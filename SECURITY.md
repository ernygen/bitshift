# Security

BitShift runs entirely on the device: it makes no network requests and stores its save in `localStorage` only. The Android app is a WebView that loads the bundled `index.html`.

## Reporting a problem

Please don't open a public issue for a security problem. Use GitHub's **Report a vulnerability** button under the repository's **Security** tab, so the report stays private until a fix is out.

## Signing keys

The APK signing key (`android/key/`) is never committed. `tools/check_repo.py` fails if a key, certificate or keystore file is tracked by git.
