# TASKS.md — Project State & Continuity Tracker

## Current Focus
- FFXI is updating (started by the owner); the tasks below follow when it is done.

## Immediate Next Steps
1. Create hotbars, after the update: log in, save a macro in book 20, close the game, run `install-macros.py`, test both bars. Adjust `macros.json` to the characters' level, weapons and subjobs.
2. Steam Controller setup, after the update (the config can't be opened while the game updates): FFXI Gamepad Config in Lumoria, then a Gamepad layout in Steam (see `README.md`).
3. Add FFXI to Playnite (see `README.md`).
4. Check in-game that the Windower add-ons load.
5. Check in-game that the 1920x1080 window has the right aspect ratio and readable menus (the owner tests this).
6. Fix the message at launch that the "XIVision" overlay is not loaded (reported by the owner). Likely cause: `addons/XIPivot/data/settings.xml` lists `XIVision`, but `data/DATs` has no such folder, also not in the Steam install. Either install that overlay or remove it from the list.

## Active Bugs / Blockers
- Hotbars and controller setup wait for the FFXI update.

## Recently Completed
- [2026-12-23] Windower profile set to a 1920x1080 window, UI scale 1.
- [2026-12-23] Launch through Steam and Playnite's Steam bridge works up to PlayOnline; the prefix opens Steam's virtual pad.
- [2026-12-23] Thief and Warrior macro bars with a tested installer.
- [2026-12-23] PlayOnline login fixed by entering the PlayOnline password again.
- [2026-12-23] Initialized project scaffold and repository.
