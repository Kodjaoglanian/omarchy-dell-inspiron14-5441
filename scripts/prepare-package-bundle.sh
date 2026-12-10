#!/bin/bash
set -euo pipefail

WORKSPACE=${WORKSPACE:-"$HOME/omarchy-dell5441"}
SRC=${SRC:-"$WORKSPACE/omarchy-pkgs/build-output/edge/aarch64"}
BUNDLE=${BUNDLE:-"$WORKSPACE/package-bundle"}

rm -rf "$BUNDLE"
mkdir -p "$BUNDLE"

cp "$SRC"/linux-omarchy-dtbs-7.3-150-aarch64.pkg.tar.zst "$BUNDLE"/
cp "$SRC"/linux-omarchy-dtbs-build-7.3-150-aarch64.pkg.tar.zst "$BUNDLE"/

(
  cd "$BUNDLE"
  sha256sum ./*.pkg.tar.zst > SHA256SUMS
  sha256sum --check --strict --quiet SHA256SUMS
)

ls -l "$BUNDLE"
cat "$BUNDLE"/SHA256SUMS
