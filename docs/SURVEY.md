# Payload survey — PS5 Payload Manager official mirror (payloads_v2.json)

Method: every released ELF was scanned for the exact old-SDK `__kernel_init` signature
(`cmpl $0x13600000, %r14d` plus the six 13.60 kernel-offset immediates) and for `0x14420000`.
Survey date: 2026-12-29. Total: 42 payloads.

## PATCHABLE (10) — fixed in this repository

| Payload | Version | File | CRT blocks |
|---|---|---|---|
| Disk Space Analyzer | v1.6.2 | `ps5-disk-space-analyzer_v1.6.2.elf` | 1 |
| ftpsrv | v0.23 | `ftpsrv_v0.23.elf` | 1 |
| LiveShell | v1.7.0 | `LiveShell_v1.7.0.elf` | 2 |
| orbit-play-ps5 | v0.8.1 | `orbit-play-ps5_v0.8.1.elf` | 1 |
| ps4mount | v0.8.0 | `ps4mount_v0.8.0.elf` | 1 |
| ps5-app-dumper | v2.10 | `ps5-app-dumper_v2.10.elf` | 2 |
| ps5-exporter | v0.3.2 | `ps5-exporter_v0.3.2.elf` | 1 |
| ps5-homeassistant | v0.3.0 | `ps5-homeassistant_v0.3.0.elf` | 1 |
| ps5-smbd | v0.3.0 | `ps5-smbd_v0.3.0.elf` | 1 |
| PSWloader | v1.4.22 | `PSWloader_v1.4.22.elf` | 1 |

## ALREADY 14.42 READY (13) — no patch needed

| Payload | Version | File |
|---|---|---|
| BFpilot | v0.5.2 | `BFpilot_v0.5.2.elf` |
| CheatRunner | v0.18.2 | `CheatRunner_v0.18.2.elf` |
| ftpsrv-drakmor | 1.16.1-ng | `ftpsrv-drakmor_1.16.1-ng.elf` |
| kstuff-ng | v1.06 | `kstuff-ng_v1.06.elf` |
| nanoDNS | 0.4a | `nanoDNS_0.4a.elf` |
| NeoEnabler | v0.8.1 | `NeoEnabler_v0.8.1.elf` |
| PKG-Manager | v1.5.2 | `PKG-Manager_v1.5.2.elf` |
| pldmgr | v0.6.7 | `pldmgr_v0.6.7.elf` |
| PrefBar | v0.4.2 | `PrefBar_v0.4.2.elf` |
| ps5upload | v14.0.15 | `ps5upload_v14.0.15.elf` |
| WebKit-Autoloader-Installer | v0.9.1 | `WebKit-Autoloader-Installer_v0.9.1.elf` |
| WelcomeHubActivator | v1.4.0 | `WelcomeHubActivator_v1.4.0.elf` |

## OTHER CRT (19) — needs individual analysis

These contain a different/absent firmware switch and cannot be patched with `patch-1442.py` as-is.
Many are kernel-level payloads (kstuff, elfldr, etaHEN) with their own startup code.

| Payload | Version | File |
|---|---|---|
| BackPork | 0.1 | `BackPork_0.1.elf` |
| elfldr | v0.28 | `elfldr_v0.28.elf` |
| etaHEN | 2.5B | `etaHEN_2.5B.bin` |
| garlic-savemgr | v2.0.12 | `garlic-savemgr_v2.0.12.elf` |
| klogsrv | v0.9 | `klogsrv_v0.9.elf` |
| kstuff-lite | v1.11 | `kstuff-lite_v1.11.elf` |
| Lapy-JB-Daemon | v1.2 | `Lapy-JB-Daemon_v1.2.elf` |
| onionHEN | v1.0.0-beta10 | `onionHEN_v1.0.0-beta10.elf` |
| ps-patch-system | 48007192576 | `ps-patch-system_48007192576.elf` |
| ps5-date-time-sync | v1.0.0 | `ps5-date-time-sync_v1.0.0.elf` |
| ps5-dump-forge | v0.7.3 | `ps5-dump-forge_v0.7.3.elf` |
| ps5-linux-loader | v2.6 | `ps5-linux-loader_v2.6.elf` |
| ps5-web-browser-fullscreen | v0.1b | `ps5-web-browser-fullscreen_v0.1b.elf` |
| ps5-web-file-manager | v1.18 | `ps5-web-file-manager_v1.18.elf` |
| ps5debug-NG | 1.3.5 | `ps5debug-NG_1.3.5.elf` |
| PS5Save | v4 | `PS5Save_v4.elf` |
| ShadowMountPlus | 1.17beta13b | `ShadowMountPlus_1.17beta13b.elf` |
| shsrv | v0.20 | `shsrv_v0.20.elf` |
| websrv | v0.34 | `websrv_v0.34.elf` |
| zftpd | v1.8.1 | `zftpd_v1.8.1.elf` |

## Reproducing the survey

Place the ELFs from `payloads_v2.json` in a `survey/` folder and run `tools/survey.py`.
