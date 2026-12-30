# Running ElNino (BreadJS) on PS5 14.42

**ElNino** is the current WebKit jailbreak chain by **BreadJS, Ascend & GK1899** for firmware **14.00, 14.10, 14.20, 14.22, 14.23, 14.40 and 14.42**. It launches `elfldr.elf` (port **9021**), which lets you load any ELF payload.

- Project: [github.com/BreadJS/elnino](https://github.com/BreadJS/elnino)
- Live page: [breadjs.github.io/elnino/](https://breadjs.github.io/elnino/)
- License: GPL-3.0

---

## Requirements

- PS5 on **14.00–14.42** (14.42 fully supported)
- Internet connection (Wi-Fi or LAN)
- No other device relying on the same DNS IP

## Step-by-step (recommended method)

1. **Set the DNS**
   - **Settings → Network → Set Up Internet Connection**
   - Select your active connection → **Custom** (or edit it)
   - **DNS Settings → Manual**
   - **Primary DNS:** `45.56.67.85`
   - **Secondary DNS:** leave empty (`0.0.0.0` / do not enter anything)
   - Save and test the connection.

2. **Open User's Guide**
   - **Settings → User's Guide and Health / Safety Information** (the user manual icon)
   - With the DNS set, this opens the PS5 browser.

3. **Visit the ElNino page**
   - Address bar: **`https://breadjs.github.io/elnino/`**
   - The chain starts **automatically**. Every step appears live in the **Logs** panel.
   - When finished, `elfldr` runs as a background daemon on **port 9021**.

4. **Verify success**
   - From your PC/phone: `nc -z <ps5-ip> 9021` → `succeeded`
   - In Payload Manager: the console is detected and you can load payloads.

5. **DNS afterwards?**
   - You can keep the DNS entry for daily use or switch back to **Automatic** — `elfldr` keeps running until the console restarts. After a reboot you must repeat steps 2–3 (or use an autoloader).

## Host ElNino locally (optional / offline)

The repository includes `start.sh` and `elfldr.elf` at the site root. The page must be served over **HTTPS** (PS5 WebKit requires HTTPS for the exploit):

```sh
git clone https://github.com/BreadJS/elnino.git
cd elnino
# Create a certificate for your local IP and adapt/start start.sh
bash start.sh
```

Then open `https://<your-pc-ip>:<port>/` in the PS5 browser. Important: `elfldr.elf` must be at the **root** of the web server.

## What to do right after the jailbreak (essential order)

```text
ElNino (elfldr :9021)
  └─> kstuff-ng / ElKerninoStuff 14.xx   (kernel patches for 14.42)
       └─> Payload Manager v0.6.6        (web UI :8084, autoload, sources)
            ├─> ShadowMountPlus          (mount /data/homebrew, API :10101)
            ├─> ftpsrv / zftpd           (FTP :2121)
            ├─> klogsrv                  (logs :3232)
            └─> 14.42-patched payloads from this archive
```

Details and download links: **[FIRST-TIME-JAILBREAK.md](FIRST-TIME-JAILBREAK.md)**

## Common problems

| Symptom | Cause / fix |
|---|---|
| Browser does not open from User's Guide | Set DNS `45.56.67.85` as Primary, leave Secondary **empty**, save and reconnect |
| Page loads but logs stay empty | Check HTTPS/internet; enter `https://breadjs.github.io/elnino/` exactly; clear cache |
| "Connection refused" on 9021 | ElNino chain did not finish → run it again; check whether another service holds port 9021 |
| Payloads crash with `SIGILL` / `rbx=00000000ffffffb2` | Old SDK ELF (≤ v0.43) → use a [patched 14.42 payload](../README.md) |
| FPKG/app will not install | Load `kstuff-ng 14.xx` before ShadowMountPlus; wait for "FPKG patch installed successfully" |
| Everything is gone after reboot | Expected: run the jailbreak again; configure autoload in Payload Manager |

## Credits

**BreadJS, Ascend & GK1899** — ElNino; **SSN (Jaden Miller)** — userland R/W; **TFujiwara** — GLM 5.3; **n13ldo** — 14.00 fixes; **siddhi ^^** — 14.40/14.42 support. See [BreadJS/elnino](https://github.com/BreadJS/elnino).
