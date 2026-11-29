# Developer Prompt: K & A Studios game (Studio Intro, Loading Page, Home Page, downloadable APK)

Copy everything below the line and give it to your developer (or AI coder). Fill in every `[BRACKET]` first and attach the images listed in section 3.

---

## PROMPT

You are building a new mobile game for **K & A Studios**. It must use the same structure, feel and build setup as our existing game **Kapé ni Lola** (repo `kenaya22/kape-ni-lola`): a **K & A Studios intro**, then a **Loading page**, then a **Home page**. It must also be **downloadable as an Android APK** from GitHub Actions, the same way Kapé ni Lola is.

### 1. Project details (fill in)
- Game title: **[GAME TITLE]**
- Subtitle on the loading page: **[e.g. "Isang Kuwento sa ..."]**
- Tagline under the title: **[e.g. "A Filipino ___ Story"]**
- Android app ID: **com.kanda.[shortname]** (lowercase, no spaces)
- Display name on the phone: **[GAME TITLE]**
- Main colors: primary **[#HEX]**, accent **[#HEX]**, dark text/outline **[#HEX]**, launcher-icon background **[#HEX]**
- Languages: **English + Filipino**, switchable in Settings (default: Filipino)

### 2. Tech stack (must match Kapé ni Lola)
- A **single `www/index.html`** offline web game: HTML + CSS + vanilla JavaScript. No React and no build step. Everything runs locally, with no internet needed.
- Wrapped as a native Android app with **Capacitor 7** (`@capacitor/core`, `@capacitor/android`, `@capacitor/cli`).
- `capacitor.config.json`:
  ```json
  { "appId": "com.kanda.[shortname]", "appName": "[GAME TITLE]", "webDir": "www", "server": { "androidScheme": "https" } }
  ```
- **Portrait phone layout.** The game sits in an `#app` container locked to 9:16 (`width:min(100vw, calc(100dvh * .5625)); height:100dvh`) with `container-type:size`. All sizes use **`cqw` units**, so it looks the same on every phone and on desktop.
- Each screen is a `<section class="screen" id="sc-NAME">`. Only one has the class `on` at a time. A `show('name')` function switches screens with a 0.35s fade-in.
- Save progress in `localStorage`.
- Preload the screen images in `<head>` with `<link rel="preload" as="image" href="screens/...">`.
- Every image needs an **`onerror` fallback**: if a file is missing, show a CSS or SVG version so the game never breaks.

### 3. Images I will provide (put them in `www/screens/`)
| File | Used on | Size / notes |
|---|---|---|
| `studio.jpg` | Studio intro background | Portrait 1080×1920 |
| `logo-studio.png` | K & A Studios logo | Transparent PNG, about 1000px wide |
| `loading.jpg` | Loading page background | Portrait 1080×1920 |
| `logo-title.png` | Game title logo on the loading page | Transparent PNG, about 1200px wide |
| `home.jpg` | Home page background | Portrait 1080×1920; keep the important parts at the top |
| `[character].jpg` | Main character portrait on the home page | Square, about 600×600 |
| `icon-512.png`, `icon-180.png`, `icon-64.png` | Web icon / favicon | Square |
| `assets/icon-only.png` | **Android launcher icon** source | Square 1024×1024, artwork centered |

### 4. Screen 1: K & A Studios intro (`#sc-studio`), shown first
- Full-screen `studio.jpg` that fades in and settles from 1.04× to 1.0× zoom over 1.2s.
- A dark radial shade in the center so the logo stands out, plus a soft golden glow behind the logo that slowly pulses (3s, alternating).
- `logo-studio.png` centered at about 60cqw wide. It **pops in** (moves up from below, scales from 0.6 with a slight bounce, 1s, cubic-bezier(.2,1.4,.4,1)) and has a warm drop-shadow glow.
- Fallback when the logo is missing: text **"K & A"** (big serif, mango/gold, with a 3D shadow) over **"STUDIOS"** (wide letter-spacing, cream).
- Tagline below that fades in after about 1.3s: *"Mga laro mula sa ating kuwento."*
- **Moves to the Loading page automatically after 3.4 seconds**, or right away if the player taps.

### 5. Screen 2: Loading page (`#sc-splash`)
- Full-screen `loading.jpg` (cover) that fades in.
- **Top:** a small italic white subtitle, then `logo-title.png` at about 80cqw wide with the same pop-in animation and a drop-shadow. Fallback: big title text with a dark outline. Below it, the white tagline.
- **Bottom** (about 7cqw from the bottom edge):
  - A **"Did you know? / Alam mo ba?"** card: cream background, dark outline, rounded corners. It shows a random fun fact related to the game's theme, in the selected language. Write at least 15 facts in each language.
  - A **loading bar** (70% wide, rounded, dark outline, gold fill) that fills over about 2.5–3 seconds.
  - When the bar is full, a blinking **"Tap to begin / Pindutin para magsimula"** appears.
- Tapping after loading plays a "pop" sound and opens the Home page. Taps before loading finishes do nothing.

### 6. Screen 3: Home page (`#sc-home`)
- `home.jpg` as the full background (`object-fit:cover; object-position:50% 0`). Fallback: an SVG scene.
- **Top bar:** coin pill and star pill on the left; round icon buttons on the right for **Almanac/Collection**, **Settings** and **Exit**.
- **Center:**
  - Main character portrait in a round frame (about 34cqw).
  - A speech bubble with a greeting that changes with the time of day and the player's progress.
  - A current chapter/stage card.
  - A big green **PLAY / MAGLARO** button that pulses gently.
- **Bottom navigation:** Home · Map · Shop · Quests (or as many as the game needs), each with an icon and a red notification badge.
- **Settings:** music volume, sound effects volume, language (EN/FIL), reset progress (asks first).
- **Exit:** a "Paalam!" goodbye overlay, then close the app.
- Style: a warm parchment background texture, thick dark outlines, chunky buttons with a bottom shadow, rounded fonts. Use Google Fonts **Fredoka** for UI text and **Fraunces** for titles, with offline fallbacks.

### 7. Sound
- Background music and sound effects generated with the **Web Audio API** (no audio files needed), or `.mp3` files in `www/audio/` if I provide them.
- Audio starts only after the first tap (on the studio screen), because of browser/Android autoplay rules.

### 8. Downloadable APK (same setup as Kapé ni Lola)
Create `.github/workflows/build-apk.yml`. It runs on push to `main`/`master` and can also be started manually (`workflow_dispatch`):
1. `actions/checkout@v4`
2. `actions/setup-node@v4` with Node 22
3. `actions/setup-java@v4` with Temurin, Java 21
4. `npm install --no-audit --no-fund`
5. `npx cap add android`, then `npx cap sync android`
6. `pip install Pillow`, then `python assets/generate_android_icons.py`. This script turns `assets/icon-only.png` into all `mipmap-*` launcher icons (48/72/96/144/192 px) and an adaptive icon (720px foreground centered on 1024, background color `[ICON BG #HEX]`). It also deletes Capacitor's default `ic_launcher_foreground.xml` so our icon is used.
7. A step that prints the icon lines in `AndroidManifest.xml` and lists the generated icon files.
8. `cd android && ./gradlew assembleDebug --no-daemon`
9. `actions/upload-artifact@v4`, artifact name **`[shortname]-debug-apk`**, path `android/app/build/outputs/apk/debug/app-debug.apk`, kept for 30 days.

Do **not** commit the `android/` folder; the workflow creates it every run. Add `node_modules/` and `android/` to `.gitignore`.

**How the player downloads it:** GitHub, then **Actions**, then **Build Android APK**, then the latest green run, then download **`[shortname]-debug-apk`**. Unzip it and install `app-debug.apk` on the phone (allow "install unknown apps").

### 9. Files to deliver
```
www/index.html
www/screens/            (my images)
assets/icon-only.png
assets/generate_android_icons.py
.github/workflows/build-apk.yml
capacitor.config.json
package.json            (name, version 1.0.0, Capacitor 7 dependencies, scripts: "build": "npx cap sync android")
.gitignore
README.md               (how to build and download the APK, like Kapé ni Lola's README)
```

### 10. Done when
- [ ] Opening `www/index.html` in Chrome (phone view) shows Studio, then Loading, then Home, with all animations working.
- [ ] Deleting any image still leaves a working fallback.
- [ ] The language switch changes every text on all 3 screens.
- [ ] The GitHub Action finishes green and the APK installs on Android with **our** launcher icon (not the Capacitor default).
- [ ] The app works fully offline (airplane mode).
