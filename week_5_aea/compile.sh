cp figs/*.webp public/figs/
cp style.css public/style.css

pandoc input.md -o public/index.html \
  --standalone \
  --css style.css \
  -M document-css=false \
  -s --mathjax \
  --lua-filter include.lua

