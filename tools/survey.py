#!/usr/bin/env python3
"""Classify PS5 ELF payloads in ./survey/ by their CRT firmware switch.

Reads payloads_v2.json (official PLK mirror) and checks every downloaded ELF
for the old-SDK 13.60 __kernel_init signature vs. a 14.42 firmware case.

Usage:
  1. Download the ELFs listed in payloads_v2.json into ./survey/
  2. python3 tools/survey.py payloads_v2.json
"""
import importlib.util
import json
import pathlib
import sys


def load_patcher():
    spec = importlib.util.spec_from_file_location("p", pathlib.Path(__file__).with_name("patch-1442.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def classify(data, patcher):
    sig_1360 = bytes.fromhex("4181fe00006013")  # cmpl $0x13600000, %r14d
    sig_1442 = bytes.fromhex("4181fe00004214")  # cmpl $0x14420000, %r14d
    blocks = 0
    start = 0
    while True:
        pos = data.find(sig_1360, start)
        if pos < 0:
            break
        if all(data[pos + off : pos + off + len(old)] == old for off, old, _ in patcher.PATCHES):
            blocks += 1
        start = pos + 1
    has_1442 = sig_1442 in data
    if blocks and not has_1442:
        return "PATCHABLE", blocks
    if blocks and has_1442:
        return "MULTI_FW", blocks
    if has_1442:
        return "ALREADY_14.42", 0
    return "OTHER_CRT", 0


def main() -> int:
    root = pathlib.Path(__file__).resolve().parent.parent
    manifest = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else root / "payloads_v2.json"
    if not manifest.exists():
        sys.exit(f"Manifest not found: {manifest}")
    patcher = load_patcher()
    survey = root / "survey"
    rows = []
    for item in json.loads(manifest.read_text())["payloads"]:
        f = survey / item["filename"]
        if not f.exists():
            rows.append(("MISSING", item["name"], item["version"], 0))
            continue
        status, blocks = classify(f.read_bytes(), patcher)
        rows.append((status, item["name"], item["version"], blocks))
    for status, name, version, blocks in sorted(rows, key=lambda r: (r[0], r[1].lower())):
        print(f"{status:13s} {name:32s} {str(version):18s} blocks={blocks}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
