# agent-desktop · leitura de segurança do que já foi instalado

*Thomas, 26/11/2026. Segui o procedimento Incorporar (DIÓGENES v1.2, seção 11.9) e a régua de programa local dos arquivos da Cloudflare (`THOMAS/auditoria/DESKTOP-MOBILE-AND-LOCAL-IPC.md`, MIT). É o item 9 do plano da revisão das coisas de fora (`agentes/revisao-coisas-de-fora/REVISAO_COISAS_DE_FORA_v1_0.md`, na pasta do projeto), que o Matheus mandou rodar ("as três, em sequência", 26/11/2026). O programa já estava instalado no PC dele, a pedido dele, sem esta leitura nem a triagem do DIÓGENES. Esta leitura fecha essa falta e dá ao programa um dono, o ULISSES v1.3.*

*O que li: `vercel-labs/agent-desktop`, licença Apache-2.0, commit `ce2ddf0` (23/11/2026), versão 1.3.1. Ficou em quarentena: cópia rasa, nada rodado, nada instalado aqui. Li a estrutura inteira e os arquivos que decidem:*
- *o README, o `SECURITY.md` e o `CHANGELOG.md`;*
- *o instalador do npm (`npm/scripts/postinstall.js`, `npm/lib/`) e o fluxo de release (`release.yml`, com a atestação de proveniência);*
- *nos fontes em Rust, a rede (só `cdp_endpoint.rs`, em `127.0.0.1`), a pasta de estado (`storage/state_root.rs`), o rastro (`trace_sanitize.rs`), o `launch` com `--cdp` e o `sandbox`;*
- *as 6 skills da pasta `skills/`.*

*Não li linha a linha os adaptadores de cada sistema (UI Automation no Windows, AX no macOS, AT-SPI no Linux) nem a biblioteca C.*

## Em uma linha

**Pode ficar instalado, com 6 ajustes, e só o ULISSES o usa, pela `mesa.mjs`.**

É um programa sério:
- não tem rede (só `127.0.0.1`), telemetria nem atualização automática;
- age sem tomar o mouse por padrão;
- recusa os atalhos perigosos e o fechamento de processo do sistema;
- esconde o texto de campo de senha.

O risco não está num defeito. Está no poder que ele tem: ele mexe em **qualquer programa aberto, com os mesmos poderes do Matheus**. Por isso quem o usa precisa de uma guarda em código, e quem chama precisa passar por ela.

## O que é

Ele lê a árvore de acessibilidade de um programa do computador e a devolve em JSON, com uma referência para cada elemento (`@s8f3k2p9:e3`). Com a referência, dá para clicar, escrever, marcar e escolher. Funciona no Windows pela UI Automation, no macOS e no Linux.

Não tem modelo de IA dentro: o laço "ler, agir, ler de novo" fica com o agente que chama. São 57 comandos, e há também um servidor MCP e uma biblioteca C.

## Achados

