#!/bin/bash
# One-time import + full auto-analysis of the installed hoi4.exe into $HOI4_GHIDRA_PROJECTS/hoi4_<version>.
# OWNER CONSENT REQUIRED before running (SKILL.md). Roughly half an hour on 12 cores / 16 GB heap: run it
# in the background. Writes hoi4_<version>.stamp (version + sha256) on success; ghidra.sh needs it.
set -u
HERE="$(cd "$(dirname "$0")" && pwd)"
eval "$(python -I "$HERE/hoi4_env.py" --shell)"
for v in HOI4_INSTALL GHIDRA_HOME JAVA_HOME HOI4_VERSION; do
  if [ -z "${!v:-}" ]; then echo "MISSING $v - run: python -I $HERE/hoi4_env.py" >&2; exit 2; fi
done
: "${GHIDRA_CPUS:=$(( $(nproc) * 3 / 4 ))}"
export PATH="$JAVA_HOME/bin:$PATH"
case "$(uname -s)" in MINGW*|MSYS*|CYGWIN*) HEADLESS="$GHIDRA_HOME/support/analyzeHeadless.bat";;
                     *) HEADLESS="$GHIDRA_HOME/support/analyzeHeadless";; esac

grep -q "MAXMEM=2G" "$HEADLESS" && \
  echo "WARN: $HEADLESS still sets MAXMEM=2G; raise it to 16G or the analysis may run out of heap." >&2
proj="hoi4_$HOI4_VERSION"
mkdir -p "$HOI4_GHIDRA_PROJECTS" "$HOI4_GHIDRA_WORK"
if [ -e "$HOI4_GHIDRA_PROJECTS/$proj.gpr" ]; then echo "EXISTS: $HOI4_GHIDRA_PROJECTS/$proj.gpr - delete it first to re-analyse." >&2; exit 2; fi
sha=$(sha256sum "$HOI4_INSTALL/hoi4.exe" | cut -c1-64)
log="$HOI4_GHIDRA_PROJECTS/${proj}_analysis.log"
"$HEADLESS" "$HOI4_GHIDRA_PROJECTS" "$proj" -import "$HOI4_INSTALL/hoi4.exe" -max-cpu "$GHIDRA_CPUS" \
  -log "$log" < /dev/null > "$HOI4_GHIDRA_PROJECTS/${proj}_stdout.log" 2>&1
if grep -q "REPORT: Save succeeded" "$log"; then
  printf 'version=%s\nsha256=%s\nanalysed=%s %s\n' "$HOI4_VERSION" "$sha" "$(date +%F)" "$(basename "$GHIDRA_HOME")" > "$HOI4_GHIDRA_PROJECTS/$proj.stamp"
  echo "OK $proj"
else
  echo "FAILED - see $log" >&2; exit 1
fi
