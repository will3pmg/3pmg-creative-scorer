#!/usr/bin/env bash
# Package each skill folder into a .skill file (a .skill is just a zip).
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p dist
for skill in ad-naming-system creative-diversity-scorer; do
  rm -f "dist/$skill.skill"
  zip -r -q "dist/$skill.skill" "$skill" \
    -x "$skill/README.md" "*/__pycache__/*" "*.pyc" "*/.DS_Store"
  echo "built dist/$skill.skill"
done
