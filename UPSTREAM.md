# Contribuição upstream

## Antes de abrir PR

Validar em hardware real:

- boot até o ambiente live;
- painel/backlight funcionando;
- teclado e touchpad;
- USB e armazenamento;
- Wi-Fi, se aplicável;
- ausência de kernel panic ou reboot;
- comportamento em ambas as variantes conhecidas do Dell 5441, quando possível.

## PR 1 — hwids

Usar somente `patches/upstream-omarchy-pkgs/0001-add-lgd-panel-hwids.diff`.

Mensagem sugerida:

```text
Add hwids for the Dell Inspiron 5441 LGD panel variant

The existing Dell 5441 hwid list only matches the CSOT panel variant.
Add the five CHIDs from the LGD07a6 variant so systemd-stub selects the
Dell DTB on that board as well.
```

Esse PR não deve incluir backlight nem desativação de áudio/vídeo.

## PR 2 — backlight e áudio/vídeo

Usar `patches/upstream-omarchy-pkgs/0002-backlight-and-disable-audio-video.diff`.

Antes do PR:

- confirmar o backlight em hardware real;
- decidir se a desativação de áudio/Iris continua necessária;
- se o áudio já funcionar, remover `0139` do PR;
- se Iris for necessário, testar e remover a desativação correspondente;
- anexar logs e uma descrição objetiva do teste.

## Checks obrigatórios

```bash
python3 tests/recipe-hygiene.py
tests/pinned-sources.sh
tests/package-metadata.sh
tests/pkgname-unique.sh
tests/pgp-keys-vendored.sh
```

## Regras relevantes do omarchy-pkgs

- patches de Device Tree puro ficam em `pkgbuilds/linux-omarchy-dtbs`;
- não alterar `.dtsi` compartilhado do SoC para quirks de uma placa;
- qualquer mudança de conteúdo empacotado exige `pkgrel` para frente;
- manter `source` e `b2sums` alinhados;
- firmware OEM deve ser instalado comprimido com `.xz`.

## Evidência para o PR

- `validation/README.md`;
- hashes da ISO e do DTB;
- `validation/hwids-bin-verification.log`;
- `validation/omarchy-pkgs-fast-checks.log`;
- descrição do teste de boot e dos periféricos.
