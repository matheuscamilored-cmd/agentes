# Rotinas do ULISSES

Roteiros repetíveis do `navegar.mjs` (seção 14 e 16 do prompt). Cada roteiro é um `.json` sem dado privado:
nada de senha, cookie, estado de login, e-mail, telefone, CPF, dado de cliente ou endereço de painel interno.
O estado de login fica fora do repositório (pasta do Matheus, apagado em 30 dias).

Como rodar: `node ULISSES/scripts/navegar.mjs roteiro ULISSES/rotinas/<nome>.json --saida <pasta>`.

Roteiro que libera escrita (`"permite_escrita": true`) só entra aqui com `ok_do_matheus` preenchido (data e o que
ele aprovou) e depois da leitura do Thomas; a guarda recusa rodar sem isso.

| Rotina | O que faz | Escrita |
| :---- | :---- | :---- |
| `exemplo_conferir_pagina.json` | Abre uma página pública, tira o retrato e o print e guarda o texto do título | Não |
| `exemplo_mesa.json` | Regras do modo mesa (desde a v1.3): só o Bloco de Notas, sem teclado físico, sem nada liberado. Uso: `node ULISSES/scripts/mesa.mjs retrato notepad --regras ULISSES/rotinas/exemplo_mesa.json` | Escreve no campo (`fazer escrever`), nunca salva |

**Regras do modo mesa** (`mesa.mjs`, desde a v1.3): o mesmo jeito do roteiro. `programas` diz o que pode ser lido e tocado
(navegador, terminal, banco, cofre de senha e painel do sistema ficam fora, nem com OK); toda liberação em `seguranca`
(`teclado_fisico`, `palavras_liberadas`, `teclas_liberadas`, `sem_nome_ok`, `fechar_programa`, `dados_pessoais_ok`) só
vale com `ok_do_matheus` escrito (data e o que ele aprovou). O registro e a memória do último retrato ficam em
`%USERPROFILE%\.ulisses\mesa`, fora do repositório.
