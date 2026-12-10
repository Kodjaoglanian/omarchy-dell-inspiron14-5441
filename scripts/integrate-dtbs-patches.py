#!/usr/bin/env python3
import hashlib
import os
import re
from pathlib import Path

PKG = Path(os.environ.get(
    "PKG",
    "omarchy-pkgs/pkgbuilds/linux-omarchy-dtbs",
))
PKGBUILD = PKG / "PKGBUILD"
PATCHES = [
    PKG / "0138-arm64-dts-qcom-x1p42100-dell-inspiron-5441-Power-the-backlight.patch",
    PKG / "0139-arm64-dts-qcom-x1p42100-dell-inspiron-5441-Disable-unproven-audio-video.patch",
]


def array_span(text, name):
    match = re.search(rf"(?ms)^{re.escape(name)}=\((.*?)\)", text)
    if not match:
        raise SystemExit(f"{name} array not found")
    return match


def quoted_items(body):
    return re.findall(r"'([^']*)'", body)


def source_items(body):
    return body.split()


text = PKGBUILD.read_text()
source_match = array_span(text, "source")
b2_match = array_span(text, "b2sums")
sources = source_items(source_match.group(1))
b2sums = quoted_items(b2_match.group(1))
print("before counts", len(sources), len(b2sums))
if len(sources) != len(b2sums):
    raise SystemExit("source/b2sums count mismatch before edit")
if any(p.name in sources for p in PATCHES):
    raise SystemExit("patch already present in source array")

anchor = "0137-arm64-dts-qcom-x1p42100-asus-zenbook-14-ux3480qa-Add-EC-fan-cooling.patch"
if anchor not in sources:
    raise SystemExit("0137 anchor not present")
anchor_index = sources.index(anchor)
print("anchor index", anchor_index)

anchor_pattern = re.compile(rf"^(\s*){re.escape(anchor)}\n", re.M)
anchor_match = anchor_pattern.search(text)
if not anchor_match:
    raise SystemExit("0137 source line not found")
insert = "".join(f"{anchor_match.group(1)}{p.name}\n" for p in PATCHES)
text = text[:anchor_match.end()] + insert + text[anchor_match.end():]

source_match = array_span(text, "source")
sources_after = source_items(source_match.group(1))
if len(sources_after) != len(sources) + len(PATCHES):
    raise SystemExit("source insertion count mismatch")

b2_match = array_span(text, "b2sums")
body_start = b2_match.start(1)
body = b2_match.group(1)
matches = list(re.finditer(r"'([^']*)'", body))
if len(matches) != len(b2sums):
    raise SystemExit("b2sums parse mismatch")
if anchor_index >= len(matches):
    raise SystemExit("anchor index outside b2sums")
anchor_hash_match = matches[anchor_index]
absolute_insert = body_start + anchor_hash_match.end()
hashes = []
for patch in PATCHES:
    digest = hashlib.blake2b(patch.read_bytes(), digest_size=64).hexdigest()
    hashes.append(digest)
    print(patch.name, digest)
hash_insert = "".join(f"\n        '{digest}'" for digest in hashes)
text = text[:absolute_insert] + hash_insert + text[absolute_insert:]

final_source = source_items(array_span(text, "source").group(1))
final_b2 = quoted_items(array_span(text, "b2sums").group(1))
print("after counts", len(final_source), len(final_b2))
if len(final_source) != len(final_b2):
    raise SystemExit("source/b2sums count mismatch after edit")
for patch, digest in zip(PATCHES, hashes):
    idx = final_source.index(patch.name)
    print(patch.name, "index", idx, "aligned", final_b2[idx] == digest)
    if final_b2[idx] != digest:
        raise SystemExit(f"checksum misaligned for {patch.name}")

json_name = "x1p42100-dell-inspiron-14-plus-5441.json"
json_idx = final_source.index(json_name)
print(json_name, "index", json_idx, "checksum", final_b2[json_idx])

PKGBUILD.write_text(text)
print("updated", PKGBUILD)
