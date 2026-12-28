# Obscura · leitura de segurança antes de entrar no ULISSES

*Thomas, 28/12/2026. Procedimento Incorporar (DIÓGENES, seção 11.9), pedido do Matheus: "Pesquisa a respeito do navegador obscura (...) veja se conseguimos trazer ele para nossa base de ferramentas".*

*O que foi visto: `h4ckf0r0day/obscura`, licença Apache-2.0, versão 0.3.0 (pacotes de 27/12/2026), código do ramo principal no commit `6dacad9` (a release é o `3714d27`). Li o README, o `SECURITY.md`, os guias de MCP, Playwright, variáveis de ambiente e a visão da arquitetura, o fluxo de release e a skill oficial; procurei no código por telemetria, atualização automática, programas chamados e endereços de fora. Rodei o executável do Linux na nuvem, sem conta nenhuma. **Não li o código inteiro linha a linha e não rodei o executável do Windows** (só conferi o arquivo).*

## Em uma linha

**Pode entrar, só como motor de leitura do ULISSES, em página pública e sem conta. Não substitui o Chromium.**

## Achados

| # | Nível | O que acontece | O que fazemos |
| :-- | :---- | :---- | :---- |
| 1 | Alta | **Não achei caixa de areia em volta do JavaScript das páginas.** O Chromium isola cada página num processo com poucos poderes; o Obscura roda a página dentro do próprio programa, e a documentação só fala de caixa de areia para o WebGL. Uma falha no motor daria à página os poderes de quem abriu o programa. | Nunca com conta logada, escrita, login ou download: o `motor_leve.mjs` recusa antes de abrir. O programa recebe só o mínimo do ambiente, sem chave nem token da sessão. |
| 2 | Média | **Projeto novo e rápido.** Nasceu em abril de 2026, lança versão a cada duas semanas em média, e a 0.3.0 tinha um dia nesta leitura. | Versão presa pelo SHA-256 do executável dentro do código. Arquivo diferente não abre. Versão nova só depois de relida. |
| 3 | Média | **A origem do executável não tem atestação.** A release traz o `SHA256SUMS`, que prova que o arquivo chegou inteiro, mas não quem o fez. | Os pacotes do Linux e do Windows bateram com o `SHA256SUMS`. Fica registrado que a prova para aí. |
| 4 | Média | **Ele se apresenta como outro navegador.** Mesmo sem o modo furtivo, o Obscura no Linux diz ser um Chrome no Windows. O modo furtivo (`--stealth`) existe para enganar proteção contra robô. | A casa não finge ser pessoa (ULISSES, inegociável 4). O motor leve se apresenta como "ULISSES; navegador automatico" e nunca liga o `--stealth`, nem usa o pacote `-stealth`. |
| 5 | Média | **Servidor MCP próprio**, com cerca de 30 ferramentas, inclusive rodar código na página, sem a nossa guarda. | Não registrar. Quem usa é o ULISSES, pelo `navegar.mjs`. |
| 6 | Baixa | **Busca na web por serviço de fora** (`api.keenable.ai`) no servidor MCP, desligada por padrão. | Não ligar. |
| 7 | Info | **A skill oficial** deu THOMAS na varredura do DIÓGENES (5 altos, todos o endereço `example.com` dos exemplos; manifesto `45d0e19d…`). Ela manda usar o modo furtivo como recurso principal. | Não instalar. |

## O que passou no teste (executado em 28/12/2026)

- Rede interna fechada por padrão: `127.0.0.1`, `localhost`, `169.254.169.254` e `file://` recusados, pelo endereço e por `fetch` da página.
- Uma página não leu a outra: `fetch`, `XMLHttpRequest` e quadro (`iframe`) de outro endereço barrados.
- Certificado falso recusado. Cookies separados entre contextos.
- A guarda do ULISSES segurou os POST por `fetch`, `XMLHttpRequest`, trabalhador (`Worker`) e formulário em quadro. O `sendBeacon` não chegou ao servidor.
- Sem telemetria nem atualização automática encontradas na busca pelo código.

## Quando reler

Versão nova do Obscura, pedido para usar com conta, ou caixa de areia anunciada pelo projeto (aí o achado 1 muda).
