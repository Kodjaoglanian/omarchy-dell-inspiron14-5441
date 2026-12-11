# Agent notes

- The Dell 5441 installer image must keep Limine as its default boot stack until `omarchy-dell5441-autofix` is made boot-stack agnostic. The package depends on `limine-mkinitcpio-hook`, while `omarchy-boot-systemd` conflicts with that hook; allowing the upstream installer to swap to `systemd-boot` makes the target `pacman` transaction fail.
- The local v4 ISO patch changes the `OMARCHY_ISO_BOOT_LOADER` fallback in `usr/share/omarchy-iso/orchestrator/phases_impl.py` from `systemd-boot` to `limine`. Keep this patch when rebuilding the Snapdragon Dell 5441 ISO.
- Before using a newly written USB installer, read back exactly the ISO byte count and compare its SHA-256 with the ISO file. Also verify `arch/aarch64/airootfs.sfs` against `arch/aarch64/airootfs.sha512` and `omarchy-root.sfs` against `omarchy-root.sfs.sha256`.
