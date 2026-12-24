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

- Controller: filled in the empty button mapping (`padsin000`, see `README.md`). Backup of the old key: `~/.local/state/ffxi-on-linux/ffxi-key-before-padsin.reg`. Not confirmed in-game.

## Current State
- `main` pushed to https://github.com/DutchProcrastinator/ffxi-on-linux
- FFXI is updated, and the gamepad with XInput is enabled in its config.
- A character folder exists. The macros are not installed yet; book 1 holds the game's default macros.
- Not confirmed in-game yet: sticks and buttons, macros, add-ons.
- Closing: tested with stand-in processes, not yet with the real PlayOnline.

## Next Step
- Install the macros in books 2 and 3 once the owner agrees and the game is closed, then test the controller (steps 1-2 in `TASKS.md`).
