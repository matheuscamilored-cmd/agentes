# ULISSES · Base viva de 28/12/2026

Base do `ULISSES_v1_4.md` (a de 26/11/2026 inteira, mais a parte G, do motor leve, e as linhas dele na parte E). Fatos que mudam: os navegadores de cada lugar onde o Matheus trabalha, a ferramenta de fora que inspirou o agente e por que ela não foi instalada, as portas que já se sabe fechadas e as referências de segurança. Cada item tem a força (**executado**, **lido na fonte**, **de memória**) e a data. **Reconferir até 23/02/2027** (parte F: até 26/02/2027; parte G: até 28/01/2027, porque o Obscura muda a cada duas semanas); item vencido se usa marcado como vencido.

## A. Os navegadores de cada lugar

| # | Lugar | Navegador | O que dá para fazer | Força e data |
| :-- | :---- | :---- | :---- | :---- |
| A1 | Claude Code na nuvem (este ambiente) | Playwright 1.63.0 com o Chromium já instalado (`require('playwright')` funciona de qualquer pasta; não rodar `playwright install`) | O `navegar.mjs` inteiro: retrato, roteiro, prints, arquivos | **Executado** em 23/11/2026: `--testar` 23/23; retrato real de `https://github.com/vercel-labs` (193 itens com referência, em 2 segundos) |
| A2 | Mesmo ambiente, rede | Toda saída passa por um proxy com lista de sites permitidos. O Chromium só sai se receber o proxy (`HTTPS_PROXY`); o `navegar.mjs` faz isso sozinho e deixa `127.0.0.1` e `localhost` de fora | Sites da lista abrem; os outros dão `ERR_TUNNEL_CONNECTION_FAILED` ou 403 do proxy | **Executado** em 23/11/2026: sem o proxy, `example.com` deu `ERR_TUNNEL_CONNECTION_FAILED`; com o proxy, `github.com` abriu; `example.com` e `wikipedia.org` continuaram fechados (403 do proxy, regra do ambiente) |
| A3 | Regra para a rede fechada | Porta fechada pela rede **não se arromba**: nada de desligar a verificação de certificado, tirar o proxy, trocar de endereço para fugir da regra ou repetir o pedido que deu 403. Diz-se "porta fechada pela rede deste ambiente" e oferece-se outro degrau (aplicativo no computador ou Claude in Chrome) | | Regra do ambiente, **lida** em 23/11/2026 |
| A4 | Aplicativo Claude no computador | Navegador próprio do aplicativo (ferramentas `Claude_Browser`: abrir, ler a página, procurar elemento, clicar, digitar, ler o console e a rede) com perfil que guarda os logins que o Matheus fizer nele; pede acesso por site | Ler e agir em sites com a conta dele, sem o script | **Lido** na lista de ferramentas da sessão em 23/11/2026; não executado nesta versão |
| A5 | Claude in Chrome | Extensão no Chrome do Matheus, com as abas e as contas dele; pede permissão por site na própria extensão | O mesmo, no navegador do dia a dia dele | **Lido** na lista de ferramentas da sessão em 23/11/2026; não executado nesta versão |
| A6 | Computador do Matheus (Windows), script | Node + Playwright (o kit do TESEU instala; `TESEU/kit/package.json` pede o Playwright 1.56.1) | O `navegar.mjs` com `--mostrar` (janela aberta) e o `entrar` para ele fazer o login | **De memória** (kit do TESEU); o `navegar.mjs` procura o Playwright na pasta do script, na pasta atual e no Node global |

## B. A skill de fora que inspirou o ULISSES

| # | Item | Valor |
| :-- | :---- | :---- |
| B1 | Nome e fonte | *agent-browser*, da Vercel Labs, repositório `vercel-labs/agent-browser` (cerca de 1,4 milhão de usos no ranking que o Matheus mandou em 23/11/2026) |
| B2 | Commit lido | `0a923358ea989d7602f0d06507ad3447c62ffe9b` (23/11/2026), em quarentena, sem instalar e sem executar nada |
| B3 | Veredito do DIÓGENES | **THOMAS** (0 crítico, 1 alto, 1 info): `allowed-tools: Bash(agent-browser:*)` libera o comando sem perguntar. Manifesto sha256 `12483d211ae0c0699fc554ac817fd6646ee3df518f4f2de18720a96e74d1fe45` |
| B4 | O que a leitura mostrou | O SKILL.md é um ponteiro: manda rodar o programa instalado para receber as instruções de cada versão (o texto que guia o agente muda sem ninguém ler) e pede para ser preferido "sobre qualquer ferramenta de navegador embutida". O programa é um binário de linha de comando que precisa ser instalado à parte |
| B5 | Por que não instalar | O Matheus já tem navegador nos três lugares (parte A); a skill traria um programa de fora com instrução que muda sozinha e liberado sem perguntar. Pelo DIÓGENES 11.7, ficou a ideia, reescrita do zero na casa: retrato com referências curtas, laço retrato → ação → retrato, esperar por condição, estado de login guardado |
| B6 | Crédito | Nota de calibragem da v1.0 do ULISSES e esta parte B |

