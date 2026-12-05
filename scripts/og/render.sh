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

# Logo: site icons + Telegram avatar (square, content kept inside the central circle)
TMP2=$(mktemp -d)
"$CHROME" --headless=new --disable-gpu --no-sandbox --hide-scrollbars --force-device-scale-factor=1 \
  --window-size=512,512 --screenshot="$TMP2/logo.png" "file://$PWD/scripts/og/logo.html" 2>/dev/null
mkdir -p brand
convert "$TMP2/logo.png" -strip assets/logo-512.png
convert "$TMP2/logo.png" -strip -resize 180x180 assets/apple-touch-icon.png
convert "$TMP2/logo.png" -strip brand/telegram-logo-512.png
rm -r "$TMP2"
echo "wrote assets/logo-512.png, assets/apple-touch-icon.png, brand/telegram-logo-512.png"
