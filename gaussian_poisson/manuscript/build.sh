#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
pdflatex -halt-on-error -interaction=nonstopmode main.tex
pdflatex -halt-on-error -interaction=nonstopmode main.tex
