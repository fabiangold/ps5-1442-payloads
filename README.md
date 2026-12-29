<div align="center">

# 🎮 PS5 14.42 Patched Payloads

[![Downloads (repo)](https://img.shields.io/github/downloads/fabiangold/ps5-1442-payloads/total?label=total%20downloads&color=0095ff&style=for-the-badge)](https://github.com/fabiangold/ps5-1442-payloads/releases)
[![Release downloads](https://img.shields.io/github/downloads/fabiangold/ps5-1442-payloads/v1.0-14.42/total?label=release%20downloads&color=52d39a&style=for-the-badge)](https://github.com/fabiangold/ps5-1442-payloads/releases/tag/v1.0-14.42)
[![Auto-update](https://img.shields.io/badge/auto--update-every%206h-6fe4ff?style=for-the-badge)](.github/workflows/auto-update.yml)
[![FW 14.42](https://img.shields.io/badge/PS5-FW%2014.42-0095ff?style=for-the-badge)](https://github.com/BreadJS/elnino)
[![License](https://img.shields.io/badge/license-GPL--3.0--or--later-blue?style=for-the-badge)](LICENSE)

**46 patched homebrew payloads + 56 already 14.42-ready + 102 confirmed ELFs — no more `SIGILL` on firmware 14.42.**

**Bundled third-party payload:** [`ps5-db-restore` v0.1.0](https://github.com/Maleficent-Fee-6131/ps5-db-restore) by [Maleficent-Fee-6131](https://github.com/Maleficent-Fee-6131) - restores `app.db` / `appinfo.db` game entries after a factory reset / database rebuild (M.2 fPKGs, folder games, exFAT images). Built natively for 14.42 (not a CRT patch).

![Animated boot flow: SIGILL before / main() after](assets/boot-flow.gif)

</div>

---

## 📊 At a glance

| Metric | Value |
|---|---:|
| Patched payloads in this repo | **46** |
| Bundled third-party payload | **[ps5-db-restore](https://github.com/Maleficent-Fee-6131/ps5-db-restore) v0.1.0** (native 14.42 build, not a CRT patch) |
| Already 14.42-capable upstream ELFs documented | **56** |
| Total confirmed 14.42-compatible ELFs | **102** (+ Orbit Store / TV app / PS5 Library in [orbit-14.xx](https://github.com/fabiangold/orbit-14.xx)) |
| Upstream downloads of the original 10 tools | **168,767** ([PLK mirror](https://github.com/itsPLK/ps5-payloads-mirror), 2026-12-29) |
| Public sources scanned for patchable ELFs | **7** (256 unique ELFs) |
| Auto-update interval | **every 6 hours** (GitHub Actions) |

## 🧭 Quick start — pick your path

| You are… | Start here |
|---|---|
| **New to PS5 jailbreaking** | [🇩🇪 Erstmals jailbreaken: essenzielle Payloads & Schritte](docs/FIRST-TIME-JAILBREAK.md) |
| **On 14.42 and need the jailbreak** | [🇩🇪 ElNino / BreadJS Schritt-für-Schritt](docs/ELNINO-GUIDE.md) · [breadjs.github.io/elnino](https://breadjs.github.io/elnino/) |
| **Just want the patched payloads** | [Add the Payload Manager source](#-install--auto-update) or [browse `payloads/`](payloads/) |
| **Curious which payloads work on 14.42** | [✅ Full confirmed list (102 ELFs)](docs/CONFIRMED-14.42.md) · [🔍 Full 256-ELF survey](docs/SURVEY.md) |
| **Want to patch another ELF yourself** | [`tools/patch-1442.py`](#-patch-another-elf) |

---

## 🔧 Why old payloads crash on 14.42

```mermaid
flowchart LR
  A["kernel_get_fw_version()<br/>0x14420000"] --> B__kernel_init()<br/>SDK <= v0.43
  B -->|"no case"| C["default: -ENOSYS<br/>0xffffffb2"]
  C --> D["payload_terminate()<br/>ud2"]
  D --> E["💥 SIGILL (4)<br/>before main()"]
  B -. "patch-1442.py<br/>or SDK dfcd88c" .-> F["case 0x14420000<br/>14.42 kernel offsets"]
  F --> G["✅ main()<br/>service starts"]
```

`crt/kernel.c` → `__kernel_init()` switches on `kernel_get_fw_version() & 0xffff0000`; SDK ≤ v0.43 stops at `0x13600000` (13.60). The `default:` branch returns `-ENOSYS` (`-78` = `0xffffffb2`), and `payload_terminate()` executes `ud2` → **SIGILL before `main()`**. The `rbx=00000000ffffffb2` fingerprint appears in 14.42 klogs.

The offsets come from `ps5-payload-dev/sdk` commit `dfcd88c5b30c6afd60a8ee771e46fef23e6a6aa0` (`case 0x14420000`), the same SDK used by ElKerninoStuff / kstuff-ng 14.42:

| Offset | 13.60 | 14.42 |
|---|---|---|
| Firmware mask | `0x13600000` | `0x14420000` |
| `KERNEL_ADDRESS_TEXT_BASE` | `DATA_BASE - 0x0CC0000` | `DATA_BASE - 0x0CE0000` |
| `KERNEL_ADDRESS_ALLPROC` | `+0x28C9E80` | `+0x28D9EA0` |
| `KERNEL_ADDRESS_SECURITY_FLAGS` | `+0x0D9C064` | `+0x0DA4064` |
| `KERNEL_ADDRESS_ROOTVNODE` | `+0x314B510` | `+0x315B510` |
| `KERNEL_ADDRESS_BUS_DATA_DEVICES` | `+0x2098228` | `+0x20A8878` |
| `VMSPACE_P_ROOT` / `VMSPACE_VM_PMAP` | `0x1d0` / `0x2e8` | unchanged |

---

## 🔄 Automatic upstream updates — are the download buttons really updated?

**Yes — both the Payload Manager source and the GitHub Release download buttons now stay in sync.**

![Animated auto-update pipeline](assets/auto-update.gif)

```mermaid
flowchart LR
  S["4 upstream<br/>source manifests"] --> C["auto-update.py<br/>cron every 6 h"]
  C --> V["verify upstream SHA-256<br/>+ patch-1442.py"]
  V --> M["main: payloads/*.elf<br/>payloads.json + SHA256SUMS"]
  M --> PM["📱 Payload Manager<br/>shows newest version"]
  M --> R["⬇️ GitHub Release v1.0-14.42<br/>assets synced with --clobber"]
```

- `payloads.json` points directly at `raw.githubusercontent.com/.../main/payloads/<file>` → a push to `main` is live **immediately** for Payload Manager.
- `.github/workflows/auto-update.yml` also re-uploads changed files to the **Release `v1.0-14.42`** and deletes stale `.elf` assets → **the Release download buttons are refreshed too**.
- Upstream version strings become `<upstream>-14.42`; stable payload names keep your installed slots.
- Every update runs `tools/verify.sh` before committing (SHA-256 + `0x14420000` signature).

---

## 📥 Install & auto-update

**Requirements:** PS5 **14.42** with ElNino (`elfldr` on port **9021**) + kstuff-ng / ElKerninoStuff **0.1.3+**.

### Option A — Payload Manager source (recommended, auto-updating)
1. **Settings → Manage Sources → Add Source**
2. Paste:
   ```text
   https://raw.githubusercontent.com/fabiangold/ps5-1442-payloads/main/payloads.json
   ```
3. Open **PS5 14.42 Patched Payloads**, press **Install**, then **Launch**.
4. New upstream versions appear automatically (press **Refresh** in Sources to force an immediate check).

### Option B — Download directly
- **Always-current files:** [`payloads/`](payloads/) on `main` (each file has a direct Download button)
- **Release bundle:** [v1.0-14.42 Releases](https://github.com/fabiangold/ps5-1442-payloads/releases/tag/v1.0-14.42) (all 46 ELFs + `SHA256SUMS`, synced by CI)
- Upload the `.elf` via the Payload Manager web UI or FTP to `/data/pldmgr/payloads/local/<name>/`.

### Verify your downloads
```sh
bash tools/verify.sh
```
Checks every SHA-256 in `payloads/SHA256SUMS` **and** the `cmpl $0x14420000` CRT signature in every ELF.

---

## 📦 All 46 patched payloads

<details>
<summary><b>Click to expand the full table (46 payloads with direct download links)</b></summary>

| Payload | Upstream version | File | Download | Patched SHA-256 |
|---|---|---|---|---|
| Any-Pad-ps5 | v0.9.5-beta | `anypad-ps5-0.9.5-beta.elf` | [Download](payloads/anypad-ps5-0.9.5-beta.elf) | `c7fe6fd550bbec71…` |
| AnyACE-PS5 | v0.9.3-beta | `anyace-ps5-0.9.3-beta.elf` | [Download](payloads/anyace-ps5-0.9.3-beta.elf) | `3bb894048f8fa566…` |
| BlackwireSMB | v0.3.0-beta.3 | `blackwire.elf` | [Download](payloads/blackwire.elf) | `3e1a045f7b51f697…` |
| BlueBird | v1.0.0 | `bluebird.elf` | [Download](payloads/bluebird.elf) | `e4e4aa592f1df76d…` |
| BlueV | v0.5.0 | `bluev.elf` | [Download](payloads/bluev.elf) | `935a8abd34af2941…` |
| CALLiONE | v2.0.5 | `callione-2.0.5.elf` | [Download](payloads/callione-2.0.5.elf) | `5fd18b26c90b9228…` |
| davinci-core | v1.0.1 | `davinci-core-v1.0.elf` | [Download](payloads/davinci-core-v1.0.elf) | `795f3042f23a94a0…` |
| Disk Space Analyzer | v1.6.2 | `ps5-disk-space-analyzer_v1.6.2.elf` | [Download](payloads/ps5-disk-space-analyzer_v1.6.2.elf) | `5af9f1e2bea9a38a…` |
| ftpsrv | v0.23 | `ftpsrv_v0.23.elf` | [Download](payloads/ftpsrv_v0.23.elf) | `a6dc88479073cde7…` |
| GT7Patcher | 0.41 | `gt7patcher_0.41.elf` | [Download](payloads/gt7patcher_0.41.elf) | `a7f6336960e62865…` |
| Kabuki (librespot-ps5) | v2.0.0 | `kabuki-ps5_v2.0.0.elf` | [Download](payloads/kabuki-ps5_v2.0.0.elf) | `9888e1e10b204c33…` |
| KeepAwake | v1.5.0 | `keepawake_ps5_v1.5.0.elf` | [Download](payloads/keepawake_ps5_v1.5.0.elf) | `01483e280a27d81c…` |
| LiveShell | v1.7.0 | `LiveShell_v1.7.0.elf` | [Download](payloads/LiveShell_v1.7.0.elf) | `96d4f1e5b9a99774…` |
| NP Fake Signin | v1.4 | `np-fake-signin_v1.4.elf` | [Download](payloads/np-fake-signin_v1.4.elf) | `6004307f400fcd0d…` |
| OmniPad | v1.0.4-hotfix1 | `OmniPad-PS5_v1.0.4-hotfix1.elf` | [Download](payloads/OmniPad-PS5_v1.0.4-hotfix1.elf) | `e8a94b2c50d1c4f2…` |
| orangehud | v1.2.0 | `orangehud.elf` | [Download](payloads/orangehud.elf) | `3e6e4853bc0b7f54…` |
| orbit-play-ps5 | v0.8.1 | `orbit-play-ps5_v0.8.1.elf` | [Download](payloads/orbit-play-ps5_v0.8.1.elf) | `0e2ce81c6caa7083…` |
| Pegasus DL | v1.11.0 | `pegasus_dl_v1.11.0.elf` | [Download](payloads/pegasus_dl_v1.11.0.elf) | `8228b2978a23f90e…` |
| pLinux5-NG | v0.1.0 | `plinux5-ng.elf` | [Download](payloads/plinux5-ng.elf) | `a4ca22f875ab5c82…` |
| PoorDS4 | v0.3.0 | `poords4.elf` | [Download](payloads/poords4.elf) | `632c81b682d00237…` |
| ps4mount | v0.8.0 | `ps4mount_v0.8.0.elf` | [Download](payloads/ps4mount_v0.8.0.elf) | `19ece4c2e7d00f90…` |
| PS5 Discord RPC | v2 | `ps5-discord-rpc_v2.elf` | [Download](payloads/ps5-discord-rpc_v2.elf) | `999c8ac844073124…` |
| PS5 Themes | v2.05 | `ps5-theme_v2.05.elf` | [Download](payloads/ps5-theme_v2.05.elf) | `9b55ccabf246b41a…` |
| PS5 Themes (Stop) | v2.05 | `ps5-theme-stop_v2.05.elf` | [Download](payloads/ps5-theme-stop_v2.05.elf) | `da44245b792d6b8b…` |
| ps5-60FPS | v1.0.0 | `fps60.elf` | [Download](payloads/fps60.elf) | `25d4014a25180eaf…` |
| ps5-airplay | v0.1.2 | `airplay-installer.elf` | [Download](payloads/airplay-installer.elf) | `1c459d1328257a8e…` |
| ps5-app-dumper | v2.10 | `ps5-app-dumper_v2.10.elf` | [Download](payloads/ps5-app-dumper_v2.10.elf) | `2ec6c4e7e0ee50b3…` |
| ps5-dualsense-deadzone | v0.1 | `ps5-dualsense-deadzone.elf` | [Download](payloads/ps5-dualsense-deadzone.elf) | `5def005e99a4fa59…` |
| ps5-dualsense-overlay | v1.0.1 | `ps5-dualsense-overlay-v1.0.1.elf` | [Download](payloads/ps5-dualsense-overlay-v1.0.1.elf) | `1780afbb96aa53bd…` |
| ps5-exporter | v0.3.2 | `ps5-exporter_v0.3.2.elf` | [Download](payloads/ps5-exporter_v0.3.2.elf) | `59945aefbbc206e7…` |
| PS5-Game-Compressor | v1.1.1 | `game-compressor.elf` | [Download](payloads/game-compressor.elf) | `5b4700b1920365a2…` |
| ps5-hltb | v0.2.0 | `hltb.elf` | [Download](payloads/hltb.elf) | `9f2190ff64bbfc00…` |
| ps5-homeassistant | v0.3.0 | `ps5-homeassistant_v0.3.0.elf` | [Download](payloads/ps5-homeassistant_v0.3.0.elf) | `c56fd94e0976eded…` |
| ps5-hud-dualsense-overlay | v1.0.0 | `ps5-hud-dualsense-overlay-v1.0.0.elf` | [Download](payloads/ps5-hud-dualsense-overlay-v1.0.0.elf) | `20902d139796c4b5…` |
| PS5-Media-Gallery-Payload | v0.1.3 | `ps5-media-gallery.elf` | [Download](payloads/ps5-media-gallery.elf) | `471721e1d00365eb…` |
| PS5-NetDis | v1.0.0 | `netdis.elf` | [Download](payloads/netdis.elf) | `8b2457737493ac70…` |
| ps5-playtime-tracker | v1.6.1 | `gowithme.club_v1.6.1.elf` | [Download](payloads/gowithme.club_v1.6.1.elf) | `3827b8843cd61045…` |
| ps5-signal | v0.2.1 | `ps5-signal.elf` | [Download](payloads/ps5-signal.elf) | `5365073c5a0958fb…` |
| ps5-smbd | v0.3.0 | `ps5-smbd_v0.3.0.elf` | [Download](payloads/ps5-smbd_v0.3.0.elf) | `0bf69ab200c19cbd…` |
| ps5-tailscale | 1.0.0 | `tailscale-1.0.0.elf` | [Download](payloads/tailscale-1.0.0.elf) | `a05ff16fbb4f18bf…` |
| PSWloader | v1.4.22 | `PSWloader_v1.4.22.elf` | [Download](payloads/PSWloader_v1.4.22.elf) | `23e3b275b03316ce…` |
| rdr2-60fps-runtime-patcher | v2.0 | `reddead2.60fps_v2.0.elf` | [Download](payloads/reddead2.60fps_v2.0.elf) | `925d46ae8176968f…` |
| spotless | v0.2.0-beta | `spotless.elf` | [Download](payloads/spotless.elf) | `e10d86ae8b7ecdcc…` |
| y2jb-update-blocker | v1.0.2 | `yt-blocker_v1.0.2.elf` | [Download](payloads/yt-blocker_v1.0.2.elf) | `9c1505c90a41c581…` |
| YetAnotherControllerEnabler | v0.0.1 | `yetanothercontrollerenabler.elf` | [Download](payloads/yetanothercontrollerenabler.elf) | `e76861118141aba0…` |
| ytps5-sponsorblock | v1.4.0 | `ytps5.elf` | [Download](payloads/ytps5.elf) | `5621026406633bba…` |

</details>

Full upstream URLs and original checksums are tracked in [`config/patch-list.json`](config/patch-list.json).

### 📈 Upstream download popularity
The original (unpatched) releases of the first 10 payloads were downloaded **168,767 times** as of 2026-12-29: `ftpsrv` 41,247 · `ps5-app-dumper` 37,728 · `ps4mount` 24,562 · `LiveShell` 24,094 · `Disk Space Analyzer` 19,527 · `orbit-play-ps5` 8,424 · `ps5-exporter` 4,054 · `ps5-smbd` 3,143 · `ps5-homeassistant` 3,080 · `PSWloader` 2,908. Live download counts for *our* patched builds are in the badges at the top and per asset via:

```sh
gh api repos/fabiangold/ps5-1442-payloads/releases/latest --jq '.assets[] | "\(.name): \(.download_count)"'
```

---

---

## Bundled third-party payload: ps5-db-restore

[`ps5-db-restore`](https://github.com/Maleficent-Fee-6131/ps5-db-restore) v0.1.0 by [Maleficent-Fee-6131](https://github.com/Maleficent-Fee-6131) is bundled here as `payloads/ps5-db-restore_v0.1.0.elf` and listed in `payloads.json`, `SHA256SUMS` and the release. It is **not an upstream patch** - the ELF was built natively for firmware 14.42 (`cmp $0x14420000, %ebx` CRT check instead of the patched `%r14d` form; `tools/verify.sh` accepts both signatures).

**What it does:** puts games back on the home screen after `app.db` / `appinfo.db` lost their entries (e.g. after a factory reset or database rebuild) without re-downloading or reinstalling anything. On start it scans for three kinds of sources and detects each title from its `param.json`:

| source | where | what is written |
|---|---|---|
| **fPKG on M.2** | `/mnt/ext1/user/app/<TITLE>/app.pkg` | reads `param.json`, icons, PlayGo and trophies from the package header; M.2 package rows (`contentLocation=0`, `metaDataPath=/user/appmeta/<TITLE>`, appinfo slot `prior:internal:1`) + metadata in `/user/appmeta/<TITLE>` and `/system_data/priv/appmeta/<TITLE>` |
| **folder game** | folders with `sce_sys/param.json` + `eboot.bin` under `/mnt/ext1`, `/mnt/ext1/homebrew`, `/data/homebrew`, `/mnt/ext0`, `/mnt/usb0...7` (2 levels deep) | stages metadata into `/user/app/<TITLE>` and `/user/appmeta/<TITLE>`, folder-pattern rows (`contentLocation=2`, appinfo slot `prior:internal:0`) and `/user/app/<TITLE>/mount.lnk` |
| **exFAT image** | `*.exfat` in the same roots | reads `sce_sys/param.json` and the metadata **directly from the image** with a built-in read-only exFAT reader (no mounting), then like a folder game plus `mount_img.lnk` and `mount.lnk` = `/mnt/shadowmnt/<name>_<fnv1a32>` (ShadowMount+ format) |

**Safety:** backs up `app.db` + `appinfo.db` to `/data/ps5upload/dbcopy/backup-dbr-<epoch>/` before writing, one transaction per title, `PRAGMA integrity_check`, idempotent (already registered titles are never touched), optional allowlist `/data/ps5upload/ps5_db_restore_titles.txt`, kernel-log prefix `[DBR]`.

**Requirements:** jailbroken PS5 on 14.42 with a payload loader and kstuff-ng / ElKerninoStuff (needed to launch fPKGs). Folder and exFAT-image titles additionally need ShadowMount+ (or a similar mounter that honours `mount.lnk` / `mount_img.lnk`) running, because the payload itself does not mount anything.

**Limits:** no downloads or copying of game data; no PS4 packages, DLC or standalone patch packages (`gp`); no `.ffpkg` / UFS / PFS / compressed images; no signature bypass or PlayGo repair; no automatic rollback (restore the backup manually). The fPKG/M.2 path was verified on hardware (a restored title launched from the new rows); the folder/exFAT-image paths follow working reference installations and ShadowMount+ formats but were not yet run on hardware in v0.1.0.

Full README, database layout and build instructions: <https://github.com/Maleficent-Fee-6131/ps5-db-restore>

## ✅ Compatibility & documentation

| Document | Contents |
|---|---|
| [🇩🇪 Erstmals jailbreaken](docs/FIRST-TIME-JAILBREAK.md) | Essential payloads (kstuff, ShadowMountPlus, elfldr, Payload Manager, FTP, klogsrv, nanoDNS…) with links, recommended autoload order, sources, first apps |
| [🇩🇪 ElNino / BreadJS Anleitung](docs/ELNINO-GUIDE.md) | DNS `45.56.67.85`, User's Guide, running the current ElNino chain on 14.42, local hosting, troubleshooting |
| [✅ All 102 confirmed 14.42 ELFs](docs/CONFIRMED-14.42.md) | 46 patched here + 56 already upstream-capable + Orbit Store TV app / PS5 Library |
| [🔍 256-ELF survey](docs/SURVEY.md) | Classification of all ELFs from 7 Payload Manager sources (66 patchable found) |
| [📝 Changelog](CHANGELOG.md) · [📄 Source notes](SOURCE-NOTES.md) | Version history, upstream links, GPL-3.0 attribution |

---

## 🛠️ Patch another ELF yourself

```sh
python3 tools/patch-1442.py input.elf output.elf
```

Works on ELFs **and** UFS/FFPKG images (e.g. `PPSA99177.ffpkg`). Verifies all opcode/immediate guards before patching every matching CRT block, including embedded runtime copies. Use `python3 tools/survey.py` to classify any ELF first.

| Tool | Purpose |
|---|---|
| `tools/patch-1442.py` | Signature-verified 14.42 CRT patcher |
| `tools/verify.sh` | SHA-256 + CRT signature verification |
| `tools/survey.py` | Classify ELFs as PATCHABLE / ALREADY_14.42 / OTHER_CRT |
| `tools/auto-update.py` | Upstream sync & `payloads.json` regeneration |
| `tools/make-banner.mjs` | Regenerate `assets/boot-flow.gif` (`@resvg/resvg-js` + `ffmpeg`) |

---

## 🆘 Troubleshooting

| Symptom | Cause / fix |
|---|---|
| `SIGILL`, `reason=0x4`, `rbx=00000000ffffffb2` | Unpatched old ELF → use a patched file from this repo |
| Payload transfers, nothing starts | Check `elfldr` on port **9021** and kstuff-ng 14.42 profile |
| Port already in use (`ftpsrv` 2121, `ps5-smbd` 445, store 34177) | Stop the old daemon first |
| New upstream version not visible in Payload Manager | Press **Refresh** in Sources; check the [Actions tab](https://github.com/fabiangold/ps5-1442-payloads/actions) for the latest 6 h sync |
| First time setting this up | Follow [FIRST-TIME-JAILBREAK.md](docs/FIRST-TIME-JAILBREAK.md) + [ELNINO-GUIDE.md](docs/ELNINO-GUIDE.md) |

---

## 📁 Repository layout

```text
.
├── assets/                 boot-flow.gif, auto-update.gif
├── config/patch-list.json  upstream URLs + checksums for 46 patched + 1 bundled payload
├── docs/                   FIRST-TIME-JAILBREAK.md, ELNINO-GUIDE.md,
│                           CONFIRMED-14.42.md, SURVEY.md
├── payloads/               46 patched ELFs + bundled ps5-db-restore_v0.1.0.elf + SHA256SUMS
├── payloads.json           Payload Manager source (auto-updated)
├── tools/                  patch-1442.py, verify.sh, survey.py,
│                           auto-update.py, make-banner.mjs
└── .github/workflows/      auto-update.yml (6 h), release.yml (tag)
```

## 🙏 Credits & license

Patched binaries are unmodified upstream applications except for the six `__kernel_init()` firmware-offset immediates documented above. Copyright stays with the respective upstream authors; upstream releases are GPL-3.0-or-later (see [SOURCE-NOTES.md](SOURCE-NOTES.md)). Kernel offsets from [ps5-payload-dev/sdk](https://github.com/ps5-payload-dev/sdk); jailbreak chain [BreadJS/elnino](https://github.com/BreadJS/elnino); kernel patches [Fenix46/kstuff-ng-14.xx](https://github.com/Fenix46/kstuff-ng-14.xx); upstream indices from the 7 public Payload Manager sources.
