#!/usr/bin/env python3
"""Repo hygiene for BitShift, no dependencies.

- every local link and image in the Markdown files points to a file that exists
- no signing key, certificate or keystore is tracked by git
- index.html is one self-contained file: no external scripts, styles or network calls
  (absolute URLs are allowed only in <meta> tags, which browsers never fetch)
- CHANGELOG.md keeps an Unreleased section
"""
import os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
errors = []

tracked = subprocess.run(['git', 'ls-files'], cwd=ROOT, capture_output=True, text=True, check=True).stdout.split()

# 1. links in Markdown
for md in [f for f in tracked if f.endswith('.md')]:
    text = open(os.path.join(ROOT, md), encoding='utf-8').read()
    targets = re.findall(r'\]\(([^)\s]+)\)', text) + re.findall(r'(?:src|href)="([^"]+)"', text)
    for t in targets:
        if re.match(r'^(https?:|mailto:|#)', t):
            continue
        path = os.path.normpath(os.path.join(ROOT, os.path.dirname(md), t.split('#')[0]))
        if not os.path.exists(path):
            errors.append(f'{md}: broken link {t}')

# 2. secrets
SECRET = re.compile(r'(^|/)android/key/|\.(pem|der|jks|keystore|p12|pfx|key)$|(^|/)\.env(\.|$)', re.I)
for f in tracked:
    if SECRET.search(f):
        errors.append(f'secret-looking file is tracked: {f}')

# 3. single self-contained file
html = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()
for pat, why in [(r'<script[^>]+src=', 'external script'), (r'<link[^>]+stylesheet', 'external stylesheet'),
                 (r'\bfetch\(|XMLHttpRequest|WebSocket|sendBeacon|<(?:img|iframe|audio|video|source)[^>]+src="https?:', 'network access')]:
    if re.search(pat, html):
        errors.append(f'index.html: {why} found')
if re.search(r'https?://', re.sub(r'<meta[^>]*>', '', html)):
    errors.append('index.html: absolute URL outside a <meta> tag')

# 4. changelog
if '## [Unreleased]' not in open(os.path.join(ROOT, 'CHANGELOG.md'), encoding='utf-8').read():
    errors.append('CHANGELOG.md: missing "## [Unreleased]" section')

for e in errors:
    print('✗', e)
print('repo check:', 'FAILED' if errors else 'ok')
sys.exit(1 if errors else 0)
