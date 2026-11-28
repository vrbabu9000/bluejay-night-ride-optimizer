#!/usr/bin/env bash
# Rebuild the final report PDF.  Usage (from anywhere):  docs/report/final/build.sh
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO="$(cd "$HERE/../../.." && pwd)"
PDFLATEX="${PDFLATEX:-$HOME/Library/TinyTeX/bin/universal-darwin/pdflatex}"
PY="${PY:-$REPO/.venv/bin/python}"

cd "$REPO"
"$PY" "$HERE/make_report_figures.py"   # result figures A-E (asserts every plotted value)
"$PY" "$HERE/fig_charts.py"            # reused midterm charts (c_volume, c_assumed, c_phi, ...)
"$PY" "$HERE/fig_diagrams.py"          # reused midterm diagrams (d_system, d_transfer, ...)

BUILD="$HERE/_build"
mkdir -p "$BUILD"
cd "$HERE"
for pass in 1 2 3; do
  "$PDFLATEX" -interaction=nonstopmode -halt-on-error -output-directory="$BUILD" BlueJayNightRide_Final.tex > "$BUILD/pass$pass.out"
done
cp "$BUILD/BlueJayNightRide_Final.pdf" "$HERE/BlueJayNightRide_Final.pdf"
echo "Wrote $HERE/BlueJayNightRide_Final.pdf"
grep -E "Overfull|Underfull|undefined|LaTeX Warning" "$BUILD/BlueJayNightRide_Final.log" || echo "No overfull boxes or LaTeX warnings."
