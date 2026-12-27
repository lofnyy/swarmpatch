# SwarmPatch

An updater that you **embed in your own program**. A small first wave of users downloads a new version from your server and passes it
on to the others, the way a torrent works. Anyone who can't reach other users downloads from your server.

Add `swarmpatch.js` and the library (`swarmpatch.dll`, `libswarmpatch.so` or `libswarmpatch.dylib`) to your program. You'll find
them in `swarmpatch-<version>.zip` on the [Releases](https://github.com/lofnyy/swarmpatch/releases/latest) page. There is no build step.

```js
const swarmpatch = require('./swarmpatch');

swarmpatch.start('my-app', 'https://updates.example.com', 'PUBLIC_KEY');
const text = swarmpatch.notice();       // returned once per installation
if (text) show(text);                   // tell the user that updates are shared

// "Update now" button; the program is updated and reopened once it has closed
if (swarmpatch.ready() && swarmpatch.restart()) process.exit();
```

Updates download in the background and are installed when the program closes. SwarmPatch has no dependencies.

## Publishing

Publish the folder that you give to your users. The tool for this, `swarmpatch-cli`, is in the same zip file:

```
swarmpatch-cli keygen                                           creates your signing key
swarmpatch-cli publish ./build --app my-app --version 1.0.0     publishes a version
swarmpatch-cli serve                                            runs the update server
```

## Good to know

- Runs on Windows 10 and later (x64), Linux with glibc 2.28 or later (x64) and macOS (Apple silicon and Intel).
- In Electron, call SwarmPatch from the main process. Electron has only been tested on Windows. electron-builder needs
  `"extraResources": ["swarmpatch.dll"]`, Electron Forge needs `asar: { unpack: '*.{dll,so,dylib}' }`.
- Your users don't install anything. Every chunk is checked against the SHA-256 in your signed manifest before it is used.
- Sharing is on by default. It uses the user's internet connection, and users who connect to each other can see each other's IP
  address. Nothing is uploaded to other users until your program has fetched the sharing notice, and users can turn sharing off.
- Until version 1.0, function names and the network protocol may change.

[Integration guide](https://github.com/lofnyy/swarmpatch/blob/main/docs/integration.md#nodejs-and-electron) ·
[Publishing and hosting](https://github.com/lofnyy/swarmpatch/blob/main/docs/publishing.md) ·
[How it works](https://github.com/lofnyy/swarmpatch/blob/main/docs/how-it-works.md) ·
[Limitations](https://github.com/lofnyy/swarmpatch#limitations) ·
[Source code](https://github.com/lofnyy/swarmpatch)
