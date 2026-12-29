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
sigs = [
    bytes.fromhex('4181fe00004214'),  # cmpl $0x14420000, %r14d  (CRT-patched payloads)
    bytes.fromhex('81fb00004214'),    # cmpl $0x14420000, %ebx   (native 14.42 builds, e.g. ps5-db-restore)
]
files = sorted(f for f in glob.glob('*.elf') if os.path.isfile(f))
if not files:
    sys.exit('No .elf files found in payloads/')
keep = max(len(s) for s in sigs) - 1
for f in files:
    found = False
    with open(f, 'rb') as fh:
        tail = b''
        while True:
            chunk = fh.read(4 * 1024 * 1024)
            if not chunk:
                break
            window = tail + chunk
            if any(sig in window for sig in sigs):
                found = True
                break
            tail = window[-keep:]
    if not found:
        sys.exit(f'FAIL: no 14.42 CRT signature in {f}')
    print(f'OK: 14.42 CRT signature present in {f}')
print(f'All checks passed ({len(files)} payloads).')
PY
