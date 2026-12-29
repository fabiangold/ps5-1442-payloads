# PS5 14.42 Patched Payloads

Ten popular PS5 homebrew ELF payloads that work on firmware **13.60** but die with `SIGILL` on **14.42**, patched and verified. All patches are minimal, byte-preserving in-place edits of `__kernel_init()` in the PS5 Payload SDK CRT — no source code of the original tools was modified beyond the firmware offset table.

## Why they crash on 14.42

ELFs built with **PS5 Payload SDK <= v0.43** contain a firmware switch in `crt/kernel.c` → `__kernel_init()` whose last supported ID is `0x13600000` (13.60). On firmware 14.42 `kernel_get_fw_version() & 0xffff0000` returns **`0x14420000`**, which hits `default: return -ENOSYS` (`-78` = `0xffffffb2`). `__crt_start()` passes that error to `payload_terminate()`, which falls through to `__builtin_trap()` = `ud2` → **SIGILL (signal 4)** *before* `main()` ever runs. The telltale `rbx: 00000000ffffffb2` appears in 14.42 klogs.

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

## Patched payloads (10)

Every binary in `payloads/` was generated directly from the exact upstream release ELF with `tools/patch-1442.py` and verified by `tools/verify.sh` (SHA-256 **and** `cmpl $0x14420000` signature).

| Payload | Upstream version | Patched file | SHA-256 |
|---|---|---|---|
| Disk Space Analyzer | v1.6.2 | `ps5-disk-space-analyzer_v1.6.2.elf` | `5af9f1e2bea9a38ac5062fd88b5867e0af42e0e239e632565cc592e5e2d01ec4` |
| ftpsrv | v0.23 | `ftpsrv_v0.23.elf` | `a6dc88479073cde72cd630abb8f11ca9e70ef3676f324076cc244d44f2afdc11` |
| LiveShell | v1.7.0 | `LiveShell_v1.7.0.elf` | `96d4f1e5b9a997749571d90a0ac9fd04b4822baacbc9bcd619b15cb9b4a03dbe` |
| orbit-play-ps5 | v0.8.1 | `orbit-play-ps5_v0.8.1.elf` | `0e2ce81c6caa708327bbb21b4e8f0cc8cdad1760320b8218029a6ac5dcd3d458` |
| ps4mount | v0.8.0 | `ps4mount_v0.8.0.elf` | `19ece4c2e7d00f90e2cee1f6a522cd74fd8db241803731ea52084ea6ea68e871` |
| ps5-app-dumper | v2.10 | `ps5-app-dumper_v2.10.elf` | `2ec6c4e7e0ee50b394121919da4a0de0c960a72c78518a0264b51ff3bee6cf70` |
| ps5-exporter | v0.3.2 | `ps5-exporter_v0.3.2.elf` | `59945aefbbc206e7dd01403e94cf7bfcddca8e80c628c2375a04dcf56a3c8f08` |
| ps5-homeassistant | v0.3.0 | `ps5-homeassistant_v0.3.0.elf` | `c56fd94e0976eded4dd5739bed34a0b2d0e19d331d744dcd89c0340ed2626fe0` |
| ps5-smbd | v0.3.0 | `ps5-smbd_v0.3.0.elf` | `0bf69ab200c19cbd534994769f425c0891bfa607a5d969d14002376cdc85f276` |
| PSWloader | v1.4.22 | `PSWloader_v1.4.22.elf` | `23e3b275b03316ce664a8592135ba5027e7ab671fcdc8ed5b0a793c2c514256d` |

Full upstream URLs and original upstream checksums are recorded in `payloads.json` and `docs/SURVEY.md`.

## How to install

**Requirements:** jailbroken PS5 on 14.42 with `elfldr` on port **9021** (ElNino), kstuff-ng / ElKerninoStuff 0.1.3+ with the 14.42 profile.

### Option A — Payload Manager source (easiest)
1. In Payload Manager: **Settings → Manage Sources → Add Source**.
2. Paste: `https://raw.githubusercontent.com/fabiangold/ps5-1442-payloads/main/payloads.json`
3. Open the new source, install the payload you want and press **Launch**.

### Option B — Manual upload / FTP
1. Download the patched `.elf` from `payloads/` here or from the [Release](../../releases/latest).
2. Upload it to Payload Manager (or copy via FTP to `/data/pldmgr/payloads/local/<name>/`).
3. Launch the slot from Payload Manager; the toast shows `<filename> launched`.

### Verify your downloads
```sh
# Put the patched ELFs and SHA256SUMS together, then:
bash tools/verify.sh
```
The script checks every SHA-256 in `payloads/SHA256SUMS` and confirms the `0x14420000` CRT instruction is present in each ELF.

## Troubleshooting

- **`SIGILL` / `reason=0x4` / `rbx=00000000ffffffb2`** — an unpatched ELF was launched. Use the patched file from this repo.
- **Payload loads but nothing starts / no notification** — check that `elfldr` is listening on port 9021 and kstuff-ng 14.42 is loaded.
- **App-specific ports** (e.g. `ftpsrv` 2121, `ps5-smbd` 445, `LiveShell` shell port) — make sure no other daemon already owns that port.
- **Want to patch another payload?** Run `python3 tools/patch-1442.py input.elf output.elf`. It verifies the exact 13.60 signature (all opcode/immediate guards) and patches every matching CRT block, including embedded runtime copies. Use `tools/survey.py` to check whether a given ELF has the patchable signature.

## Repository contents

- `payloads/` — 10 patched ELFs + `SHA256SUMS`
- `payloads.json` — Payload Manager source manifest
- `tools/patch-1442.py` — signature-verified binary patcher
- `tools/verify.sh` — checksum + CRT signature verifier
- `tools/survey.py` — classifier for the old-SDK firmware switch
- `docs/SURVEY.md` — full classification of all 42 payloads in the official PLK mirror (10 patchable, 13 already 14.42-ready, 19 other CRT)
- `CHANGELOG.md`, `SOURCE-NOTES.md`, `LICENSE`

## Credits & license

Payloads are unmodified upstream binaries except for the six firmware-offset immediates described above. Copyright belongs to the respective upstream authors; all upstream releases are GPL-3.0-or-later (see `SOURCE-NOTES.md` for links and original checksums). Kernel offsets from [ps5-payload-dev/sdk](https://github.com/ps5-payload-dev/sdk), upstream payload index from [itsPLK/ps5-payloads-mirror](https://github.com/itsPLK/ps5-payloads-mirror).
