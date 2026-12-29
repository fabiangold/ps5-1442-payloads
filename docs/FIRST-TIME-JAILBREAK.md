# Erstmals jailbreaken? — Essenzielle Payloads & Schritt-für-Schritt

> **Deutsch** · Für PS5 mit Firmware **14.00–14.42** (ElNino/BreadJS).
> Nur auf deiner eigenen Konsole anwenden. Homebrew kann Sandbox-Grenzen verlassen; sichere vorher deine Daten und accounts.

---

## Überblick: Was brauche ich überhaupt?

| # | Komponente | Wofür | Link |
|---|---|---|---|
| 1 | **ElNino (BreadJS)** | Jailbreak-Kette + `elfldr` auf Port **9021** | [BreadJS/elnino](https://github.com/BreadJS/elnino) · [breadjs.github.io/elnino](https://breadjs.github.io/elnino/) |
| 2 | **kstuff-ng / ElKerninoStuff 14.xx** | Kernel-Patches, FPKG/PS4-Support, **zwingend für 14.42** | [Fenix46/kstuff-ng-14.xx](https://github.com/Fenix46/kstuff-ng-14.xx/releases/latest) |
| 3 | **Payload Manager v0.6.6** (PLK) | Web-Dashboard (Port **8084**), Payloads hochladen & autoloaden | [itsPLK/ps5-payload-manager](https://github.com/itsPLK/ps5-payload-manager) |
| 4 | **ShadowMountPlus** | Mountet `/data/homebrew/` & FFPKG-Images → Spiele/Apps im Home-Menü | [drakmor/ShadowMountPlus](https://github.com/drakmor/ShadowMountPlus) · Web-UI Port **10101** |
| 5 | **elfldr** | Nimmt ELFs auf Port **9021** entgegen (kommt mit ElNino) | [ps5-payload-dev/elfldr](https://github.com/ps5-payload-dev/elfldr) |
| 6 | **FTP-Server** (`ftpsrv` oder `zftpd`) | Dateien per FTP auf `/data/homebrew/` kopieren (Port **2121**) | [ps5-payload-dev/ftpsrv](https://github.com/ps5-payload-dev/ftpsrv) · [seregonwar/zftpd](https://github.com/seregonwar/zftpd) |
| 7 | **klogsrv** | Echtzeit-Systemlog auf Port **3232** (unverzichtbar bei Fehlern) | [itsPLK/ps5-payloads-mirror](https://github.com/itsPLK/ps5-payloads-mirror/releases/tag/payloads-mirror) (`klogsrv_v0.9.elf`) |
| 8 | **nanoDNS** (optional) | DNS-Filter/Hosts für Browser-Hosts | [drakmor/nanoDNS](https://github.com/drakmor/nanoDNS) |
| 9 | **Store / Downloader** (optional) | Apps & Spiele direkt auf der Konsole | [Orbit Store 14.42](https://github.com/fabiangold/orbit-14.xx/releases/latest) · [PS5 Library 0.7.39 (14.42)](https://github.com/deox1111/ps5-library) |
| 10 | **Diese 14.42-Patch-Sammlung** | 46 gepatchte Payloads für FW 14.42 | [fabiangold/ps5-1442-payloads](https://github.com/fabiangold/ps5-1442-payloads) |

---

## Schritt 1 — ElNino-Jailbreak ausführen

Ausführliche Schritte: **[docs/ELNINO-GUIDE.md](ELNINO-GUIDE.md)**

Kurzfassung:
1. **Settings → Network → Set Up Internet Connection** → Verbindung bearbeiten → **Primary DNS: `45.56.67.85`**, Secondary leer lassen.
2. **Settings → User's Guide** öffnen (mit diesem DNS startet der Browser).
3. **`https://breadjs.github.io/elnino/`** eingeben — die Kette läuft automatisch, Fortschritt im **Logs**-Panel.
4. Danach läuft `elfldr` auf Port **9021** (prüfbar mit `nc -z <ps5-ip> 9021`).

## Schritt 2 — Kernel-Patches & Loader laden

1. **ElKerninoStuff / kstuff-ng 14.xx** (aktuell **0.1.6+**) laden — auf **14.42 zwingend**, sonst funktionieren keine FPKGs/App-Patches.
   - Download: [Fenix46/kstuff-ng-14.xx Releases](https://github.com/Fenix46/kstuff-ng-14.xx/releases/latest) (`kstuff.elf`)
   - Warten bis „FPKG patch installed successfully“ (beim ersten Boot dauert es ~20–60 s).
2. **Payload Manager v0.6.6** (`pldmgr.elf`) starten → Web-UI auf `http://<ps5-ip>:8084`.
3. **ShadowMountPlus** laden → Web-UI/API auf Port **10101**, scannt `/data/homebrew/` automatisch alle 15 s.
4. **FTP-Server** (`ftpsrv` oder `zftpd`) laden → Port **2121**, Login meist anonym (`anonymous` / beliebiges Passwort).
5. **klogsrv** laden → Port **3232** für Live-Logs.

## Schritt 3 — Autoload einrichten (empfohlene Reihenfolge)

Im Payload Manager unter **Autoload** diese Reihenfolge setzen (so läuft nach jedem Jailbreak alles automatisch):

```text
1. kstuff (ElKerninoStuff 14.xx)
2. ShadowMountPlus
3. elfldr / nexHEN (falls für deine Kette nötig)
4. nanoDNS (optional)
5. ftpsrv / zftpd (optional)
6. klogsrv (optional)
7. Dein Store/Downloader (Orbit Store 14.42 oder PS5 Library)
```

> Erst `kstuff`, **dann** ShadowMountPlus – umgekehrt kann FPKG-Patches verpassen.

## Schritt 4 — Payload-Manager-Quellen hinzufügen

**Settings → Manage Sources → Add Source** (eine URL pro Zeile):

```text
https://itsplk.github.io/ps5-payloads-mirror/payloads_v2.json
https://raw.githubusercontent.com/fabiangold/ps5-1442-payloads/main/payloads.json
```

- Die **Official Repository**-Quelle liefert aktuelle Basis-Payloads (viele davon sind bereits 14.42-fähig).
- Unsere Quelle liefert **46 für 14.42 gepatchte Payloads** und aktualisiert sich **automatisch alle 6 Stunden** bei neuen Upstream-Versionen.

## Schritt 5 — Erste Apps installieren

1. Per FTP (Port 2121) oder Payload Manager Datei-Manager:
   - Homebrew-Ordner/Apps nach **`/data/homebrew/<TITLEID>/`** kopieren (z. B. `PPSA99177` für Orbit Store TV-App).
   - FFPKG-Images ebenfalls nach `/data/homebrew/<TITLEID>.ffpkg`.
2. ShadowMountPlus registriert sie automatisch → App erscheint im **Games**-Menü.
3. Alternativ über den Payload Manager: Quelle öffnen → **Install** → **Launch**.

## Schritt 6 — Für FW 14.42: gepatchte Payloads nutzen

Viele ältere ELFs (SDK ≤ v0.43) brechen auf 14.42 **vor `main()` mit `SIGILL`** ab (`rbx = 0xffffffb2`). Erkennungsmerkmal: Payload wird übertragen, aber kein Port öffnet sich, keine Meldung.

**Lösung:** Nutze die [46 gepatchten Payloads](https://github.com/fabiangold/ps5-1442-payloads#all-46-patched-payloads) oder die [14.42-Orbit/Ps5-Library-Patches](https://github.com/fabiangold/orbit-14.xx/releases/latest). Die [vollständige Liste aller 102 bestätigten 14.42-ELFs](CONFIRMED-14.42.md) zeigt auch, welche Original-Payloads bereits 14.42-kompatibel sind.

## Troubleshooting für Einsteiger

| Problem | Lösung |
|---|---|
| Browser öffnet sich nicht über User's Guide | DNS `45.56.67.85` als **Primary**, Secondary **leer**; Verbindung speichern & neu verbinden |
| Logs bleiben leer / Chain startet nicht | `https://breadjs.github.io/elnino/` exakt eingeben; HTTPS und Internetverbindung prüfen |
| `SIGILL` / `reason=0x4` / `rbx=00000000ffffffb2` im klog | Ungepatchte alte ELF → gepatchte Version aus dieser Repo nutzen |
| Port 9021 nicht erreichbar | ElNino erneut ausführen; `elfldr` muss als Daemon laufen |
| App erscheint nicht im Home-Menü | ShadowMountPlus läuft? Datei in `/data/homebrew/`? 15 s Scan abwarten oder in der Web-UI **Rescan** drücken |
| Port 34177 / 2121 / 8084 „connection refused“ | Entsprechenden Dienst (Store / FTP / Payload Manager) laden; prüfen ob ein anderer Dienst den Port hält |
| Konsole hängt / PS-Taste reagiert nicht | 1–2 min warten; PS-Taste 5–10 s halten; kurzer Power-Druck (Ruhemodus); sonst Power ~7 s für Neustart |

## Weiterführende Links

- [ElNino BreadJS Anleitung (deutsch)](ELNINO-GUIDE.md)
- [Alle 14.42-bestätigten Payloads](CONFIRMED-14.42.md)
- [Umfrage aller 256 ELFs aus 7 Quellen](SURVEY.md)
- [ElKerninoStuff / kstuff-ng 14.xx](https://github.com/Fenix46/kstuff-ng-14.xx)
- [BreadJS/elnino](https://github.com/BreadJS/elnino)
