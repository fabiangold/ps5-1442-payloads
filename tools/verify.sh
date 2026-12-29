#!/usr/bin/env bash
# Verify all patched payloads: SHA-256 checksums + 14.42 CRT signature.
set -euo pipefail
root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$root/payloads"

if command -v shasum >/dev/null 2>&1; then
  shasum -a 256 -c SHA256SUMS
else
  sha256sum -c SHA256SUMS
fi

python3 - <<'PY'
import glob, os, sys
sig = bytes.fromhex('4181fe00004214')  # cmpl $0x14420000, %r14d
files = sorted(f for f in glob.glob('*.elf') if os.path.isfile(f))
if not files:
    sys.exit('No .elf files found in payloads/')
for f in files:
    found = False
    with open(f, 'rb') as fh:
        tail = b''
        while True:
            chunk = fh.read(4 * 1024 * 1024)
            if not chunk:
                break
            if sig in tail + chunk:
                found = True
                break
            tail = chunk[-len(sig) + 1:]
    if not found:
        sys.exit(f'FAIL: no 14.42 CRT signature in {f}')
    print(f'OK: 14.42 CRT signature present in {f}')
print(f'All checks passed ({len(files)} payloads).')
PY
