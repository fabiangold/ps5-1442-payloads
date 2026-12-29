#!/usr/bin/env python3
"""Patch an old PS5 Payload SDK ELF (crt/kernel.c __kernel_init) for FW 14.42.

Old SDKs (<= v0.43) only know firmware IDs up to 0x13600000 (13.60). On 14.42
(0x14420000) __kernel_init returns -ENOSYS (-78 / 0xffffffb2), which makes
payload_terminate() hit __builtin_trap() -> ud2 -> SIGILL before main().

This script rewrites the masked 13.60 comparison and its six kernel-offset
immediates to the verified 14.40/14.42 values from ps5-payload-dev/sdk commit
dfcd88c5b30c6afd60a8ee771e46fef23e6a6aa0. No section sizes or relocations change.

Usage: python3 patch-1442.py input.elf output.elf
"""
import sys
from pathlib import Path

CMP = bytes.fromhex("4181fe00006013")  # cmpl $0x13600000, %r14d

# relative offset within the 13.60 case: (original bytes, replacement bytes)
PATCHES = [
    (0,  bytes.fromhex("4181fe00006013"), bytes.fromhex("4181fe00004214")),  # 0x14420000
    (23, bytes.fromhex("488d88000034ff"), bytes.fromhex("488d88000032ff")),  # TEXT_BASE -0xCE0000
    (40, bytes.fromhex("488d88809e8c02"), bytes.fromhex("488d88a09e8d02")),  # ALLPROC +0x28D9EA0
    (57, bytes.fromhex("488d8864c0d900"), bytes.fromhex("488d886440da00")),  # SECURITY_FLAGS +0xDA4064
    (74, bytes.fromhex("488d8810b51403"), bytes.fromhex("488d8810b51503")),  # ROOTVNODE +0x315B510
    (91, bytes.fromhex("480528820902"),   bytes.fromhex("480578880a02")),    # BUS_DATA_DEVICES +0x20A8878
]

# Verify surrounding instruction opcodes so we never patch unrelated data.
GUARDS = [
    (7,  bytes.fromhex("0f85")),
    (20, bytes.fromhex("488b00")),
    (23, bytes.fromhex("488d88")),
    (40, bytes.fromhex("488d88")),
    (57, bytes.fromhex("488d88")),
    (74, bytes.fromhex("488d88")),
    (91, bytes.fromhex("4805")),
]


def main() -> int:
    if len(sys.argv) != 3:
        print("Usage: patch-1442.py <input.elf> <output.elf>", file=sys.stderr)
        return 2
    data = bytearray(Path(sys.argv[1]).read_bytes())
    hits = []
    start = 0
    while True:
        pos = data.find(CMP, start)
        if pos < 0:
            break
        hits.append(pos)
        start = pos + 1

    patched_at = []
    for pos in hits:
        # Skip non-code occurrences by validating all guards and immediates.
        if not all(data[pos + off : pos + off + len(op)] == op for off, op in GUARDS):
            continue
        if not all(data[pos + off : pos + off + len(old)] == old for off, old, _ in PATCHES):
            continue
        for off, old, new in PATCHES:
            data[pos + off : pos + off + len(new)] = new
        patched_at.append(pos)

    if not patched_at:
        print("No __kernel_init 13.60 block found (already patched or different SDK)", file=sys.stderr)
        return 1
    Path(sys.argv[2]).write_bytes(data)
    print("Patched 14.42 kernel offsets at: " + ", ".join(f"0x{p:x}" for p in patched_at))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
