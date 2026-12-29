#!/usr/bin/env python3
"""Keep patched 14.42 payloads in sync with upstream sources.

Checks the public Payload Manager source manifests configured on PS5, finds the
newest upstream version for every entry in config/patch-list.json, verifies the
upstream SHA-256, patches the CRT for 14.42, and regenerates payloads.json /
SHA256SUMS. Called by .github/workflows/auto-update.yml every 6 hours; because
payloads.json points at raw.githubusercontent.com/.../main/payloads/*.elf, a
push to main immediately makes the newest patched version visible in Payload
Manager on its next source refresh.
"""
import hashlib
import json
import pathlib
import re
import subprocess
import sys
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
CONFIG = ROOT / "config/patch-list.json"
PATCHER = ROOT / "tools/patch-1442.py"
SOURCES = [
    "https://itsplk.github.io/ps5-payloads-mirror/payloads_v2.json",
    "https://lucaszhongsj.github.io/ps5-payloads-atlas/payloads.json",
    "https://payloads.pspackforge.com/payloads.json",
    "https://lucasliet.github.io/ps5-custom-payloads/payloads.json",
]
SIG_1442 = bytes.fromhex("4181fe00004214")


def fetch_json(url):
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=45) as r:
            return json.loads(r.read())
    except Exception as e:
        print(f"WARN: source unavailable: {url}: {e}", file=sys.stderr)
        return None


def norm(s):
    return re.sub(r"[^a-z0-9]", "", (s or "").lower())


def version_key(v):
    return tuple(int(x) if x.isdigit() else 0 for x in re.findall(r"\d+", str(v or "0")))


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def main() -> int:
    cfg = json.loads(CONFIG.read_text())
    by_name = {}
    for url in SOURCES:
        doc = fetch_json(url)
        if not isinstance(doc, dict):
            continue
        for item in doc.get("payloads", []):
            u = item.get("url", "")
            if not u.lower().split("?")[0].endswith(".elf"):
                continue
            rec = {
                "name": item.get("name", ""),
                "version": item.get("version", ""),
                "filename": item.get("filename") or u.rsplit("/", 1)[-1],
                "url": u,
                "checksum": item.get("checksum", ""),
                "description": item.get("description", ""),
                "category": item.get("category", "Utilities"),
            }
            for k in (norm(rec["name"]), norm(pathlib.Path(rec["filename"]).stem)):
                if k:
                    by_name.setdefault(k, []).append(rec)
            for k in (norm(rec["name"]), norm(pathlib.Path(rec["filename"]).stem)):
                by_name[k].append(rec)

    updated = 0
    for entry in cfg:
        keys = {norm(entry["key"]), norm(entry["name"]), norm(pathlib.Path(entry["filename"]).stem)}
        candidates = []
        for k in keys:
            candidates.extend(by_name.get(k, []))
        # Only candidates whose checksum differs from what we already patched.
        candidates = [c for c in candidates if c["checksum"] and c["checksum"] != entry.get("upstream_checksum")]
        if not candidates:
            continue
        candidates.sort(key=lambda c: (version_key(c["version"]), c["checksum"]), reverse=True)
        best = candidates[0]
        try:
            req = urllib.request.Request(best["url"], headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=120) as r:
                raw = r.read()
        except Exception as e:
            print(f"WARN: download failed {best['url']}: {e}", file=sys.stderr)
            continue
        if sha256(raw) != best["checksum"]:
            print(f"WARN: upstream checksum mismatch for {best['filename']}", file=sys.stderr)
            continue
        tmp = ROOT / ".auto-update-raw.elf"
        tmp.write_bytes(raw)
        out = ROOT / "payloads" / best["filename"]
        res = subprocess.run([str(PATCHER), str(tmp), str(out)], capture_output=True, text=True)
        tmp.unlink(missing_ok=True)
        if res.returncode != 0 or SIG_1442 not in out.read_bytes():
            print(f"WARN: not patchable: {best['filename']}", file=sys.stderr)
            continue
        old = ROOT / "payloads" / entry["filename"]
        if old != out and old.exists():
            old.unlink()
        entry.update({"name": best["name"] or entry["name"], "version": best["version"],
                      "filename": best["filename"], "url": best["url"],
                      "upstream_checksum": best["checksum"],
                      "patched_checksum": sha256(out.read_bytes()),
                      "description": best["description"] or entry.get("description", ""),
                      "category": best["category"] or entry.get("category", "Utilities")})
        updated += 1
        print(f"UPDATED {entry['name']}: {best['version']} -> {best['filename']}")

    if not updated:
        print("No upstream updates found.")
        return 0

    CONFIG.write_text(json.dumps(cfg, indent=2) + "\n")
    raw_base = "https://raw.githubusercontent.com/fabiangold/ps5-1442-payloads/main/payloads"
    pj = {"name": "PS5 14.42 Patched Payloads", "payloads": [
        {"name": f"{e['name']} (14.42)", "filename": e["filename"],
         "url": f"{raw_base}/{e['filename']}",
         "description": f"Patched for PS5 FW 14.42 (upstream {e['version']}): {e['description']}",
         "version": f"{e['version']}-14.42", "category": e["category"] or "Utilities",
         "checksum": e["patched_checksum"], "receiveProtocol": 1}
        for e in cfg]}
    (ROOT / "payloads.json").write_text(json.dumps(pj, indent=2) + "\n")
    lines = [f"{sha256(f.read_bytes())}  {f.name}" for f in sorted((ROOT / "payloads").glob("*.elf"))]
    (ROOT / "payloads/SHA256SUMS").write_text("\n".join(lines) + "\n")
    print(f"Done: {updated} payload(s) updated.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
