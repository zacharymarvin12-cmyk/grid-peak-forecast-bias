#!/bin/sh
# Build paper.pdf with the first available free engine.
# Never use Overleaf or any paid compiler.
set -e
cd "$(dirname "$0")"
MAIN="${1:-paper}"

if command -v latexmk >/dev/null 2>&1; then
  echo "Building with latexmk"
  latexmk -pdf -interaction=nonstopmode "${MAIN}.tex"
elif command -v pdflatex >/dev/null 2>&1 && command -v bibtex >/dev/null 2>&1; then
  echo "Building with pdflatex + bibtex"
  pdflatex -interaction=nonstopmode "${MAIN}.tex"
  bibtex "${MAIN}"
  pdflatex -interaction=nonstopmode "${MAIN}.tex"
  pdflatex -interaction=nonstopmode "${MAIN}.tex"
elif command -v tectonic >/dev/null 2>&1; then
  echo "Building with tectonic"
  tectonic -X compile "${MAIN}.tex"
else
  echo "No TeX engine found (looked for latexmk, pdflatex, tectonic)." >&2
  echo "Install a free engine, or use the Markdown fallback paper.md." >&2
  echo "Do not use Overleaf or any paid service." >&2
  exit 1
fi

echo "Wrote ${MAIN}.pdf"
