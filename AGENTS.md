# AGENTS.md

`ffxi-on-linux`: notes and small tools (Bash, Python standard library) for FFXI on Linux with Lumoria, Windower 4, Steam Input and Playnite.

## Cold start
Read `HANDOFF.md`, `TASKS.md` and `DECISIONS.md` before exploring or editing.

## Rules
- Never commit game files, Windower files, add-ons, character folders, logins or account details.
- Never write to a character's USER folder except through `install-macros.py`, and only with the game closed.
- The Steam install of FFXI is the fallback: don't change it.
- Mark what is not tested in-game as such in `README.md`.
- Keep this file under 60 lines.

## Verify
- `python3 -B tests/test_macros.py` (checks ability names against Windower's own data)
- `bash -n launch.sh` (and `shellcheck` if installed)
- Launch test: `steam steam://rungameid/<ID>`, then `flatpak run net.windower.Lumoria stop <prefix-id>`.

## Wrap-up
Verify first. Keep `README.md`, `TASKS.md`, `DECISIONS.md` and `HANDOFF.md` current. Make small commits after verified changes and push to `main`.
