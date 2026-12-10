# Patches

## `upstream-omarchy-pkgs/`

Dois diffs separados para aplicar sobre `omacom/omarchy-pkgs`:

- `0001-add-lgd-panel-hwids.diff`: adiciona os cinco hwids da variante `LGD07a6` ao JSON do Dell 5441.
- `0002-backlight-and-disable-audio-video.diff`: adiciona os patches `0138` e `0139`, atualiza `source`, `b2sums` e `pkgrel`.

Aplicação:

```bash
git switch -c dell-5441-a1-variant
git apply 0001-add-lgd-panel-hwids.diff
git apply 0002-backlight-and-disable-audio-video.diff
```

## `linux-omarchy-dtbs/`

Os dois patches de Device Tree no formato usado pelo pacote:

- `0138`: alimentação/enable do backlight.
- `0139`: desativação experimental de áudio/SoundWire e Iris.

## `reference/`

- `0000-dell5441-hwid-variant.patch`: diff original apenas dos hwids e `pkgrel`.
- `dell5441-pkgbuild-and-hwid.diff`: diff combinado usado durante o build local.

Os arquivos finais do pacote também estão em `upstream-omarchy-pkgs/pkgbuilds/linux-omarchy-dtbs/`.
