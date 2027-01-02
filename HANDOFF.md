# HANDOFF.md

## Completed (2027-01-02, last session)
- Updated Balloon to 0.13.2 and Chronicle to 2.3.7 in the Windower folder, not seen in-game (backup in `~/.local/state/ffxi-on-linux/addons-backup-2027-01-02/`). Other GitHub add-ons were current; XIPivot left on 0.4.7 (`TASKS.md`).
- Add-on sources: StarlitGhost/Balloon, jintawk/ffxi-chronicle (release zip), Tylas11/XivParty, AkadenTK/superwarp, Daleterrence/SpamBlock (updates itself), Remapster/Remapster, HealsCodes/XIPivot, Mr-Sithel/XIVision.

## Current State
- Everything is pushed to `main`, except `src-ref/`: untracked Lumoria source for reference, not part of this project.
- No failing tests known; the launch tests passed on 2026-12-28. CI runs the Python tests on every push.
- BarFiller has two local fixes, sent upstream as [Windower/Lua#2631](https://github.com/Windower/Lua/pull/2631) (open, base `dev`). A Windower update can overwrite them until released.
- Installed in books 1 and 2, not tested in-game: trust parties on set 2 (left trigger); two-line mount macro that refreshes the mount list first. There are two character folders in `USER`: use the one with recently changed `mcr*.dat` files (`--user-dir`).
- Changed, not seen in-game: Balloon scale (character override removed), intro skip (`mov999.pmv` renamed to `.bak` in `FINAL FANTASY XI/mov`), window 2856x1354 with XP bar text X 1186, Chronicle out of `init.txt`, Deja Window position rule (`TASKS.md`, step 24).
- Also not confirmed in-game: Balloon symbols, XP bar, GameTime removal, graphics and add-on changes (`TASKS.md`), `type-password.py` in PlayOnline.
- Raised draw distance is not active: `Config.dll` is missing (`TASKS.md`, blockers).
- One `LuaCore.dll` crash on 2026-12-25 (`README.md`); after another, read the newest `logs/run-*.log` in the Lumoria prefix folder.
- The Steam install's overlay list names `XIVision`, which has no folder there.
- Playnite's backup runs at launch, so it holds the previous session's files; restoring was only previewed.
- Backups: `~/.local/state/ffxi-on-linux/`, `.bak*` files in `Windower4/` and next to the macro files, `~/.config/ludusavi/config.yaml.bak-ffxi`.

## Useful to know
- Steam's logs: `~/.local/share/Steam/logs/`.
- Font tests without the game: temporary prefix with the real `*.reg` files and `gdiplus.dll`, run with Lumoria's GE-Proton (`~/.var/app/net.windower.Lumoria/data/runners/ge-proton/`). The old font cache `GDIPFONTCACHEV1.DAT` is set aside as `.bak-fonts`.
- Game questions: use the local BG Wiki copy (`~/Documents/Projects/ffxi/quest-compass/tools/search_wiki.py`), not the website. Read `PLAYING.md` first.
- The owner is relearning the game: Warrior to 99 for Wings of the Goddess, Thief for hard fights.
- `//lua load export` writes gear, stats and items to the add-on's `data` folder; `gear.md` is local only.
- Separate projects: [ffxi-maps-upscaled](https://github.com/DutchProcrastinator/ffxi-maps-upscaled), [ffxi-auto-engage](https://github.com/DutchProcrastinator/ffxi-auto-engage), [ffxi-now-playing](https://github.com/DutchProcrastinator/ffxi-now-playing).

## Next Step
- The owner tests in-game: ♪ in Balloon (`TASKS.md`, step 20), the trigger layout (steps 1, 3, 5, 14) and the NoAoE party (set 3, Ctrl 6), watching Shantotto II's area attacks.
- To change a button: edit `macros.json`, close the game, run `./install-macros.py --force`.
- If the Rajas Ring is not back after a warp: raise `/wait 25` in `macros.json`.
- Open questions to the owner: run `ludusavi backup --force "Final Fantasy XI Online"` from `launch.sh` after the game closes (not approved)? Cornelia instead of Zeid II in the Damage trust macro?
- Files: `TASKS.md`, `macros.json`, `register-fonts.py`.
