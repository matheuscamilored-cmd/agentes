# ULISSES · Base viva de 23/11/2026

Base do `ULISSES_v1_0.md`. Fatos que mudam: os navegadores de cada lugar onde o Matheus trabalha, a ferramenta de fora que inspirou o agente e por que ela não foi instalada, as portas que já se sabe fechadas e as referências de segurança. Cada item tem a força (**executado**, **lido na fonte**, **de memória**) e a data. **Reconferir até 23/02/2027**; item vencido se usa marcado como vencido.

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
| `navegar.mjs` | 1.0 (23/11/2026), 25 conferências no `--testar` | `ULISSES/scripts/` |
