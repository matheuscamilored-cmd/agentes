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
