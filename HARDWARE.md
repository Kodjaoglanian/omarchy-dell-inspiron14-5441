# Hardware

## Notebook

- Modelo: Dell Inspiron 14 5441
- SoC: Qualcomm Snapdragon X Plus `X1P-42-100`
- Arquitetura: AArch64
- Baseboard SMBIOS: `0DM3W1`
- SKU: `0C84`
- BIOS: Dell `2.17.0`
- Painel: `LGD07a6`
- Áudio Windows: `"Thena 2spk"` (`SUBSYS_10280C84`, 2x WSA884x em `swr0`, WCD9385 em `swr1`/`swr2`, VA DMIC0/DMIC1)
- Compatible do DTS: `dell,purwa-inspiron-14-plus-5441`

## CHIDs reais do `systemd-stub` (sem zeros à esquerda)

O `systemd-stub` remove zeros à esquerda dos campos SMBIOS (`0C84` → `C84`, `0DM3W1` → `DM3W1`, `0DGG6Y` → `DGG6Y`) antes de calcular os CHIDs.

### Variante `0DM3W1` (`LGD07a6`, report `a1c78b83`)

- CHID-3: `d99b548c-4145-5ef9-af27-3dff731f8512`
- CHID-6: `8afa7d9f-3f01-582d-a186-7bd542298f91`
- CHID-8: `8c278044-0423-535d-91fb-b9f737c3773a`
- CHID-10: `0f494011-e802-510e-8134-d6770c153adf`
- CHID-13: `9b94097c-d6cc-59e7-92fd-130660332f95`

### Variante `0DGG6Y` (CSOT, report `c4e26892`)

- CHID-3: `0f0af504-ffe8-5467-8bb6-1f9264c0dd0f`
- CHID-6: `3e6ea0af-af3b-5d85-b760-63adf6355e75`
- CHID-8: `c4327e0d-24d9-5f4f-bda7-e6e0f946f34c`
- CHID-10: `adff40e6-76ea-596b-b37f-d4cb9e273222`
- CHID-13: `a9bcfe3f-1727-52c7-a7bf-b0b6087c6d8b`

## Referências públicas

- Hardware report: <https://github.com/turbineBMW/omarchy-hardware-reports/issues/82>
- Hardware report PR: <https://github.com/turbineBMW/omarchy-hardware-reports/pull/83>
- Implementação anterior do Dell 5441: <https://github.com/omacom/omarchy-pkgs/pull/2404>
- Omarchy packages: <https://github.com/omacom/omarchy-pkgs>
- Omarchy runtime: <https://github.com/omacom/omarchy>
- Omarchy ISO builder: <https://github.com/omacom/omarchy-iso>

Números de série, service tag, identificadores de volume e outros dados específicos da máquina não são publicados aqui.
