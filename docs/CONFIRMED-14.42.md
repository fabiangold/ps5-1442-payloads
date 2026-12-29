# All confirmed 14.42-compatible PS5 payloads

Status as of **2026-12-29**, based on binary inspection of all 256 unique ELFs across the 7 Payload Manager sources configured on the console plus the official PLK mirror.
- **46 patched here** (old 13.60 CRT → 14.42 offsets, verified via `tools/verify.sh`)
- **56 already 14.42-capable upstream** (contain `cmpl $0x14420000`)
- **4 additional patched payloads** in [fabiangold/orbit-14.xx](https://github.com/fabiangold/orbit-14.xx): `orbit_store-14.42.elf`, `orbit_store-14.42-multifw.elf`, `PPSA99177-14.42.ffpkg` (TV app), `ps5-library-14.42.elf` (in earlier release)

## Patched by this repository (46)

| Payload | Version | File | Patched SHA-256 |
|---|---|---|---|
| Any-Pad-ps5 | v0.9.5-beta | `anypad-ps5-0.9.5-beta.elf` | `c7fe6fd550bbec710a919843cf1524151f489092ae31ff36fbf9088397f1b4c2` |
| AnyACE-PS5 | v0.9.3-beta | `anyace-ps5-0.9.3-beta.elf` | `3bb894048f8fa5666cbccea569af56fcc8ba8f3f748f59260c286c36167983ae` |
| BlackwireSMB | v0.3.0-beta.3 | `blackwire.elf` | `3e1a045f7b51f697a05859962fab9ee8dba93aa30270f668e0349d607152cd72` |
| BlueBird | v1.0.0 | `bluebird.elf` | `e4e4aa592f1df76d3e8e77634c1f66b1d2199765a9d07580c4492bb59cdef8d2` |
| BlueV | v0.5.0 | `bluev.elf` | `935a8abd34af2941dd3522ab42dee420ee58ae62f9d4d53ffeb37236ad1d8030` |
| CALLiONE | v2.0.5 | `callione-2.0.5.elf` | `5fd18b26c90b922861672f922aad74eb72230537935dc2a20a9ee04ed0da89a5` |
| davinci-core | v1.0.1 | `davinci-core-v1.0.elf` | `795f3042f23a94a0dce8738ff79f2e4cbbc4a9b14408daae4963b7185e750495` |
| Disk Space Analyzer | v1.6.2 | `ps5-disk-space-analyzer_v1.6.2.elf` | `5af9f1e2bea9a38ac5062fd88b5867e0af42e0e239e632565cc592e5e2d01ec4` |
| ftpsrv | v0.23 | `ftpsrv_v0.23.elf` | `a6dc88479073cde72cd630abb8f11ca9e70ef3676f324076cc244d44f2afdc11` |
| GT7Patcher | 0.41 | `gt7patcher_0.41.elf` | `a7f6336960e628652cc51b29d50ac3eb105b6b5db358ad65dc937dd94a08d508` |
| Kabuki (librespot-ps5) | v2.0.0 | `kabuki-ps5_v2.0.0.elf` | `9888e1e10b204c33f20d50ba905b253e9c587d2353b0bc2010583032fe21fd78` |
| KeepAwake | v1.5.0 | `keepawake_ps5_v1.5.0.elf` | `01483e280a27d81c92cf42d7e9b09d66492b90d2f55ee3dac3cc0e8b229af828` |
| LiveShell | v1.7.0 | `LiveShell_v1.7.0.elf` | `96d4f1e5b9a997749571d90a0ac9fd04b4822baacbc9bcd619b15cb9b4a03dbe` |
| NP Fake Signin | v1.4 | `np-fake-signin_v1.4.elf` | `6004307f400fcd0dd0d0d68e32afca085f17c98d7a8fe8cacdd1c4befb1fb5a3` |
| OmniPad | v1.0.4-hotfix1 | `OmniPad-PS5_v1.0.4-hotfix1.elf` | `e8a94b2c50d1c4f26e555a9186477212bf261b71e5efdd717fa3dd8d06459222` |
| orangehud | v1.2.0 | `orangehud.elf` | `3e6e4853bc0b7f545ac982e624a528ce3f4b2b8e0afd0e64c6c2390cb9e4135e` |
| orbit-play-ps5 | v0.8.1 | `orbit-play-ps5_v0.8.1.elf` | `0e2ce81c6caa708327bbb21b4e8f0cc8cdad1760320b8218029a6ac5dcd3d458` |
| Pegasus DL | v1.11.0 | `pegasus_dl_v1.11.0.elf` | `8228b2978a23f90e55425ce50f94a02fe00a7b9fbb1b22921481abf67c6ecd9d` |
| pLinux5-NG | v0.1.0 | `plinux5-ng.elf` | `a4ca22f875ab5c8218229fd2c1ec2ca44789aa75dddea8e3d2ea5691dc241075` |
| PoorDS4 | v0.3.0 | `poords4.elf` | `632c81b682d002370d4d5a29244e177434094540988a38d759f13fea2f8f6e67` |
| ps4mount | v0.8.0 | `ps4mount_v0.8.0.elf` | `19ece4c2e7d00f90e2cee1f6a522cd74fd8db241803731ea52084ea6ea68e871` |
| PS5 Discord RPC | v2 | `ps5-discord-rpc_v2.elf` | `999c8ac8440731245afcd336009538d31a10fa30ff7fd431b34a363a886cfd07` |
| PS5 Themes | v2.05 | `ps5-theme_v2.05.elf` | `9b55ccabf246b41a0a6026fd397b6b24850eddd60a9b2d9ab12213499a7a3a3d` |
| PS5 Themes (Stop) | v2.05 | `ps5-theme-stop_v2.05.elf` | `da44245b792d6b8b1b4afd4ca79ae1ce7d73be3041df1dc1558f8f803a38d080` |
| ps5-60FPS | v1.0.0 | `fps60.elf` | `25d4014a25180eaf62de3dacd04f5735c406e68d5eed94bdf8da2b7253f2c63d` |
| ps5-airplay | v0.1.2 | `airplay-installer.elf` | `1c459d1328257a8ec18f85bade9f74daabed7f48d999e8a797bfd0270df49003` |
| ps5-app-dumper | v2.10 | `ps5-app-dumper_v2.10.elf` | `2ec6c4e7e0ee50b394121919da4a0de0c960a72c78518a0264b51ff3bee6cf70` |
| ps5-dualsense-deadzone | v0.1 | `ps5-dualsense-deadzone.elf` | `5def005e99a4fa59cbb4783171ef2c825b7b562da8be6fb214b87401532e640d` |
| ps5-dualsense-overlay | v1.0.1 | `ps5-dualsense-overlay-v1.0.1.elf` | `1780afbb96aa53bd8aa2ca453490e4a7b9935a5093446981ca7525f5bb3834b7` |
| ps5-exporter | v0.3.2 | `ps5-exporter_v0.3.2.elf` | `59945aefbbc206e7dd01403e94cf7bfcddca8e80c628c2375a04dcf56a3c8f08` |
| PS5-Game-Compressor | v1.1.1 | `game-compressor.elf` | `5b4700b1920365a26e9692c5ef39387b58701c619d8af2bd495d105cd9fc8cce` |
| ps5-hltb | v0.2.0 | `hltb.elf` | `9f2190ff64bbfc00809f1d830b7919f4c3c04de7fd6bbc3ae8883088af1b5895` |
| ps5-homeassistant | v0.3.0 | `ps5-homeassistant_v0.3.0.elf` | `c56fd94e0976eded4dd5739bed34a0b2d0e19d331d744dcd89c0340ed2626fe0` |
| ps5-hud-dualsense-overlay | v1.0.0 | `ps5-hud-dualsense-overlay-v1.0.0.elf` | `20902d139796c4b5eb39ccb72c9c60ba3dd60f3b002016b3aacc2760ddf6671e` |
| PS5-Media-Gallery-Payload | v0.1.3 | `ps5-media-gallery.elf` | `471721e1d00365ebd4887517e7fb4f618e46bb9e2de43ad4bf0d84b6e6d458bb` |
| PS5-NetDis | v1.0.0 | `netdis.elf` | `8b2457737493ac70e30331af923e30f4c2600c7b7fde9855572da449a2301bf3` |
| ps5-playtime-tracker | v1.6.1 | `gowithme.club_v1.6.1.elf` | `3827b8843cd610452869dfcf17f1e8d1c5f246b773cd0641c688fba988bd4fd2` |
| ps5-signal | v0.2.1 | `ps5-signal.elf` | `5365073c5a0958fb49221fd9d2ca91a20e0e2230711441f7281f26dd6fbd2ced` |
| ps5-smbd | v0.3.0 | `ps5-smbd_v0.3.0.elf` | `0bf69ab200c19cbd534994769f425c0891bfa607a5d969d14002376cdc85f276` |
| ps5-tailscale | 1.0.0 | `tailscale-1.0.0.elf` | `a05ff16fbb4f18bf0b39b9a25676a7abd9c7603d9512ef532667688f8aa7a789` |
| PSWloader | v1.4.22 | `PSWloader_v1.4.22.elf` | `23e3b275b03316ce664a8592135ba5027e7ab671fcdc8ed5b0a793c2c514256d` |
| rdr2-60fps-runtime-patcher | v2.0 | `reddead2.60fps_v2.0.elf` | `925d46ae8176968f6c40e3474bb3be142a2936714c537d83c5567e9876a701d9` |
| spotless | v0.2.0-beta | `spotless.elf` | `e10d86ae8b7ecdccf85c586e123463d9a2d8f2ea5b435f25ee4e0354141b69c7` |
| y2jb-update-blocker | v1.0.2 | `yt-blocker_v1.0.2.elf` | `9c1505c90a41c5812cbd52abe1ffeb45165ccc585edf914755c081c5756c6651` |
| YetAnotherControllerEnabler | v0.0.1 | `yetanothercontrollerenabler.elf` | `e76861118141aba00c2ffd9f33fe38bbc7f1d3ce51ffb151463a6a9fec4edb71` |
| ytps5-sponsorblock | v1.4.0 | `ytps5.elf` | `5621026406633bba5dd32c5036b72129cc42bb15f94c7aeac5d96be9949fe36f` |

## Already 14.42-capable upstream (56)

| Payload | Version | File | Source |
|---|---|---|---|
| AniketosHEN | v2.1.3 | `AniketosHEN.elf` | PS5 14.42 Payloads |
| BFpilot | v0.5.2 | `BFpilot_v0.5.2.elf` | Official Repository |
| BFpilot | v0.5.2 | `bfpilot.elf` | lucaszhongsj/ps5-payloads-atlas |
| Breeze | v1.9.2 | `breeze.elf` | lucaszhongsj/ps5-payloads-atlas |
| CheatRunner | v0.18.2 | `CheatRunner_v0.18.2.elf` | Official Repository |
| CheatRunner | v0.18.2 | `cheatrunner.elf` | lucaszhongsj/ps5-payloads-atlas |
| Discord NG | 1.0.7 | `ps5-discord-ng.elf` | PS5 14.42 Payloads |
| elf-launcher | v2.1.8 | `elf-launcher.elf` | lucaszhongsj/ps5-payloads-atlas |
| ElNino Autoloader | elnino-v1.0.7 | `elnino-autoloader.elf` | PS5 14.42 Payloads |
| FileDen | v0.0.2 | `fileden.elf` | lucaszhongsj/ps5-payloads-atlas |
| ftpsrv | 1.16.1-ng | `ftpsrv-ps5.elf` | lucaszhongsj/ps5-payloads-atlas |
| ftpsrv-drakmor | 1.16.1-ng | `ftpsrv-drakmor_1.16.1-ng.elf` | Official Repository |
| garlic-worker | v1.7.15 | `garlic-worker-ps5.elf` | lucaszhongsj/ps5-payloads-atlas |
| Haul | v2.4.3 | `haul.elf` | lucaszhongsj/ps5-payloads-atlas |
| HearBridge | v1.5.3 | `HearBridge.elf` | PS5 14.42 Payloads |
| HearBridge-PS5 | v1.5.3 | `hearbridge-1.5.3.elf` | lucaszhongsj/ps5-payloads-atlas |
| Kacpers-PS5-Account-Activator | v2.2.0-14.xx | `aio-activator.elf` | lucaszhongsj/ps5-payloads-atlas |
| kstuff-ng | v1.06 | `kstuff-ng_v1.06.elf` | Official Repository |
| kstuff-ng | v1.06 | `kstuff-ng.elf` | lucaszhongsj/ps5-payloads-atlas |
| Kstuff-ng | v1.06 | `kstuff_v1.06.elf` | Lucas PS5 Payloads |
| kstuff-ng (14.xx) | v0.1.8 | `kstuff-ng-14xx_v0.1.8.elf` | PSPackForge Curated Payloads |
| map by tzc (GTA VI Menu) | 105 | `map_1442.elf` | PS5 14.42 Payloads |
| nanoDNS | 0.4a | `nanoDNS_0.4a.elf` | Official Repository |
| nanoDNS | 0.4a | `nanodns.elf` | lucaszhongsj/ps5-payloads-atlas |
| nanoDNS | 0.4a | `nanodns_0.4a.elf` | PSPackForge Curated Payloads |
| NeoEnabler | v0.8.1 | `NeoEnabler_v0.8.1.elf` | Official Repository |
| np-fake-signin | v1.5 | `np-fake-signin-2.elf` | lucaszhongsj/ps5-payloads-atlas |
| onionHEN | v1.1.0 | `onionhen.elf` | lucaszhongsj/ps5-payloads-atlas |
| OpenLeonidaMenu (GTA VI) | v0.6.1-menu | `openleonida-menu.elf` | PS5 14.42 Payloads |
| PKG-Manager | v1.5.2 | `PKG-Manager_v1.5.2.elf` | Official Repository |
| pldmgr | v0.6.7 | `pldmgr_v0.6.7.elf` | Official Repository |
| PrefBar | v0.4.2 | `PrefBar_v0.4.2.elf` | Official Repository |
| PrefBar | v0.4.2 | `prefbar_v0.4.2.elf` | lucaszhongsj/ps5-payloads-atlas |
| Prospero Manager | v1.2.2 | `ProsperoMgr_v1.2.2.elf` | Lucas PS5 Payloads |
| ProsperoMgr | v1.2.2 | `prosperomgr.elf` | lucaszhongsj/ps5-payloads-atlas |
| ProsperoSunshine | v1.0.0 | `prospero_sunshine.elf` | lucaszhongsj/ps5-payloads-atlas |
| PS5 Dev Dumper | v1.0.2 | `ps5-dev-dumper.elf` | PS5 14.42 Payloads |
| PS5 WebKit Autoloader | v0.9.1 | `ps5-webkit-autoloader_v0.9.1.elf` | PSPackForge Curated Payloads |
| ps5-discord-ng | 1.0.7 | `ps5-discord-ng_1.0.7.elf` | PSPackForge Curated Payloads |
| ps5-patchdl | v0.3.20 | `patchdl_0.3.20.elf` | lucaszhongsj/ps5-payloads-atlas |
| ps5-pkg-manager | v1.5.2 | `pkg-manager_v1.5.2.elf` | lucaszhongsj/ps5-payloads-atlas |
| ps5-spotify-card | v0.6.3 | `spotify-card.elf` | lucaszhongsj/ps5-payloads-atlas |
| ps5-webkit-autoloader | v0.9.1 | `webkit-autoloader-installer_v0.9.1.elf` | lucaszhongsj/ps5-payloads-atlas |
| ps5upload | v14.0.15 | `ps5upload_v14.0.15.elf` | Official Repository |
| ps5upload | v14.0.15 | `ps5upload-14.0.15.elf` | lucaszhongsj/ps5-payloads-atlas |
| PS5Upload | v14.0.15 | `ps5upload.elf` | PS5 14.42 Payloads |
| RecompStore | v4.0.3 | `recompstore-installer.elf` | lucaszhongsj/ps5-payloads-atlas |
| RecompStore | v4.0.3 | `recompstore_v4.0.3.elf` | PSPackForge Curated Payloads |
| RecompStore | v4.0.3 | `RecompStore-Installer_v4.0.3.elf` | Lucas PS5 Payloads |
| ViceTuner | v2.4.4 | `vicetuner_v2.4.4.elf` | lucaszhongsj/ps5-payloads-atlas |
| ViceTuner | v2.4.4 | `ViceTuner.elf` | PS5 14.42 Payloads |
| VIModLoader (GTA VI PC Mods) | beta-0.35 | `vimodloader.elf` | PS5 14.42 Payloads |
| WebKit-Autoloader-Installer | v0.9.1 | `WebKit-Autoloader-Installer_v0.9.1.elf` | Official Repository |
| WelcomeHubActivator | v1.4.0 | `WelcomeHubActivator_v1.4.0.elf` | Official Repository |
| WelcomeHubActivator | v1.4.0 | `welcomehubactivator-v1.4.0.elf` | lucaszhongsj/ps5-payloads-atlas |
| YTune | v0.3.3 | `ytune-app.elf` | lucaszhongsj/ps5-payloads-atlas |

## Notes

- `OTHER_CRT` (128 files) have a different or absent firmware switch and need individual analysis; see `docs/SURVEY.md`.
- Newer upstream versions of the 46 patched payloads are picked up automatically by `tools/auto-update.py` (GitHub Action every 6 h).
