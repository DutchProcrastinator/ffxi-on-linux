# HANDOFF.md

## Completed (2026-12-24, last session)
- `type-password.py`: types the Square Enix password from the desktop keyring on Ctrl+Alt+P, through a `/dev/uinput` virtual keyboard. `--setup` stores the password and adds the GNOME shortcut.
- Added `tests/test_type_password.py`; updated `README.md`, `AGENTS.md`, `TASKS.md` and `DECISIONS.md`.
- Chronicle set to start minimized (`collapsed_on_load` in its `data/settings.xml`); not seen in-game yet (`TASKS.md`, step 11).

## Current State
- Everything is pushed to `main`, except `src-ref/`: untracked Lumoria source code for reference, not part of this project.
- `tests/test_type_password.py` passes. The virtual keyboard could be created, but no real text was typed with it.
- Not tested: typing in PlayOnline, and the check that refuses to type in-game (it looks for `FFXiMain.dll` in the memory map of `pol.exe`). No `--setup` run by the owner is known yet.
- Three crashes on 2026-12-24 (16:53, 17:54, 19:11). The last two were the game's full 192 MB resource pool: see `README.md`, Crashes. AshenbubsHD-Prime is now off; next test: a long session without it. Settings backup and pool measurements: `~/.local/state/ffxi-on-linux/`.
- `launch.sh` now closes 3 seconds after the game; not seen with the real game yet.
- Not confirmed in-game yet: the larger Balloon and party list, the raised XivBar, the updated add-ons, the 2400x1350 window, the macros (including Mount), the zone music while riding (MountMuzzle set to `zone`), the XIVision overlay.
- Graphics raised on 2026-12-24 while the game ran, so not active until the next launch: see `README.md`, Better graphics. This also changes the crash test without AshenbubsHD-Prime: a new crash can come from either. Backup: `graphics-backup-2026-12-24` in the state folder.
- Backups: `~/.local/state/ffxi-on-linux/` and `settings.xml.bak*` in `Windower4/`.

## Next Step
- The owner runs `./type-password.py --setup` and tests the shortcut (`TASKS.md`, step 10), then steps 1-9, 11 and 12.
- If it types in-game or types wrong characters: fix `playonline_state` or `type_events` in `type-password.py`.
- After another crash: read the newest `logs/run-*.log` in the Lumoria prefix folder.
- Files: `type-password.py`, `TASKS.md`, `README.md`.
