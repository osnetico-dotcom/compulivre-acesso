# Compu Livre Acesso

Cliente de acesso remoto da **Compu Livre**, baseado no [RustDesk](https://github.com/rustdesk/rustdesk) (AGPL-3.0).

O instalador já sai configurado para o servidor da Compu Livre:

| Item | Valor |
|---|---|
| Servidor ID / Relay | `acesso.compulivre.com.br` |
| Chave pública | `oTYUVIdoWh5vUzrTC8s9f7ahGv8SjAzrMh6PbNE6yyg=` |

## Como gerar um novo instalador

1. Na aba **Actions**, abra **Gerar instalador Windows (Compu Livre Acesso)**.
2. Clique em **Run workflow**. Leva cerca de 1 hora.
3. Quando terminar, o arquivo `CompuLivreAcesso-<versão>-x64.exe` aparece em **Releases** (e como artefato da execução).

## O que fica onde

- `marca/marca.json`: nome do app, empresa, servidor e chave pública.
- `marca/logo.png`: logo completo, usado no cabeçalho do programa.
- `marca/icone.png`: símbolo (as gotas) usado nos ícones. Ideal: quadrado, 256 px ou mais.
- `scripts/aplicar_marca.py`: aplica nome, servidor, chave e ícones ao código do RustDesk.
- `.github/workflows/build-windows.yml`: baixa o RustDesk na versão fixada, aplica a marca e compila.

Para atualizar a versão do RustDesk, mude `RUSTDESK_TAG` e `VERSION` no workflow (confira antes se as variáveis de build do upstream mudaram).

## Licença

Este projeto modifica o RustDesk e é distribuído sob a **GNU AGPL-3.0**, a mesma licença do original.
O código-fonte das modificações está neste repositório. "RustDesk" é marca dos seus respectivos donos;
este produto não é afiliado ao projeto RustDesk.