## C. Portas fechadas conhecidas

| # | Site | O que se sabe | Força e data |
| :-- | :---- | :---- | :---- |
| C1 | Sites fora da lista de rede do ambiente na nuvem | Fecham com 403 do proxy; usar o aplicativo no computador ou o Claude in Chrome | **Executado** em 23/11/2026 |
| C2 | Lojas grandes (Shopee, Mercado Livre, Amazon) | Costumam ter proteção contra robô, pedir login para ver detalhes e proibir coleta automática nos termos; leitura pontual como uma pessoa faria, volume só com o MURDOCK | **De memória**; reconferir o termo antes de qualquer rotina de volume |
| C3 | Central de ajuda do Mercado Livre e do Meta | Páginas montadas por script, às vezes vazias para leitor simples; o navegador resolve o que a leitura simples não resolve | **De memória** (DIÓGENES e ARGOS já trombaram com isso) |
| C4 | Login com código no celular ou no e-mail | Sempre pela pessoa (inegociável 3); o `entrar` abre a janela e espera | Regra da casa |

## D. Referências de segurança

| # | Referência | Uso no ULISSES | Força |
| :-- | :---- | :---- | :---- |
| D1 | A "tríade letal" (dado privado + conteúdo de fora + canal de saída na mesma conversa) | Por que os domínios ficam fechados e por que dado do Matheus só sai com OK | **De memória**; também na base do DIÓGENES (parte C) |
| D2 | Ordem escondida em página ("prompt injection" indireta) | Inegociável 1, `procurarSereias` em `guarda.mjs`, conteúdo sempre dentro de `<conteudo_externo>` | **De memória**; regras escritas e testadas no `--testar` |
| D3 | Guarda do TESEU (`TESEU/kit/lib/guarda.mjs`) | Base da guarda do ULISSES; mudança numa é avisada à outra no mesmo dia | **Lido** em 23/11/2026 |
| D4 | Thomas, seção 19.1 (skills e ferramentas de fora) | Toda ferramenta de navegador de fora passa pelo DIÓGENES e pelo Thomas | **Lido** em 23/11/2026 (Thomas v6.40) |

## E. Versões das ferramentas

| Ferramenta | Versão | Onde |
| :---- | :---- | :---- |
| Playwright | 1.63.0 (nuvem); 1.56.1 (kit do TESEU) | Parte A |
| Node | o da nuvem e o do kit do TESEU | |
| `navegar.mjs` | 1.1 (28/12/2026), 41 conferências no `--testar` com o Obscura instalado, 30 sem ele | `ULISSES/scripts/` |
| Obscura (motor leve) | 0.3.0, presa pelo SHA-256 em `scripts/lib/motor_leve.mjs` | Parte G |
| `mesa.mjs` | 1.0 (26/11/2026), 40 conferências no `--testar` (com um agent-desktop falso) | `ULISSES/scripts/` |
| agent-desktop | 1.3.1 lida pelo Thomas (commit `ce2ddf0`, 23/11/2026); a instalada no PC do Matheus **a confirmar** (`mesa.mjs estado`) | Parte F |

## F. A mesa: programas do computador (desde a v1.3)

