#!/bin/bash
set -euo pipefail

WORKSPACE=${WORKSPACE:-"$HOME/omarchy-dell5441"}

cd "$WORKSPACE/omarchy-iso"
exec ./bin/omarchy-iso-make \
  --snapdragon \
  --edge \
  --package-dir "$WORKSPACE/package-bundle" \
  --local-source "$WORKSPACE/omarchy" "$WORKSPACE/omarchy-pkgs" \
  --no-boot-offer
