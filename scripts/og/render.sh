#!/usr/bin/env bash
# Render the social preview image (needs google-chrome or chromium).
set -euo pipefail
TMPDIR_OG=$(mktemp -d)
cd "$(dirname "$0")/../.."
CHROME=$(command -v google-chrome || command -v chromium || command -v chromium-browser)
"$CHROME" --headless=new --disable-gpu --no-sandbox --hide-scrollbars --force-device-scale-factor=1 \
  --window-size=1200,630 --screenshot="$TMPDIR_OG/og.png" "file://$PWD/scripts/og/og-image.html" 2>/dev/null
convert "$TMPDIR_OG/og.png" -strip -quality 88 -sampling-factor 4:2:0 assets/og-image.jpg && rm -r "$TMPDIR_OG"
echo "wrote assets/og-image.jpg"
