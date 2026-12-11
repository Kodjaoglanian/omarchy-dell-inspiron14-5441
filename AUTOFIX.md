# Autofix — manter as correções do Dell Inspiron 14 5441 para sempre

O pacote `omarchy-dell5441-autofix` existe para que você possa rodar
`omarchy update` normalmente e **nunca mais precisar lembrar** das correções
deste notebook.

## O que ele protege

Três arquivos que o upstream sobrescreve em atualizações:

1. `/boot/dtbs/linux-omarchy/qcom/x1p42100-dell-inspiron-14-plus-5441.dtb`
   — backlight (`0138`).
2. `/usr/lib/systemd/boot/hwids/aa64/linux-omarchy/x1p42100-dell-inspiron-14-plus-5441.json`
   — CHIDs sem zero à esquerda (o `systemd-stub` remove `0C84` → `C84`,
   `0DM3W1` → `DM3W1`).
3. `/usr/share/alsa/ucm2/Qualcomm/x1e80100/` — perfil de 2 alto-falantes
   (`DELL-Inspiron-14-5441.conf` + `Inspiron14-5441-HiFi.conf`) e o dispatcher
   `x1e80100.conf` ajustado para não mandar o 5441 para o perfil de 4
   alto-falantes do Latitude 7455.

## Como funciona

- **Pacman hook** (`/etc/pacman.d/hooks/80-omarchy-dell5441-autofix.hook`):
  roda depois de qualquer atualização de `linux-omarchy`,
  `linux-omarchy-headers`, `linux-omarchy-dtbs`, `alsa-ucm-conf` ou
  `limine-mkinitcpio-hook`. Ele recompila o DTB a partir dos headers do kernel
  instalado, mescla os CHIDs e reaplica o UCM. Como roda antes do hook
  `90-mkinitcpio-install`, o limine reconstrói as UKIs já com os arquivos
  corrigidos.
- **Timer diário** (`omarchy-dell5441-autofix.timer`): confere se algo foi
  sobrescrito fora do pacman e corrige. Também cobre o caso de uma UKI ter sido
  reconstruída antes da correção.
- **Fallback**: se a compilação do DTB falhar (por exemplo, upstream mudou o
  DTS), usa o DTB conhecido-bom da mesma série de kernel (7.3) e registra no
  log. Em séries novas, tenta novamente a compilação.
- **Log**: `/var/log/omarchy-dell5441-autofix.log`.

## Verificar

```bash
omarchy-dell5441-status
```

Saída esperada: `backlight DTB : OK`, `stripped CHIDs : OK`,
`2-speaker UCM : OK`, `timer : enabled`.

## Desativar (não recomendado)

```bash
sudo systemctl disable --now omarchy-dell5441-autofix.timer
sudo rm /etc/pacman.d/hooks/80-omarchy-dell5441-autofix.hook
```

Sem isso, a próxima atualização de `linux-omarchy-dtbs` pode reverter as
correções e o loop no logo Dell pode voltar.

## Por que isso é necessário

As correções ainda não estão nos pacotes oficiais. Quando os PRs em
`UPSTREAM.md` forem aceitos, este pacote pode ser removido.
