#!/usr/bin/env sh
# Gera os PNGs a partir dos SVGs. Requer rsvg-convert (librsvg).
set -e
cd "$(dirname "$0")/.."
for f in logo/mini-wordmark-claro logo/mini-wordmark-escuro; do
  rsvg-convert -w 1224 "$f.svg" -o "$f@2x.png"
  rsvg-convert -w 612 "$f.svg" -o "$f.png"
done
rsvg-convert -w 1792 logo/mini-16x9-preto.svg -o logo/mini-16x9-preto.png
for f in guia/*.svg; do rsvg-convert -w 1600 "$f" -o "${f%.svg}.png"; done
echo "PNGs gerados em logo/ e guia/"
