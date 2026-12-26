# SwarmPatch

An updater that you **embed in your own program**. A small first wave of users downloads a new version from your server and passes it
on to the others, the way a torrent works. Anyone who can't reach other users downloads from your server.

```
pip install swarmpatch
```

```python
import swarmpatch

swarmpatch.start("my-app", "https://updates.example.com", "PUBLIC_KEY")
text = swarmpatch.notice()              # returned once per installation
if text:
    show(text)                          # tell the user that updates are shared


def update_now():                       # connect this to a button
    if swarmpatch.restart():
        window.destroy()                # close the program as usual
```

Updates download in the background and are installed when the program closes.

## Building and publishing

PyInstaller packs the library into your program by itself, so your users don't even need Python:

```
pyinstaller --onefile --noconsole program.py
```

The package also installs `swarmpatch-cli`, a tool that is only for you:

```
swarmpatch-cli keygen                                           creates your signing key
swarmpatch-cli publish ./dist --app my-app --version 1.0.0      publishes a version
swarmpatch-cli serve                                            runs the update server
```

## Good to know

- Runs on Windows 10 and later (x64), Linux with glibc 2.28 or later (x64) and macOS (Apple silicon and Intel), with Python 3.10 or later.
- Your users don't install anything. Every chunk is checked against the SHA-256 in your signed manifest before it is used.
- Sharing is on by default. It uses the user's internet connection, and users who connect to each other can see each other's IP
  address. Nothing is uploaded to other users until your program has fetched the sharing notice, and users can turn sharing off.
- Until version 1.0, function names and the network protocol may change.

[Integration guide](https://github.com/lofnyy/swarmpatch/blob/main/docs/integration.md#python) ·
[Publishing and hosting](https://github.com/lofnyy/swarmpatch/blob/main/docs/publishing.md) ·
[How it works](https://github.com/lofnyy/swarmpatch/blob/main/docs/how-it-works.md) ·
[Limitations](https://github.com/lofnyy/swarmpatch#limitations) ·
[Source code](https://github.com/lofnyy/swarmpatch)
