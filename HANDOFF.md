# HANDOFF.md

## Completed (2026-12-23)
- Scaffolded the project; documented the Lumoria setup and the login fix.
- `launch.sh` and the Steam shortcut, tested through Playnite's Steam bridge up to PlayOnline.
- `macros.json` and `install-macros.py` for Thief and Warrior; tests pass.
- Windower profile set to a 1280x1024 window, UI scale 1 (backup: `settings.xml.bak` next to it). Applied to the game settings at launch; the game window itself is not checked yet.

## Current State
- `main` pushed to https://github.com/DutchProcrastinator/ffxi-on-linux
- FFXI is updating. Not tested in-game yet: add-ons, controller, macros.
- No character folder exists yet, so the macros are not installed.
- The macro file format was not yet compared with a real file; the installer does that itself.
- Closing: tested with stand-in processes, not yet with the real PlayOnline.

## Next Step
- When the update is done: hotbars, Steam Controller, Playnite (steps 1-3 in `TASKS.md`).
