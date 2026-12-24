#!/usr/bin/env bash
set -euo pipefail
if find . -name '*:Zone.Identifier' -not -path './.git/*' | grep -q .; then
  echo "FAIL: Zone.Identifier sidecar detected"
  exit 1
fi
python3 - <<'PY'
import glob, xml.etree.ElementTree as ET
for path in sorted(glob.glob("*_context.xml")):
    ET.parse(path)
    print(f"XML_OK: {path}")
PY
python3 scripts/verify_mirror_addendum.py | tee logs/verify_mirror_local.log
echo "PRECHECK_PASS"
