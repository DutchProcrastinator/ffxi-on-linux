# AGENTS.md

`ffxi-on-linux`: notes and small tools (Bash, Python standard library) for FFXI on Linux with Lumoria, Windower 4, Steam Input and Playnite.

## Cold start
Read `HANDOFF.md`, `TASKS.md` and `DECISIONS.md` before exploring or editing.

## Rules
- Never commit game files, Windower files, add-ons, character folders, logins or account details.
- Never write to a character's USER folder except through `install-macros.py`, and only with the game closed.
- Change the prefix's registry files only with the game closed (Wine rewrites them on exit); see `register-fonts.py`.
- The Steam install of FFXI is the fallback: don't change it.
- Mark what is not tested in-game as such in `README.md`.
- Keep this file under 60 lines.

## Verify
- `python3 -B tests/test_macros.py` (checks ability names against Windower's own data)
- `python3 -B tests/test_type_password.py` (types nothing)
- `tests/test_launch.sh` (about 17 seconds, uses stand-in processes)
- `bash -n launch.sh` (and `shellcheck` if installed)
- Replace `launch.sh` by renaming a new file over it while the game runs: Bash reads a script as it goes.
- Launch test: `steam steam://rungameid/<ID>`, then close the window. Check for a running `pol.exe` before stopping anything: the owner may be using it.

## Wrap-up
Verify first. Keep `README.md`, `TASKS.md`, `DECISIONS.md` and `HANDOFF.md` current. Make small commits after verified changes and push to `main`.
