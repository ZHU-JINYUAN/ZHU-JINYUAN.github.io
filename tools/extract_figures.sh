#!/bin/sh
# Extract embedded images and full-page renders from a paper PDF, plus figure captions.
# Usage: sh tools/extract_figures.sh <paper.pdf> <slug>
# Output: sources/<slug>/figures/ (embedded images), sources/<slug>/page-renders/ (150 dpi), captions.txt
# For reading only: these are the publisher's images, never copy them into posts/.
set -e
pdf="$1"; slug="$2"; out="sources/$slug"
mkdir -p "$out/figures" "$out/page-renders"
pdfimages -png "$pdf" "$out/figures/img"
pdftoppm -r 150 -png "$pdf" "$out/page-renders/page"
pdftotext "$pdf" - | grep -nE '^\s*(图|表|Fig\.?|Figure|Table)\s*[0-9]+' > "$out/captions.txt" || true
# drop tiny fragments (< 8 KB): usually equation glyphs, not figures
find "$out/figures" -name '*.png' -size -8k -delete
echo "figures: $(ls "$out/figures" | wc -l | tr -d ' ')  pages: $(ls "$out/page-renders" | wc -l | tr -d ' ')  captions: $(wc -l < "$out/captions.txt" | tr -d ' ')"
