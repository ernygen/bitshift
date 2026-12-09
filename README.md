<p align="center"><img src="docs/media/banner.png" alt="BitShift: from LCD to HD. The same Snake game shown in all eight graphics eras." width="100%"></p>

<p align="center">
  <b>A pocket arcade that starts on a green phone LCD and grows up while you play.</b><br>
  14 one-thumb mini-games · 8 graphics eras · a story mode with Bit · one HTML file
</p>

<p align="center">
  <img alt="single file" src="https://img.shields.io/badge/single%20file-index.html-c7f0d8?labelColor=43523d">
  <img alt="no dependencies" src="https://img.shields.io/badge/dependencies-none-c7f0d8?labelColor=43523d">
  <img alt="platforms" src="https://img.shields.io/badge/plays%20on-Android%20%7C%20browser-c7f0d8?labelColor=43523d">
  <a href="LICENSE"><img alt="MIT license" src="https://img.shields.io/badge/license-MIT-c7f0d8?labelColor=43523d"></a>
  <a href=".github/workflows/check.yml"><img alt="checks" src="https://github.com/ernygen/bitshift/actions/workflows/check.yml/badge.svg"></a>
</p>

<p align="center">
  <a href="https://ernygen.github.io/bitshift/"><b>▶ Play in your browser</b></a> · <a href="https://github.com/ernygen/bitshift/releases/latest"><b>⬇ Download for Android</b></a>
</p>

<p align="center">
  <a href="docs/media/trailer.mp4"><img src="docs/media/demo.gif" alt="Trailer: a green LCD Snake turns into color, 16-bit, 32-bit, 2.5D, voxel, low-poly and HD 3D, then Runner, Crate Blast and the Journey hub." width="300"></a><br>
  <sub>▶ <a href="docs/media/trailer.mp4">Watch the 20 s trailer with sound</a></sub>
</p>

## Contents

