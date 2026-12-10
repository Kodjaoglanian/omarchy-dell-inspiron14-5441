# Omarchy no Dell Inspiron 14 5441 (Snapdragon X Plus)

Artefatos de engenharia para fazer o Omarchy iniciar no Dell Inspiron 14 5441 com Snapdragon X Plus `X1P-42-100`.

Status atual: ISO experimental AArch64/Snapdragon construída, gravada em USB e verificada por releitura. O boot real no notebook ainda não foi validado.

## O que está aqui

- `patches/upstream-omarchy-pkgs/`: dois diffs prontos para aplicar sobre `omacom/omarchy-pkgs`, separados por assunto.
- `patches/linux-omarchy-dtbs/`: patches de Device Tree usados pelo pacote `linux-omarchy-dtbs`.
- `patches/reference/`: artefatos intermediários usados durante o desenvolvimento.
- `dts/`: DTS experimental final e o DTB compilado.
- `scripts/`: scripts usados para gerar patches, compilar o DTS e construir a ISO.
- `validation/`: hashes, resultados de checks e resumo das validações.
- `upstream-omarchy-pkgs/`: cópia dos arquivos finais do pacote para inspeção direta.

## Hardware alvo

- Dell Inspiron 14 5441
- Snapdragon X Plus `X1P-42-100` (`x1p42100`)
- Baseboard SMBIOS `0DM3W1`
- SKU `0C84`
- Painel `LGD07a6`
- BIOS `2.17.0`
- Compatible: `dell,purwa-inspiron-14-plus-5441`

## Correções

1. Adição de cinco CHIDs/hwids da variante com painel `LGD07a6` ao JSON do Dell 5441.
2. Alimentação e enable do backlight via `PMC8380_3` GPIO4, regulador `VBL9` de 3,6 V controlado por GPIO10 e PWM de 250 Hz preservado.
3. Desativação experimental de `sound`/SoundWire e do decoder Iris, mantendo ADSP/CDSP.

## Aplicar sobre o omarchy-pkgs

```bash
git clone https://github.com/omacom/omarchy-pkgs.git
cd omarchy-pkgs
git switch -c dell-5441-a1-variant
../omarchy-dell-inspiron14-5441/scripts/apply-to-omarchy-pkgs.sh .
```

O script aplica os dois diffs, normaliza os novos patches para LF e imprime os `b2sums`. Isso evita a conversão CRLF do Git for Windows, que quebraria os checksums do `PKGBUILD`.

Aplicação manual equivalente:

```bash
git apply --ignore-whitespace --whitespace=nowarn 0001-add-lgd-panel-hwids.diff
git apply --ignore-whitespace --whitespace=nowarn 0002-backlight-and-disable-audio-video.diff
sed -i 's/\r$//' pkgbuilds/linux-omarchy-dtbs/0138-*.patch pkgbuilds/linux-omarchy-dtbs/0139-*.patch
```

Depois, validar com os checks do repositório e construir o pacote:

```bash
python3 tests/recipe-hygiene.py
tests/pinned-sources.sh
tests/package-metadata.sh
tests/pkgname-unique.sh
tests/pgp-keys-vendored.sh
bin/build --package linux-omarchy-dtbs
```

## Construir a ISO

O comando usado foi:

```bash
./bin/omarchy-iso-make \
  --snapdragon \
  --edge \
  --package-dir "$WORKSPACE/package-bundle" \
  --local-source "$WORKSPACE/omarchy" "$WORKSPACE/omarchy-pkgs" \
  --no-boot-offer
```

O bundle de pacotes deve conter `linux-omarchy-dtbs-7.3-150-aarch64.pkg.tar.zst` e um `SHA256SUMS` válido.

## Validação

Resumo e hashes em `validation/README.md`. O log de checks do `omarchy-pkgs` está em `validation/omarchy-pkgs-fast-checks.log`.

## Escopo e segurança

Este repositório contém somente artefatos técnicos compartilháveis. Não inclui ISO, imagem de pendrive, firmware proprietário, logs com seriais de hardware, identificadores de volume do Windows, credenciais, chaves ou dados pessoais.

Os patches de áudio/vídeo e backlight são experimentais. Não trate a ISO como suporte oficial até o boot e os periféricos serem validados em hardware real.
