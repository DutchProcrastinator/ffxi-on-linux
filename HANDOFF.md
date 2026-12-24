# HANDOFF.md

## Completed (2026-12-24, last session)
- Explained how to play Thief and sorted the owner's gear and items: `PLAYING.md`. Changed and installed the Thief and ring macros.
- Items not stacking was the game's own Inventory Sort setting, not an add-on: see `README.md`, Items don't stack. No files in the game or Windower were changed.
- Looked up the game's own settings for two chat windows side by side (chat left, battle and system right) that don't shrink. Steps added to `README.md` and `TASKS.md` (step 13). No game or Windower settings were changed.
- Earlier the same day: `type-password.py`, Chronicle minimized, AshenbubsHD-Prime off, graphics raised (see `TASKS.md`).

## Current State
- Everything is pushed to `main`, except `src-ref/`: untracked Lumoria source code for reference, not part of this project.
- All tests pass. The virtual keyboard could be created, but no real text was typed with it.
- Not tested: typing in PlayOnline, and the check that refuses to type in-game (it looks for `FFXiMain.dll` in the memory map of `pol.exe`). No `--setup` run by the owner is known yet.
- The crashes of 2026-12-24 are solved: the AshenbubsHD-Prime textures filled the game's 192 MB resource pool, see `README.md`, Crashes. The overlay is off; 3 hours of play without it went fine. Settings backup and pool measurements: `~/.local/state/ffxi-on-linux/`.
- `launch.sh` closes 3 seconds after the game (seen with the real game). It skipped its cleanup when Lumoria's main process had already ended, so Steam kept showing FFXI as running; fixed, but only tested with stand-ins (`TASKS.md`, step 9).
- Not confirmed in-game yet: the larger Balloon and party list, the raised XivBar, the updated add-ons, the 2400x1350 window, the macros (including Mount), the zone music while riding (MountMuzzle set to `zone`), the XIVision overlay.
- Graphics raised on 2026-12-24 while the game ran, so not active until the next launch: see `README.md`, Better graphics. This also changes the crash test without AshenbubsHD-Prime: a new crash can come from either. Backup: `graphics-backup-2026-12-24` in the state folder.
- Backups: `~/.local/state/ffxi-on-linux/` and `settings.xml.bak*` in `Windower4/`.

- Installed, not tested in-game: Thief Alt 6 (Berserk, Aggressor, Warcry) and ring macros that put the Rajas Ring back (now also Warp, after the zone change).

## Next Step
- Questions about playing, gear or items: read `PLAYING.md` first. The owner is relearning the game as Thief 99 / Warrior 49.
- The owner runs `./type-password.py --setup` and tests the shortcut (`TASKS.md`, step 10), then steps 1-9 and 11-13.
- If it types in-game or types wrong characters: fix `playonline_state` or `type_events` in `type-password.py`.
- After another crash: read the newest `logs/run-*.log` in the Lumoria prefix folder.
- Files: `type-password.py`, `TASKS.md`, `README.md`.
