# Validação

## ISO experimental

- Arquivo: `omarchy-2026.12.10-aarch64-snapdragon-local.iso`
- Tamanho: `7110971392` bytes
- SHA-256: `1c43d06485cae8820d8d29f80617c2e42875a5a195780d349867c0d40223c99f`
- Volume label: `OMARCHY_202612`
- UUID archiso: `2026-12-10-13-26-33-00`

A ISO não é distribuída neste repositório por tamanho. O hash permite verificar uma cópia obtida separadamente.

## Pacotes

- `linux-omarchy-dtbs-7.3-150-aarch64.pkg.tar.zst`
  - SHA-256: `9a7d5d04da660ca5d71c71c1a6e4ea53ae4a05a9d588a5f5b80515b8ae77ba92`
- `linux-omarchy-dtbs-build-7.3-150-aarch64.pkg.tar.zst` (build local)
  - SHA-256: `91eab36b8001e2757024a8895386823b3688c5faef69ee5610e4111f5bd2f2f6`

## Device Tree

- DTS experimental: `dts/x1p42100-dell-inspiron-14-plus-5441.experimental.dts`
- DTB compilado: `dts/x1p42100-dell-inspiron-14-plus-5441.experimental.dtb`
- SHA-256 do DTB: `15fad00e7d67863fc4daea48df55b4ea6c5fed25a6507bad462bf414443b1605`
- Tamanho do DTB: `216468` bytes

O DTB embutido no UKI da ISO foi comparado ao DTB do pacote e tem o mesmo SHA-256 e tamanho.

## Hwids

O JSON final contém dez identificadores: os cinco da variante já suportada e os cinco da variante `LGD07a6`. Todos os dez foram encontrados em `hwids.bin` no UKI em codificação little-endian.

Verificação reproduzível: `validation/hwids-bin-verification.log`.

## Conteúdo da imagem instalável

- `linux-omarchy 7.3.6-52`
- `linux-omarchy-dtbs 7.3-150`
- `systemd-stub-omarchy 262.2-2`
- DTB Dell em `boot/dtbs/linux-omarchy/qcom/x1p42100-dell-inspiron-14-plus-5441.dtb`
- Firmware Dell no mirror offline, incluindo ADSP/CDSP/GPU/vídeo

## Checks do omarchy-pkgs

Passaram:

- `tests/recipe-hygiene.py`
- `tests/pinned-sources.sh`
- `tests/package-metadata.sh`
- `tests/pkgname-unique.sh`
- `tests/pgp-keys-vendored.sh`

Log sanitizado: `validation/omarchy-pkgs-fast-checks.log`.

## Gravação USB

A ISO foi gravada por SCSI pass-through no Windows e verificada pela leitura de volta de todos os `7110971392` bytes.

- Hash bruto lido do USB: `1eeb5ed9e4cca28dfd90545216704f893e9643bac68772ec8da01938f9c19bc6`
- Hash da ISO após aplicar a normalização GPT feita pelo Windows: `1eeb5ed9e4cca28dfd90545216704f893e9643bac68772ec8da01938f9c19bc6`

O Windows alterou somente 12 bytes do GPT para ajustar backup LBA e último LBA utilizável ao tamanho físico do pendrive. As entradas de partição, GUIDs e todo o conteúdo bootável permanecem iguais aos da ISO.

## Limitação principal

O boot no Dell Inspiron 14 5441 ainda não foi validado. A hipótese testável é que os hwids adicionados façam o `systemd-stub` selecionar o DTB correto; o backlight e a desativação de áudio/vídeo precisam de validação em hardware real.
