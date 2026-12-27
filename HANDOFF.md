# HANDOFF.md

## Completed (2026-12-27, last session)
- Macro bars split by trigger: left (Ctrl) is rings and mount in sets 1 and 2; right (Alt) is attacks in set 1, support in set 2. Trusts stay in set 3. Tests pass. The game was running, so check that it is installed: with the game closed, `./install-macros.py --force` should say everything is up to date.
- XP bar: BarFiller installed, fixed and set to load from `init.txt` (`README.md`, XP bar). Not tested in-game (`TASKS.md`, step 19).
- GameTime taken out of the autoload list in Windower's `settings.xml` while the game was running: check that the change is still there after the game closes. Backups of both files are in `~/.local/state/ffxi-on-linux/`.

## Map upscaling
Moved to its own project, [ffxi-maps-upscaled](https://github.com/DutchProcrastinator/ffxi-maps-upscaled) (`~/Documents/Projects/ffxi-maps-upscaled`), with the local `map-upscale/` folder. Continue it there.

## Completed (2026-12-26, later session)
- Ring set Ctrl 9 added: uses an Instant Retrace scroll (none owned in the latest export). Installed, not tested in-game.
- Ring set Ctrl 8 added: Retrace (needs Black Mage 55, so not usable yet). Installed, not tested in-game.
- Warrior bar changed for level 84 (great axe, Thief subjob) and installed; the macro tests pass. Not tested in-game.
- Ring set Ctrl 7 added (Echad Ring, then the Jubilee Ring back). Installed, not tested in-game.
- The owner plans to play Wings of the Goddess as Warrior and level it to 99 along the way; Thief stays available for hard fights.
- Suggested, not answered: Cornelia instead of Zeid II in the Damage trust macro (she can be summoned until the March 2027 update).

## Completed (2026-12-26)
- 5 XIVision maps enlarged to 2048x2048 with Real-ESRGAN and installed as the XIPivot overlay `XIVision-HD`; the owner rejected the result (see `ffxi-maps-upscaled`). Undo: take `XIVision-HD` out of `<overlays>`.

## Completed (2026-12-25)
- Export add-on written in `Windower4/addons/export`; works in-game, only the currency amounts are not compared with the menus yet (`TASKS.md`, step 17). It does not load at startup. The newest file in its `data` folder is the best source for gear, stats and items.
- Equipped gear read with GearSwap's `//gs export`; `PLAYING.md` corrected to match. `gear.md` (all owned gear) is local only, listed in `.git/info/exclude`.
- `launch.sh` shows a warning and waits when Proton VPN isn't connected. `tests/test_launch.sh` covers it and passes; the real dialog was not seen yet (`TASKS.md`, step 16).

## Completed (2026-12-24)
- The unused AshenbubsHD-Prime textures are deleted from Lumoria's Windower and, at the owner's request, from the Steam install. This freed about 11 GB.
- The Steam install's XIPivot overlay list no longer names the pack; the old file is next to it as `settings.xml.bak-ashenbubs`.
- Files: `README.md`, `TASKS.md`, `DECISIONS.md`. No code changed, no tests run.

## Current State
- Everything is pushed to `main`, except `src-ref/`: untracked Lumoria source code for reference, not part of this project.
- Playnite's backup runs at launch, not after playing, so it holds the previous session's files. Ludusavi keeps one backup per game.
- The macro tests passed on 2026-12-26, after the Warrior bar changed.
- The Steam install was not started after the change. Its overlay list also names `XIVision`, which has no folder there, so it may show an error at launch (already so before).
- One new crash on 2026-12-25, in Windower's `LuaCore.dll`, seen once (`README.md`, Windower's LuaCore). The crashes of 2026-12-24 are solved.
- The raised draw distance is not active: `Config.dll` is missing (`TASKS.md`, blockers).
- Not confirmed in-game yet (steps in `TASKS.md`):
  - the macros: Warp and the other rings, Mount, Thief Alt 6 (Berserk, Aggressor, Warcry), trusts
  - the raised graphics, the XIVision overlay and the 2400x1350 window
  - the larger Balloon and party list, the raised XivBar, the updated add-ons, zone music while riding, two chat windows
  - `launch.sh` cleanup when Lumoria's main process ended first (only tested with stand-ins)
  - `type-password.py`: typing in PlayOnline, and refusing to type in-game. No `--setup` run by the owner is known.
- Ludusavi restore was only previewed. Its old config is `~/.config/ludusavi/config.yaml.bak-ffxi`.
- Backups: `~/.local/state/ffxi-on-linux/` (settings, graphics, pool measurements), `settings.xml.bak*` in `Windower4/`, and `.bak` files next to the macro files.

## Next Step
- Open question to the owner: let `launch.sh` run `ludusavi backup --force "Final Fantasy XI Online"` after the game closes? Not approved yet; test with `tests/test_launch.sh`.
- The owner tests in-game: first the ring macros (`TASKS.md`, step 14), then the password shortcut (step 10) and the rest.
- If the Rajas Ring is not back after a warp: raise `/wait 25` in `macros.json`, close the game, run `./install-macros.py --force`.
- Questions about playing, gear or items: read `PLAYING.md` first. The owner is relearning the game as Thief 99 / Warrior 49.
- After another crash: read the newest `logs/run-*.log` in the Lumoria prefix folder.
- Files: `TASKS.md`, `macros.json`, `launch.sh`.
