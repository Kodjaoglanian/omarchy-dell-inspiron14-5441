# Validação

## ISO final (v3)

- Arquivo: `omarchy-2026.12.10-aarch64-snapdragon-local.iso`
- Tamanho: `7111180288` bytes
- SHA-256: `cf7342b160d92ba4d935cf470bca21d5afadc6c1cd4454cd613113659ba1e65c`
- Volume label: `OMARCHY_202612`
- Kernel: `linux-omarchy 7.3.8-1`
- Root image: 219 pacotes, incluindo `omarchy-dell5441-autofix 1.0.0-1`

A ISO não é distribuída neste repositório por tamanho. O hash permite verificar
uma cópia obtida separadamente.

## Pacotes

- `linux-omarchy-dtbs-7.3-151-aarch64.pkg.tar.zst`
  - SHA-256: `04d49ac8b10be2578ced507bedd868cac0b8d8c4ed03e4d5cb2207d99c25c109`
- `linux-omarchy-dtbs-build-7.3-151-aarch64.pkg.tar.zst`
  - SHA-256: `eb49ef65b9b4fefab1e696716920ecb0e5a0553d22839abd4feabd39d91d4625`
- `alsa-ucm-conf-1.2.16.1.r45.gd260eed-14-aarch64.pkg.tar.zst`
  - SHA-256: `ad513486a5969306c66cd1d964b08bf88638c8b135eab7fa75b3a831b813f1d8`
- `omarchy-dell5441-autofix-1.0.0-1-aarch64.pkg.tar.zst`
  - SHA-256: `61ecc27dd407ddd4547ef077fa3be74d6338618b4c5a957f6ab52f9c915163b8`

## Device Tree

- DTS: `dts/x1p42100-dell-inspiron-14-plus-5441.experimental.dts`
- DTB: `dts/x1p42100-dell-inspiron-14-plus-5441.experimental.dtb`
- SHA-256 do DTB: `428615303da19be5fec525c6238018d68352321d2688ca2260f685d0e94218a4`
- Tamanho do DTB: `216436` bytes

## Hwids

O JSON contém dez identificadores sem zero à esquerda: cinco da variante
`0DGG6Y` e cinco da variante `0DM3W1`. Os dez foram confirmados dentro de
`.hwids` no UKI.

## Conteúdo verificado da imagem instalável

- `linux-omarchy 7.3.8-1`
- `linux-omarchy-dtbs 7.3-151`
- `alsa-ucm-conf ...-14`
- `omarchy-dell5441-autofix 1.0.0-1`
- DTB Dell com `VBL9` e `sound` habilitado
- UCM com `If.DellInspiron5441`
- Timer `omarchy-dell5441-autofix.timer` habilitado
- Firmware Dell no mirror offline (ADSP/CDSP/GPU/vídeo)

## Checks do omarchy-pkgs

Passaram:

- `tests/recipe-hygiene.py`
- `tests/pinned-sources.sh`
- `tests/package-metadata.sh`
- `tests/pkgname-unique.sh`
- `tests/pgp-keys-vendored.sh`

Log sanitizado: `validation/omarchy-pkgs-fast-checks.log`.

## Gravação USB

A ISO foi gravada em `\\.\PhysicalDrive1` no pendrive autorizado
(`AUT483 CP340ACF_CP340A`) e verificada pela releitura integral. O serial do
dispositivo foi conferido localmente e não é publicado.

- Hash lido do pendrive: `cf7342b160d92ba4d935cf470bca21d5afadc6c1cd4454cd613113659ba1e65c`
- Hash da ISO: `cf7342b160d92ba4d935cf470bca21d5afadc6c1cd4454cd613113659ba1e65c`
- Correspondência exata byte a byte.