| # | Item | Valor | Força e data |
| :-- | :---- | :---- | :---- |
| F1 | O motor | *agent-desktop*, da Vercel Labs (`vercel-labs/agent-desktop`, Apache-2.0). Lê a árvore de acessibilidade de um programa (UI Automation no Windows) e age por referência (`@s8f3k2p9:e3`). Sem modelo de IA dentro, sem rede (só `127.0.0.1`), sem telemetria, sem atualização automática | **Lido na fonte** (commit `ce2ddf0`, versão 1.3.1) em 26/11/2026 |
| F2 | Como chegou | O Matheus instalou direto no PC, antes da triagem do DIÓGENES e da leitura do Thomas (revisão das coisas de fora, item 9). As duas foram feitas depois, em 26/11/2026 | **Lido** na revisão |
| F3 | Veredito do DIÓGENES | Skills oficiais `agent-desktop` (4 altos, manifesto `2aa7441fec1d5338…`) e `agent-desktop-windows` (2 altos, manifesto `48a35b9dcd540244…`): **THOMAS**; os altos são falsos positivos (`~/` é a pasta de estado do programa; "silently" descreve falha). Não instalar as skills: o ULISSES é a casa | **Executado** em 26/11/2026 |
| F4 | Veredito do Thomas | Pode ficar instalado com 6 ajustes e só o ULISSES usa, pela `mesa.mjs`: `THOMAS/auditorias/agent-desktop/LEITURA_AGENT_DESKTOP_2026_11_26.md` | **Lido** em 26/11/2026 |
| F5 | O que é diferente no Windows | `type`, `right-click`, `double-click`, `focus` e `press` precisam de `--headed` (teclado e mouse de verdade; `press` cai na janela da frente). Escrever sem o teclado físico é `set-value` (a `mesa.mjs` usa por padrão). Janela minimizada não responde: `restore` antes. Programa em Chromium ou Electron demora a mostrar a árvore: retrato de novo com mais tempo | **Lido** na skill do Windows, 26/11/2026 |
| F6 | Botões gêmeos | No Windows uma referência só age quando o elemento é único na janela; botões iguais em cada linha ("Excluir") voltam `AMBIGUOUS_TARGET` e nada acontece. A saída honesta é a ação por outro caminho (filtrar a lista até sobrar uma linha), nunca o clique por coordenada | **Lido**, 26/11/2026 |
| F7 | Tentar de novo | Só quando o resultado diz `retry: safe` (nada foi entregue). Qualquer outro: ler o estado de novo (retrato) e decidir; repetir pode clicar ou enviar duas vezes | **Lido**, 26/11/2026 |
| F8 | Ajustes no PC (o Matheus faz) | (1) `agent-desktop version` e mandar a versão; (2) conferir o arquivo (`gh attestation verify` ou o SHA-256 do `checksums.txt`); (3) negar a chamada direta no Claude Code (`Bash(agent-desktop:*)`); (4) sem servidor MCP; (5) sem a skill `jev-desktop` nem as oficiais; (6) apagar `.agent-desktop\sessions` e `.ulisses\mesa` depois de pedido com dado de cliente | **A confirmar** com o Matheus |
| F9 | Ainda não visto | Nenhum programa de verdade foi lido ou tocado pela mesa; o formato da saída do `find` (`achar`) foi escrito pela documentação, sem rodar | **A conferir** no primeiro uso |

## G. O motor leve: Obscura (desde a v1.4)

| # | Item | Valor | Força e data |
| :-- | :---- | :---- | :---- |
| G1 | O que é | Navegador sem tela, em Rust, para agentes (`h4ckf0r0day/obscura`, Apache-2.0). Roda o JavaScript da página e fala o protocolo do Chrome, então o Playwright o comanda. Nasceu em abril de 2026; 36,9 mil estrelas em 22/11/2026 | **Lido na fonte** em 28/12/2026 |
| G2 | O que o projeto promete | 30 MB de memória e página em 51 a 84 ms, contra 500 a 800 ms do Chrome | **Lido** no README; não se repetiu no nosso uso (G3) |
| G3 | O que medimos | 12 páginas ao mesmo tempo, duas rodadas: 343 e 363 MB em 12,0 s, contra 1.078 e 949 MB em 8,4 e 8,6 s do Chromium. Uma página: tempo parecido | **Executado** na nuvem em 28/12/2026 |
| G4 | O retrato | Mesma quantidade de itens do Chromium em 7 páginas públicas (Commons 290, Playwright no GitHub 269, Django no GitHub 210, NumPy 117, requests 99, Node.js 66, Marmiteca 31), depois do contorno da G5 | **Executado** em 28/12/2026 |
| G5 | Defeito contornado | Link em linha com imagem, ícone ou bloco dentro é medido como 0x0. O retrato usa `checkVisibility` no motor leve, e o clique vai pelo elemento | **Executado** em 28/12/2026, com página de teste |
| G6 | Onde ele falha | O Linktor (Next.js) quebra depois de carregar: 10 de 10 tentativas. Na página inicial da Igreja, 10 de 35 links não aparecem. O desenho sai errado em fundo com transparência (Marmiteca) | **Executado** em 28/12/2026 |
| G7 | Instalar no Windows | Baixar `obscura-x86_64-windows.zip` da release v0.3.0 (SHA-256 `953de759aef7839876a03423cd905d64ad79a334be28bce4bc1cec642acea579`) e extrair em `%USERPROFILE%\.ulisses\obscura\`, com as DLLs junto | Arquivo **conferido** em 28/12/2026; não executado no Windows |
| G8 | Instalar no Linux ou na nuvem | Baixar `obscura-x86_64-linux.tar.gz` da mesma release (SHA-256 `ec768f4ebe0148c32985e62114397a86974691e9f0364d14b24057aab4df1bdd`) e extrair em `~/.ulisses/obscura/`. Outro lugar: variável `ULISSES_OBSCURA` com o caminho do executável | **Executado** em 28/12/2026 |
| G9 | Veredito do Thomas | Só leitura de página pública, sem conta: `THOMAS/auditorias/obscura/LEITURA_OBSCURA_2026_12_28.md` | **Lido** em 28/12/2026 |
