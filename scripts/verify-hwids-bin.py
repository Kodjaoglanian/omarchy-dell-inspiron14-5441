#!/usr/bin/env python3
import sys
import uuid
from pathlib import Path

HWIDS = [
    "3d8cd946-63d3-5ec7-8ebf-211a41be8d3e",
    "292909ae-0328-5ee8-b965-f8d64266ea1f",
    "f110a06d-0540-5b88-9dab-25f4f1f2073d",
    "11c02816-fd4f-554c-945d-06331bb5089a",
    "402dea86-8a39-50fc-84b4-2e373e1bb25a",
    "d8bc7a2f-05f0-5983-abb2-b0ffcbe47bf4",
    "f2d7abf1-668c-5adf-94f8-5231d3f92e0f",
    "be47367f-a666-5bc3-aa35-ef681c846099",
    "c97daef6-221d-5565-974a-9e14acc519bd",
    "1683f9ac-a3d1-557d-8890-affe263329da",
]


def main():
    if len(sys.argv) != 2:
        raise SystemExit(f"usage: {sys.argv[0]} /path/to/hwids.bin")
    blob = Path(sys.argv[1]).read_bytes()
    print(f"hwids_bin_size={len(blob)}")
    missing = []
    for text in HWIDS:
        value = uuid.UUID(text)
        little = blob.find(value.bytes_le)
        big = blob.find(value.bytes)
        print(f"{text} little_endian_offset={little} big_endian_offset={big}")
        if little < 0:
            missing.append(text)
    if missing:
        raise SystemExit("MISSING " + " ".join(missing))
    print("ALL_10_HWIDS_PRESENT_LITTLE_ENDIAN")


if __name__ == "__main__":
    main()
