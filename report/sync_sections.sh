#!/bin/sh
# Copy the report sections, tables and figures from the three package repos
# into this folder. Usage: ./sync_sections.sh <folder that holds the three repos>
set -e
SRC="${1:-../../CS423}"
HERE="$(cd "$(dirname "$0")" && pwd)"
G="$SRC/CS_423_Project_Gursel/docs/report"
C="$SRC/CS_423_Project_Cihangir/docs/report"
B="$SRC/CS_423_Project_Barlas/docs/report"
for d in "$G" "$C" "$B"; do
  [ -d "$d" ] || { echo "missing: $d" >&2; exit 1; }
done
rm -rf "$HERE/sections" "$HERE/tables" "$HERE/figures"
mkdir -p "$HERE/sections" "$HERE/tables" "$HERE/figures"
cp "$G/preamble.tex" "$G/references.bib" "$HERE/"
cp "$G"/introduction.tex "$G"/related_work.tex "$G"/data.tex "$G"/protocol.tex "$G"/method_m1.tex "$HERE/sections/"
cp "$C"/method_m2.tex "$C"/error_analysis.tex "$C"/conclusion.tex "$HERE/sections/"
cp "$B"/method_m3_m4.tex "$B"/results.tex "$HERE/sections/"
cp "$C"/tables/*.tex "$B"/tables/*.tex "$HERE/tables/"
cp "$G"/figures/* "$C"/figures/* "$HERE/figures/"
echo "sections, tables and figures copied from $SRC"
