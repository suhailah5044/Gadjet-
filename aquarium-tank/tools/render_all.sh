#!/usr/bin/env bash
# Build, check and render every edit: renders/aquarium-v1.mp4 ... v5
set -euo pipefail
cd "$(dirname "$0")/.."
HF="npx --yes hyperframes@0.9.107"
for v in ${@:-v1 v2 v3 v4 v5}; do
  len=$(python3 tools/build.py "$v" | awk '{print $2}')
  python3 tools/make_beat.py "assets/music/$v.wav" "$len" >/dev/null
  $HF check >/dev/null || echo "check reported issues for $v (see .hyperframes/artifacts/checks)"
  $HF render -o "renders/aquarium-$v.mp4"
done
python3 tools/build.py v1 >/dev/null   # leave index.html on v1
