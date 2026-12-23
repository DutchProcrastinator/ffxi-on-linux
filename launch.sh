#!/usr/bin/env bash
# Start FFXI (Windower) through Lumoria. Steam runs this, so that Steam Input works.
# SPDX-License-Identifier: GPL-3.0-or-later
set -euo pipefail
prefix_id=${LUMORIA_PREFIX_ID:-ffxi}
# Steam's overlay libraries don't exist inside the Flatpak sandbox.
unset LD_PRELOAD LD_LIBRARY_PATH
exec flatpak run net.windower.Lumoria launch "$prefix_id" "$@"