| # | Nível | O que acontece | O que fazemos |
| :-- | :---- | :---- | :---- |
| 1 | Alta (pelo poder, não por defeito) | **Ele mexe em qualquer janela do mesmo nível de permissão do Matheus.** Isso inclui o WhatsApp do computador, o e-mail, o ERP, o painel da loja e o banco, se estiver aberto. Quem chama o programa tem a mão do Matheus no PC. | Só o ULISSES usa, e sempre pela `ULISSES/scripts/mesa.mjs`. Ela abre apenas os programas que o pedido lista, nunca navegador, terminal, banco, cofre de senha ou painel do sistema, nem com OK. Botão com palavra perigosa precisa do OK escrito. Campo de senha, nunca. No Claude Code do PC, negar a chamada direta: `"permissions": {"deny": ["Bash(agent-desktop:*)", "Bash(agent-desktop.exe:*)"]}` nas configurações do usuário. Assim a guarda vira barreira de verdade, e não só texto. |
| 2 | Média | **No Windows, o programa sai sem assinatura.** A skill do Windows diz isso ("ships unsigned on Windows"). O npm confere o SHA-256 contra o `checksums.txt` da mesma release, o que prova que o arquivo chegou inteiro, mas não prova quem o fez. Quem prova a origem é a atestação de proveniência do GitHub (`release.yml`, `attest-build-provenance`). | Conferir a versão instalada (`agent-desktop version`) e o arquivo com `gh attestation verify <arquivo> --repo vercel-labs/agent-desktop`, ou o SHA-256 contra o `checksums.txt` da release da versão. Atualizar só à mão, depois que a casa reler a versão nova. A `mesa.mjs estado` avisa quando a versão é diferente da 1.3.1 lida. |
| 3 | Média | **O que está na tela vai para o disco e para a conversa.** Retrato, print, área de transferência e rastro (`trace`) carregam o conteúdo da tela, que pode ter cliente, valor ou senha à vista. A pasta de estado (`%USERPROFILE%\.agent-desktop`) guarda as sessões e os rastros. | A `mesa.mjs` faz cinco coisas: (1) não chama o rastro nem a área de transferência; (2) grava o print só fora de repositório; (3) troca e-mail, CPF, telefone e número longo por marcas no retrato; (4) esconde o valor de campo de senha; (5) não guarda o texto digitado no registro, só o tamanho. Ao fim de pedido com dado de cliente, apagar `%USERPROFILE%\.agent-desktop\sessions` e `%USERPROFILE%\.ulisses\mesa`. |
| 4 | Média | **Teclado e mouse de verdade.** No Windows, `type`, `right-click`, `double-click`, `focus` e `press` precisam de `--headed` e usam o teclado e o mouse físicos. O `press` cai na janela da frente: se o Matheus estiver digitando em outra janela, a tecla vai para lá. | O padrão é sem teclado físico: escrever usa `set-value`, que vai direto ao campo. O `--headed` só entra com `teclado_fisico` e o OK nas regras do pedido, e com o Matheus sabendo que não deve mexer no PC durante. Enter, Delete e Ctrl+S precisam de OK próprio; Alt+F4, Win+R e outros atalhos do sistema, nunca. A mesa nunca passa `--force`. |
| 5 | Média | **`launch --cdp` abre a porta de depuração** de um programa feito em Chromium ou Electron (como o WhatsApp do computador e o Slack) em `127.0.0.1`. Enquanto a porta está aberta, qualquer programa do PC pode comandar esse aplicativo com a sessão do Matheus. | A `mesa.mjs abrir` chama só `launch <programa>`, nunca com `--cdp`, `--arg` ou `--env`. |
| 6 | Baixa | **Servidor MCP** (`agent-desktop mcp`): entrega os 57 comandos como ferramentas, sem guarda, a quem o registrar. | Não registrar. Se estiver registrado no Claude Code ou no aplicativo, tirar (`claude mcp list`). Fica na prateleira, com o gatilho "a guarda precisar morar no servidor", e aí passa por aqui de novo. |
| 7 | Baixa | **A skill `jev-desktop`** (no repositório, fora do pacote npm) manda a árvore da tela para um serviço de fora com chave (`TYPESAFE_API_KEY`). | Não usar: o conteúdo da tela do Matheus não sai do PC para um terceiro. |
| 8 | Info | **As skills oficiais** passaram pela varredura do DIÓGENES (`buscar_skills.py conferir`), com veredito THOMAS. A `agent-desktop` teve 4 achados altos e o manifesto `2aa7441f…`; a `agent-desktop-windows` teve 2 altos e o manifesto `48a35b9d…`. Li cada linha marcada e todos são falsos positivos. O `~/` é a pasta de estado do próprio programa, e "silently" descreve uma falha ("quebram em silêncio"), não uma ordem escondida. | O conteúdo é bom e foi lido como referência. Não instalar como skill: o ULISSES v1.3 é a casa, em português, com a guarda. As regras boas entraram nele: tentar de novo só quando `retry` é `safe`, nunca usar `--headed` para sair de uma falha, e tirar retrato novo depois de cada ação. |

## O que está bom (conferido no código ou na documentação da versão)

- **Sem rede.** A única conexão é com `127.0.0.1`, para achar a porta da CDP quando alguém pede `--cdp`. Não tem telemetria (a palavra no código é registro interno de leitura) nem atualização automática.
- **Ação sem mouse por padrão.** O `--headed` é pedido explícito, e a própria skill manda usar só quando a pessoa permite entrada física.
- **Atalhos do sistema.** `alt+f4`, `win+l`, `win+d`, `alt+tab`, `win+r`, `win+x`, `win+e` e `ctrl+shift+esc` são recusados sem `--force`. Fechar processo protegido do sistema dá `INVALID_ARGS`.
- **Texto e senha.** O texto vai por `--stdin`, fora dos argumentos do processo. O campo de senha volta com o texto escondido, e o rastro apaga os campos sensíveis.
- **Pasta de estado.** Ela é conferida pelo dono do processo, para não aceitar uma pasta plantada por outro usuário.
- **Referências.** Uma referência só age quando o elemento é único na janela. Botões gêmeos ("Excluir" em cada linha) são recusados com `AMBIGUOUS_TARGET`, e nada chega ao programa, o que evita clicar na linha errada.
- **Instalação pelo npm.** O npm traz o binário junto. Quando precisa baixar, confere o SHA-256 e a lista exata de arquivos do pacote.

