#!/usr/bin/env bash
# Copies and compresses media from the two game repos into the site.
# Re-run after a release to refresh screenshots and previews.
# Needs: cwebp, ffmpeg, sips (macOS).
set -euo pipefail

SITE="$(cd "$(dirname "$0")/.." && pwd)"
SPORE="${SPORE:-$HOME/Projects/project-mushroom-gods/game}"
GHOST="${GHOST:-$HOME/Projects/project-fog-of-war}"

webp() { # src dst width [quality]
  local tmp; tmp="$(mktemp -d)"
  sips -Z "$3" "$1" --out "$tmp/x.png" >/dev/null
  cwebp -quiet -q "${4:-82}" "$tmp/x.png" -o "$2"
  rm -rf "$tmp"
}
png() { sips -Z "$3" "$1" --out "$2" >/dev/null; }
poster() { # video dst seconds (ffmpeg here has no webp encoder: png, then cwebp)
  local tmp; tmp="$(mktemp -d)"
  ffmpeg -loglevel error -y -ss "$3" -i "$1" -frames:v 1 -vf "scale='min(1280,iw)':-2" "$tmp/x.png"
  cwebp -quiet -q 80 "$tmp/x.png" -o "$2"; rm -rf "$tmp"
}

# ---------- Spore & Skog ----------
S="$SITE/spore-and-skog/media"
mkdir -p "$S/shots" "$S/phone" "$S/press"
png  "$SPORE/web/icon-ios-1024.png"            "$S/icon-512.png" 512
png  "$SPORE/web/icon-ios-1024.png"            "$S/icon-180.png" 180
webp "$SPORE/itchio/cover/cover@2x.png"        "$S/cover.webp" 1260
webp "$SPORE/itchio/banner/banner@2x.png"      "$S/banner.webp" 1920
cp   "$SPORE/itchio/banner/banner.png"         "$S/og.png"
for f in "$SPORE"/itchio/screenshots/*.png; do
  webp "$f" "$S/shots/$(basename "${f%.png}").webp" 1600
done
for f in "$SPORE"/appstore/screenshots/iphone/*.png; do
  webp "$f" "$S/phone/$(basename "${f%.png}").webp" 1200
done
cp "$SPORE/appstore/previews/ipad/01-game.mp4" "$S/preview.mp4"
poster "$S/preview.mp4" "$S/preview-poster.webp" 9
# Press kit: the logo, and full-size originals zipped
cp "$SPORE/../art/logo/spore-and-skog.svg" "$S/press/logo.svg"
rm -f "$S/press/spore-and-skog-press-kit.zip"
( cd "$SPORE" && zip -q -j "$S/press/spore-and-skog-press-kit.zip" \
    web/icon-ios-1024.png itchio/cover/cover@2x.png itchio/banner/banner@2x.png \
    itchio/screenshots/*.png ../art/logo/spore-and-skog.svg )

# ---------- Ghost Knights ----------
G="$SITE/ghost-knights/media"
mkdir -p "$G/shots" "$G/phone" "$G/press"
cp   "$GHOST/googleplay/icon.png"              "$G/icon-512.png"
sips -z 180 180 "$GHOST/googleplay/icon.png" --out "$G/icon-180.png" >/dev/null
webp "$GHOST/googleplay/feature-graphic.png"   "$G/feature.webp" 1024 90
cp   "$GHOST/googleplay/feature-graphic.png"   "$G/og.png"
for f in "$GHOST"/appstore/screenshots/mac/*.png; do
  webp "$f" "$G/shots/$(basename "${f%.png}").webp" 1600 88
done
for f in "$GHOST"/appstore/screenshots/iphone/*.png; do
  webp "$f" "$G/phone/$(basename "${f%.png}").webp" 1200 85
done
cp "$GHOST/appstore/previews/mac/01-hold-the-line.mp4" "$G/preview-hold.mp4"
cp "$GHOST/promo/whats-new/ghost-knights-themes.mp4"   "$G/themes.mp4"
poster "$G/preview-hold.mp4" "$G/preview-hold-poster.webp" 6
poster "$G/themes.mp4"       "$G/themes-poster.webp" 2
rm -f "$G/press/ghost-knights-press-kit.zip"
( cd "$GHOST" && zip -q -j "$G/press/ghost-knights-press-kit.zip" \
    googleplay/icon.png googleplay/feature-graphic.png appstore/screenshots/mac/*.png )

echo "media imported"; du -sh "$S" "$G"
