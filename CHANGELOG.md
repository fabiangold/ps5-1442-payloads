# Changelog

## Unreleased
- Bundled the unmodified native 14.42 `saveguard_installer.elf` from [PS5 SaveGuard v0.10.0](https://github.com/Maleficent-Fee-6131/PS5-SaveGuard/releases/tag/v0.10.0), including Payload Manager catalog metadata, release SHA-256 verification, MIT license provenance and installation notes.
- Removed store/downloader payloads and references. The static inventory contains 53 upstream entries (98 surveyed ELFs in total).
- Fixed the Mermaid boot-flow diagram syntax.
- Paused automated publishing and marked the current release as a historical snapshot. GitHub release immutability is enabled for future releases.
- Clarified survey evidence, recorded source and license provenance per artifact, and revised the repository issue form and documentation checks.
- Bundled third-party payload `ps5-db-restore` v0.3.0 by [Maleficent-Fee-6131](https://github.com/Maleficent-Fee-6131/ps5-db-restore): restores `app.db`/`appinfo.db` entries after a factory reset or database rebuild for PS5 fPKGs on M.2, **PS4 fPKGs on M.2** (`CUSA#####/app.pkg`, `param.sfo`), folder games and exFAT images (`payloads/ps5-db-restore_v0.3.0.elf`, `payloads.json`). Shared SQLite transaction across `app.db` and `appinfo.db`, database integrity checks before commit, improved rollback handling, detection of incomplete AppInfo registrations and strict title allowlist validation; hardware-tested on FW 14.42 (folder/exFAT restores, allowlist rejection, repeat scan, integrity checks; PS4/PS5 fPKG restores, launching restored titles and the missing-AppInfo case are not yet tested on hardware with this build).
- `tools/verify.sh` also accepts the native 14.42 CRT check `cmp $0x14420000, %ebx` (`81 fb 00 00 42 14`) used by the bundled payload.

## v1.2-14.42
- Fixed Release sync: `auto-update.yml` now re-uploads changed assets to `v1.0-14.42` and removes stale `.elf` buttons, so GitHub Release download buttons always match `main`.
- Redesigned repository homepage: animated `auto-update.gif`, Mermaid flow diagrams, quick-start cards, statistics bar, collapsible 46-payload download table, FAQ/troubleshooting.
- Added German beginner guide `docs/FIRST-TIME-JAILBREAK.md` (essential payloads with links, autoload order, sources) and `docs/ELNINO-GUIDE.md` (current BreadJS ElNino chain on 14.42).

## v1.1-14.42
- Expanded from 10 to 46 patched payloads (36 additional distinct tools from the community sources configured in Payload Manager).
- Added `config/patch-list.json`, `tools/auto-update.py` and `.github/workflows/auto-update.yml` (every 6 h) so newer upstream versions are patched and pushed to `main` automatically; `payloads.json` now points directly at `main` for instant Payload Manager updates.
- Added `docs/CONFIRMED-14.42.md` listing all 102 confirmed 14.42-compatible ELFs (46 patched here + 56 already upstream-ready).

## v1.0-14.42
- Patched 10 payloads from the official PLK mirror `payloads_v2.json` for PS5 firmware 14.42:
  `ftpsrv v0.23`, `ps5-app-dumper v2.10`, `ps5-exporter v0.3.2`, `ps5-smbd v0.3.0`,
  `ps4mount v0.8.0`, `LiveShell v1.7.0`, `Disk Space Analyzer v1.6.2`,
  `orbit-play-ps5 v0.8.1`, `PSWloader v1.4.22`, `ps5-homeassistant v0.3.0`.
- Added `payloads.json` for one-click Payload Manager source installation.
- Added `tools/patch-1442.py`, `tools/verify.sh`, `tools/survey.py` and `docs/SURVEY.md` (full 42-payload classification).
- Added GitHub Actions workflow to rebuild patched assets from the upstream mirror on tag push.
