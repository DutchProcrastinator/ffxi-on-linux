# HANDOFF.md

## Resume here

**Goal:** the owner wants XIVision's map images sharper in the game, in bulk and automated. XIVision's maps are 512x512, Remapster's 2048x2048. 180 XIVision maps match a game file and have no Remapster version. First a test with 5 maps, then the rest if the owner likes them.

**Done**
- Local work folder `map-upscale/` (in `.git/info/exclude`, never commit it; it holds game images):
  - `ffximap.py`: `decode()` reads a map DAT (8-bit palette or DXT3), `encode()` writes a DXT3 DAT laid out like Remapster's. The size fix below is not seen in-game yet. It can convert all 180 maps (tested with dummy images); only `ROM/242/60`-`62.DAT`, not among the 180, are unsupported.
  - `maps.py extract DRIVE_C in [dat...]`: DAT to PNG in `in/`; without names, all 180.
  - `maps.py build DRIVE_C in UPSCALED_DIR OUTPUT_DIR`: PNGs (same names as in `in/`) to DATs. `DRIVE_C` is the Lumoria prefix's `drive_c`.
  - `in/` holds North Gustaberg [S] `rom_285_40` and the 5 test maps: Ranguemont Pass `rom_17_111`, Western Altepa Desert `rom_282_127`, Den of Rancor `rom_283_15`, Rabao `rom_283_68`, Windurst Waters [S] `rom_285_48`.
- Real-ESRGAN versions of those 5 are installed as the overlay `XIVision-HD` in XIPivot's `data/DATs`, listed before `XIVision` in `data/settings.xml` (backup: `settings.xml.bak-xivision-hd`). They are still installed.
- Antigravity's CLI (`agy` 1.6.1, already signed in) tried on Rabao only: 35 seconds, 1024x1024 JPEG, crisp and correctly spelled text, nothing moved by eye (not measured: numpy is missing). Result: `map-upscale/rabao-antigravity-raw.jpg`, comparison in `rabao-antigravity.png`.

**Decisions and dead ends**
- Real-ESRGAN: the owner says it "looks horrible" (misshapen letters, smeared paper). The two other bundled models did worse on text. Don't do the other 175 with it.
- `agy` has no size setting, only an aspect ratio, so 1024x1024 is what it gives. It worked in an empty folder holding only `map.png`, with: `agy --mode accept-edits --new-project --output-format json -p "<prompt>"`. The prompt: use the built-in image generation tool exactly once with map.png as input, square 1:1, "Faithful high-resolution remaster of this exact game map. Keep every line, icon, grid line, color and label in exactly the same position and proportions, edge to edge, same crop. Keep all text spelled exactly as in the input and redraw it crisply. Add nothing, remove nothing.", save unmodified as out.png, no other upscaler or script.
- Unknown: the image quota (some Pro users report early limits) and whether Google's terms allow bulk use.
- Alternative: Gemini API (`gemini-nano-banana-3`, 2048x2048, about $0.05 per map, $9 for 180, needs a key with billing; the owner has not chosen it).

**SeedVR2 7B, local (2026-12-26)**
- All 5 test maps done at 2048x2048, about 16 seconds each (all 180: about 50 minutes). Results in `map-upscale/out/seedvr2-7b/`, comparisons in `map-upscale/compare-seedvr2/`. These 5 are not installed in the game.
- Much sharper than Real-ESRGAN, and no measurable shift against the originals (whole-image check, steps of 2 pixels). Weak points: some small labels get a wrong letter (Llewellyn became "Llewallyn", Mindala-Andola "Mindsla-Andola", Door "Ooor"), and the paper shows speckles.
- Color setting `wavelet`; the default `lab` turned blue labels purple.
- Model files are in ComfyUI's shared model folders (`diffusion_models/seedvr2_7b_int8_convrot.safetensors`, `vae/seedvr2_ema_vae_fp16.safetensors`), checksums verified.
- Run: ComfyUI must listen on port 8199. A separate temporary one was used, with the owner's own ComfyUI settings untouched; it is stopped now. In the installed ComfyUI folder (`~/ComfyUI-Installs/*/ComfyUI`): `T=$(mktemp -d); mkdir $T/{in,out,user,temp}; printf 'shared:\n  base_path: %s/ComfyUI-Shared/models\n  vae: vae\n  diffusion_models: diffusion_models\n' "$HOME" > $T/paths.yaml; .venv/bin/python main.py --listen 127.0.0.1 --port 8199 --disable-auto-launch --disable-all-custom-nodes --disable-api-nodes --extra-model-paths-config $T/paths.yaml --input-directory $T/in --output-directory $T/out --user-directory $T/user --temp-directory $T/temp --database-url sqlite:///:memory:` (in the background). Then in `map-upscale/`: `python3 -B seedvr2.py in out/seedvr2-7b`. It skips finished maps.
- The "Tiled VAE decoding" out-of-memory warning in its log is harmless.
- Ask before downloading models: the owner chose to download the 7B file personally.

