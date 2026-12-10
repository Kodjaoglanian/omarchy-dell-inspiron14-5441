# Scripts

Os scripts usam variáveis de ambiente e não dependem de caminhos ou nomes de usuário desta máquina.

## `apply-to-omarchy-pkgs.sh`

Aplica os dois diffs em um clone limpo do `omarchy-pkgs`, normaliza os patches novos para LF e mostra os `b2sums`.

Uso:

```bash
./apply-to-omarchy-pkgs.sh /caminho/para/omarchy-pkgs
```

## `make-dell5441-dts-patch.py`

Gera o DTS experimental e os patches `0138`/`0139` a partir do DTS original do kernel.

Requer:

- `WORKSPACE` apontando para a raiz do workspace;
- árvore extraída em `analysis/headers-tree/usr/src/linux-omarchy`;
- clone do `omarchy-pkgs` em `omarchy-pkgs`.

## `test-compile-dell5441-dts.sh`

Compila o DTS experimental com o `dtc` da árvore do kernel.

Requer:

- `KERNEL_TREE`;
- `EXPERIMENTAL_DTS`.

## `integrate-dtbs-patches.py`

Insere os patches `0138`/`0139` e seus `b2sums` no `PKGBUILD` do pacote.

Requer `PKG` apontando para `pkgbuilds/linux-omarchy-dtbs`.

## `prepare-package-bundle.sh`

Copia os pacotes gerados e cria o `SHA256SUMS` aceito pelo `omarchy-iso-make`.

Variáveis opcionais: `WORKSPACE`, `SRC`, `BUNDLE`.

## `build-iso-wsl.sh`

Executa o builder oficial no modo Snapdragon. Requer `WORKSPACE` com os clones `omarchy`, `omarchy-pkgs` e `omarchy-iso` e o bundle de pacotes.

## `verify-hwids-bin.py`

Confere se os dez hwids estão presentes em `hwids.bin` em little-endian.

Uso:

```bash
python3 verify-hwids-bin.py /caminho/para/hwids.bin
```
