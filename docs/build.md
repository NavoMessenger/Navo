---
layout: default
lang: en
title: Build Navo Messenger from source
description: Get the Navo client source, check your Flutter toolchain and choose a build target for Android, iOS, macOS or Windows.
permalink: /build.html
nav_order: 3
last_modified_at: "2026-12-21"
---

# Build Navo Messenger from source

For an everyday installation, [choose a download for your device](/download.html). To compile Navo, use the [Navo-Client source repository](https://github.com/NavoMessenger/Navo-Client). The separate [Navo releases repository](https://github.com/NavoMessenger/Navo/releases) hosts the website and published packages.

## Check the target and tools

Use the [build instructions for your checkout](https://github.com/NavoMessenger/Navo-Client/blob/main/docs/BUILD.md) to match Flutter, native dependencies and signing tools. A successful Flutter check alone does not verify the TDLib libraries for your target.

| Target | Build host | Check first |
| --- | --- | --- |
| Android APK or AAB | Linux x86_64 or Apple silicon Mac | JDK, Android SDK, NDK and the Firebase configuration |
| iOS IPA | macOS | Xcode, CocoaPods and provisioning |
| macOS DMG or PKG | Apple silicon Mac | Xcode, CocoaPods and the signing identity for your distribution channel |
| Windows EXE or ZIP | Windows x64 | Visual Studio C++ tooling, Git Bash and [the Windows Flutter pin](https://github.com/NavoMessenger/Navo-Client/blob/main/windows/flutter_sdk.version) |

## Prepare a checkout {#clone--setup}

```bash
git clone https://github.com/NavoMessenger/Navo-Client.git
cd Navo-Client
flutter doctor -v
flutter pub get
dart pub get --directory buildscripts
python3 scripts/release/credentials.py client-env
```

Use your own [Telegram API credentials](https://my.telegram.org/apps). Follow the [credential setup instructions](https://github.com/NavoMessenger/Navo-Client/blob/main/docs/BUILD.md#credentials) for the selected platform. Keep signing keys and passwords out of source control and out of the distributed app.

## Android {#build-android}

For a single ARM64 APK, initialize the Android target and complete its local configuration before running the build.

```bash
python3 scripts/release/credentials.py init --platform android
python3 scripts/release/credentials.py run android -- --arch=arm64
```

For an Android App Bundle, use the Android build command with `--aab` in place of `--arch=arm64`.

## Windows {#build-windows}

Run these commands in PowerShell. For a portable build, extract the entire ZIP and keep the libraries beside the executable.

```powershell
python scripts/release/credentials.py init --platform windows
python scripts/release/credentials.py run windows -- --arch=amd64
```

## macOS {#build-macos}

Choose the distribution channel before configuring signing. This command targets Apple silicon.

```bash
python3 scripts/release/credentials.py init --platform macos
python3 scripts/release/credentials.py run macos -- --arch=arm64
```

## iOS {#ios}

Check that the bundle identifier, signing team and provisioning profile agree in Xcode before creating an archive.

```bash
python3 scripts/release/credentials.py init --platform ios
python3 scripts/release/credentials.py run ios
```

## TDLib native libraries

If a build cannot load TDLib, check the target architecture and native library paths in the [native build reference](https://github.com/NavoMessenger/Navo-Client/blob/main/docs/BUILD.md#native-libraries-and-symbols) before changing Dart dependencies.

## CI

See the [client workflow instructions](https://github.com/NavoMessenger/Navo-Client/blob/main/docs/BUILD.md#github-actions) for automation and packaging. A local build does not publish a release.

## Related

[English](https://github.com/NavoMessenger/Navo-Client/blob/main/docs/BUILD.md) · [简体中文](https://github.com/NavoMessenger/Navo-Client/blob/main/docs/BUILD.zh-CN.md) · [Русский](https://github.com/NavoMessenger/Navo-Client/blob/main/docs/BUILD.ru.md) · [Español](https://github.com/NavoMessenger/Navo-Client/blob/main/docs/BUILD.es.md) · [Português](https://github.com/NavoMessenger/Navo-Client/blob/main/docs/BUILD.pt-BR.md) · [العربية](https://github.com/NavoMessenger/Navo-Client/blob/main/docs/BUILD.ar.md) · [فارسی](https://github.com/NavoMessenger/Navo-Client/blob/main/docs/BUILD.fa.md) · [Türkçe](https://github.com/NavoMessenger/Navo-Client/blob/main/docs/BUILD.tr.md) · [Bahasa Indonesia](https://github.com/NavoMessenger/Navo-Client/blob/main/docs/BUILD.id.md) · [日本語](https://github.com/NavoMessenger/Navo-Client/blob/main/docs/BUILD.ja.md)
