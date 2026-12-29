# Changelog

## v1.0-14.42
- Patched 10 payloads from the official PLK mirror `payloads_v2.json` for PS5 firmware 14.42:
  `ftpsrv v0.23`, `ps5-app-dumper v2.10`, `ps5-exporter v0.3.2`, `ps5-smbd v0.3.0`,
  `ps4mount v0.8.0`, `LiveShell v1.7.0`, `Disk Space Analyzer v1.6.2`,
  `orbit-play-ps5 v0.8.1`, `PSWloader v1.4.22`, `ps5-homeassistant v0.3.0`.
- Added `payloads.json` for one-click Payload Manager source installation.
- Added `tools/patch-1442.py`, `tools/verify.sh`, `tools/survey.py` and `docs/SURVEY.md` (full 42-payload classification).
- Added GitHub Actions workflow to rebuild patched assets from the upstream mirror on tag push.