- [What is it?](#what-is-it)
- [The eight eras](#the-eight-eras)
- [Games](#games)
- [Play](#play)
- [Build the Android app](#build-the-android-app)
- [How it works](#how-it-works)
- [Development](#development)
- [Roadmap](#roadmap)
- [Changelog](#changelog)
- [License](#license)

## What is it?

Remember playing Snake on an old phone? BitShift begins right there: a 64×112 monochrome LCD, a pixel font, a beep. Every game you play earns XP, and XP moves the whole arcade forward in time. Colors arrive, then 16-bit sprites, a tilted 2.5D board, voxels, faceted low-poly and finally real 3D chase cameras.

Nothing is swapped out. Each era is a new renderer for the **same** game logic, so the snake you steer in HD is the very snake from the LCD, just seen through better hardware.

- **One thumb.** Swipe, drag or tap. Arrow keys, Space and Enter work on a keyboard.
- **One life.** Every game starts with one heart; boosters inside the game can raise it to three.
- **Journey.** Bit, a pixel creature who escaped the LCD, picks your next stop, chats between games and evolves with every era.
- **Offline.** One `index.html`, no libraries, no network calls. The 3D renderer is a small hand-written WebGL2 engine.

## The eight eras

<p align="center"><img src="docs/media/eras.png" alt="The same Snake run captured in LCD, Color, 16-bit, 32-bit, 2.5D, Voxel, Low-poly and HD 3D." width="100%"></p>

| Era | Unlocks at | What changes |
|---|---:|---|
| LCD | 0 XP | Monochrome 64×112 screen, ghosting, beeps |
| Color | 2,000 | Color LCD palettes |
| 16-bit | 6,000 | Detailed sprites, parallax backdrops |
| 32-bit | 13,000 | Hi-res art, smooth scenes |
| 2.5D | 20,000 | Tilted board, thick blocks, shadows |
| Voxel | 30,000 | Every sprite extruded into cubes (WebGL2) |
| Low-poly | 43,000 | Faceted meshes with a follow camera |
| HD 3D | 60,000 | Smooth shading, highlights, fog; Snake, Racer, Space War and Runner become true 3D |

A full run from LCD to HD takes roughly five hours of play. If a device has no WebGL2, the 3D eras fall back to 32-bit art.

## Games

<table>
<tr>
<td align="center"><img src="docs/media/games/yilan.png" width="160" alt="Snake in HD"><br><b>Snake</b><br><sub>swipe · from the start</sub></td>
<td align="center"><img src="docs/media/games/yaris.png" width="160" alt="Racer in HD"><br><b>Racer</b><br><sub>swipe · from the start</sub></td>
<td align="center"><img src="docs/media/games/top.png" width="160" alt="Bounce in 32-bit"><br><b>Bounce</b><br><sub>drag · from the start</sub></td>
<td align="center"><img src="docs/media/games/duvar.png" width="160" alt="Brick Break in color"><br><b>Brick Break</b><br><sub>drag · 100 XP</sub></td>
<td align="center"><img src="docs/media/games/kule.png" width="160" alt="Tower with the Apartment skin"><br><b>Tower</b><br><sub>tap · 250 XP</sub></td>
</tr>
<tr>
<td align="center"><img src="docs/media/games/kanat.png" width="160" alt="Flap in 16-bit"><br><b>Flap</b><br><sub>tap · 650 XP</sub></td>
<td align="center"><img src="docs/media/games/uzay.png" width="160" alt="Space War in HD"><br><b>Space War</b><br><sub>drag · 950 XP</sub></td>
<td align="center"><img src="docs/media/games/catisma.png" width="160" alt="Shootout on the LCD"><br><b>Shootout</b><br><sub>stick · 1,650 XP</sub></td>
<td align="center"><img src="docs/media/games/kosucu.png" width="160" alt="Runner in HD 3D"><br><b>Runner</b><br><sub>tap · 16-bit era</sub></td>
<td align="center"><img src="docs/media/games/hopper.png" width="160" alt="Hopper in 2.5D"><br><b>Hopper</b><br><sub>swipe · 2.5D era</sub></td>
</tr>
<tr>
<td align="center"><img src="docs/media/games/bomba.png" width="160" alt="Crate Blast in voxel"><br><b>Crate Blast</b><br><sub>swipe · Voxel era</sub></td>
<td align="center"><img src="docs/media/games/slalom.png" width="160" alt="Slalom in low-poly"><br><b>Slalom</b><br><sub>drag · Low-poly era</sub></td>
<td align="center"><img src="docs/media/games/puck.png" width="160" alt="Puck Duel in HD"><br><b>Puck Duel</b><br><sub>drag · HD era</sub></td>
<td align="center"><img src="docs/media/games/pist.png" width="160" alt="Circuit in 32-bit: a top-down race track with four cars"><br><b>Circuit</b><br><sub>hold left/right · 32-bit era</sub></td>
<td></td>
</tr>
</table>

From 32-bit on, each era brings its own game, built for what that era can do. Circuit is a top-down race: three laps against three rivals, hold the left or right side of the screen to steer, finish on the podium to reach the next track. The shop sells skins with the gold you earn (one fifth of your XP), for example LCD palettes, balls, cars, snakes and an Apartment tower whose floors hang from a crane.

## Play

**In a browser:** play at **[ernygen.github.io/bitshift](https://ernygen.github.io/bitshift/)**, or open `index.html` from a clone. That's it: no server, no build step. It's made for a phone held upright; on a desktop, use the arrow keys, Space and Enter (Esc goes back).

**On Android:** download `BitShift.apk` from the [latest release](https://github.com/ernygen/bitshift/releases/latest) and open it on the phone (allow installs from your browser or file manager when Android asks). Or build it yourself (below).

## Build the Android app

`android/build_apk.py` builds the APK **without the Android SDK**. It hand-writes a tiny WebView activity (`classes.dex`), the binary manifest and resources, zip-aligns them and signs with APK Signature Scheme v2.

```bash
pip install pillow cryptography
python3 android/build_apk.py index.html BitShift.apk android/key
```

`android/key/` holds your signing key. It is created on the first run and is git-ignored; keep it safe, because Android only installs updates signed with the same key.

## How it works

Everything lives in `index.html`:

- **One logic, many renderers.** Each game exposes `scene()`: a plain list of objects with a role (player, enemy, item…). Every era has its own renderer for that list: the LCD pixel grid, an up-scaler for 16/32-bit art, a tilted board for 2.5D, instanced cubes for voxels, height-field meshes for low-poly and a perspective matrix pipeline for HD.
- **Family resemblance rule.** Silhouettes, proportions, role colors and hit boxes never change; resolution, light, depth and camera do. A new-era sprite scaled back to 64×112 should still read as the old one.
- **Performance.** The 3D eras draw the piece layer at low resolution, cache models on the sprite itself and drop to half resolution when frames take too long.
- **Saves** live in `localStorage`. Append `?dev` to the URL for the developer mode (all eras open, overflow warnings in the console).

The design log, phase by phase, is in [`PLAN.md`](PLAN.md) (Turkish).

## Development

```bash
python3 tools/check_repo.py              # repo hygiene: media links, no secrets, valid files
npm i --no-save playwright && npx playwright install chromium
node tools/smoke.js                       # boots the game headless and plays a few frames of every game in every era
```

Both run on every push through GitHub Actions ([`check.yml`](.github/workflows/check.yml)). See [CONTRIBUTING.md](CONTRIBUTING.md) before sending changes and [SECURITY.md](SECURITY.md) to report a problem.

## Roadmap

Ideas being considered, not started yet:

- **16:9 landscape layout for the web.** First a landscape frame around the portrait screen (Bit and the story on one side, XP, lives and era info on the other) that evolves with the eras, from an old phone body to a modern HUD. Then true widescreen play for the games that gain the most from it: the HD 3D games, Runner, Flap, Racer, Puck Duel and Slalom. The Android app stays portrait.

Have an idea? [Open an issue](https://github.com/ernygen/bitshift/issues/new/choose).

## Changelog

See [CHANGELOG.md](CHANGELOG.md).

## License

[MIT](LICENSE) © 2026 ernygen
