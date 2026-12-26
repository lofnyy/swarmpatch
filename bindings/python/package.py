#!/usr/bin/env python3
"""Builds the packages for PyPI, one per system: package.py <version> <folder of tools/package.sh> <output folder>

The folder holds windows-x64, linux-x64, macos and LICENSES.txt; systems that are missing are skipped.
"""
import base64
import hashlib
import pathlib
import sys
import zipfile

HERE = pathlib.Path(__file__).parent
SYSTEMS = {  # folder: library, command-line tool, tag that tells pip where the package runs
    "windows-x64": ("swarmpatch.dll", "swarmpatch-cli.exe", "py3-none-win_amd64"),
    "linux-x64": ("libswarmpatch.so", "swarmpatch-cli", "py3-none-manylinux_2_28_x86_64"),
    "macos": ("libswarmpatch.dylib", "swarmpatch-cli", "py3-none-macosx_10_12_universal2"),
}
METADATA = """\
Metadata-Version: 2.4
Name: swarmpatch
Version: {version}
Summary: Peer-to-peer updater that you embed in your program: users pass new versions on to each other, like a torrent
Author: lofnyy
License-Expression: MIT
License-File: LICENSE
License-File: LICENSES.txt
Keywords: auto-update,updater,self-update,p2p,peer-to-peer,pyinstaller
Classifier: Development Status :: 4 - Beta
Classifier: Environment :: Win32 (MS Windows)
Classifier: Environment :: X11 Applications
Classifier: Environment :: MacOS X
Classifier: Intended Audience :: Developers
Classifier: Operating System :: Microsoft :: Windows
Classifier: Operating System :: POSIX :: Linux
Classifier: Operating System :: MacOS
Classifier: Programming Language :: Python :: 3
Classifier: Programming Language :: Rust
Classifier: Topic :: System :: Software Distribution
Requires-Python: >=3.10
Project-URL: Homepage, https://github.com/lofnyy/swarmpatch
Project-URL: Documentation, https://github.com/lofnyy/swarmpatch/blob/main/docs/integration.md#python
Project-URL: Changelog, https://github.com/lofnyy/swarmpatch/blob/main/CHANGELOG.md
Project-URL: Issues, https://github.com/lofnyy/swarmpatch/issues
Description-Content-Type: text/markdown

"""


def build(version, source, out, system):
    library, tool, tag = SYSTEMS[system]
    info = f"swarmpatch-{version}.dist-info"
    files = {
        "swarmpatch/__init__.py": (HERE / "swarmpatch.py").read_bytes(),
        f"swarmpatch/{library}": (source / system / library).read_bytes(),
        # PyInstaller finds these through the entry point and then packs the library into the program.
        "swarmpatch/_pyinstaller/__init__.py": (HERE / "pyinstaller/__init__.py").read_bytes(),
        "swarmpatch/_pyinstaller/hook-swarmpatch.py": (HERE / "pyinstaller/hook-swarmpatch.py").read_bytes(),
        # For the developer only: pip puts it next to its own commands, PyInstaller doesn't pack it.
        f"swarmpatch-{version}.data/scripts/{tool}": (source / system / tool).read_bytes(),
        f"{info}/licenses/LICENSE": (HERE / "../../LICENSE").read_bytes(),
        f"{info}/licenses/LICENSES.txt": (source / "LICENSES.txt").read_bytes(),
        f"{info}/entry_points.txt": b"[pyinstaller40]\nhook-dirs = swarmpatch._pyinstaller:hook_dirs\n",
        f"{info}/METADATA": METADATA.format(version=version).encode() + (HERE / "README.md").read_bytes(),
        f"{info}/WHEEL": f"Wheel-Version: 1.0\nGenerator: swarmpatch\nRoot-Is-Purelib: false\nTag: {tag}\n".encode(),
    }
    checksum = lambda data: base64.urlsafe_b64encode(hashlib.sha256(data).digest()).rstrip(b"=").decode()
    record = [f"{name},sha256={checksum(data)},{len(data)}" for name, data in files.items()]
    files[f"{info}/RECORD"] = "\n".join([*record, f"{info}/RECORD,,", ""]).encode()
    path = out / f"swarmpatch-{version}-{tag}.whl"
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for name, data in files.items():
            # A fixed date and fixed rights, so that the same files always make the same package.
            entry = zipfile.ZipInfo(name)
            entry.external_attr = (0o100755 if "/scripts/" in name else 0o100644) << 16
            entry.compress_type = zipfile.ZIP_DEFLATED
            z.writestr(entry, data)
    print(path.name, path.stat().st_size)


if __name__ == "__main__":
    version, source, out = sys.argv[1], pathlib.Path(sys.argv[2]), pathlib.Path(sys.argv[3])
    for system in SYSTEMS:
        if (source / system).is_dir():
            build(version, source, out, system)
