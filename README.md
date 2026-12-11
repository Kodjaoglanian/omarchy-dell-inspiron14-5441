# Omarchy no Dell Inspiron 14 5441 (Snapdragon X Plus)

Artefatos de engenharia para fazer o Omarchy funcionar no Dell Inspiron 14 5441 com Snapdragon X Plus `X1P-42-100`.

**Status atual:** boot real validado com sucesso no hardware (display/backlight, teclado, touchpad, Wi-Fi e Bluetooth funcionando). A revisão v2 reabilita áudio/vídeo no DTB e adiciona o perfil ALSA UCM de 2 alto-falantes para o Dell Inspiron 14 5441 (aguardando teste de áudio/microfone/câmera no hardware).

## Descoberta principal (causa do loop de boot)

O `systemd-stub` (`src/boot/chid.c`, `smbios_to_hashable_string`) **remove zeros à esquerda** dos campos SMBIOS antes de calcular os CHIDs (`0C84` → `C84`, `0DM3W1` → `DM3W1`, `0DGG6Y` → `DGG6Y`). Os CHIDs usados anteriormente no JSON upstream tinham sido calculados preservando o zero à esquerda, fazendo o `systemd-stub` falhar na correspondência do DTB e cair em modo ACPI (loop no logo Dell).

## Correções

1. **`linux-omarchy-dtbs` (`7.3-151`)**:
   - Substituição dos CHIDs em `x1p42100-dell-inspiron-14-plus-5441.json` pelos CHIDs reais sem zero à esquerda calculados pelo `systemd-stub` para ambas as variantes (`0DGG6Y` e `0DM3W1`).
   - Patch `0138`: alimentação e enable do backlight via `PMC8380_3` GPIO4, regulador `VBL9` de 3,6 V controlado por GPIO10 e PWM de 250 Hz preservado.
   - `&sound`, `&swr0` (2x WSA884x) e `&iris` mantidos habilitados.
2. **`alsa-ucm-conf` (`1.2.16.1.r45.gd260eed-14`)**:
   - Restrição de `If.DellLatitude7455` (4 alto-falantes) para não capturar o Dell Inspiron 14 5441.
   - Novo perfil `DELL-Inspiron-14-5441.conf` / `Inspiron14-5441-HiFi.conf` (2x WSA884x com `PA Volume` limitado a `6` por segurança, WCD9385 headset e VA DMIC0/DMIC1).

## Estrutura

- `patches/upstream-omarchy-pkgs/`: diffs prontos para `omacom/omarchy-pkgs`.
- `patches/linux-omarchy-dtbs/`: patch `0138` do Device Tree.
- `upstream-omarchy-pkgs/pkgbuilds/`: cópia final de `linux-omarchy-dtbs`, `alsa-ucm-conf` e `omarchy-dell5441-autofix` para inspeção direta.
- `dts/`: DTS final e DTB compilado.
- `scripts/`: scripts de build, validação e integração.
- `validation/`: hashes e logs dos fast checks do `omarchy-pkgs`.

## Atualizações sem dor de cabeça

A ISO v3 inclui o pacote `omarchy-dell5441-autofix`, que reaplica
automaticamente as correções depois de qualquer atualização de kernel,
`linux-omarchy-dtbs` ou `alsa-ucm-conf`, e confere diariamente se algo foi
sobrescrito. Detalhes em [`AUTOFIX.md`](AUTOFIX.md).

Verificação rápida:

```bash
omarchy-dell5441-status
```

## Escopo e segurança

Este repositório contém somente artefatos técnicos compartilháveis. Não inclui ISO, imagem de pendrive, firmware proprietário, seriais de hardware, identificadores de volume do Windows, credenciais, chaves ou dados pessoais.
