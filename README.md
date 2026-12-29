# PS5 14.42 Patched Payloads

[![Downloads (repo)](https://img.shields.io/github/downloads/fabiangold/ps5-1442-payloads/total?label=downloads%20here&color=0095ff)](https://github.com/fabiangold/ps5-1442-payloads/releases)
[![Latest release downloads](https://img.shields.io/github/downloads/fabiangold/ps5-1442-payloads/v1.0-14.42/total?label=v1.0--14.42%20downloads&color=52d39a)](https://github.com/fabiangold/ps5-1442-payloads/releases/tag/v1.0-14.42)
[![Auto-update](https://img.shields.io/badge/auto--update-every%206h-6fe4ff)](.github/workflows/auto-update.yml)
[![Release](https://img.shields.io/github/v/release/fabiangold/ps5-1442-payloads?color=6fe4ff)](https://github.com/fabiangold/ps5-1442-payloads/releases/latest)
[![License: GPL-3.0](https://img.shields.io/badge/license-GPL--3.0--or--later-blue)](LICENSE)
[![PS5 FW 14.42](https://img.shields.io/badge/PS5-FW%2014.42-0095ff)](https://github.com/ps5-payload-dev/sdk)

![Animated boot flow: SIGILL before / main() after](assets/boot-flow.gif)

**46 homebrew ELF payloads** that work on firmware **13.60** but die with `SIGILL` on **14.42**, patched and verified — plus **56 more** already 14.42-capable payloads documented in [`docs/CONFIRMED-14.42.md`](docs/CONFIRMED-14.42.md). Every patch is a minimal, signature-checked in-place edit of `__kernel_init()` in the PS5 Payload SDK CRT; no application logic was changed.

> **Popularity:** the original upstream releases of the first 10 payloads alone have **168,767 downloads** ([itsPLK/ps5-payloads-mirror](https://github.com/itsPLK/ps5-payloads-mirror), snapshot 2026-12-29). Live download badges for this repo are above.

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

## All 46 patched payloads

Every ELF in `payloads/` was generated directly from its exact upstream release with `tools/patch-1442.py` and verified by `tools/verify.sh` (SHA-256 **and** `cmpl $0x14420000` signature). Full upstream URLs, original checksums and per-file SHA-256 hashes are in `config/patch-list.json`, `payloads.json` and `payloads/SHA256SUMS`.

| Payload | Upstream version | Patched file |
|---|---|---|
| Any-Pad-ps5 | v0.9.5-beta | `anypad-ps5-0.9.5-beta.elf` |
| AnyACE-PS5 | v0.9.3-beta | `anyace-ps5-0.9.3-beta.elf` |
| BlackwireSMB | v0.3.0-beta.3 | `blackwire.elf` |
| BlueBird | v1.0.0 | `bluebird.elf` |
| BlueV | v0.5.0 | `bluev.elf` |
| CALLiONE | v2.0.5 | `callione-2.0.5.elf` |
| davinci-core | v1.0.1 | `davinci-core-v1.0.elf` |
| Disk Space Analyzer | v1.6.2 | `ps5-disk-space-analyzer_v1.6.2.elf` |
| ftpsrv | v0.23 | `ftpsrv_v0.23.elf` |
| GT7Patcher | 0.41 | `gt7patcher_0.41.elf` |
| Kabuki (librespot-ps5) | v2.0.0 | `kabuki-ps5_v2.0.0.elf` |
| KeepAwake | v1.5.0 | `keepawake_ps5_v1.5.0.elf` |
| LiveShell | v1.7.0 | `LiveShell_v1.7.0.elf` |
| NP Fake Signin | v1.4 | `np-fake-signin_v1.4.elf` |
| OmniPad | v1.0.4-hotfix1 | `OmniPad-PS5_v1.0.4-hotfix1.elf` |
| orangehud | v1.2.0 | `orangehud.elf` |
| orbit-play-ps5 | v0.8.1 | `orbit-play-ps5_v0.8.1.elf` |
| Pegasus DL | v1.11.0 | `pegasus_dl_v1.11.0.elf` |
| pLinux5-NG | v0.1.0 | `plinux5-ng.elf` |
| PoorDS4 | v0.3.0 | `poords4.elf` |
| ps4mount | v0.8.0 | `ps4mount_v0.8.0.elf` |
| PS5 Discord RPC | v2 | `ps5-discord-rpc_v2.elf` |
| PS5 Themes | v2.05 | `ps5-theme_v2.05.elf` |
| PS5 Themes (Stop) | v2.05 | `ps5-theme-stop_v2.05.elf` |
| ps5-60FPS | v1.0.0 | `fps60.elf` |
| ps5-airplay | v0.1.2 | `airplay-installer.elf` |
| ps5-app-dumper | v2.10 | `ps5-app-dumper_v2.10.elf` |
| ps5-dualsense-deadzone | v0.1 | `ps5-dualsense-deadzone.elf` |
| ps5-dualsense-overlay | v1.0.1 | `ps5-dualsense-overlay-v1.0.1.elf` |
| ps5-exporter | v0.3.2 | `ps5-exporter_v0.3.2.elf` |
| PS5-Game-Compressor | v1.1.1 | `game-compressor.elf` |
| ps5-hltb | v0.2.0 | `hltb.elf` |
| ps5-homeassistant | v0.3.0 | `ps5-homeassistant_v0.3.0.elf` |
| ps5-hud-dualsense-overlay | v1.0.0 | `ps5-hud-dualsense-overlay-v1.0.0.elf` |
| PS5-Media-Gallery-Payload | v0.1.3 | `ps5-media-gallery.elf` |
| PS5-NetDis | v1.0.0 | `netdis.elf` |
| ps5-playtime-tracker | v1.6.1 | `gowithme.club_v1.6.1.elf` |
| ps5-signal | v0.2.1 | `ps5-signal.elf` |
| ps5-smbd | v0.3.0 | `ps5-smbd_v0.3.0.elf` |
| ps5-tailscale | 1.0.0 | `tailscale-1.0.0.elf` |
| PSWloader | v1.4.22 | `PSWloader_v1.4.22.elf` |
| rdr2-60fps-runtime-patcher | v2.0 | `reddead2.60fps_v2.0.elf` |
| spotless | v0.2.0-beta | `spotless.elf` |
| y2jb-update-blocker | v1.0.2 | `yt-blocker_v1.0.2.elf` |
| YetAnotherControllerEnabler | v0.0.1 | `yetanothercontrollerenabler.elf` |
| ytps5-sponsorblock | v1.4.0 | `ytps5.elf` |

### Upstream download popularity
The first 10 payloads (from the official PLK mirror) account for **168,767 upstream downloads** as of 2026-12-29: `ftpsrv` 41,247 · `ps5-app-dumper` 37,728 · `ps4mount` 24,562 · `LiveShell` 24,094 · `Disk Space Analyzer` 19,527 · `PSWloader` 2,908 · `ps5-exporter` 4,054 · `ps5-smbd` 3,143 · `ps5-homeassistant` 3,080 · `orbit-play-ps5` 8,424. Downloads of *our* patched builds are shown live in the badges above; per-asset counts:

```sh
gh api repos/fabiangold/ps5-1442-payloads/releases/latest --jq '.assets[] | "\(.name): \(.download_count)"'
```

---

## Automatic upstream updates (Payload Manager)

`payloads.json` is generated from `config/patch-list.json` and points directly at
`https://raw.githubusercontent.com/fabiangold/ps5-1442-payloads/main/payloads/<filename>`.

- [`.github/workflows/auto-update.yml`](.github/workflows/auto-update.yml) runs **every 6 hours** (and on manual dispatch): [`tools/auto-update.py`](tools/auto-update.py) checks all 4 upstream source manifests configured on PS5, picks the newest upstream version for every tracked payload, verifies its upstream SHA-256, patches the 14.42 CRT, and regenerates `payloads.json` + `SHA256SUMS`.
- If anything changed, the workflow commits and pushes to `main` — so the **newest patched version automatically appears in Payload Manager** on the next source refresh (press **Refresh** in Sources to force it immediately).
- Stable payload names keep your installed slots; version strings are `<upstream>-14.42`.

---

## How to install

**Requirements:** jailbroken PS5 on **14.42** with `elfldr` listening on port **9021** (ElNino) and kstuff-ng / ElKerninoStuff **0.1.3+** with the 14.42 profile loaded.

### Option A — Payload Manager source (easiest, auto-updating)
1. Open Payload Manager → **Settings → Manage Sources → Add Source**.
2. Paste: `https://raw.githubusercontent.com/fabiangold/ps5-1442-payloads/main/payloads.json`
3. Open the new source, pick a payload, press **Install**, then **Launch**. Future upstream updates appear automatically here.

### Option B — Manual upload / FTP
1. Download a patched `.elf` from `payloads/` or the [Release](../../releases/latest).
2. Upload it through the Payload Manager web UI or copy it via FTP to `/data/pldmgr/payloads/local/<name>/`.
3. Launch the slot from Payload Manager; the toast reads `<filename> launched`.

### Verify your downloads
```sh
bash tools/verify.sh
```
Checks all SHA-256 hashes in `payloads/SHA256SUMS` and confirms the `0x14420000` CRT instruction is present in every ELF.

---

## Complete 14.42 compatibility list

See [`docs/CONFIRMED-14.42.md`](docs/CONFIRMED-14.42.md) for **all 102 confirmed 14.42-compatible ELFs** (46 patched here + 56 already upstream-capable) plus the patched Orbit Store TV app and PS5 Library in [fabiangold/orbit-14.xx](https://github.com/fabiangold/orbit-14.xx). The survey of all 256 ELFs from your 7 configured sources is in [`docs/SURVEY.md`](docs/SURVEY.md).

## Troubleshooting

| Symptom | Cause / fix |
|---|---|
| `SIGILL`, `reason=0x4`, `rbx=00000000ffffffb2` | An unpatched ELF was launched. Use one of the patched files from this repo. |
| Payload transfers but nothing starts | Check that `elfldr` is running on port **9021** and kstuff-ng 14.42 is loaded. |
| Port already in use (e.g. `ftpsrv` 2121, `ps5-smbd` 445) | Stop the old service/daemon that owns the port and relaunch. |
| Want to patch another payload? | `python3 tools/patch-1442.py input.elf output.elf` — verifies all opcode/immediate guards and patches every matching CRT block (including embedded runtime copies). Use `tools/survey.py` to check compatibility first. |

## Repository contents

- `assets/boot-flow.gif` — animated before/after boot-flow illustration (`tools/make-banner.mjs` to regenerate)
- `payloads/` — 46 patched ELFs + `SHA256SUMS`
- `payloads.json` — Payload Manager source manifest (46 entries, auto-updated)
- `config/patch-list.json` — upstream tracking metadata for the auto-updater
- `tools/patch-1442.py`, `tools/verify.sh`, `tools/survey.py`, `tools/auto-update.py`, `tools/make-banner.mjs`
- `docs/CONFIRMED-14.42.md`, `docs/SURVEY.md`, `CHANGELOG.md`, `SOURCE-NOTES.md`, `LICENSE`
- `.github/workflows/auto-update.yml` (every 6 h), `.github/workflows/release.yml` (on tag)

## Credits & license

Payloads are unmodified upstream binaries except for the six firmware-offset immediates documented above. Copyright belongs to the respective upstream authors; upstream releases are GPL-3.0-or-later (see `SOURCE-NOTES.md`). Kernel offsets from [ps5-payload-dev/sdk](https://github.com/ps5-payload-dev/sdk); upstream indices from the 7 public Payload Manager sources.
