<div align="center">

# 🎮 PS5 14.42 Payload Archive

![badge](https://img.shields.io/badge/PS5-FW%2014.42-0095ff?style=for-the-badge)
![badge](https://img.shields.io/badge/artifacts-47-52d39a?style=for-the-badge)
![badge](https://img.shields.io/badge/docs--checks-passing-6fe4ff?style=for-the-badge)
![badge](https://img.shields.io/badge/license-GPL--3.0--or--later-blue?style=for-the-badge)

**45 CRT-patched payloads + 2 separately contributed native builds · complete 14.42 setup guides · static evidence inventory**

![Why old payloads crash on 14.42 and how the patch fixes it](assets/boot-flow.gif)

</div>

---

## 🚀 Start here — beginners & first jailbreak

![Essential PS5 14.42 setup chain](assets/setup-flow.gif)

| Goal | Guide |
|---|---|
| **First time jailbreaking? Which payloads are essential?** | [First-time jailbreak: kstuff, ShadowMountPlus, elfldr & more](docs/FIRST-TIME-JAILBREAK.md) |
| **Run ElNino / BreadJS on FW 14.42** | [ElNino step-by-step (DNS, User's Guide, logs)](docs/ELNINO-GUIDE.md) |
| **Look up all confirmed 14.42 ELFs** | [Full inventory (98 ELFs)](docs/CONFIRMED-14.42.md) |
| **Find out which payloads are patchable** | [Survey of all 256 ELFs from 7 sources](docs/SURVEY.md) |
| **Transfer files via FTP / check a transfer** | [FTP transfer status](docs/FTP-TRANSFER-STATUS.md) |

## 🧩 Essential payloads (the foundation for FW 14.42)

| # | Component | What it does | Project / Download |
|---|---|---|---|
| 1 | **ElNino (BreadJS)** | WebKit jailbreak chain for 14.00–14.42; starts `elfldr` on port **9021** | [BreadJS/elnino](https://github.com/BreadJS/elnino) · [breadjs.github.io/elnino](https://breadjs.github.io/elnino/) |
| 2 | **kstuff-ng / ElKerninoStuff 14.xx** | Kernel patches, FPKG/PS4 support — **required on 14.42** | [Fenix46/kstuff-ng-14.xx](https://github.com/Fenix46/kstuff-ng-14.xx/releases/latest) |
| 3 | **Payload Manager v0.6.6** (PLK) | Web dashboard on port **8084**, autoload and source management | [itsPLK/ps5-payload-manager](https://github.com/itsPLK/ps5-payload-manager) |
| 4 | **ShadowMountPlus** | Mounts `/data/homebrew/` and FFPKG images → apps/games in the Games row (API **10101**) | [drakmor/ShadowMountPlus](https://github.com/drakmor/ShadowMountPlus) |
| 5 | **elfldr** | Receives ELF payloads on port **9021** (included with ElNino) | [ps5-payload-dev/elfldr](https://github.com/ps5-payload-dev/elfldr) |
| 6 | **FTP server** (`ftpsrv` / `zftpd`) | Transfer files to `/data/homebrew/` (port **2121**) | [ps5-payload-dev/ftpsrv](https://github.com/ps5-payload-dev/ftpsrv) · [seregonwar/zftpd](https://github.com/seregonwar/zftpd) |
| 7 | **klogsrv** | Live system log on port **3232** — essential for diagnosing `SIGILL`/errors | [klogsrv_v0.9.elf in the PLK mirror](https://github.com/itsPLK/ps5-payloads-mirror/releases/tag/payloads-mirror) |
| 8 | **nanoDNS** (optional) | DNS filter for browser hosts | [drakmor/nanoDNS](https://github.com/drakmor/nanoDNS) |

**Recommended autoload order:** `kstuff (14.xx)` → `ShadowMountPlus` → `elfldr / nexHEN` → `nanoDNS` → `ftpsrv` → `klogsrv`.
For full setup steps with links, see **[docs/FIRST-TIME-JAILBREAK.md](docs/FIRST-TIME-JAILBREAK.md)** and **[docs/ELNINO-GUIDE.md](docs/ELNINO-GUIDE.md)**.

```mermaid
flowchart LR
  E["ElNino<br/>DNS 45.56.67.85<br/>elfldr :9021"] --> K["kstuff-ng 14.xx<br/>kernel patches"]
  K --> PM["Payload Manager<br/>:8084"]
  PM --> SM["ShadowMountPlus<br/>/data/homebrew · :10101"]
  SM --> P["45 patched + 2 native<br/>14.42 payloads"]
```

## 🔧 Why old ELFs crash with SIGILL on 14.42

```mermaid
flowchart LR
  A["kernel_get_fw_version()<br/>0x14420000"] --> B["__kernel_init()<br/>SDK &lt;= v0.43"]
  B -->|"no case"| C["default: -ENOSYS<br/>rbx = 0xffffffb2"]
  C --> D["payload_terminate()<br/>ud2"]
  D --> E["💥 SIGILL (4) before main()"]
  B -. "patch-1442.py<br/>or SDK dfcd88c" .-> F["case 0x14420000<br/>14.42 kernel offsets"]
  F --> G["✅ main()<br/>service starts"]
```

The offsets come from `ps5-payload-dev/sdk`, commit `dfcd88c5b30c6afd60a8ee771e46fef23e6a6aa0` (`case 0x14420000`), the same SDK commit used by ElKerninoStuff for 14.42:

| Symbol | 13.60 | 14.42 |
|---|---|---|
| Firmware mask | `0x13600000` | `0x14420000` |
| `KERNEL_ADDRESS_TEXT_BASE` | `DATA_BASE - 0x0CC0000` | `DATA_BASE - 0x0CE0000` |
| `KERNEL_ADDRESS_ALLPROC` | `+0x28C9E80` | `+0x28D9EA0` |
| `KERNEL_ADDRESS_SECURITY_FLAGS` | `+0x0D9C064` | `+0x0DA4064` |
| `KERNEL_ADDRESS_ROOTVNODE` | `+0x314B510` | `+0x315B510` |
| `KERNEL_ADDRESS_BUS_DATA_DEVICES` | `+0x2098228` | `+0x20A8878` |
| `VMSPACE_P_ROOT` / `VMSPACE_VM_PMAP` | `0x1d0` / `0x2e8` | unchanged |

## 📦 All 47 artifacts

<details>
<summary><b>Click to expand: all 47 payloads with direct downloads and SHA-256 hashes</b></summary>

| Payload | Version | File | Download | SHA-256 |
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
| pLinux5-NG | v0.1.0 | `plinux5-ng.elf` | [Download](payloads/plinux5-ng.elf) | `a4ca22f875ab5c82…` |
| PoorDS4 | v0.3.0 | `poords4.elf` | [Download](payloads/poords4.elf) | `632c81b682d00237…` |
| ps4mount | v0.8.0 | `ps4mount_v0.8.0.elf` | [Download](payloads/ps4mount_v0.8.0.elf) | `19ece4c2e7d00f90…` |
| PS5 Discord RPC | v2 | `ps5-discord-rpc_v2.elf` | [Download](payloads/ps5-discord-rpc_v2.elf) | `999c8ac844073124…` |
| PS5 Themes | v2.05 | `ps5-theme_v2.05.elf` | [Download](payloads/ps5-theme_v2.05.elf) | `9b55ccabf246b41a…` |
| PS5 Themes (Stop) | v2.05 | `ps5-theme-stop_v2.05.elf` | [Download](payloads/ps5-theme-stop_v2.05.elf) | `da44245b792d6b8b…` |
| ps5-60FPS | v1.0.0 | `fps60.elf` | [Download](payloads/fps60.elf) | `25d4014a25180eaf…` |
| ps5-airplay | v0.1.2 | `airplay-installer.elf` | [Download](payloads/airplay-installer.elf) | `1c459d1328257a8e…` |
| ps5-app-dumper | v2.10 | `ps5-app-dumper_v2.10.elf` | [Download](payloads/ps5-app-dumper_v2.10.elf) | `2ec6c4e7e0ee50b3…` |
| ps5-db-restore | v0.3.0 | `ps5-db-restore_v0.3.0.elf` | [Download](payloads/ps5-db-restore_v0.3.0.elf) | `b5bd77bf57f4dfef…` |
| PS5 SaveGuard Installer | v0.10.0 | `saveguard_installer.elf` | [Download](payloads/saveguard_installer.elf) | `114b3f051e8ed592…` |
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

<details>
<summary><b>Bundled native payload: ps5-db-restore v0.3.0 - restore PS5 &amp; PS4 games from fPKG, folder and exFAT sources (click to expand)</b></summary>

[`ps5-db-restore_v0.3.0.elf`](payloads/ps5-db-restore_v0.3.0.elf) - SHA-256 `b5bd77bf57f4dfef86b49908d696a18599e9652f4d6df09956238a50b52aa2de` - GPL-3.0-only

`ps5-db-restore` by [Maleficent-Fee-6131](https://github.com/Maleficent-Fee-6131/ps5-db-restore) is a native 14.42 build (not a CRT patch). It puts games back into `app.db` / `appinfo.db` after a factory reset or database rebuild - nothing is downloaded or reinstalled.

| Source | Where it is found | What the payload writes |
|---|---|---|
| PS5 fPKG | `/mnt/ext1/user/app/PPSA#####/app.pkg` (`param.json`) | M.2 package rows, metadata in `/user/appmeta` |
| PS4 fPKG | `/mnt/ext1/user/app/CUSA#####/app.pkg` (`param.sfo`) | PS4 rows (`platform=1`, `ps4*` columns, PS4 AppInfo/ConceptInfo) |
| Folder game | folder with `sce_sys/param.json` + `eboot.bin` | folder-pattern rows + `mount.lnk` |
| exFAT image | `*.exfat` with `sce_sys/param.json` | read directly (no mounting) + `mount.lnk` / `mount_img.lnk` |

- **Database consistency (new in v0.3.0):** one shared SQLite transaction across `app.db` and `appinfo.db` per title, integrity checks on both databases before commit, rollback of both on failure; existing registrations without readable AppInfo rows are reported for manual review.
- **Safety:** backs up `app.db` + `appinfo.db` to `/data/ps5upload/dbcopy/backup-dbr-<epoch>/`, idempotent (registered titles are skipped), strict allowlist `/data/ps5upload/ps5_db_restore_titles.txt` (missing file = all titles; empty, malformed or unreadable list stops the run), run log `/data/ps5upload/dbcopy/dbr_last_run.log`.
- **Requirements:** jailbroken PS5 on 14.42 with kstuff-ng / ElKerninoStuff; folder and exFAT-image titles additionally need ShadowMount+ (or a similar mounter) running.
- **Hardware-tested with v0.3.0 (FW 14.42):** normal scan with 49 registered titles, invalid allowlist rejection, folder game (`PPSA16527`) and exFAT image (`PPSA04159`) restoration, idempotent repeated execution, integrity checks on both databases. Earlier builds additionally verified PS4 fPKG (`CUSA09665`), PS5 fPKG (`PPSA21567`) and launching restored titles.
- **Not yet tested on hardware with v0.3.0:** PS4/PS5 fPKG restoration, launching restored titles, missing-AppInfo handling.
- **Limits:** PS4 only as M.2 fPKG (no PS4 folders or PS4 `.exfat` images); no DLC, updates or `.ffpkg`; rollback covers the database transaction only (staged files and earlier titles stay; restore the DB backup manually if needed).
- **Docs, changelog, other releases:** <https://github.com/Maleficent-Fee-6131/ps5-db-restore> - see also [SOURCE-NOTES.md](SOURCE-NOTES.md)

</details>

<details>
<summary><b>Bundled native payload: PS5 SaveGuard v0.10.0 - automatic save backups (click to expand)</b></summary>

[`saveguard_installer.elf`](payloads/saveguard_installer.elf) - SHA-256 `114b3f051e8ed5929ebd6349d48c9461ca317ee4f979728a5618dc8476d5927c` - [MIT](licenses/PS5-SaveGuard-LICENSE.txt)

[PS5 SaveGuard](https://github.com/Maleficent-Fee-6131/PS5-SaveGuard) automatically backs up changed PS5 saves to an M.2 SSD, USB drive or another configured destination. The unmodified upstream installer contains the app and background agent and was tested by its author on firmware 14.42; it is not a CRT patch.

1. Start kstuff, an ELF loader and ShadowMount+.
2. In Payload Manager, open the **PS5 14.42 Patched Payloads** source, find **PS5 SaveGuard Installer (native 14.42)** and choose **Install**, then **Launch**. The installer installs or repairs the app and agent, starts the agent and exits without opening the app.
3. Open **PS5 SaveGuard** from the home screen and select a backup destination in **Settings**. The app and agent must not be confused: the installer ELF starts the background service; the home-screen app provides the interface.
4. Optional: add the installer to Payload Manager autoload so it checks the installation and starts the agent after every restart. See the upstream [installer guide](https://github.com/Maleficent-Fee-6131/PS5-SaveGuard/blob/v0.10.0/INSTALLER.md) for its recommended service order.

</details>

The patches are minimal, signature-verified edits to the six `__kernel_init()` immediates. `ps5-db-restore_v0.3.0.elf` and `saveguard_installer.elf` are separate native 14.42 builds with the upstream checksums and license evidence recorded in [SOURCE-NOTES.md](SOURCE-NOTES.md). Verify locally with `bash tools/verify.sh` (SHA-256 + `0x14420000` marker).

## 📌 Release status & downloads

Automated publishing is paused. [v1.0-14.42](https://github.com/fabiangold/ps5-1442-payloads/releases/tag/v1.0-14.42) is a **historical snapshot**; the latest tracked files always live in [`payloads/`](payloads/) on `main` and in [`payloads.json`](payloads.json) (Payload Manager source: `https://raw.githubusercontent.com/fabiangold/ps5-1442-payloads/main/payloads.json`). See [docs/MAINTENANCE.md](docs/MAINTENANCE.md) for branch and publishing rules.

## 📚 Documentation

| File | Contents |
|---|---|
| [FIRST-TIME-JAILBREAK.md](docs/FIRST-TIME-JAILBREAK.md) | Beginner guide: essential payloads with links, autoload order, sources, first apps, troubleshooting |
| [ELNINO-GUIDE.md](docs/ELNINO-GUIDE.md) | Running ElNino/BreadJS on 14.42 (DNS `45.56.67.85`, User's Guide, local hosting, errors) |
| [CONFIRMED-14.42.md](docs/CONFIRMED-14.42.md) | Static inventory: 45 patched + 53 upstream-capable ELFs (2026-12-29 survey) |
| [SURVEY.md](docs/SURVEY.md) | Classification of 256 ELFs from 7 Payload Manager sources |
| [FTP-TRANSFER-STATUS.md](docs/FTP-TRANSFER-STATUS.md) | Compare local and remote file sizes over FTP |
| [SOURCE-NOTES.md](SOURCE-NOTES.md) · [CHANGELOG.md](CHANGELOG.md) · [MAINTENANCE.md](docs/MAINTENANCE.md) | Provenance, licenses, history, maintenance |

## 🛠️ Tools

`tools/patch-1442.py` (CRT patcher for ELF & FFPKG) · `tools/verify.sh` (checksums + signature) · `tools/survey.py` (classification) · `tools/auto-update.py` (upstream sync) · `tools/check-docs.py` (documentation CI) · `tools/ftp-transfer-status.py` · `tools/make-banner.mjs` (GIF generator, `@resvg/resvg-js` + `ffmpeg`).

## 🆘 Troubleshooting

| Symptom | Fix |
|---|---|
| `SIGILL`, `reason=0x4`, `rbx=00000000ffffffb2` | An unpatched old ELF was launched → use a patched file from `payloads/` |
| Port 9021 unreachable | Run ElNino again; `elfldr` must be running |
| App does not appear in the Games row | Is `ShadowMountPlus` running? File in `/data/homebrew/`? Wait 15 s for the scan |
| Port 2121 / 8084 already in use | Stop the old daemon, then launch the patched payload |
| Documentation CI reports an error | Run `python tools/check-docs.py` and `cspell` locally (see [MAINTENANCE.md](docs/MAINTENANCE.md)) |

## 🙏 Credits & license

The binaries are unmodified upstream applications except for the six documented `__kernel_init()` offset immediates; copyright and licenses remain with their respective projects ([SOURCE-NOTES.md](SOURCE-NOTES.md), [LICENSE](LICENSE)). Kernel offsets: [ps5-payload-dev/sdk](https://github.com/ps5-payload-dev/sdk) · Jailbreak: [BreadJS/elnino](https://github.com/BreadJS/elnino) · Kernel patches: [Fenix46/kstuff-ng-14.xx](https://github.com/Fenix46/kstuff-ng-14.xx).
