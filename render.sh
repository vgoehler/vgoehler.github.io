#!/usr/bin/env bash
# Renders both languages into docs/. Quarto clears docs/ on a full render,
# so the German profile renders into _site_de/ and is copied in afterwards.
set -euo pipefail
cd "$(dirname "$0")"
python3 scripts/de_categories.py
quarto render --profile en
quarto render --profile de
rm -rf docs/de
cp -r _site_de/de docs/de
