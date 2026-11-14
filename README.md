# Kapé ni Lola — Android APK build

This repository packages the existing Kapé ni Lola V2 HTML game as a native Android application using Capacitor. The game remains a local/offline web app inside the Android WebView; it is **not** a hosted website or a PWA-only build.

## App icon

The Android launcher icon is generated from `assets/icon-only.png` (the supplied Kapé ni Lola artwork) during the GitHub Actions build. The generated icon is included in the installed APK; no manual Android Studio steps are needed.

## Build an APK with GitHub Actions

1. Create a GitHub repository and upload/push the contents of this folder to the repository root.
2. Open **Actions** and enable workflows if GitHub asks.
3. Run **Build Android APK** with **Run workflow**, or push to `main` / `master`.
4. Open the completed workflow run and download the `kape-ni-lola-debug-apk` artifact.
5. Extract the artifact ZIP. Install `app-debug.apk` on an Android device (allow installation from that source if prompted).

The workflow creates the Capacitor Android project during the run, syncs the `www/` game files, builds the APK, and uploads it as an artifact. No Android Studio project needs to be committed.

## Local build (optional)

Requirements: Node.js 22, Java 21, Android SDK.

```bash
npm ci
npx cap add android
npx cap sync android
cd android
./gradlew assembleDebug
```

APK output: `android/app/build/outputs/apk/debug/app-debug.apk`.

## App details

- Android application ID: `com.kapeni.lola`
- Display name: `Kapé ni Lola`
- Web assets: `www/`
- Save data: browser WebView local storage on the device

This workflow produces an installable **debug APK**. A Play Store-ready signed release (AAB/APK) requires a release signing keystore and GitHub Secrets; do not publish the debug APK to the Play Store.
