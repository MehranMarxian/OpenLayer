#!/bin/bash
# Rebuild "Layer by Layer" and copy it to docs/tutorial/ (served by GitHub Pages).
#   1. pages  -> out/print.html     (Python, no dependencies beyond fontTools/brotli/pypdf)
#   2. PDF    -> out/*.pdf          (Playwright Chromium + pdf-lib; fails on overflow)
#   3. checks -> link/field counts
#   4. web    -> out/*-Companion.html, then both copied to docs/tutorial/
set -euo pipefail
cd "$(dirname "$0")"
python3 -I build.py
node make_pdf.mjs ../out/OpenLayer-Tutorial.pdf
python3 -I verify_pdf.py ../out/OpenLayer-Tutorial.pdf
python3 -I build_web.py
mkdir -p ../../docs/tutorial
cp ../out/OpenLayer-Tutorial.pdf ../../docs/tutorial/OpenLayer-Tutorial.pdf
cp ../out/OpenLayer-Tutorial-Companion.html ../../docs/tutorial/index.html
echo "copied to docs/tutorial/"