## O modo mesa (o que a casa somou)

`ULISSES/scripts/mesa.mjs` (escrito na casa; do agent-desktop só a interface foi lida) é a única porta para o programa. O `--testar` roda 40 conferências com um agent-desktop falso, e todas passam.

O que ela faz:
- **Regras do pedido.** Lê o arquivo de regras (`programas` e `seguranca`, com o `ok_do_matheus` escrito) e não trabalha sem ele.
- **Programas.** Barra o programa fora do pedido e os fechados (navegador, terminal, banco, cofre e sistema), mesmo listados e com OK.
- **Palavras perigosas.** Barra botão com palavra perigosa (as do navegador, mais as de programa: instalar, formatar, substituir, emitir, transmitir...), botão sem nome e campo de senha.
- **Texto.** Escreve por `--stdin`. Recusa texto com quebra de linha sem o OK do Enter e texto com cara de cartão ou senha.
- **Retrato.** Devolve um retrato curto em português, dentro de `<conteudo_externo>`, com a sereia cortada, os dados pessoais mascarados e a conta de tokens contra o JSON.
- **Registro.** Guarda tudo em `~/.ulisses/mesa/registro.jsonl`, sem o texto digitado.
- **Versão.** Avisa quando a versão instalada não é a que eu li.

**A guarda reduz o risco, não o zera.** Ela só vale quando a chamada passa por ela. Por isso o ajuste 1 nega a chamada direta, e o ULISSES continua pedindo o OK imediatamente antes de toda ação com efeito no mundo.

## Ajustes no PC (o Matheus faz, uma vez)

1. No PowerShell, rodar `agent-desktop version` e me mandar a versão. Se não for a 1.3.1, eu leio o que mudou antes de qualquer pedido com conta de verdade.
2. Conferir o arquivo: `gh attestation verify` (com o GitHub CLI) ou o SHA-256 contra o `checksums.txt` da release dessa versão.
3. Nas configurações do usuário do Claude Code (`%USERPROFILE%\.claude\settings.json`), negar a chamada direta: `"permissions": {"deny": ["Bash(agent-desktop:*)", "Bash(agent-desktop.exe:*)"]}`. A `mesa.mjs` chama o programa por dentro, então segue funcionando.
4. Não registrar o servidor MCP do agent-desktop. Se estiver registrado, tirar.
5. Não usar a skill `jev-desktop`, nem instalar as skills oficiais: quem usa o programa é o ULISSES.
6. Ao fim de um pedido com dado de cliente na tela, apagar `%USERPROFILE%\.agent-desktop\sessions` e `%USERPROFILE%\.ulisses\mesa`.

## Incorporar (DIÓGENES 11.9)

| Peça | Útil para nós? | Risco | Licença | Como trazer | Melhoria | Dono na casa | Placar |
| :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- |
| O programa (ler e agir em programa do PC) | sim: ERP, planilha, programa da impressora, nota fiscal sem API | achados 1 a 5 | Apache-2.0 | d: já instalado; recriar seria desperdício (Rust nativo para três sistemas) | só pela `mesa.mjs`, com os 6 ajustes | ULISSES | não rodou com programa de verdade |
| O laço e as regras das skills oficiais | sim | nenhum | Apache-2.0 | a: as regras viram texto do ULISSES (seção 11.1) | em português, com a guarda e o retrato curto | ULISSES | 40 conferências da mesa |
| Servidor MCP | não agora | achado 6 | Apache-2.0 | prateleira | — | Thomas | — |
| `jev-desktop` (resumo da tela por serviço de fora) | não | achado 7 (a tela sai do PC) | Apache-2.0 | não trazer; a ideia de "menos token" já está no retrato curto da mesa | o retrato curto, sem mandar nada para fora | — | — |
| Sandbox (máquina virtual do macOS) | não se aplica (o PC é Windows) | — | Apache-2.0 | — | — | — | — |
| Biblioteca C | não agora | — | Apache-2.0 | prateleira, com o gatilho "um software da casa precisar automatizar um programa do PC" | — | Thomas | — |
