# PS5 14.42 Patched Payloads

[![Downloads (repo)](https://img.shields.io/github/downloads/fabiangold/ps5-1442-payloads/total?label=downloads%20here&color=0095ff)](https://github.com/fabiangold/ps5-1442-payloads/releases)
[![Latest release downloads](https://img.shields.io/github/downloads/fabiangold/ps5-1442-payloads/v1.0-14.42/total?label=v1.0--14.42%20downloads&color=52d39a)](https://github.com/fabiangold/ps5-1442-payloads/releases/tag/v1.0-14.42)
[![Release](https://img.shields.io/github/v/release/fabiangold/ps5-1442-payloads?color=6fe4ff)](https://github.com/fabiangold/ps5-1442-payloads/releases/latest)
[![License: GPL-3.0](https://img.shields.io/badge/license-GPL--3.0--or--later-blue)](LICENSE)
[![PS5 FW 14.42](https://img.shields.io/badge/PS5-FW%2014.42-0095ff)](https://github.com/ps5-payload-dev/sdk)

![Animated boot flow: SIGILL before / main() after](assets/boot-flow.gif)

Ten popular PS5 homebrew ELF payloads that work on firmware **13.60** but die with `SIGILL` on **14.42**, patched and verified. Each patch is a minimal, signature-checked in-place edit of `__kernel_init()` in the PS5 Payload SDK CRT — no application logic was changed.

> **Popularity:** the original upstream releases of these **10** payloads have been downloaded **168,767 times** ([itsPLK/ps5-payloads-mirror](https://github.com/itsPLK/ps5-payloads-mirror), snapshot 2026-12-29). The badges above track downloads of *this* repository's patched builds live.

---

## Why they crash on 14.42

```text
                          SDK <= v0.43                       PATCHED CRT
  kernel_get_fw_version() ──> 0x14420000 ──> default:       ──> case 0x14420000:
                                               return -ENOSYS      load 14.42 offsets
                                                    │                    │
                                                    ▼                    ▼
                                           payload_terminate()       main() ✓
                                                    │
                                                    ▼
                                          __builtin_trap() (ud2)
                                                    │
                                                    ▼
                                          SIGILL (signal 4) ✗
```

`crt/kernel.c` → `__kernel_init()` switches on `kernel_get_fw_version() & 0xffff0000`. The last case in SDK ≤ v0.43 is `0x13600000` (13.60). On 14.42 the value is **`0x14420000`**, so the switch hits `default: return -ENOSYS` (`-78` = `0xffffffb2`). `__crt_start()` passes that error to `payload_terminate()`, which—unable to resolve `exit` via `kernel_dynlib_dlsym`—executes `ud2` → **SIGILL before `main()`**. The telltale `rbx: 00000000ffffffb2` shows up in 14.42 klogs.

The correct 14.40/14.42 kernel offsets come from `ps5-payload-dev/sdk` commit `dfcd88c5b30c6afd60a8ee771e46fef23e6a6aa0` (`case 0x14420000`), the same SDK commit used by ElKerninoStuff / kstuff-ng 14.42.

| Offset | 13.60 | 14.42 |
|---|---|---|
| Firmware mask | `0x13600000` | `0x14420000` |
| `KERNEL_ADDRESS_TEXT_BASE` | `DATA_BASE - 0x0CC0000` | `DATA_BASE - 0x0CE0000` |
| `KERNEL_ADDRESS_ALLPROC` | `+0x28C9E80` | `+0x28D9EA0` |
| `KERNEL_ADDRESS_SECURITY_FLAGS` | `+0x0D9C064` | `+0x0DA4064` |
| `KERNEL_ADDRESS_ROOTVNODE` | `+0x314B510` | `+0x315B510` |
| `KERNEL_ADDRESS_BUS_DATA_DEVICES` | `+0x2098228` | `+0x20A8878` |
| `KERNEL_OFFSET_VMSPACE_P_ROOT` / `_VM_PMAP` | `0x1d0` / `0x2e8` | unchanged |

---

## Patched payloads & download statistics

Every ELF in `payloads/` was generated directly from its exact upstream release with `tools/patch-1442.py` and verified by `tools/verify.sh` (SHA-256 **and** `cmpl $0x14420000` signature). Sorted by upstream popularity:

| Payload | Upstream version | Patched file | Upstream downloads | Patched SHA-256 |
|---|---|---|---:|---|
| ftpsrv | v0.23 | `ftpsrv_v0.23.elf` | 41,247 | `a6dc88479073cde72cd630abb8f11ca9e70ef3676f324076cc244d44f2afdc11` |
| ps5-app-dumper | v2.10 | `ps5-app-dumper_v2.10.elf` | 37,728 | `2ec6c4e7e0ee50b394121919da4a0de0c960a72c78518a0264b51ff3bee6cf70` |
| ps4mount | v0.8.0 | `ps4mount_v0.8.0.elf` | 24,562 | `19ece4c2e7d00f90e2cee1f6a522cd74fd8db241803731ea52084ea6ea68e871` |
| LiveShell | v1.7.0 | `LiveShell_v1.7.0.elf` | 24,094 | `96d4f1e5b9a997749571d90a0ac9fd04b4822baacbc9bcd619b15cb9b4a03dbe` |
| Disk Space Analyzer | v1.6.2 | `ps5-disk-space-analyzer_v1.6.2.elf` | 19,527 | `5af9f1e2bea9a38ac5062fd88b5867e0af42e0e239e632565cc592e5e2d01ec4` |
| orbit-play-ps5 | v0.8.1 | `orbit-play-ps5_v0.8.1.elf` | 8,424 | `0e2ce81c6caa708327bbb21b4e8f0cc8cdad1760320b8218029a6ac5dcd3d458` |
| ps5-exporter | v0.3.2 | `ps5-exporter_v0.3.2.elf` | 4,054 | `59945aefbbc206e7dd01403e94cf7bfcddca8e80c628c2375a04dcf56a3c8f08` |
| ps5-smbd | v0.3.0 | `ps5-smbd_v0.3.0.elf` | 3,143 | `0bf69ab200c19cbd534994769f425c0891bfa607a5d969d14002376cdc85f276` |
| ps5-homeassistant | v0.3.0 | `ps5-homeassistant_v0.3.0.elf` | 3,080 | `c56fd94e0976eded4dd5739bed34a0b2d0e19d331d744dcd89c0340ed2626fe0` |
| PSWloader | v1.4.22 | `PSWloader_v1.4.22.elf` | 2,908 | `23e3b275b03316ce664a8592135ba5027e7ab671fcdc8ed5b0a793c2c514256d` |

**Upstream downloads** = GitHub download count of the original unpatched ELF in the official [itsPLK/ps5-payloads-mirror `payloads-mirror` release](https://github.com/itsPLK/ps5-payloads-mirror/releases/tag/payloads-mirror) as of **2026-12-29** (total **168,767** for these 10 tools). Downloads of *our* patched builds are shown live in the badges at the top and can be inspected per file with:

```sh
gh api repos/fabiangold/ps5-1442-payloads/releases/latest --jq '.assets[] | "\(.name): \(.download_count)"'
```

---

## How to install

**Requirements:** jailbroken PS5 on **14.42** with `elfldr` listening on port **9021** (ElNino) and kstuff-ng / ElKerninoStuff **0.1.3+** with the 14.42 profile loaded.

### Option A — Payload Manager source (easiest)
1. Open Payload Manager → **Settings → Manage Sources → Add Source**.
2. Paste: `https://raw.githubusercontent.com/fabiangold/ps5-1442-payloads/main/payloads.json`
3. Open the new source, pick a payload, press **Install**, then **Launch**.

### Option B — Manual upload / FTP
1. Download a patched `.elf` from `payloads/` or the [Release](../../releases/latest).
2. Upload it through the Payload Manager web UI or copy it via FTP to `/data/pldmgr/payloads/local/<name>/`.
3. Launch the slot from Payload Manager; the toast reads `<filename> launched`.

### Verify your downloads
```sh
# Keep the patched ELFs and SHA256SUMS together, then:
bash tools/verify.sh
```
The script checks all SHA-256 hashes in `payloads/SHA256SUMS` and confirms the `0x14420000` CRT instruction is present in every ELF.

---

## Troubleshooting

| Symptom | Cause / fix |
|---|---|
| `SIGILL`, `reason=0x4`, `rbx=00000000ffffffb2` | An unpatched ELF was launched. Use one of the patched files from this repo. |
| Payload transfers but nothing starts | Check that `elfldr` is running on port **9021** and kstuff-ng 14.42 is loaded. |
| Port already in use (e.g. `ftpsrv` 2121, `ps5-smbd` 445) | Stop the old service/daemon that owns the port and relaunch. |
| Want to patch another payload? | `python3 tools/patch-1442.py input.elf output.elf` — verifies all opcode/immediate guards and patches every matching CRT block (including embedded runtime copies). Use `tools/survey.py` to check compatibility first. |

## Compatibility survey

All **42** ELFs from the official PLK mirror were classified in [`docs/SURVEY.md`](docs/SURVEY.md):

| Category | Count | Meaning |
|---|---:|---|
| **PATCHABLE** | 10 | Exact 13.60 CRT block, no 14.42 case → fixed here |
| **ALREADY 14.42** | 13 | Already include `0x14420000` → no patch needed |
| **OTHER CRT** | 19 | Different/absent firmware switch → needs individual analysis |

## Repository contents

- `assets/boot-flow.gif` — animated before/after boot-flow illustration (regenerate with `tools/make-banner.mjs` + `ffmpeg`, requires `@resvg/resvg-js`)
- `payloads/` — 10 patched ELFs + `SHA256SUMS`
- `payloads.json` — Payload Manager source manifest (10 entries)
- `tools/patch-1442.py` — signature-verified binary patcher (ELF & UFS/FFPKG)
- `tools/verify.sh` — checksum + CRT signature verifier
- `tools/survey.py` — classifier for the old-SDK firmware switch
- `docs/SURVEY.md`, `CHANGELOG.md`, `SOURCE-NOTES.md`, `LICENSE`
- `.github/workflows/release.yml` — rebuilds all 10 patched ELFs from the upstream mirror on tag push, verifies and publishes a Release

## Credits & license

Payloads are unmodified upstream binaries except for the six firmware-offset immediates documented above. Copyright belongs to the respective upstream authors; upstream releases are GPL-3.0-or-later (see `SOURCE-NOTES.md` for links and original checksums). Kernel offsets from [ps5-payload-dev/sdk](https://github.com/ps5-payload-dev/sdk); upstream payload index and download counts from [itsPLK/ps5-payloads-mirror](https://github.com/itsPLK/ps5-payloads-mirror).
