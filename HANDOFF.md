# HANDOFF.md

## Completed (2026-12-29, last session)
- Controller not detected on the first start after boot: `launch.sh` restarts the game once through Steam when the virtual pad is `pad 1`. Confirmed by the owner. Steam's logs are in `~/.local/share/Steam/logs/`.
- Files: `launch.sh`, `tests/test_launch.sh`, `README.md`, `TASKS.md`, `DECISIONS.md`.

## Current State
- 2027-01-02: BarFiller has two local fixes (`barfiller.lua` and `statics.lua`), sent upstream as [Windower/Lua#2631](https://github.com/Windower/Lua/pull/2631) (open, base `dev`, not tested in-game). Until it is merged and released, a Windower update can overwrite them.
- 2027-01-02: trust parties moved from set 3 to set 2 (left trigger), installed in books 1 and 2. Not tested in-game. The character folder in `USER` is the one with the recently changed `mcr*.dat` files (there are two, so pass `--user-dir`).
- 2027-01-01: Mount did nothing after a login (confirmed: `//lua r MountRoulette` fixed it). `macros.json` now refreshes the mount list first. The two-line macro was installed on 2027-01-02 in books 1 and 2 and is not tested in-game.
- 2027-01-01: Balloon scale kept resetting to 1 because the character section in its `data/settings.xml` overrode the global 1.7. That line and the useless `bl scale 1.7` in `init.txt` were removed (backups in `~/.local/state/ffxi-on-linux/`). Not confirmed in-game.
- 2027-01-01: intro movie skipped: `mov/mov999.pmv` in the Lumoria game folder renamed to `mov999.pmv.bak` (`mov` folder under FINAL FANTASY XI). Not seen at a game start yet; undo by renaming it back.
- 2026-12-31: window set to 2856x1354, the size of the middle snap zone (`settings.xml`, XP bar text X 1186; backups `.bak-width3980`). Not seen in-game yet. Replaces 3980x1350.
- 2026-12-31: Chronicle taken out of `Windower4/scripts/init.txt` (backup `init.txt.bak-chronicle`). Not seen at a game start yet.
- 2026-12-30: window widened from 2400 to 3980 (`settings.xml`, XP bar text X 1748; backups `.bak-width`). Not seen in-game yet.
- 2026-12-30: Deja Window rule added so the game's window position is remembered (`TASKS.md`, step 24). Not tested with a real launch.
- Everything is pushed to `main`, except `src-ref/`: untracked Lumoria source code for reference, not part of this project.
- No failing tests known; the launch tests passed on 2026-12-28.
- Not confirmed in-game: Balloon symbols, macros (incl. the trigger layout), XP bar, GameTime removal, graphics, add-on and window changes (steps in `TASKS.md`), and `type-password.py` in PlayOnline.
- Balloon ♪: the old GDI+ font cache (`drive_c/users/steamuser/AppData/Local/GDIPFONTCACHEV1.DAT` in the prefix) was set aside as `.bak-fonts`. To test fonts without the game: a temporary prefix with the real `*.reg` files and `gdiplus.dll`, run with Lumoria's GE-Proton (`~/.var/app/net.windower.Lumoria/data/runners/ge-proton/`).
- The raised draw distance is not active: `Config.dll` is missing (`TASKS.md`, blockers).
- One crash in Windower's `LuaCore.dll` on 2026-12-25 (`README.md`). After another: read the newest `logs/run-*.log` in the Lumoria prefix folder.
- The Steam install's overlay list names `XIVision`, which has no folder there.
- Playnite's backup runs at launch, so it holds the previous session's files. Restoring was only previewed.
- Backups: `~/.local/state/ffxi-on-linux/`, `settings.xml.bak*` in `Windower4/`, `.bak` files next to the macro files, `~/.config/ludusavi/config.yaml.bak-ffxi`.

## Useful to know
- Local BG Wiki copy, for game questions (don't fetch the wiki): `~/Documents/Projects/ffxi/quest-compass/tools/search_wiki.py`, data in `~/.local/share/bg-wiki/`. It has no `BGWiki:Trusts` page.
- Map upscaling is its own project, [ffxi-maps-upscaled](https://github.com/DutchProcrastinator/ffxi-maps-upscaled).
- `//lua load export` writes gear, stats and items to the add-on's `data` folder. `gear.md` is local only.
- The owner is relearning the game: Warrior to 99 for Wings of the Goddess, Thief for hard fights. Read `PLAYING.md` first for questions about playing.

## Next Step
- AutoEngage has its own project, `~/Documents/Projects/ffxi/ffxi-auto-engage` ([ffxi-auto-engage](https://github.com/DutchProcrastinator/ffxi-auto-engage)).
- NowPlaying has its own project, `~/Documents/Projects/ffxi/ffxi-now-playing` ([ffxi-now-playing](https://github.com/DutchProcrastinator/ffxi-now-playing)).
- The owner tries the NoAoE party (set 3, Ctrl 6) and watches for area attacks, especially from Shantotto II's weapon skills.
- The owner tests in-game: ♪ in Balloon (`TASKS.md`, step 20) and the trigger layout (steps 1, 3, 5 and 14). To change a button: edit `macros.json`, close the game, run `./install-macros.py --force`.
- If the Rajas Ring is not back after a warp: raise `/wait 25` in `macros.json`.
- Open questions to the owner: run `ludusavi backup --force "Final Fantasy XI Online"` from `launch.sh` after the game closes (not approved)? Cornelia instead of Zeid II in the Damage trust macro?
- Files: `TASKS.md`, `macros.json`, `register-fonts.py`.

## CI
- 2027-01-01: Python tests run on every push and pull request (`.github/workflows/test.yml`, shared workflow).
