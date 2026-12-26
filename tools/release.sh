#!/usr/bin/env bash
# Publishes the version in Cargo.toml on the Releases page, under the name of whoever runs this: release.sh
# Uses the files that GitHub Actions built and tested. Before this, push the commit and start the "test" workflow
# by hand (gh workflow run test.yml); started that way, it also tests on Macs with Apple silicon.
#
# release.sh --packages <folder> publishes nothing: it fetches the packages for PyPI, npm and NuGet that were built
# together with the released files. publish.yml does this.
set -euo pipefail
cd "$(dirname "$0")/.."
version=$(sed -n 's/^version = "\(.*\)"$/\1/p' Cargo.toml | head -1); packages=
if [ "${1:-}" = --packages ]; then
  packages=$2; commit=$(gh release view "v$version" --json targetCommitish --jq .targetCommitish)
else
  commit=$(git rev-parse HEAD)
  [ -z "$(git status --porcelain)" ] || { echo "ERROR: there are uncommitted changes"; exit 1; }
fi
run=$(gh run list --workflow test.yml --event workflow_dispatch --commit "$commit" --status success --limit 1 --json databaseId --jq '.[].databaseId')
[ -n "$run" ] || { echo "ERROR: no successful test run that was started by hand for $commit"; exit 1; }
tmp=$(mktemp -d); trap 'rm -rf "$tmp"' EXIT
gh run download "$run" -n release -D "$tmp"
[ "$(cat "$tmp/version.txt")" = "$version" ] || { echo "ERROR: run $run built version $(cat "$tmp/version.txt"), not $version"; exit 1; }
if [ -n "$packages" ]; then mkdir -p "$packages"; cp "$tmp"/packages/* "$packages/"; ls -l "$packages"; exit; fi
(cd "$tmp/files" && sha256sum -c SHA256SUMS.txt)
gh release create "v$version" "$tmp"/files/* --target "$commit" --title "SwarmPatch $version" --notes-file "$tmp/notes.md"
