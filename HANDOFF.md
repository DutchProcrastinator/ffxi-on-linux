# HANDOFF.md

## Completed (2026-12-27, last session)
- Macro bars split by trigger: left (Ctrl) is rings and mount in sets 1 and 2; right (Alt) is attacks in set 1, support in set 2. Trusts stay in set 3. Installed in books 1 (Thief) and 2 (Warrior); the macro tests pass. Not tested in-game.
- Files: `macros.json`, `install-macros.py`, `tests/test_macros.py`, `README.md`, `PLAYING.md`, `TASKS.md`, `DECISIONS.md`.

## Current State
- Balloon showed ♪ as a box: Meiryo was not registered in the prefix. `register-fonts.py` fixes it, with the game closed; applied if `/mnt/Games/Lumoria/pfx/system.reg.bak-fonts` exists. Not tested in-game (`TASKS.md`, step 20).
- Everything is pushed to `main`, except `src-ref/`: untracked Lumoria source code for reference, not part of this project.
- No failing tests known. Only the macro tests were run this session.
- Not confirmed in-game yet: the macros, XP bar, GameTime removal, graphics, add-on and window changes (steps in `TASKS.md`), and `type-password.py` in PlayOnline.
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

## Next Step
- The owner tests the trigger layout in-game (`TASKS.md`, steps 1, 3, 5 and 14). To change a button: edit `macros.json`, close the game, run `./install-macros.py --force`.
- If the Rajas Ring is not back after a warp: raise `/wait 25` in `macros.json`.
- Open questions to the owner: run `ludusavi backup --force "Final Fantasy XI Online"` from `launch.sh` after the game closes (not approved)? Cornelia instead of Zeid II in the Damage trust macro?
- Files: `macros.json`, `install-macros.py`, `TASKS.md`.
