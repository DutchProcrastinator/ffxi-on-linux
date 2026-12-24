# HANDOFF.md

## Completed (2026-12-24, last session)
- Balloon: scale 1 to 1.7, position reset to the bottom center for the 2400x1350 window.
- XivParty: the scale was a leftover from a much smaller window (0.47); set to automatic. The add-on has since loaded and saved 0.94, so buff icons go from about 9 to 19 pixels.
- Files changed, outside this repository: `data/settings.xml` of both add-ons in `Windower4/addons/`. Backup: `~/.local/state/ffxi-on-linux/ui-size-backup-2026-12-24`.
- Documented in `README.md` ("Text and icon size") and `TASKS.md`.
- "Buff icons" meant the game's own icons at the top left: new add-on `Windower4/addons/bigbuffs`, loaded from `scripts/init.txt`. XivBar has `OffsetY` -150. Backup: `~/.local/state/ffxi-on-linux/bigbuffs-backup-2026-12-24`.

## Current State
- Everything is pushed to `main`, except `src-ref/`: untracked Lumoria source code for reference, not part of this project.
- Macro tests pass. No known bugs.
- Confirmed in-game by the owner: controller, 1920x1080 window, add-ons before their update, closing.
- Not confirmed in-game yet: the look of the larger Balloon and party list, the updated add-ons, the 2400x1350 window, the macros, the XIVision overlay.
- The mount macro is in `macros.json` but not installed: that needs the game closed.
- Older backups: `~/.local/state/ffxi-on-linux/` (add-ons, controller registry key) and `settings.xml.bak*` in `Windower4/`.

## Next Step
- The owner goes through steps 1-8 in `TASKS.md`; start with the sizes (step 7) and the mount macro (step 5, `./install-macros.py --force` with the game closed).
- BigBuffs and the raised XivBar are not seen in-game yet (step 8). If the size or position is off: `//bb size`, `//bb pos`, and `OffsetY` for XivBar.
- Files: `TASKS.md`, `macros.json`, `install-macros.py`.
