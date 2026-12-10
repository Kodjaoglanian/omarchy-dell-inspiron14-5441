#!/bin/bash
set -euo pipefail

REPO=${1:-"$HOME/omarchy-pkgs"}
HERE=$(cd "$(dirname "$0")/.." && pwd)

if ! git -C "$REPO" diff --quiet || ! git -C "$REPO" diff --cached --quiet; then
  echo "working tree is not clean: $REPO" >&2
  exit 1
fi

git -C "$REPO" apply --ignore-whitespace --whitespace=nowarn \
  "$HERE/patches/upstream-omarchy-pkgs/0001-add-lgd-panel-hwids.diff"
git -C "$REPO" apply --ignore-whitespace --whitespace=nowarn \
  "$HERE/patches/upstream-omarchy-pkgs/0002-backlight-and-disable-audio-video.diff"

# Git for Windows may check the new patch files out as CRLF even though the
# PKGBUILD b2sums are for LF content.
sed -i 's/\r$//' \
  "$REPO/pkgbuilds/linux-omarchy-dtbs/0138-arm64-dts-qcom-x1p42100-dell-inspiron-5441-Power-the-backlight.patch" \
  "$REPO/pkgbuilds/linux-omarchy-dtbs/0139-arm64-dts-qcom-x1p42100-dell-inspiron-5441-Disable-unproven-audio-video.patch"

cd "$REPO"
b2sum \
  pkgbuilds/linux-omarchy-dtbs/0138-arm64-dts-qcom-x1p42100-dell-inspiron-5441-Power-the-backlight.patch \
  pkgbuilds/linux-omarchy-dtbs/0139-arm64-dts-qcom-x1p42100-dell-inspiron-5441-Disable-unproven-audio-video.patch

printf 'patches applied; run the repository fast checks before building\n'
