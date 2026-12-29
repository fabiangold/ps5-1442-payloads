# Corresponding source & license notices

This repository distributes patched binaries of GPL-3.0-or-later PS5 homebrew payloads. The complete corresponding source of every upstream tool is available from its original project and/or the official mirror:

- Payload index with upstream URLs, versions and upstream SHA-256 checksums: https://itsplk.github.io/ps5-payloads-mirror/payloads_v2.json
- Official mirror repository (source links per payload): https://github.com/itsPLK/ps5-payloads-mirror
- PS5 Payload SDK (14.42 kernel offsets, commit `dfcd88c5b30c6afd60a8ee771e46fef23e6a6aa0`): https://github.com/ps5-payload-dev/sdk

The only modification to the upstream binaries is the six-immediate `__kernel_init()` firmware-offset patch applied by `tools/patch-1442.py` (`0x13600000` → `0x14420000`, `TEXT_BASE -0xCE0000`, `ALLPROC +0x28D9EA0`, `SECURITY_FLAGS +0xDA4064`, `ROOTVNODE +0x315B510`, `BUS_DATA_DEVICES +0x20A8878`; `VMSPACE` offsets unchanged). No other bytes are changed — the script is completely deterministic and reproducible from the upstream ELFs listed in `payloads.json`.

Copyright of the upstream applications remains with their respective authors. See `LICENSE` (GPL-3.0-or-later) and each upstream project's own license and source distribution.