- North Gustaberg [S] (`ROM/285/40.DAT`) also done, at the owner's request, and installed in `XIVision-HD`; the other 5 files there are still the Real-ESRGAN versions. Labels are readable, but the faint "Drachenfall" is misshapen and the paper shows fine diagonal stripes. Comparison: `map-upscale/compare-seedvr2/north-gustaberg-s.png`.

- First in-game try: the map was drawn 4x too large. Cause: the record after the image also stores the size (`00 02 00 02` for 512x512) and `encode()` left it unchanged. Fixed in `ffximap.py`: apart from the image, the output now equals Remapster's byte for byte (checked on `ROM/282/123.DAT`). All 6 files in `XIVision-HD` were rebuilt and reinstalled.

- The owner confirmed that the map now fits. In-game it is zoomed in more than in the preview, so the misshapen letters and stripes stood out.

**Labels drawn as real text (2026-12-26)**
- `map-upscale/labels.py`: `fit` matches font, size, position and color of each label to the original pixels, `clean` erases the labels and smooths the palette dithering (the cause of the diagonal stripes), `draw` puts the labels on the upscaled map at full size. Run it with ComfyUI's Python (`~/ComfyUI-Installs/*/ComfyUI/.venv/bin/python`, has numpy and scipy).
- XIVision's own labels are Tahoma, 10 pixels; the game's old-style names are close to P052 (not identical).
- Per map: the plain upscale (`out/seedvr2-7b`), `fit`, `clean` to `clean/`, `seedvr2.py clean out/seedvr2-7b-clean`, then `draw` to `out/final/`. Icons and the border with grid letters come from the plain upscale, because smoothing damages them. So two upscales per map, about 35 seconds.
- Input per map: `labels/<map>.json`, with style, text and box of each label. For North Gustaberg [S] these were read by eye, not by OCR. No OCR program is installed.
- Dead end: smoothing the dithering only away from edges gives whiskers along the coastlines. `EDGE` in `labels.py` must stay above their contrast.
- North Gustaberg [S] is done this way and installed in `XIVision-HD`; the previous version is in `map-upscale/dat/installed-before-labels/`. Known flaws: the coastlines are a little softer, and the worn "15" on the right border looks like "19".

**Waiting for the owner:** look at this version in-game (reopen the map, or restart the game).

**Next step:** if the owner likes it, get the labels of the other maps: OCR with a review of the results, or let a vision model read them. Then run the steps above for all, build with `maps.py build DRIVE_C in out/final <temporary folder>`, and copy into `XIVision-HD` by renaming each file into place (safe while the game runs). Then correct the Real-ESRGAN lines in `README.md`, `TASKS.md` (step 18) and `DECISIONS.md`.

## Completed (2026-12-26, last session)
- Ring set Ctrl 8 added: Retrace (needs Black Mage 55, so not usable yet). Not installed, because the game was running: close the game and run `./install-macros.py --force`.
- Warrior bar changed for level 84 (great axe, Thief subjob) and installed; the macro tests pass. Not tested in-game.
- Ring set Ctrl 7 added (Echad Ring, then the Jubilee Ring back). Not tested in-game. The game was running, so check that it is installed: close the game and run `./install-macros.py --force`.
- The owner plans to play Wings of the Goddess as Warrior and level it to 99 along the way; Thief stays available for hard fights.
- Suggested, not answered: Cornelia instead of Zeid II in the Damage trust macro (she can be summoned until the March 2027 update).

## Completed (2026-12-26)
- 5 XIVision maps enlarged to 2048x2048 with Real-ESRGAN and installed as the XIPivot overlay `XIVision-HD`; the owner rejected the result (see Resume here). Undo: take `XIVision-HD` out of `<overlays>`.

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
- The installed macros don't have Ctrl 8 (Retrace) of the ring set yet.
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
