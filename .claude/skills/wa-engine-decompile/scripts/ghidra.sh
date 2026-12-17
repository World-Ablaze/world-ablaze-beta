#!/bin/bash
# Run one of this folder's Ghidra scripts READ-ONLY against the analysed hoi4.exe project.
#   ghidra.sh <Script.java> [script args...]
#   e.g. ghidra.sh Decomp.java "$HOI4_GHIDRA_WORK/dec" 141afd4a0
# Paths come from hoi4_env.py (environment, ~/.hoi4-ghidra.env, auto-detection) - none is hard-coded.
# Refuses to run when the installed hoi4.exe is not the analysed one (stamp file).
set -u
HERE="$(cd "$(dirname "$0")" && pwd)"
eval "$(python -I "$HERE/hoi4_env.py" --shell)"
for v in HOI4_INSTALL GHIDRA_HOME JAVA_HOME HOI4_VERSION; do
  if [ -z "${!v:-}" ]; then echo "MISSING $v - run: python -I $HERE/hoi4_env.py" >&2; exit 2; fi
done
export PATH="$JAVA_HOME/bin:$PATH"
case "$(uname -s)" in MINGW*|MSYS*|CYGWIN*) HEADLESS="$GHIDRA_HOME/support/analyzeHeadless.bat"; SP="$(cygpath -m "$HERE")";;
                     *) HEADLESS="$GHIDRA_HOME/support/analyzeHeadless"; SP="$HERE";; esac

proj="hoi4_$HOI4_VERSION"
stamp="$HOI4_GHIDRA_PROJECTS/$proj.stamp"
if [ ! -f "$stamp" ]; then
  echo "NO-PROJECT: no analysed project for hoi4 $HOI4_VERSION ($stamp). Run analyze.sh - owner consent required (SKILL.md)." >&2; exit 3
fi
sha=$(sha256sum "$HOI4_INSTALL/hoi4.exe" | cut -c1-64)
if ! grep -q "sha256=$sha" "$stamp"; then
  echo "STALE: installed hoi4.exe ($sha) is not the analysed binary ($stamp). Re-analyse before citing anything." >&2; exit 4
fi
script="$1"; shift
"$HEADLESS" "$HOI4_GHIDRA_PROJECTS" "$proj" -process hoi4.exe -noanalysis -readOnly \
  -scriptPath "$SP" -postScript "$script" "$@" < /dev/null 2>&1 \
  | grep -E "\.java> |ERROR|Exception" | grep -v "VarnodeContext"
