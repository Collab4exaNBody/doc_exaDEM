#!/bin/bash
# Builds the English and French sites in site/en and site/fr, plus the root redirect pages.
# usage: scripts/build.sh [--serve [port]]
set -e
cd "$(dirname "$0")/.."
python3 scripts/nav.py
zensical build --clean -f zensical.toml
zensical build --clean -f zensical.fr.toml
python3 scripts/redirects.py site
if [ "$1" == "--serve" ]; then
  PORT=${2:-8000}
  echo "Serving site/ on http://localhost:${PORT}/ (both languages)"
  python3 -m http.server "${PORT}" --directory site
fi
