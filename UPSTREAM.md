# Contribuição upstream (`omacom/omarchy-pkgs`)

## Estado da validação em hardware real (`0DM3W1` / `LGD07a6`)

- [x] Boot UEFI até o ambiente live do Omarchy
- [x] Display e backlight (`0138`)
- [x] Teclado e touchpad
- [x] Wi-Fi e Bluetooth
- [x] Fast checks de `omarchy-pkgs` (`recipe-hygiene.py`, `pinned-sources.sh`, `package-metadata.sh`, `pkgname-unique.sh`, `pgp-keys-vendored.sh`)
- [ ] Áudio (2x WSA884x + WCD9385 + DMIC) com `alsa-ucm-conf` v2 — pronto para teste na ISO v2
- [ ] Câmera e microfone

## PR 1 — `linux-omarchy-dtbs`: corrigir CHIDs (zeros à esquerda) e adicionar variante `0DM3W1`

`systemd-stub` (`src/boot/chid.c`) remove zeros à esquerda dos campos SMBIOS (`0C84` → `C84`, `0DGG6Y` → `DGG6Y`, `0DM3W1` → `DM3W1`). Os CHIDs originais de `x1p42100-dell-inspiron-14-plus-5441.json` (e provavelmente `x1p64100-dell-inspiron-14-plus-5441.json` e `sc8180xp-dell-inspiron-3420.json`) foram calculados preservando os zeros à esquerda e nunca davam match no `systemd-stub`.

Patch: `patches/upstream-omarchy-pkgs/0001-fix-dell5441-stripped-chids.diff`.

## PR 2 — `linux-omarchy-dtbs`: alimentação e enable do backlight (`0138`)

Patch: `patches/linux-omarchy-dtbs/0138-arm64-dts-qcom-x1p42100-dell-inspiron-5441-Power-the-backlight.patch`.

## PR 3 — `alsa-ucm-conf`: perfil 2-speakers para Dell Inspiron 14 5441

Restringe `If.DellLatitude7455` (4 alto-falantes) a `Latitude` e `Inspiron 14 Plus 7441` e adiciona `DELL-Inspiron-14-5441.conf` + `Inspiron14-5441-HiFi.conf` (2x WSA884x com `PA Volume` 6, WCD9385 headset, VA DMIC0/1).

Arquivos: `upstream-omarchy-pkgs/pkgbuilds/alsa-ucm-conf/` e `patches/upstream-omarchy-pkgs/0003-alsa-ucm-conf-dell5441-2spk.diff`.

## Autofix (não é upstream)

O pacote `omarchy-dell5441-autofix` é local a esta ISO: ele mantém as correções
aplicadas enquanto os PRs acima não entram. Não deve ser enviado ao
`omarchy-pkgs`; quando os três PRs forem aceitos, ele pode ser removido.

