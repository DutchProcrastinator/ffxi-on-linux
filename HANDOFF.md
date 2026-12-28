# HANDOFF.md

## Completed (2026-12-27, last session)
- Balloon showed ♪ as a box: Meiryo was not registered in the Wine prefix. `register-fonts.py` registers it; it was run on the real prefix with the game closed (backup `system.reg.bak-fonts`). Not tested in-game.
- Files: `register-fonts.py`, `README.md`, `TASKS.md`, `DECISIONS.md`, `AGENTS.md`.

## Current State
- Everything is pushed to `main`, except `src-ref/`: untracked Lumoria source code for reference, not part of this project.
- No failing tests known. Only the macro tests were run this session.
- Not confirmed in-game yet: Balloon symbols, macros (incl. the trigger layout), XP bar, GameTime removal, graphics, add-on and window changes (steps in `TASKS.md`), and `type-password.py` in PlayOnline.
- GameTime was taken out of Windower's `settings.xml` while the game was running: check that the change is still there.
- The raised draw distance is not active: `Config.dll` is missing (`TASKS.md`, blockers).
- One crash in Windower's `LuaCore.dll` on 2026-12-25, seen once (`README.md`, Windower's LuaCore). After another crash: read the newest `logs/run-*.log` in the Lumoria prefix folder.
- The Steam install's overlay list names `XIVision`, which has no folder there, so it may show an error at launch.
- Playnite's backup runs at launch, not after playing, so it holds the previous session's files. Restoring was only previewed.
- Backups: `~/.local/state/ffxi-on-linux/` (settings, graphics), `settings.xml.bak*` in `Windower4/`, `.bak` files next to the macro files, and `~/.config/ludusavi/config.yaml.bak-ffxi`.

## Useful to know
- Map upscaling lives in its own project, [ffxi-maps-upscaled](https://github.com/DutchProcrastinator/ffxi-maps-upscaled).
- The Export add-on (`//lua load export`) writes gear, stats and items to its `data` folder: the best source for those. `gear.md` is local only.
- The owner is relearning the game, and plans to play Wings of the Goddess as Warrior and level it to 99; Thief stays for hard fights. Read `PLAYING.md` first for questions about playing.

## Controller not detected (2026-12-28)
- Cause, from Steam's `console_log.txt` and the kernel log: the first controller after Steam starts gets XInput slot 1 (`pad 1`) while the puck's placeholder holds slot 0. `launch.sh` now restarts the game once through Steam in that case. Not tested with the real controller (`TASKS.md`, step 21). Steam's logs are in `~/.local/share/Steam/logs/`.

## Next Step
- The owner tests in-game: ♪ in Balloon (`TASKS.md`, step 20) and the trigger layout (steps 1, 3, 5 and 14). To change a button: edit `macros.json`, close the game, run `./install-macros.py --force`.
- If the Rajas Ring is not back after a warp: raise `/wait 25` in `macros.json`.
- Open questions to the owner: run `ludusavi backup --force "Final Fantasy XI Online"` from `launch.sh` after the game closes (not approved)? Cornelia instead of Zeid II in the Damage trust macro?
- Files: `TASKS.md`, `macros.json`, `register-fonts.py`.
