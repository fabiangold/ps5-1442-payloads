# ElNino (BreadJS) auf PS5 14.42 ausführen

**ElNino** ist die aktuelle WebKit-Jailbreak-Kette von **BreadJS, Ascend & GK1899** für die Firmwares **14.00, 14.10, 14.20, 14.22, 14.23, 14.40 und 14.42**. Sie startet `elfldr.elf` (Port **9021**) und öffnet damit die Möglichkeit, beliebige ELF-Payloads zu laden.

- Projekt: [github.com/BreadJS/elnino](https://github.com/BreadJS/elnino)
- Live-Seite: [breadjs.github.io/elnino/](https://breadjs.github.io/elnino/)
- Lizenz: GPL-3.0

---

## Voraussetzungen

- PS5 auf **14.00–14.42** (14.42 vollständig unterstützt)
- Internetverbindung (WLAN oder LAN)
- Kein anderes Gerät nutzt dieselbe DNS-IP für etwas anderes

## Schritt-für-Schritt (empfohlener Weg)

1. **DNS setzen**
   - **Settings → Network → Set Up Internet Connection**
   - Deine aktive Verbindung auswählen → **Custom** (oder bearbeiten)
   - **DNS Settings → Manual**
   - **Primary DNS:** `45.56.67.85`
   - **Secondary DNS:** leer lassen (`0.0.0.0` / nicht eintragen)
   - Speichern und Verbindung testen.

2. **User's Guide öffnen**
   - **Settings → User's Guide and Health / Safety Information** (Symbol „Benutzerhandbuch“)
   - Mit dem gesetzten DNS öffnet sich der PS5-Browser.

3. **ElNino-Seite aufrufen**
   - Adressleiste: **`https://breadjs.github.io/elnino/`**
   - Die Kette startet **automatisch**. Im **Logs**-Panel siehst du jeden Schritt live.
   - Zum Schluss läuft `elfldr` als Hintergrund-Daemon auf **Port 9021**.

4. **Erfolg prüfen**
   - Auf deinem PC/Handy: `nc -z <ps5-ip> 9021` → `succeeded`
   - Im Payload Manager: Gerät wird erkannt, Payloads können geladen werden.

5. **DNS danach?**
   - Der DNS-Eintrag kann für die tägliche Nutzung bleiben oder auf „Automatic“ zurückgesetzt werden – `elfldr` läuft weiter, bis die Konsole neu startet.Nach einem Reboot musst du die Schritte 2–3 wiederholen (oder einen Autoloader nutzen).

## ElNino lokal hosten (optional / offline)

Im Repo liegt `start.sh` und `elfldr.elf` im Site-Root. Die Seite muss über **HTTPS** erreichbar sein (das PS5-WebKit verlangt HTTPS für den Exploit):

```sh
git clone https://github.com/BreadJS/elnino.git
cd elnino
# Zertifikat für die lokale IP erzeugen und start.sh entsprechend aufrufen
bash start.sh
```

Im PS5-Browser dann `https://<deine-pc-ip>:<port>/` öffnen. Wichtig: `elfldr.elf` muss im **Root** des Webservers liegen.

## Direkt nach dem Jailbreak (essenzielle Reihenfolge)

```text
ElNino (elfldr :9021)
  └─> kstuff-ng / ElKerninoStuff 14.xx   (Kernel-Patches für 14.42)
       └─> Payload Manager v0.6.6        (Web-UI :8084, Autoload, Sources)
            ├─> ShadowMountPlus          (/data/homebrew mounten, API :10101)
            ├─> ftpsrv / zftpd           (FTP :2121)
            ├─> klogsrv                  (Logs :3232)
            └─> 14.42-Payloads aus dieser Repo
```

Details und Download-Links: **[FIRST-TIME-JAILBREAK.md](FIRST-TIME-JAILBREAK.md)**

## Häufige Probleme

| Symptom | Ursache / Fix |
|---|---|
| Browser öffnet sich nicht aus User's Guide | DNS `45.56.67.85` Primary, Secondary **leer**, Verbindung neu herstellen |
| Seite lädt, Logs bleiben leer | HTTPS/Internet prüfen; exakt `https://breadjs.github.io/elnino/` aufrufen; Cache löschen |
| „Connection refused“ auf 9021 | ElNino-Kette nicht bis zum Ende gelaufen → erneut ausführen; prüfen ob anderer Dienst Port 9021 belegt |
| Payloads crashen mit `SIGILL` / `rbx=00000000ffffffb2` | Alte SDK-ELF (≤ v0.43) → [46 gepatchte 14.42-Payloads](../README.md#all-46-patched-payloads) verwenden |
| FPKG/App installiert sich nicht | `kstuff-ng 14.xx` vor ShadowMountPlus laden; auf „FPKG patch installed successfully“ warten |
| Nach Reboot alles weg | Normal: Jailbreak muss erneut ausgeführt werden; Autoload im Payload Manager einrichten |

## Credits

**BreadJS, Ascend & GK1899** — ElNino; **SSN (Jaden Miller)** — Userland R/W; **TFujiwara** — GLM 5.3; **n13ldo** — 14.00-Fixes; **siddhi ^^** — 14.40/14.42-Support. Siehe [BreadJS/elnino](https://github.com/BreadJS/elnino).
