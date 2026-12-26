# SwarmPatch

An updater that you **embed in your own program**. A small first wave of users downloads a new version from your server and passes it
on to the others, the way a torrent works. Anyone who can't reach other users downloads from your server.

```
dotnet add package SwarmPatch
```

The first line of `Main`:

```csharp
SwarmPatch.Start("my-app", "https://updates.example.com", "PUBLIC_KEY");
```

Once your window is open:

```csharp
string text = SwarmPatch.Notice();      // returned once per installation
if (text != null) MessageBox.Show(text);

updateButton.Click += delegate { if (SwarmPatch.Restart()) Application.Exit(); };
```

Updates download in the background and are installed when the program closes.

## Building and publishing

The library goes to the output folder by itself. To support users who don't have .NET:

```
dotnet publish -c Release -r win-x64 --self-contained -p:PublishSingleFile=true
```

Publish the folder that you give to your users. The tool for this, `swarmpatch-cli`, is in `swarmpatch-<version>.zip` on the
[Releases](https://github.com/lofnyy/swarmpatch/releases/latest) page:

```
swarmpatch-cli keygen                                           creates your signing key
swarmpatch-cli publish ./publish --app my-app --version 1.0.0   publishes a version
swarmpatch-cli serve                                            runs the update server
```

## Good to know

- Runs on Windows 10 and later (x64), Linux with glibc 2.28 or later (x64) and macOS (Apple silicon and Intel), with .NET 5 or later or .NET Framework 4.5
  or later. The library is 64-bit, so 32-bit programs can't use it.
- Your users don't install anything. Every chunk is checked against the SHA-256 in your signed manifest before it is used.
- Sharing is on by default. It uses the user's internet connection, and users who connect to each other can see each other's IP
  address. Nothing is uploaded to other users until your program has fetched the sharing notice, and users can turn sharing off.
- Until version 1.0, function names and the network protocol may change.

[Integration guide](https://github.com/lofnyy/swarmpatch/blob/main/docs/integration.md#c) ·
[Publishing and hosting](https://github.com/lofnyy/swarmpatch/blob/main/docs/publishing.md) ·
[How it works](https://github.com/lofnyy/swarmpatch/blob/main/docs/how-it-works.md) ·
[Limitations](https://github.com/lofnyy/swarmpatch#limitations) ·
[Source code](https://github.com/lofnyy/swarmpatch)
