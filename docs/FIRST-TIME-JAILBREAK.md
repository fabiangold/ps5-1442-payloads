# First time jailbreaking? — Essential payloads & step-by-step

> **English** · For PS5 on firmware **14.00–14.42** (ElNino/BreadJS).
> Only use this on your own console. Homebrew can leave sandbox boundaries; back up your data before you start.

---

## Overview: what do you actually need?

| # | Component | Why you need it | Link |
|---|---|---|---|
| 1 | **ElNino (BreadJS)** | Jailbreak chain + `elfldr` on port **9021** | [BreadJS/elnino](https://github.com/BreadJS/elnino) · [breadjs.github.io/elnino](https://breadjs.github.io/elnino/) |
| 2 | **kstuff-ng / ElKerninoStuff 14.xx** | Kernel patches, FPKG/PS4 support, **mandatory on 14.42** | [Fenix46/kstuff-ng-14.xx](https://github.com/Fenix46/kstuff-ng-14.xx/releases/latest) |
| 3 | **Payload Manager v0.6.6** (PLK) | Web dashboard (port **8084**), upload payloads and configure autoload | [itsPLK/ps5-payload-manager](https://github.com/itsPLK/ps5-payload-manager) |
| 4 | **ShadowMountPlus** | Mounts `/data/homebrew/` & FFPKG images → apps/games on the home screen | [drakmor/ShadowMountPlus](https://github.com/drakmor/ShadowMountPlus) · Web UI port **10101** |
| 5 | **elfldr** | Accepts ELF payloads on port **9021** (ships with ElNino) | [ps5-payload-dev/elfldr](https://github.com/ps5-payload-dev/elfldr) |
| 6 | **FTP server** (`ftpsrv` or `zftpd`) | Copy files to `/data/homebrew/` over FTP (port **2121**) | [ps5-payload-dev/ftpsrv](https://github.com/ps5-payload-dev/ftpsrv) · [seregonwar/zftpd](https://github.com/seregonwar/zftpd) |
| 7 | **klogsrv** | Live system log on port **3232** (essential when something fails) | [itsPLK/ps5-payloads-mirror](https://github.com/itsPLK/ps5-payloads-mirror/releases/tag/payloads-mirror) (`klogsrv_v0.9.elf`) |
| 8 | **nanoDNS** (optional) | DNS filter / hosts for browser-based hosts | [drakmor/nanoDNS](https://github.com/drakmor/nanoDNS) |
| 9 | **Store / Downloader** (optional) | Apps & games directly on the console | [Orbit Store 14.42](https://github.com/fabiangold/orbit-14.xx/releases/latest) · [PS5 Library 0.7.39 (14.42)](https://github.com/deox1111/ps5-library) |
| 10 | **This 14.42 patch archive** | 46 CRT-patched payloads + 1 separately contributed native build (47 artifacts) | [fabiangold/ps5-1442-payloads](../README.md) |

---

## Step 1 — Run the ElNino jailbreak

Detailed steps: **[docs/ELNINO-GUIDE.md](ELNINO-GUIDE.md)**

Short version:
1. **Settings → Network → Set Up Internet Connection** → edit your connection → **Primary DNS: `45.56.67.85`**, leave Secondary empty.
2. Open **Settings → User's Guide** (with this DNS, the browser opens).
3. Go to **`https://breadjs.github.io/elnino/`** — the chain runs automatically; watch the **Logs** panel.
4. `elfldr` now runs on port **9021** (check with `nc -z <ps5-ip> 9021`).

## Step 2 — Load kernel patches & loader

1. Load **ElKerninoStuff / kstuff-ng 14.xx** (currently **0.1.6+**) — **required on 14.42**, otherwise FPKG/app patches will not work.
   - Download: [Fenix46/kstuff-ng-14.xx Releases](https://github.com/Fenix46/kstuff-ng-14.xx/releases/latest) (`kstuff.elf`)
   - Wait for "FPKG patch installed successfully" (first boot takes ~20–60 s).
2. Launch **Payload Manager v0.6.6** (`pldmgr.elf`) → web UI at `http://<ps5-ip>:8084`.
3. Load **ShadowMountPlus** → web UI/API on port **10101**; scans `/data/homebrew/` every 15 s.
4. Load an **FTP server** (`ftpsrv` or `zftpd`) → port **2121**, login is usually anonymous (`anonymous` / any password).
5. Load **klogsrv** → port **3232** for live logs.

## Step 3 — Configure autoload (recommended order)

In Payload Manager under **Autoload**, set this order so everything starts automatically after each jailbreak:

```text
1. kstuff (ElKerninoStuff 14.xx)
2. ShadowMountPlus
3. elfldr / nexHEN (if needed for your chain)
4. nanoDNS (optional)
5. ftpsrv / zftpd (optional)
6. klogsrv (optional)
7. Your store/downloader (Orbit Store 14.42 or PS5 Library)
```

> Load `kstuff` **first**, then `ShadowMountPlus` — the reverse order can miss FPKG patches.

## Step 4 — Add Payload Manager sources

**Settings → Manage Sources → Add Source** (one URL per line):

```text
https://itsplk.github.io/ps5-payloads-mirror/payloads_v2.json
https://raw.githubusercontent.com/fabiangold/ps5-1442-payloads/main/payloads.json
```

- **Official Repository** provides current base payloads (many already support 14.42).
- Our source provides **46 payloads patched for 14.42** plus 1 native build; automated publishing is currently paused (see [MAINTENANCE.md](../docs/MAINTENANCE.md)).

## Step 5 — Install your first apps

1. Over FTP (port 2121) or the Payload Manager file manager:
   - Copy homebrew folders to **`/data/homebrew/<TITLEID>/`** (e.g. `PPSA99177` for the Orbit Store TV app).
   - FFPKG images go to `/data/homebrew/<TITLEID>.ffpkg`.
2. ShadowMountPlus registers them automatically → the app appears in the **Games** row.
3. Alternatively, open a source in Payload Manager → **Install** → **Launch**.

## Step 6 — On FW 14.42: use patched payloads

Many older ELFs (SDK ≤ v0.43) crash **before `main()` with `SIGILL`** on 14.42 (`rbx = 0xffffffb2`). Symptom: the payload transfers, but no port opens and no notification appears.

**Solution:** Use the [46 patched payloads](https://github.com/fabiangold/ps5-1442-payloads) or the [14.42 Orbit Store / PS5 Library patches](https://github.com/fabiangold/orbit-14.xx/releases/latest). The [full list of 102 confirmed 14.42 ELFs](CONFIRMED-14.42.md) also shows which original payloads already support 14.42.

## Troubleshooting for beginners

| Problem | Solution |
|---|---|
| Browser does not open from User's Guide | Set DNS `45.56.67.85` as **Primary**, leave Secondary **empty**; save and reconnect |
| Logs stay empty / chain does not start | Enter `https://breadjs.github.io/elnino/` exactly; check HTTPS/internet; clear browser cache |
| `SIGILL` / `reason=0x4` / `rbx=00000000ffffffb2` in klog | Old unpatched ELF → use a patched version from this archive |
| Port 9021 not reachable | Run ElNino again; `elfldr` must run as a daemon |
| App does not appear on the home screen | Is ShadowMountPlus running? File in `/data/homebrew/`? Wait 15 s or press **Rescan** in its web UI |
| Port 34177 / 2121 / 8084 "connection refused" | Load the corresponding service (store / FTP / Payload Manager); check for port conflicts |
| Console hangs / PS button unresponsive | Wait 1–2 min; hold PS button 5–10 s; short power press (Rest Mode); otherwise hold power ~7 s to force restart |

## Further reading

- [ElNino BreadJS guide (English)](ELNINO-GUIDE.md)
- [All confirmed 14.42 payloads](CONFIRMED-14.42.md)
- [Survey of all 256 ELFs from 7 sources](SURVEY.md)
- [ElKerninoStuff / kstuff-ng 14.xx](https://github.com/Fenix46/kstuff-ng-14.xx)
- [BreadJS/elnino](https://github.com/BreadJS/elnino)
