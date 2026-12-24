# TASKS.md — Project State & Continuity Tracker

## Current Focus
- Hotbars and controller, now that FFXI is updated.

## Immediate Next Steps
1. Install the macros with the game closed. Book 1 holds the game's default macros; proposed: `./install-macros.py --thf 2 --war 3` (waiting for the owner's choice). Adjust `macros.json` to the characters' level, weapons and subjobs.
2. Test the Steam Controller in-game: sticks, buttons and menus.
3. Add FFXI to Playnite (see `README.md`).
4. Check in-game that the Windower add-ons load.
5. Check in-game that the 1920x1080 window has the right aspect ratio and readable menus (the owner tests this).
6. Fix the message at launch that the "XIVision" overlay is not loaded (reported by the owner). Likely cause: `addons/XIPivot/data/settings.xml` lists `XIVision`, but `data/DATs` has no such folder, also not in the Steam install. Either install that overlay or remove it from the list.

## Active Bugs / Blockers
- Controller did nothing in-game (2026-12-24). Steam, the virtual pad and XInput in the prefix all work; every action in `padsin000` was `-1`. Mapping filled in; the owner still has to confirm it after a restart of the game.

## Recently Completed
- [2026-12-24] `launch.sh` forces the FFXI controller layout (tested with stand-ins).
- [2026-12-24] Macro menus on the trackpads tried, didn't work, removed; the owner's own Steam layout is restored.
- [2026-12-24] FFXI updated, gamepad with XInput enabled, macro file format confirmed against a real file.
- [2026-12-23] Windower profile set to a 1920x1080 window, UI scale 1.
- [2026-12-23] Launch through Steam and Playnite's Steam bridge works up to PlayOnline; the prefix opens Steam's virtual pad.
- [2026-12-23] Thief and Warrior macro bars with a tested installer.
- [2026-12-23] PlayOnline login fixed by entering the PlayOnline password again.
- [2026-12-23] Initialized project scaffold and repository.
