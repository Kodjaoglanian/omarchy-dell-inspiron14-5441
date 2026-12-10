#!/bin/bash
set -euo pipefail

: "${KERNEL_TREE:?set KERNEL_TREE to the extracted linux-omarchy source tree}"
: "${EXPERIMENTAL_DTS:?set EXPERIMENTAL_DTS to the experimental Dell 5441 DTS}"

DTS_REL=arch/arm64/boot/dts/qcom/x1p42100-dell-inspiron-14-plus-5441.dts
DTS="$KERNEL_TREE/$DTS_REL"
BACKUP=$(mktemp)
OUT=$(mktemp -u)

cp "$DTS" "$BACKUP"
restore() {
  cp "$BACKUP" "$DTS"
  rm -f "$BACKUP" "$OUT.pre.dts" "$OUT.dtb"
}
trap restore EXIT

cp "$EXPERIMENTAL_DTS" "$DTS"
cd "$KERNEL_TREE"

gcc -E -nostdinc -undef -D__DTS__ -x assembler-with-cpp \
  -I scripts/dtc/include-prefixes -o "$OUT.pre.dts" "$DTS_REL"

scripts/dtc/dtc -q -@ -O dtb -b 0 \
  -i arch/arm64/boot/dts/qcom -i scripts/dtc/include-prefixes \
  -o "$OUT.dtb" "$OUT.pre.dts"

ls -l "$OUT.dtb"
printf 'dtb compile ok\n'
