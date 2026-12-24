# HANDOFF.md

## Completed (2026-12-24, last session)
- The Warp macro now also puts the Rajas Ring back, 25 seconds after using the Warp Ring. Changing zones does not stop a macro; the README wrongly said it does. Installed in set 2 of both books, with backups.
- Ludusavi has a custom entry for the game, so Playnite's backup works. It runs at launch, not after playing (`README.md`, Back up settings with Ludusavi).
- Files: `macros.json`, `README.md`, `TASKS.md`, `DECISIONS.md`.

## Current State
- Everything is pushed to `main`, except `src-ref/`: untracked Lumoria source code for reference, not part of this project.
- The macro tests pass. The other tests were not run again; their code did not change.
- The installed macros match `macros.json`.
- No known open bugs. The crashes of 2026-12-24 are solved (`README.md`, Crashes). Graphics were raised after that, so a new crash can come from those settings: see `README.md`, Better graphics.
- Not confirmed in-game yet (steps in `TASKS.md`):
  - the macros: Warp and the other rings, Mount, Thief Alt 6 (Berserk, Aggressor, Warcry), trusts
  - the raised graphics, the XIVision overlay and the 2400x1350 window
  - the larger Balloon and party list, the raised XivBar, the updated add-ons, zone music while riding, two chat windows
  - `launch.sh` cleanup when Lumoria's main process ended first (only tested with stand-ins)
  - `type-password.py`: typing in PlayOnline, and refusing to type in-game. No `--setup` run by the owner is known.
- Backups: `~/.local/state/ffxi-on-linux/` (settings, graphics, pool measurements), `settings.xml.bak*` in `Windower4/`, and `.bak` files next to the macro files.

## Next Step
- The owner tests in-game: first the ring macros (`TASKS.md`, step 14), then the password shortcut (step 10) and the rest.
- If the Rajas Ring is not back after a warp: raise `/wait 25` in `macros.json`, close the game, run `./install-macros.py --force`.
- Questions about playing, gear or items: read `PLAYING.md` first. The owner is relearning the game as Thief 99 / Warrior 49.
- After another crash: read the newest `logs/run-*.log` in the Lumoria prefix folder.
- Files: `TASKS.md`, `macros.json`, `README.md`.
