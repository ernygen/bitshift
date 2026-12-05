# Contributing to BitShift

Thanks for wanting to help. BitShift is small on purpose, so a few house rules keep it that way.

## Ground rules

- **One file.** The game is `index.html` and nothing else: no libraries, no build step, no network calls.
- **Family resemblance.** A new era may change resolution, light, depth and camera. It must keep silhouettes, proportions, role colors and hit boxes. Scaled back to 64×112, a new sprite should still read as the old one.
- **Logic stays 2D.** Renderers draw the object list a game returns from `scene()`; they never change how the game plays.
- **One life.** Every game starts with one heart; extra hearts (max 3) only come from in-game boosters.
- **English** for all on-screen text. Run with `?dev` and watch the console: text that leaves the screen is logged as `OVF`.
- **Saves are sacred.** Never rename the save key or the Android package. When the save format changes, add a migration.

## Before you open a pull request

```bash
python3 tools/check_repo.py
node tools/smoke.js
```

Both must pass. If you change visuals, add before/after screenshots to the pull request. If players will notice the change, add a line under **Unreleased** in [CHANGELOG.md](CHANGELOG.md).

## Never commit

- Anything under `android/key/` (signing keys).
- Built APKs or other generated files (`*.apk`, `brag-output/`).
