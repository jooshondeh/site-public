#!/usr/bin/env python3
"""Build the public GitHub Pages files without publishing repository documents.

Use `python3 scripts/build_site.py` for _site, or add `--output dist` for a
local preview. Only these two disposable output directories may be replaced.
"""
from pathlib import Path
import argparse
import shutil

ROOT = Path(__file__).resolve().parent.parent
PUBLIC_FILES = (
    'index.html', '404.html', 'robots.txt', 'sitemap.xml', 'CNAME', '.nojekyll',
    'social-preview.png', 'nexgenbinary-logo.png', 'favicon.ico', 'favicon.svg',
    'favicon-16x16.png', 'favicon-32x32.png', 'favicon-192x192.png',
    'favicon-512x512.png', 'apple-touch-icon.png',
)
PUBLIC_DIRECTORIES = ('assets', 'book', 'privacy', 'terms', 'accessibility', '.well-known')

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', choices=('_site', 'dist'), default='_site')
    args = parser.parse_args()
    destination = ROOT / args.output
    missing = [name for name in (*PUBLIC_FILES, *PUBLIC_DIRECTORIES) if not (ROOT / name).exists()]
    if missing:
        raise SystemExit('Missing public source files: ' + ', '.join(missing))
    if destination.is_symlink():
        raise SystemExit('Refusing to replace a symlink as the build output.')
    if destination.exists():
        shutil.rmtree(destination)
    destination.mkdir()
    for name in PUBLIC_FILES:
        shutil.copyfile(ROOT / name, destination / name)
    for name in PUBLIC_DIRECTORIES:
        shutil.copytree(ROOT / name, destination / name)
    count = sum(1 for item in destination.rglob('*') if item.is_file())
    print(f'Built {count} public files in {destination.name}/. Repository documents stay outside the deployment.')

if __name__ == '__main__':
    main()
