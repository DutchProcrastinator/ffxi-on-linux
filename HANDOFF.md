# HANDOFF.md

## Completed (2026-12-23)
- Scaffolded the project; documented the Lumoria setup and the login fix.
- `launch.sh` and the Steam shortcut, tested through Playnite's Steam bridge up to PlayOnline.
- `macros.json` and `install-macros.py` for Thief and Warrior; tests pass.
- Windower profile set to a 1920x1080 window, UI scale 1 (backup: `settings.xml.bak` next to it). Windowed mode works in-game; this size was not launched yet, the owner tests it.

## Completed (2026-12-24)
- Macro menus on the trackpads tried, didn't work, removed; the owner's own Steam layout is restored.
- `launch.sh` forces the FFXI controller layout while the game runs, because Steam doesn't see the Wayland window's focus. Tested with stand-ins, not yet with a real launch.
- Macro file format confirmed against the game's own file.

- Controller: filled in the empty button mapping (`padsin000`, see `README.md`). Backup of the old key: `~/.local/state/ffxi-on-linux/ffxi-key-before-padsin.reg`. Confirmed in-game.

- Macros installed (books 1 and 2, rings in set 2, trusts in set 3) and XIVision overlay installed.

- `launch.sh` restarts itself so that Proton VPN's split tunneling sees it. Confirmed with the real game, started from Steam: all its internet connections used the VPN.

- Windower profile changed to a 2400x1350 window, still 16:9 (backup: `settings.xml.bak-1920x1080` next to it). Not launched yet.

- Mount macro (Ctrl 6 in the ring set) added to `macros.json`, not installed yet because the game was running.

- Add-ons updated: Chronicle 2.3.5, XIPivot 0.4.7, XivParty (source of 2026-09-12), XiView widescreen (2026-11-10). FuckOff replaced by SpamBlock 1.6.0, with the owner's block list moved over. Files verified, not started in-game yet. Backup: `~/.local/state/ffxi-on-linux/addons-backup-2026-12-24`.

- Balloon scale 1 to 1.7, position reset to the bottom center; XivParty scale set to automatic. Both had sizes from an older, small window. Not seen in-game yet. Backup: `~/.local/state/ffxi-on-linux/ui-size-backup-2026-12-24`.

## Current State
- `main` pushed to https://github.com/DutchProcrastinator/ffxi-on-linux
- Confirmed in-game by the owner: controller, 1920x1080 window, add-ons, closing.
- Not confirmed in-game yet: the updated add-ons, the larger Balloon and XivParty, the 2400x1350 window, the macros and the XIVision overlay.

## Next Step
- The owner tests the macros and XIVision (steps 1-2 in `TASKS.md`), and installs the mount macro (step 5).
