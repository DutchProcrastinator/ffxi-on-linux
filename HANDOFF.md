# HANDOFF.md

## Completed (2026-12-24, last session)
- Balloon: scale 1 to 1.7, position reset to the bottom center for the 2400x1350 window.
- XivParty: the scale was a leftover from a much smaller window (0.47); set to automatic. The add-on has since loaded and saved 0.94, so buff icons go from about 9 to 19 pixels.
- Files changed, outside this repository: `data/settings.xml` of both add-ons in `Windower4/addons/`. Backup: `~/.local/state/ffxi-on-linux/ui-size-backup-2026-12-24`.
- Documented in `README.md` ("Text and icon size") and `TASKS.md`.
- "Buff icons" meant the game's own icons at the top left: new add-on `Windower4/addons/bigbuffs`. No longer loaded at startup (the owner dislikes it). XivBar has `OffsetY` -150. Backup: `~/.local/state/ffxi-on-linux/bigbuffs-backup-2026-12-24`.
- After a crash at 16:53: Lumoria log files and large-address support turned on. Backup: `~/.local/state/ffxi-on-linux/lumoria-config-backup-2026-12-24`.
- Mount macro: Ctrl 6 in the ring set (`/console mr`, MountRoulette add-on), installed in set 2 of both books and checked against the files. Changed: `macros.json`, `tests/test_macros.py`, docs.
- `type-password.py`: types the Square Enix password from the keyring on Ctrl+Alt+P. The owner still has to run `--setup` and test it (`TASKS.md`, step 10).

## Current State
- Everything is pushed to `main`, except `src-ref/`: untracked Lumoria source code for reference, not part of this project.
- Macro tests pass. One unexplained crash, see `TASKS.md`.
- Confirmed in-game by the owner: controller, 1920x1080 window, add-ons before their update, closing.
- Not confirmed in-game yet: the look of the larger Balloon and party list, the updated add-ons, the 2400x1350 window, the macros (including Mount), the XIVision overlay.
- Older backups: `~/.local/state/ffxi-on-linux/` (add-ons, controller registry key) and `settings.xml.bak*` in `Windower4/`.

## Next Step
- The owner goes through steps 1-8 in `TASKS.md`; start with the sizes (step 7) and the mount macro (step 5).
- After another crash: read the newest `logs/run-*.log` in the Lumoria prefix folder (step 9).
- Files: `TASKS.md`, `macros.json`, `install-macros.py`.
