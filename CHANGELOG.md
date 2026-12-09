# Changelog

All notable changes to BitShift. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and versions follow [Semantic Versioning](https://semver.org/).

## [Unreleased]

### Added
- **Circuit** (32-bit era): a top-down race on three tracks, three laps against three rival cars. Hold the left or right half of the screen to steer; finishing last costs a heart. New badge *Podium*.
- `sides` touch mode: hold the left or right half of the screen.
- README with a banner, an eras strip, game screenshots, a demo GIF and a 20 s trailer (`docs/media/`).
- `CHANGELOG.md`, `CONTRIBUTING.md`, `SECURITY.md` and an MIT `LICENSE`.
- Link-preview tags (`og:*`) in `index.html` and a social image, ready for GitHub Pages.
- Issue templates for bugs and ideas.
- `tools/check_repo.py` (repo hygiene) and `tools/smoke.js` (headless boot of every game in every era), run on each push by GitHub Actions.

### Fixed
- Journey road progress was reset on every launch since the Voxel-era update (a save-migration check ran again on each launch). Progress now stays; players who were affected get the skipped chests again.

## [1.0.0] - 2026-12-05

The full trip from LCD to HD.

### Added
- **Modern HD era:** smooth per-vertex shading, highlights, distance fog; Snake, Racer, Space War and Runner get real 3D chase cameras. New game **Puck Duel**.
- **Low-poly era:** faceted height-field meshes with a follow camera. New game **Slalom**.
- **Voxel era:** a hand-written WebGL2 renderer extrudes every sprite into cubes. New game **Crate Blast**.
- **Journey** story mode with Bit, replacing Random Tour: Bit picks the next stop, talks between games and evolves with the eras.
- **Apartment** skin for Tower: floors hang from a crane and drop on tap.
- Pick a game is sorted by era.

### Changed
- Release mode by default; developer mode only with `?dev`.
- XP curve tuned for about five hours from LCD to HD, with per-game XP balance.
- The 3D eras draw the piece layer at low resolution, cache models and lower the resolution on slow devices.

### Fixed
- Eras screen: the XP info no longer overlaps the era list.
- Runner frame-rate drop in the 3D eras.

## 0.5.0 - 2026-12-05

### Added
- **2.5D era:** tilted board, thick blocks, shadows and an era-shift animation. New game **Hopper**.
- **32-bit** art for all games.
- Lives: every game starts with one heart; in-game boosters raise it to three.

### Changed
- Renamed to **BitShift** (save key and package name kept, so old saves and installs carry over).
- English only.
- Nine core games: Refleks, Sayı Ezberi, Renk Kapısı, Balon Avı and Blok were removed.

## 0.1.0 - 2026-12-05

### Added
- First version as *Sürpriz Salonu*: LCD and color games, 16-bit era, chest road, VHS effect, era-bound games and skins.

[Unreleased]: https://github.com/ernygen/bitshift/compare/v1.0.0...HEAD
[1.0.0]: https://github.com/ernygen/bitshift/releases/tag/v1.0.0
