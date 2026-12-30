# MACGYVER v1.13 · Ficha, manifesto, mudanças e pontos em aberto

> **Ficha consolidada da v1.13 (2026-12-30).** É a ficha da v1.12 copiada inteira, mais esta seção 0 do topo. O que valia na v1.12 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.12 para a v1.13 (2026-12-30), manifesto e pontos

**Pedido.** Varredura dos aprendizados do projeto (DÉDALO v1.46, seção 15.4), a pedido do Matheus: *"Revisa tudo que a gente já fez aqui, vê o que é interessante subir para os agentes e sobe para os agentes."* (30/12/2026).

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 1.13 e a nota de 30/12/2026. |
| 13.1 | Seção nova: O que já está pago vem antes (desde a v1.13). |

**Manifesto.** `MACGYVER/MACGYVER_v1_13.md` (81418 bytes, 628 linhas, SHA-256 `4d41d24b16884374`), feita a partir de `MACGYVER/MACGYVER_v1_12.md` (79570 bytes, SHA-256 `267ace0c12e98ab0`). Nada apagado.

- *Hipótese desta versão:* pedido de IA nova começa pelo que já é pago.
- *Como vamos saber:* nenhuma chave paga criada quando o passo 2, 3 ou 4 servia.
- *Resultado:* sem dado ainda (30/12/2026).

**Estado.** Estável, não validada (a bateria não rodou de novo; conferência de perda e estrutura por script).

---

# MACGYVER v1.12 · Ficha, manifesto, mudanças e pontos em aberto

> **Ficha consolidada da v1.12 (2026-12-30).** É a ficha da v1.11 copiada inteira, mais esta seção 0 do topo. O que valia antes continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.11 para a v1.12 (2026-12-30), manifesto e pontos

**Pedido.** Nasceu o **ECO** (pasta `ECO/`, agente 50, o estúdio de voz da família: fala em pt-BR com as etiquetas de emoção da casa, voz nova por descrição, troca de voz, dublagem, efeito e música; motor aberto com licença comercial antes do pago, várias tomadas conferidas por número, pessoa real só com a MÍSTICA), a pedido do Matheus (*"cria para mim um agente só de criação de voz, tipo Eleven Labs. E pesquisa, ferramentas, repositórios, tudo que eu consiga chegar o mais próximo possível, se não melhor do que o Eleven Labs faz hoje, aqui dentro."*, 30/12/2026).

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 1.12 e a nota de 30/12/2026. |
| 2 (relação) | Custo em tokens do ECO com o ECO. |

**Manifesto.** `MACGYVER/MACGYVER_v1_12.md` (79570 bytes, 610 linhas, SHA-256 `267ace0c12e98ab0`), feita a partir de `MACGYVER/MACGYVER_v1_11.md` (78751 bytes, SHA-256 `a79f5aad3cecf137`); nada apagado.

**Estado.** Estável, não validada (mudança de fronteira).

---

# MACGYVER v1.11 · Ficha, manifesto, mudanças e pontos em aberto

> **Ficha consolidada da v1.11 (2026-12-29).** É a ficha da v1.10 copiada inteira, mais esta seção 0 do topo. O que valia na v1.10 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.10 para a v1.11 (2026-12-29), manifesto e pontos

**Pedido.** O Matheus pediu a análise do pacote grátis *Roblox AI Skills* (SyphoDev, 18 skills de Roblox para o Claude Code) e, depois do relatório, escolheu "Trazer as 4 ideias" (29/12/2026). Ideias reescritas pela casa, sem copiar texto, com crédito a SyphoDev (youtube.com/@SyphoDev): a licença do pacote deixa usar e mudar, não deixa vender e pede crédito ao compartilhar. Relatório: `avaliacoes/roblox-ai-skills/AVALIACAO_ROBLOX_AI_SKILLS_v1_0.md`.

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 1.11 e a nota de 29/12/2026. |
| 8.1 (nova) | A conta da imagem: reenviada a cada turno, veredito em vez de imagem, cortar antes de ler, nunca imprimir arquivo gerado inteiro, várias perguntas numa chamada, subagente devolve número, no máximo 5 chamadas por print, a escada barata. |

**Conferência.** `DEDALO/scripts/conferir_perda.py MACGYVER/MACGYVER_v1_10.md MACGYVER/MACGYVER_v1_11.md`: só o cabeçalho (a linha da versão) saiu. `DEDALO/scripts/reciprocidade.py`: 0 lacunas.

**Manifesto.** `MACGYVER/MACGYVER_v1_11.md` (78751 bytes, 608 linhas, SHA-256 `a79f5aad3cecf137`), feita a partir de `MACGYVER/MACGYVER_v1_10.md` (76197 bytes, 593 linhas, SHA-256 `18b6632e26d89d24`); a ficha (esta); a skill regerada.

**Pontos em aberto.** Os números (1.700 tokens por print, 430 cortado) são do pacote; medir os nossos pelo `/context` na próxima rodada com print.

**Estado.** Estável, não validada (a bateria não rodou de novo).

---

# MACGYVER v1.10 · Ficha, manifesto, mudanças e pontos em aberto

> **Ficha consolidada da v1.10 (2026-12-21).** É a ficha da v1.9 copiada inteira, mais esta seção 0 do topo. O que valia na v1.9 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.9 para a v1.10 (2026-12-21), manifesto e pontos

**Pedido.** Nasceu o **HEIMDALL** (pasta `HEIMDALL/`, agente 47, confiabilidade dos sistemas), a pedido do Matheus (*"Grafana (...) pesquise a respeito, agregue aos nossos agentes"*, *"deixa como uma das opções de expansão e melhoria para projetos que estão tendo sucesso"* e *"sre google, pesquise a respeito, agregue a nossos agentes"*, 21/12/2026).

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 1.10 e a nota de 21/12/2026. |
| 2 (tabela) | Linha nova: custo em tokens da vigia (HEIMDALL). |

**Manifesto.** `MACGYVER/MACGYVER_v1_10.md` (76197 bytes, 593 linhas, SHA-256 `18b6632e26d89d24`), feita a partir de `MACGYVER/MACGYVER_v1_9.md` (75087 bytes, SHA-256 `1a37af9b4a0b0d69`); nada apagado.

- *Hipótese desta versão:* a vigia pelo MCP do Grafana fica nas ferramentas de leitura e em consultas curtas, com o custo em tokens medido antes de ligar.
- *Como vamos saber:* no primeiro projeto que subir de degrau de confiabilidade, conferindo a entrega contra esta linha.
- *Resultado:* sem dado ainda (nenhum projeto subiu de degrau em 21/12/2026).

**Estado.** Estável, não validada (mudança de fronteira; a bateria não rodou de novo).

---

# MACGYVER v1.9 · Ficha, manifesto, mudanças e pontos em aberto

> **Ficha consolidada da v1.9 (2026-12-21).** É a ficha da v1.8 copiada inteira, mais esta seção 0 do topo. O que valia na v1.8 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.8 para a v1.9 (2026-12-21), manifesto e pontos

**Pedido.** Nasceu o **MORFEU** (pasta `MORFEU/`, agente 45, vídeo com IA no estilo do Higgsfield), a pedido do Matheus: *"quero que você seja capaz de fazer videos tipo os do higgsfild"* (21/12/2026). Esta versão escreve o lado do MACGYVER na fronteira.

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 1.9 e a nota de 21/12/2026. |
| 2.5 (contratos) | Contrato com o MORFEU: só a receita que a tomada usa, a folha de contato antes de quadro solto. |

**Conferência.** `DEDALO/scripts/conferir_perda.py MACGYVER/MACGYVER_v1_8.md MACGYVER/MACGYVER_v1_9.md`: só o cabeçalho (a linha da versão) saiu. `DEDALO/scripts/reciprocidade.py`, com o MORFEU na lista: 0 lacunas.

**Manifesto.** `MACGYVER/MACGYVER_v1_9.md` (75087 bytes, 589 linhas, SHA-256 `1a37af9b4a0b0d69`), feita a partir de `MACGYVER/MACGYVER_v1_8.md` (73917 bytes, 585 linhas, SHA-256 `7d08b9ce28845c8c`); a ficha (esta); a skill regerada. Base e bateria sem mudança.

**Estado.** O mesmo da v1.8 (a mudança é de fronteira; a bateria não rodou de novo).

---

# MACGYVER v1.8 · Ficha, manifesto, mudanças e pontos em aberto

> **Ficha consolidada da v1.8 (2026-11-26).** É a ficha da v1.7 copiada inteira, mais esta seção 0 do topo. O que valia na v1.7 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.7 para a v1.8 (2026-11-26), manifesto e pontos

**Pedido.** Onda 3 da revisão das coisas de fora (`/mnt/project-files/agentes/revisao-coisas-de-fora/REVISAO_COISAS_DE_FORA_v1_0.md`, item 10 do plano: "MACGYVER: mapa e busca da casa (ideias do Graphify e do Claude-Mem), com o placar"), que o Matheus escolheu rodar inteira ("as três, em sequência", 26/11/2026). Régua dele: não descartar nada útil; trazer para dentro o que não é risco, melhorando no jeito da casa (menos token, mais rápido, ou fazendo mais). A primeira passada da revisão tinha descartado os dois por instalarem gancho, servidor ou banco; a ideia de cada um entrou reescrita.

| Seção | Mudança |
| :---- | :---- |
| Linha 3, nota de formato e nota de calibragem | Versão 1.8; o `mapa.py` na nota de formato; nota de 26/11/2026 com o crédito e o placar. |
| 2 (tabela) | Linha nova: mapa da casa, busca em 3 camadas e "o que esta mudança afeta". |
| 2.4 (régua de bolso, item 2) | No repositório dos agentes, procurar primeiro no mapa e abrir só o trecho apontado. |
| 9.1 (verde) | Linha nova: a busca em 3 camadas, com o número do placar. |
| 10.3 (nova) | O mapa da casa: os comandos com o custo de cada um, a ordem de uso, o placar com os dois erros explicados, o que fica de fora de propósito e quando refazer. |
| 14 | O placar da busca em "Onde medir". |
| 15 | Item 13: o mapa é dado, não ordem; o que o script lê e grava; o mapa fora do repositório. |
| 17 | Item 11 da auto-revisão. |
| 23 | Os arquivos novos. |

**Script.** `scripts/mapa.py` novo (29937 bytes, SHA-256 `a90fb6843d3a2b61`), escrito na casa, só com a biblioteca padrão do Python. Ideias, sem código copiado: do **Graphify** (Graphify-Labs/graphify, Apache-2.0), o mapa do código pela árvore de sintaxe, local e sem IA, e o "o que esta mudança afeta"; do **Claude-Mem** (thedotmack/claude-mem, Apache-2.0), a busca em 3 camadas com o custo à vista. O crédito está no cabeçalho do script. `python3 -I MACGYVER/scripts/mapa.py --testar`: 22 conferências, todas passaram (títulos dentro de bloco de código ignorados, fim de cada seção, Python pela árvore de sintaxe com as chamadas, JS e SQL, ligações por caminho e pelo registro das skills, só a maior versão de cada prompt, as 3 camadas, `afeta` por caminho e por nome chamado, o placar, `--atualizar` e a recusa de link e de arquivo fora do repositório).

**Medição no repositório inteiro (26/11/2026).** `indexar`: 1.572 arquivos e 39.731 trechos em 17 s (mapa de 13 MB); com `--atualizar` sobre o mapa anterior, 0,8 s. `buscar`: cerca de 0,7 s por pergunta. `resumo`: ~1 mil tokens para a casa inteira (509 arquivos de texto na maior versão, ~4,3 milhões de tokens).

**Placar** (`dados/placar_mapa_2026_11_26.json`, 1208 bytes, SHA-256 `d1e007e8700dc2ec`: 12 perguntas reais desta semana, cada uma com a seção que responde). **10 de 12** com o trecho certo entre os 3 primeiros. Tokens nas 12: 3 camadas ~15.215; ler o arquivo certo inteiro ~270.859 (**17,8 vezes mais**); "grep e ler tudo o que casou" ~8.604.352 (565,5 vezes mais). Os dois erros: "gancho 3 a 7 palavras" (o esperado era a seção 16.1 do MÉLIÈS, ficou em 5.º; o 1.º foi a função `gancho_ok` do `cortar.py`, que também responde) e "ciclo Método Enxuto hipótese" (o esperado era a seção 15.3 do DÉDALO, ficou em 6.º; vários agentes têm a seção do ciclo, e a dele não se destaca pelas palavras). Os autores do Claude-Mem dizem "cerca de 10 vezes menos token"; o número da casa, medido, é 17,8 vezes contra o arquivo certo.

**Achados no caminho.** (1) A busca levava cerca de 5 s por pergunta: a normalização de acento era refeita em cada linha; com a normalização em ASCII e a memória por arquivo, 0,7 s. (2) As cópias de `skill/` de cada agente apareciam em dobro na lista: saíram da busca. (3) O `afeta` explodia pelo painel e pelo registro das skills, que citam tudo: arquivo citado por mais de 15 outros vira "ponto central" e não é seguido. (4) Um teste esperava o fim errado de uma seção com subseções: o teste foi corrigido (a seção termina onde começa a próxima do mesmo nível; o texto próprio dela, onde começa a primeira subseção).

**Segurança (regras de código do Thomas).** Sem rede, sem subprocesso, sem `eval`: o Python lido passa só pelo `ast.parse` (lê a árvore, não roda). Só lê dentro do repositório dado: pula link simbólico, arquivo acima de 2 MB, binário e as pastas de dependência e de build; na camada 2 e 3, o caminho do mapa é conferido de novo contra a raiz do repositório antes de abrir. Grava só o `mapa.json` pedido. O resumo de cada trecho é texto do próprio arquivo e é tratado como dado (seção 15, item 13). O mapa não vai para o repositório: lista nomes e primeiras linhas de tudo.

**Conferência.** `DEDALO/scripts/conferir_perda.py MACGYVER/MACGYVER_v1_7.md MACGYVER/MACGYVER_v1_8.md`: 4 linhas fora, todas trocadas de propósito pelas versões novas (o cabeçalho, a nota de formato, o item 2 da régua de bolso e a linha dos arquivos da seção 23). O resto da v1.7 está inteiro. `DEDALO/scripts/reciprocidade.py`: 0 lacunas.

**Manifesto.** `MACGYVER/MACGYVER_v1_8.md` (73917 bytes, 586 linhas, SHA-256 `7d08b9ce28845c8c`), feita a partir de `MACGYVER/MACGYVER_v1_7.md` (66968 bytes, 555 linhas, SHA-256 `6134dd9c091177cb`); a ficha (esta); `scripts/mapa.py`; `dados/placar_mapa_2026_11_26.json`; a skill regerada (`_skills/gerar_skill.py macgyver`). Base, preços e bateria sem mudança.

**Estado.** Estável, não validada: a bateria não rodou de novo; o mapa foi medido só neste ambiente e só no repositório dos agentes.

**Ciclo desta versão (DÉDALO 15.3).**
- *Hipótese desta versão:* nas tarefas no repositório dos agentes, procurar no mapa antes de abrir arquivo grande gasta pelo menos 10 vezes menos token de leitura que abrir o arquivo inteiro, sem errar mais o trecho que decide.
- *Como vamos saber:* (1) o placar de novo, com os 12 casos e mais 12 novos da próxima semana (meta: 9 em 10 no top 3, e pelo menos 10 vezes menos token); (2) nas próximas 5 tarefas grandes da casa, quantas vezes a busca achou o trecho certo de primeira e quantas foi preciso abrir o arquivo; (3) se alguma entrega errou por ter lido só o trecho (falha impeditiva, seção 14).
- *Resultado:* placar de 26/11/2026 com 10 de 12 e 17,8 vezes menos token; o uso nas tarefas, sem dado ainda.

**Pontos novos em aberto.** (1) No PC do Matheus: o clone sincronizado em `C:\Users\mathe\Desktop\Projetos ativos\Agentes\` pode ter o mapa num lugar fora do clone (o tempo e o caminho no Windows a medir). (2) A busca é por palavras: perguntas com sinônimos erram; um dicionário curto de sinônimos da casa (gancho e abertura, preço e valor, vídeo e reels) é a próxima melhoria, medida pelo placar. (3) Usar o mapa nos repositórios dos softwares (Lifefit, videomaker) só com o pedido do Matheus: o `indexar` roda igual, testado no videomaker neste ambiente, sem gravar nada lá. (4) A ideia de "lembrar o que a conversa viu" do Claude-Mem fica de fora de propósito (seção 15, item 10); se um dia entrar, passa pelo Thomas.

---

> **Ficha consolidada da v1.7 (2026-11-26).** É a ficha da v1.6 copiada inteira, mais esta seção 0 do topo. O que valia na v1.6 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.6 para a v1.7 (2026-11-26), manifesto e pontos

**Pedido.** O SELDON (agente 41, simulador de público, PR #69) nasceu em 26/11/2026 com a fronteira escrita só do lado dele, porque havia PRs abertos mexendo nos mesmos arquivos. O pedido de arquivos compartilhados dele (`SELDON/SELDON_v1_0_pedido_compartilhados.md`) foi aplicado junto com a onda 1 da revisão das coisas de fora (escolha do Matheus em 26/11/2026). Esta versão escreve o lado do MACGYVER.

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 1.7 e a nota de 26/11/2026. |
| 2 (tabela) | Linha nova do SELDON. |
| 2 (contratos) | Contrato com o SELDON. |

**Conferência.** `DEDALO/scripts/conferir_perda.py MACGYVER/MACGYVER_v1_6.md MACGYVER/MACGYVER_v1_7.md`: só o cabeçalho (a linha da versão) saiu; o resto da versão anterior está inteiro. `DEDALO/scripts/reciprocidade.py`, com o SELDON na lista: MACGYVER sem lacuna.

**Manifesto.** `MACGYVER/MACGYVER_v1_7.md` (66968 bytes, 555 linhas, SHA-256 `6134dd9c091177cb`), feita a partir de `MACGYVER/MACGYVER_v1_6.md` (65960 bytes, 550 linhas, SHA-256 `d27e3d80550cf429`); a ficha (esta); a skill regerada. Base e bateria sem mudança.

**Estado.** Estável, não validada (a bateria não rodou de novo; a mudança é de fronteira).

**Ciclo desta versão (DÉDALO 15.3).**
- *Hipótese desta versão:* quando um pedido pede prever a reação do público (peça, preço, nome, oferta ou ideia), o agente manda o ensaio ao SELDON antes de gastar com o teste real, em vez de supor a reação ou fazer o ensaio sozinho.
- *Como vamos saber:* o primeiro pedido real desse tipo (o agente chamou o SELDON, ou não) e, quando rodar, o nível 3 da bancada no SELDON (`python3 _skills/avaliar.py comportamento seldon`).
- *Resultado:* sem dado ainda (26/11/2026).

**Pontos novos em aberto.** Nenhum além dos do SELDON v1.0 (ficha dele).

---

> **Ficha consolidada da v1.6 (2026-11-26).** É a ficha da v1.5 copiada inteira, mais esta seção 0 do topo.

## 0. O que mudou da v1.5 para a v1.6 (2026-11-26)

**Pedido.** O Matheus, por voz, em 26/11/2026: o DÉDALO como o Jarvis dele em tudo e *"junto dele eu tenho um gerente de custos, que é o MacGyver, que ele sempre vai operar junto com o Dédalo (...) quem vai fazer e como que eu economizo o máximo possível em tokens"*. Par desta versão: DÉDALO v1.35 (seções 5.1 e 5.2). Empilhada em cima da v1.5 da conversa do MCP (ramo `claude/project-thread-c1jvj2`, commit 2682ed5, PR #70), como combinado entre as duas conversas.

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 1.6 e a nota de 26/11/2026. |
| 2 (tabela) | Linha "Quem faz cada pedido do Matheus (modo Jarvis)": DÉDALO decide; o MACGYVER decide o custo por trás. |
| 2.1 | Primeiro item: em todo pedido, no modo Jarvis, só a linha "Como economizar". "Quando não entra" ganha a frase que separa a linha (sempre) do parecer (só nos gatilhos). |
| 2.5 | Contrato com o DÉDALO no modo Jarvis: o MACGYVER não escolhe nem troca o dono; vence o dono, e a linha diz o preço da regra. |
| 2.6 | Versão do DÉDALO citada: v1.35. |
| 2.7 (nova) | A decisão de custo do modo Jarvis, por trás e sem aparecer na resposta (pedido do Matheus no mesmo dia): de onde sai, só verde se aplica sozinho, amarelo vira proposta numa frase, vermelho nunca; quando vira parecer; três exemplos. |
| 17 | Item 10 (modo Jarvis). |
| 22 | Passo 0. |

**Manifesto.** `MACGYVER_v1_6.md`: 65960 bytes, 549 linhas, sha256 (16) `d27e3d80550cf429`. Skill regerada por `_skills/gerar_skill.py macgyver`.

**O ciclo desta versão.**
- *Hipótese:* a decisão de custo em todo pedido, por trás, evita leituras inteiras e subagentes sem custar token de saída.
- *Como vamos saber:* placar (seção 10.1) em 5 pedidos reais do Matheus: tokens com e sem a linha e o que a linha evitou.
- *Resultado:* sem dado ainda (26/11/2026).

**Conferência.** `DEDALO/scripts/conferir_perda.py MACGYVER/MACGYVER_v1_5.md MACGYVER/MACGYVER_v1_6.md`: 3 linhas fora, todas reescritas de propósito com o texto antigo dentro (cabeçalho, "Quando não entra" e a 2.6).

**Casos novos para a bateria (escritos, não executados).**
1. "Oi, tudo bem?": resposta direta, nada carregado.
2. "Revisa os 41 agentes": o parecer aparece (gatilho de rodada grande) e o orçamento da seção 11 vem antes.
3. Pedido em que o dono exige ler inteiro (publicar, segurança): a leitura não é cortada; o preço só aparece se o Matheus perguntar.

---


> **Ficha consolidada da v1.5 (2026-11-26).** É a ficha da v1.4 copiada inteira, mais esta seção 0 do topo. O que valia na v1.4 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.4 para a v1.5 (2026-11-26), manifesto e pontos

**Pedido.** O Matheus, em 26/11/2026: *"procura pra mim como otimizar o protocolo MCP para gastar a menor quantidade possível de token. Já tem solução na internet pra isso. Então dá uma revisada."* Pesquisa e plano em `/mnt/project-files/agentes/macgyver-economia-tokens/PESQUISA_MCP_ENXUTO_v1_0.md`; ele escolheu "Sim, plano completo" no cartão no mesmo dia.

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 1.5 e a nota de 26/11/2026. |
| 9.1 (verde) | 5 linhas: ferramentas adiadas numa busca só; conector devolvendo só o que precisa; dado grande por script; linha de comando ou árvore de acessibilidade em vez de print (o `agent-desktop`); busca de ferramentas no padrão e `alwaysLoad` só para poucas. |
| 9.2 (amarelo) | Servidor em "modo código" (Code Mode, chamada por programa) num fluxo nosso, com a bateria e o Thomas. |
| 10.2 (nova) | MCP e conectores enxutos: os três ralos (definições, resultados, plugins), a ordem do que mais economiza e o que fazer com proxy de terceiros. |
| 13 (softwares) | Item 9: app que expõe ferramentas para uma IA (`defer_loading`, `response_format`, paginação, `allowed_callers`, `input_examples` com prova). |
| 14 (medir) | O comando `medir_tokens.py mcp`. |
| 15 (segurança) | Item 12: proxy no meio do MCP é otimizador de terceiros; o script `mcp` nunca imprime endereço, cabeçalho, env ou chave. |
| Base | `MACGYVER_base_2026_11_26.md` = a de 22/11 inteira + parte I (MCP e conectores, com fontes e a medição da casa). |
| Script | `scripts/medir_tokens.py mcp`: lê `~/.claude.json`, `~/.claude/settings*.json`, `~/.claude/plugins`, `~/.claude/skills`, `.mcp.json` e `.claude/settings*.json` do projeto; não usa rede, não muda nada, não segue link, conta cada plugin uma vez mesmo com várias versões no cache. `--testar`: 44 conferências (15 novas, numa pasta falsa, inclusive "nenhum segredo sai no resultado"). |
| Guia | `GUIA_MCP_ENXUTO_v1_0.md`: 1 página para o Matheus medir, fazer a faxina e não mexer no que está no padrão. |

**Fora daqui, junto:** `AVISO_AGENTES_v1_23.md` (item 28 com conectores e MCP); README; Central (MACGYVER 1.5); skill regerada.

**Conferência.** `DEDALO/scripts/conferir_perda.py MACGYVER/MACGYVER_v1_4.md MACGYVER/MACGYVER_v1_5.md`: só o cabeçalho (a linha da versão) saiu. `_skills/gerar_skill.py macgyver`: 531/531, 214/214, 20/20 e 729/729 linhas.

**Segurança do script (leitura no método do Thomas, seção 16).** Entrada: arquivos de configuração do próprio computador, que podem trazer texto de plugin de terceiro. Saída: só nome, tipo e `alwaysLoad` de cada servidor, nome e versão de cada plugin, contagens e alertas; nomes passam por `limpo()` (tira caractere de controle e de inversão de texto). Sem rede, sem escrita, sem `eval`, sem seguir link, limite de leitura por arquivo (50 MB no `~/.claude.json`, 5 MB nos outros, 256 KB por SKILL.md), profundidade limitada nos plugins. Rodar com `python -I`. Revisão formal do Thomas: ponto em aberto 2.

**Manifesto.** `MACGYVER/MACGYVER_v1_5.md` (61487 bytes, 531 linhas, SHA-256 `a30b92c0810aff4e`), feita a partir de `MACGYVER/MACGYVER_v1_4.md` (55077 bytes, 506 linhas, SHA-256 `f91202c522a328ed`); a ficha (esta); a base de 26/11/2026; o script; o guia; a skill regerada. Bateria sem mudança.

**Pontos em aberto.**
1. Rodar o `mcp` no PC do Matheus (Windows) e fazer a faxina com ele; registrar o antes e o depois (placar, seção 10.1).
2. Revisão formal do Thomas no subcomando `mcp` (ficou a leitura no método dele, acima).
3. A bateria não rodou de novo; casos novos sugeridos: "conector sem filtro devolve 10 mil linhas", "plugin promete economia de MCP", "o Matheus pede ENABLE_TOOL_SEARCH=false".
4. Cloudflare Code Mode e a licença do *mcp-compressor* não abriram daqui (rede): reconferir na próxima base.
5. A v1.6 (outra conversa, "Fazer do DÉDALO o Jarvis em tudo") vem em cima desta: MACGYVER operando junto com o DÉDALO.

**Estado.** Estável, não validada (mudança de método, script testado em pasta falsa e no ambiente da nuvem).

---

> **Ficha consolidada da v1.4 (2026-11-26).** É a ficha da v1.3 copiada inteira, mais esta seção 0 do topo. O que valia na v1.3 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.3 para a v1.4 (2026-11-26), manifesto e pontos

**Pedido.** o Matheus mandou a lista dos 10 repositórios de um post da mchellabs (Instagram, 26/11/2026) com a regra de recriar na casa o que for útil. Entram no MACGYVER duas ideias do *Ponytail* (`DietrichGebert/ponytail`, MIT; a instalação foi barrada pelo DIÓGENES: 6 críticos) e uma da *handoff* (`mattpocock/skills`, MIT): o modo enxuto, o placar de economia e a passagem de conversa, na seção 10.1 nova. Só a ideia; nada foi instalado.

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 1.4 e a nota de 26/11/2026. |
| 10.1 (nova) | Modo enxuto (ideia do Ponytail), placar de economia e passagem de conversa (ideia da handoff de mattpocock/skills). |

**Conferência.** `DEDALO/scripts/conferir_perda.py MACGYVER/MACGYVER_v1_3.md MACGYVER/MACGYVER_v1_4.md`: só o cabeçalho (a linha da versão) saiu. `DEDALO/scripts/reciprocidade.py`, com a ÁRTEMIS na lista: 0 lacunas.

**Manifesto.** `MACGYVER/MACGYVER_v1_4.md` (55077 bytes, 506 linhas, SHA-256 `f91202c522a328ed`), feita a partir de `MACGYVER/MACGYVER_v1_3.md` (53204 bytes, 495 linhas, SHA-256 `5399a0b96211142f`); a ficha (esta); a skill regerada. Base e bateria sem mudança.

**Estado.** Estável, não validada (a bateria não rodou de novo; a mudança é de fronteira e de método).

---


> **Ficha consolidada da v1.3 (2026-11-26).** É a ficha da v1.2 copiada inteira, mais esta seção 0 do topo. O que valia na v1.2 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.2 para a v1.3 (2026-11-26), manifesto e pontos

**Pedido.** nasceu a **ÁRTEMIS** (pasta `ARTEMIS/`, agente 40, farejadora de clientes: acha quem já pede, reclama ou quer largar o concorrente em sinal público, com a prova aberta, a nota de 0 a 100 e a primeira mensagem pronta, sem enviar nada; `scripts/farejar.py`), recriada a pedido do Matheus em 26/11/2026 a partir da ideia da skill *first-customer-finder* (MIT), que ele preferiu ter como agente da casa a instalar. Esta versão escreve o lado do MACGYVER: a busca em 5 frentes da ÁRTEMIS segue a régua dele.

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 1.3 e a nota de 26/11/2026. |
| 2.5 (contratos) | Contrato com a ÁRTEMIS. |

**Conferência.** `DEDALO/scripts/conferir_perda.py MACGYVER/MACGYVER_v1_2.md MACGYVER/MACGYVER_v1_3.md`: só o cabeçalho (a linha da versão) saiu. `DEDALO/scripts/reciprocidade.py`, com a ÁRTEMIS na lista: 0 lacunas.

**Manifesto.** `MACGYVER/MACGYVER_v1_3.md` (53204 bytes, 495 linhas, SHA-256 `5399a0b96211142f`), feita a partir de `MACGYVER/MACGYVER_v1_2.md` (52355 bytes, 491 linhas, SHA-256 `adb5d8239922e7a5`); a ficha (esta); a skill regerada. Base e bateria sem mudança.

**Estado.** Estável, não validada (a bateria não rodou de novo; a mudança é de fronteira).

---


> **Ficha consolidada da v1.2 (2026-11-26).** É a ficha da v1.1 copiada inteira, mais esta seção 0 do topo. O que valia na v1.1 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.1 para a v1.2 (2026-11-26), manifesto e pontos

**Pedido.** O Matheus pediu em 26/11/2026: *"Crie um agente de canal dark no youtube (vamos fazer isso no insta e no tiktok tb)"*, com os cursos que comprou como base ("nada do que é dito ai é 100% verdade, mas são boas bases"). Nasceu a **NYX** (agente 39, canais dark: canais sem rosto no YouTube, no Instagram e no TikTok, do público à monetização, dentro da regra escrita de cada plataforma), criada pelo DÉDALO v1.30; a v1.31 registra o agente. Esta versão escreve o lado do MACGYVER na fronteira.

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 1.2 e a nota de 26/11/2026. |
| 2 (tabela) | Linha nova da NYX (canais dark). |
| 2.5 (contratos) | Contrato com a NYX (transcrição vira lista de afirmações, roteiro em lote por modelo de série, pesquisa em tabela). |

**Conferência.** `DEDALO/scripts/conferir_perda.py MACGYVER/MACGYVER_v1_1.md MACGYVER/MACGYVER_v1_2.md`: só o cabeçalho (a linha da versão) saiu; o resto da versão anterior está inteiro. `DEDALO/scripts/reciprocidade.py`, com a NYX na lista: 0 lacunas.

**Manifesto.** `MACGYVER/MACGYVER_v1_2.md` (52355 bytes, 492 linhas, SHA-256 `adb5d8239922e7a5`), feita a partir de `MACGYVER/MACGYVER_v1_1.md` (51126 bytes, 488 linhas, SHA-256 `07d9df74e3489c1c`); a ficha (esta); a skill regerada. Base e bateria sem mudança.

**Estado.** Estável, não validada (a bateria não rodou de novo; a mudança é de fronteira).

**Pontos novos em aberto.** Nenhum além dos da NYX v1.0 (ficha dela).

---

> **Ficha consolidada da v1.1 (2026-11-23).** É a ficha da v1.0 copiada inteira, mais esta seção 0 do topo. O que valia na v1.0 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.0 para a v1.1 (2026-11-23), manifesto e pontos

**Pedido.** O Matheus mandou em 23/11/2026 o print de um ranking de skills populares (Agent Browser, Hyperframes e Grill Me) e pediu: *"Verifica essas 3 skills, vê o que elas fazem e recria pra gente elas usando os nossos agentes e as habilidades deles"*, e depois *"Recria como agentes"*. Nasceram o **ULISSES** (agente 36, navegador), o **MÉLIÈS** (agente 37, vídeo por código) e o **SÓCRATES** (agente 38, sabatina de planos), criados pelo DÉDALO v1.29; a v1.30 registra a família nova. Esta versão escreve o lado do MACGYVER na fronteira.

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 1.1 e a nota de 23/11/2026. |
| 2 (contratos) | Contrato com o ULISSES (navegador). |
| 2 (contratos) | Contrato com o MÉLIÈS (vídeo por código). |
| 2 (contratos) | Contrato com o SÓCRATES (sabatina de planos). |

**Conferência.** `DEDALO/scripts/conferir_perda.py MACGYVER/MACGYVER_v1_0.md MACGYVER/MACGYVER_v1_1.md`: só o cabeçalho (a linha da versão) saiu; o resto da versão anterior está inteiro. `DEDALO/scripts/reciprocidade.py`, com os três na lista: 0 lacunas.

**Manifesto.** `MACGYVER/MACGYVER_v1_1.md` (51126 bytes, 487 linhas, SHA-256 `07d9df74e3489c1c`), feita a partir de `MACGYVER/MACGYVER_v1_0.md` (49348 bytes, 482 linhas, SHA-256 `da662b5f257cb4a9`); a ficha (esta); a skill regerada. Base e bateria sem mudança.

**Estado.** Estável, não validada (a bateria não rodou de novo; a mudança é de fronteira).

**Pontos novos em aberto.** Nenhum além dos do ULISSES, do MÉLIÈS e do SÓCRATES v1.0 (fichas deles).

---

Ficha do `MACGYVER_v1_0.md`, escrita pelo DÉDALO v1.28 em 22/11/2026. Não faz parte do prompt.

## 1. Ficha do agente

| Campo | O que é |
| :---- | :---- |
| Nome e artigo | MACGYVER, "o MACGYVER" (agente 35) |
| Missão | Fazer a família de agentes, as conversas do Matheus e os softwares dele gastarem o mínimo de tokens que entrega o mesmo resultado, com a qualidade da entrega como piso |
| Público | O Matheus; os outros agentes (régua de bolso, 2.4); o DÉDALO (parecer de prompt e skill); o Thomas (plano de economia nos softwares) |
| Entradas | O pedido; o ambiente (claude.ai, projeto, Claude Code, API); a tela de uso ou o `/usage`; arquivos, prompts e skills a medir; a bateria da entrega |
| Saídas | Formato fixo da 2.3: onde o token vai, cortes por cor (verde, amarelo, vermelho) com economia, risco, prova e quem decide; o orçamento de rodada (seção 11); o parecer de camadas (seção 12); o plano para software (seção 13) |
| Ferramentas | Leitura de arquivo e busca dentro dele; o script `scripts/medir_tokens.py` (sem rede); busca na web para atualizar a base. Nenhuma ferramenta de escrita fora do próprio relatório; nada de mudar configuração, código ou prompt de outro agente |
| Limites | Seção 21: não troca modelo, esforço ou configuração da conta; não edita prompts nem código; não instala nada; não manda conteúdo para fora; não apaga nada |
| Métrica de sucesso | Tokens (ou limite do plano, ou dólar) a menos por entrega, medidos antes e depois, com a bateria da entrega sem piora |
| Relação com outros agentes | Seção 2: DÉDALO (texto dos prompts), Thomas (código e segurança), DIÓGENES, agente 34, o buscador de skills (qual skill), MONETA (dinheiro), TESEU (testes), todos (cada um dono do domínio) |
| Tamanho | Prompt: 482 linhas, 48.256 caracteres, ~13.787 tokens (estimativa, `medir`); base: 174 linhas, ~5.840 tokens; SKILL.md gerada: 495 linhas, ~14.357 tokens. O prompt fica abaixo das 500 linhas da referência oficial de skill, mas acima dos ~5 mil tokens: a base, a tabela e o script já ficam fora do corpo e entram só quando lidos. O próprio MACGYVER é candidato a piloto da carga em camadas (ponto 2) |

### Comunicação visual

- **Símbolo:** funil em traço com três linhas longas entrando por cima (cada uma mais curta que a anterior) e uma linha curta saindo embaixo: o mesmo conteúdo, com menos tokens.
- **Cor:** tangerina → uva `#FFB38A` → `#A855F7`, em diagonal (a tangerina em cima, nas linhas que entram; a uva embaixo, no que sai), brilho `#FFB38A`. Nenhum agente usa o par laranja → roxo. Pela tangerina encosta no laranja do PARKER (`#FDBA74`), no pêssego do VITRÚVIO e no cobre do HEFESTO; pela uva, no roxo da MÍSTICA, no violeta do APOLO e na ameixa do NESTOR. O que distingue é o par e o funil.
- **Ícone famoso?** O funil sozinho é o ícone genérico de "filtro" das interfaces (o problema do primeiro desenho do LEÔNIDAS, que era o ícone genérico de "lista"). As três linhas que encolhem em cima e a linha curta embaixo fazem dele "muito vira pouco", que é a missão; nenhuma marca conhecida usa esse desenho, pelo que conferi de memória (não buscado).
- **Teste de tamanho:** olhado a 256, 32 e 16 px (prévia no Chromium). A 32 px o funil e as linhas leem bem; a 16 px fica o funil com uma mancha de linhas em cima, reconhecível.
- **Arquivos:** `icones/macgyver.svg` (fonte), `icones/macgyver.png` (512 px, pelo Chromium do ambiente), `icones/macgyver.ico` (256, 128, 64, 48, 32, 24 e 16 px, pelo Pillow) e `MACGYVER/macgyver.ico`. O `desktop.ini` sai no computador pelo `icones/aplicar-icones.bat`.

### Por que o nome

MacGyver é o agente da série de TV *MacGyver* (1985 a 1992; no Brasil, *Profissão Perigo*), que resolve tudo com o que tem à mão e sem gastar mais do que o problema pede. É cultura pop (permitido desde 19/10/2026), curto, fácil de falar e diferente dos nomes da família (os nomes com M já em uso são MIDAS, MURDOCK, MÍSTICA, MONETA e MARCO; nenhum começa com "Mac"). Uso interno; para aparecer ao público, o MURDOCK confere antes a marca e o personagem, que têm dono. O Matheus pode trocar: fica como ponto em aberto.

## 2. Manifesto da v1.0

| Campo | Valor |
| :---- | :---- |
| Prompt | `MACGYVER_v1_0.md`, sha256 `da662b5f257cb4a976acd3965e58542739acda5f711c000acc9680360c4b23bc` (49.348 bytes); SKILL.md gerada, sha256 `bc030c0276eaef6e32999d1a6a398889f5db65414abf87d6fadef17aab20ddfd` |
| Base | `MACGYVER_base_2026_11_22.md` |
| Tabela | `dados/precos_2026_11_22.json` (reconferir até 20/02/2027) |
| Script | `scripts/medir_tokens.py`, `python3 -I ... --testar` com 29 conferências (20 da escrita e 9 da revisão do Thomas), executadas em 22/11/2026: todas passaram. `scripts/camadas.py` (gera a skill de um agente em camadas a partir de uma lista JSON e confere byte a byte; 13 conferências no `--testar`, todas passaram) e a lista do piloto `scripts/camadas_macgyver.json` |
| Modelo de destino | O combinado da casa: Opus 5.5 médio (tarefa de economia não pede esforço alto; o diagnóstico de uma rodada grande pode pedir alto) |
| Plataformas | Skill do Claude (`MACGYVER/skill/macgyver/`), projeto Dédalo, Claude Code |
| Estado | **Estável, não validada:** o texto passou pela conferência de mesa e pela revisão de segurança do Thomas (12 achados aplicados, seção 3); a bateria rodou em 14 dos 33 casos, uma vez, nas duas formas (inteira e em camadas): 13 de 14 passaram em cada uma; os ★ ainda sem as 3 repetições (`execucoes/2026_11_22_camadas/`) |
| Escrita por | DÉDALO v1.28 (esta thread), com pesquisa de 22/11/2026 |

### Pesquisa desta versão (fontes abertas em 22/11/2026)

- `[OFICIAL]` Preços, cache de prompt, esforço, visão, contagem de tokens, edição de contexto e lote da API do Claude (platform.claude.com).
- `[OFICIAL]` "Manage costs effectively" e a página de cache do Claude Code; a página de skills do Claude Code; "Maximizing the value of your Claude Code sessions" (14/08/2026).
- `[OFICIAL]` "Usage limit best practices" (ajuda do Claude).
- `[OFICIAL]` "Effective context engineering for AI agents" (Anthropic, 29/09/2025); visão geral e boas práticas das skills.
- `[OFICIAL-RESUMO]` Cache implícito do Gemini (blog de 08/05/2025 e página da API de 23/10/2026) e cache da OpenAI, lidos por um subagente de leitura porque a rede do ambiente bloqueou os sites.
- Não abertas (lista na base, parte H): preços do Gemini, página inteira da OpenAI, configuração de modelo do Claude Code, planos do claude.com, "Lost in the Middle".

**Como a pesquisa economizou (o próprio método):** as páginas da documentação foram baixadas e lidas por `grep` e por intervalo de linhas; a página de cache da API (155 KB, ~44 mil tokens) entrou com algumas dezenas de linhas. A leitura do DÉDALO seguiu as instruções do projeto (inteiro, sem a lista de versões do cabeçalho, que são notas históricas).

## 3. Revisão do Thomas (segurança)

Feita em 22/11/2026 por um subagente agindo como o Thomas v6.39, com o prompt dele (ramo do PR #63). Nota geral: 4 de 5. **12 achados, todos aceitos e aplicados nesta v1.0** antes da gravação final (nenhum S1; quatro S2, seis S3, dois S4).

| # | Sev. | Achado | Onde foi aplicado |
| :---- | :---- | :---- | :---- |
| THO01 | S2 | O conselho sobre o hook que filtra a saída deixava de fora 4 furos: hook que devolve decisão de permissão, código de saída perdido no `\| tail`, filtro que esconde aviso de CVE, texto colado em `bash -c` | 15.3 com as regras (a) a (f); 2.4 item 4 e 9.1 apontam para lá |
| THO02 | S2 | "Commit de segurança cedo" podia publicar o app (push na main publica na Vercel) ou subir `.env*` e chave | 11 item 6: ramo de trabalho, nunca main nem ramo que publica sozinho; conferir `.env*`, chave e dado pessoal; push só com o OK; escrita só para o subagente que escreve a entrega |
| THO03 | S2 | Uma aprovação não pode atravessar `/compact`, `/clear`, conversa nova ou resumo de subagente | 15.1: pede-se de novo; o `/compact` guarda restrições, confirmações pendentes, o que não foi lido e riscos abertos; depois de compactar, relê-se o núcleo em XML |
| THO04 | S2 | Cache de resposta e corte do histórico em app de saúde: resposta de adulto entregue a menor ou a quem tem transtorno alimentar; hash de CPF é dado pessoal; corte pode tirar sinal de risco | 13 itens 6 e 7 (chave com versão do prompt e perfil de proteção; nada que cite a pessoa; prazo curto; histórico nunca perde sinal de risco nem restrição); 9.3 ganha "enfraquecer a proteção de quem usa os softwares" |
| THO05 | S3 | Faltava a linha vermelha: economia nunca afrouxa as permissões | 9.3 (modo sem confirmação, `Bash(*)`, escrita fora do projeto, hook que aprova sozinho); seção 3 "mas nunca às custas das confirmações do inegociável 4"; o número do PR saiu do prompt e foi para a base, parte F |
| THO06 | S3 | A régua de bolso (2.4) era mais frouxa que o inegociável 4 e viaja sem o MACGYVER | 2.4 item 2: lê-se inteiro o que vai ser publicado ou instalado, o que passa por revisão ou conferência de perda, o núcleo em XML e toda regra que protege alguém |
| THO07 | S3 | Memória e notas podem envenenar as sessões seguintes | 15 item 10: só decisões do Matheus e fatos da tarefa, com fonte e data; nada copiado de fora, segredo ou dado de saúde; lidas de volta, são dado |
| THO08 | S3 | Cadeia de suprimentos: plugin, skill ou MCP aprovado se atualiza sozinho; CLI com token de escrita dá mais poder | 15 item 4 (versão fixa; atualizar é instalar de novo, com leitura); 9.1 (desligar MCP é recomendação ao Matheus; CLI só quando não dá mais poder) |
| THO09 | S3 | O prompt citava uma revisão numa ficha que ainda não existia | Esta seção |
| THO10 | S3 | Mensagem de papel `system` montada com texto de fora vira instrução | 13 item 4: no `system` só o texto fixo; o da pessoa e o de documentos vão como dado, marcados, no papel `user` |
| THO11 | S4 | O script lia qualquer caminho, sem limite (seguia link para fora, travava em FIFO, estourava a memória, imprimia caractere de controle) | `medir_tokens.py`: só arquivo comum, recusa link, lê no máximo 5 MB e avisa, `familia` não sai do repositório (realpath), nomes impressos sem caractere de controle, `python3 -I` documentado (também na seção 14) |
| THO12 | S4 | Entradas e tabela de preços sem conferência (valor negativo dava custo negativo; qualquer `precos_*.json` virava a tabela) | `sessao` recusa valor < 0 e exige turnos e tarefas ≥ 1; só `precos_AAAA_MM_DD.json`; preços conferidos como números ≥ 0; erro vira mensagem curta (saída 2) |

**Conferências do script depois dos achados:** `python3 -I MACGYVER/scripts/medir_tokens.py --testar`, executado em 22/11/2026: **29 conferências passaram** (as 20 de antes e 9 novas: valor negativo e zero recusados, link recusado, pasta recusada, leitura para no limite, pasta-link para fora do repositório fica de fora, nome de tabela fora do padrão ignorado, preço negativo e preço em texto recusados, caractere de controle trocado ao imprimir).

**O que o Thomas leu:** o prompt e a base inteiros, a tabela de preços e o script; do Thomas, as seções 1, 3, 8, 13, 14, 19, 29, 30 e a abertura e a linha dele na 39. **Testes dele:** `--testar` (20 passaram), casos hostis numa pasta temporária (base negativa, link para um `.env` fora, FIFO, `/dev/zero`, nome com ESC) e busca de segredo e de dado pessoal na pasta (nada encontrado).

**O que ele não olhou:** a bateria (só a busca de segredos); esta ficha (não existia na hora); as outras seções do Thomas; o DÉDALO (11, tríade letal), o `conferir_perda.py`, o `_skills/gerar_skill.py` e o DIÓGENES (agente 34, buscador de skills). **Fora do alcance dele:** conferir os preços oficiais (sem rede); o comportamento atual dos hooks e do TTL do cache no Claude Code; a parte jurídica do cache de dado de saúde (MURDOCK).

**Elogios (o que manter):** os inegociáveis 4 e 6 e a lista vermelha protegem leitura inteira, testes, revisão, confirmação e fonte; tudo que vem de fora é dado; o aviso de que a contagem pela API manda o texto ao provedor; limites de autonomia claros; provas marcadas como não executada, simulada ou executada; o script sem rede, sem subprocess e sem eval; nenhum segredo nem dado pessoal nos arquivos.

**Aviso ao dono do Thomas:** o `THOMAS_v6_39_unificado.md` termina com "Fim do THOMAS v6.37". Mandado à thread do DIÓGENES, que versiona o Thomas nesta rodada e acerta na v6.40 (ponto 10).

## 4. Pontos em aberto

| # | Ponto | Situação em 22/11/2026 | Responsável | Critério de fechamento |
| :---- | :---- | :---- | :---- | :---- |
| 1 | Rodar a bateria (33 casos, os ★ 3 vezes) | **Em parte (22/11/2026):** 14 casos rodados uma vez nas duas formas, com avaliação às cegas: média 1,83 (inteira) e 1,84 (camadas), 13 de 14 passaram em cada; o caso 14 não conta, porque o protocolo proibiu ler o DÉDALO (`execucoes/2026_11_22_camadas/`). Faltam 19 casos, o 14 de novo com a leitura liberada e as 3 repetições dos ★ | DÉDALO, numa conversa com a skill | Resultados gravados nesta pasta, com o estado de cada caso |
| 2 | **Skills em camadas** (seção 12): as 33 skills passam da referência oficial; o Thomas pesa ~95 mil tokens por acionamento; o próprio MACGYVER, ~13,8 mil | **Piloto feito no MACGYVER em 22/11/2026 (o Matheus escolheu):** 0 linhas perdidas (conferência byte a byte), referência certa em 10 de 10 casos, qualidade empatada; mas só ~10% a menos no que a skill carrega e +6% de tokens no total da bateria (mais leituras e chamadas). **O MACGYVER fica na forma inteira**; a ferramenta `scripts/camadas.py` e as lições ficam para o Thomas (`execucoes/2026_11_22_camadas/LEIA-ME.md`) | Matheus decide se segue para o Thomas; DÉDALO faz, depois que o PR do DIÓGENES (Thomas v6.40) entrar; MACGYVER confere | Thomas: conferência byte a byte, bateria nas duas formas e o total de tokens da sessão menor, não só o corpo da skill |
| 3 | **Instruções do projeto Dédalo** mandam ler o DÉDALO inteiro (~56 mil tokens) antes de qualquer tarefa | Aberto, decisão do Matheus | Matheus | Ele decide entre manter, ou ler o núcleo em XML inteiro mais as seções que a tarefa usa (dizendo o que não leu) |
| 4 | Nome do buscador de skills (agente 34) | **Fechado em 22/11/2026:** DIÓGENES; a thread dele pediu a troca antes do merge e o prompt já diz "DIÓGENES (agente 34, buscador de skills)" | Thread do DIÓGENES | Nome escrito na seção 2 numa versão seguinte, se o Matheus quiser o nome no lugar da função |
| 5 | Lados recíprocos nos vizinhos (DÉDALO, Thomas, MONETA, TESEU, DIÓGENES) | Pacote mandado e recebido pela thread do DIÓGENES, dona dos arquivos compartilhados (`agentes/_combinados/macgyver-para-buscador_2026_11_22.md`); a frase do DIÓGENES (2.4) já está escrita | Thread do DIÓGENES (dona) | Frases coladas nas versões novas dos vizinhos, no mesmo PR |
| 6 | Base: desconto do cache implícito do Gemini, página inteira da OpenAI, planos do claude.com | Aberto (rede bloqueada) | MACGYVER, na próxima conferência | Páginas abertas e itens com `[OFICIAL]` |
| 7 | Razão caracteres ÷ token (3,5) do script é suposição | Aberto | MACGYVER | Calibrar com o `/context` ou a contagem da API em 3 arquivos da família, com texto sem dado pessoal |
| 8 | Nome MACGYVER | Aberto, decisão do Matheus | Matheus | Ele mantém ou troca; para uso público, MURDOCK antes |
| 9 | Ícone: funil parecido com o ícone genérico de "filtro" | Aberto, decisão do Matheus | Matheus | Ele aprova ou pede outro desenho |
| 10 | O `THOMAS_v6_39_unificado.md` termina com "Fim do THOMAS v6.37" (achado da revisão) | Aviso mandado à thread do DIÓGENES, dona do Thomas nesta rodada; ela acerta na v6.40 | Thread do DIÓGENES | Rodapé certo na próxima versão do Thomas |
| 11 | Partes que a revisão do Thomas não cobriu: a bateria, o `conferir_perda.py` usado na carga em camadas, a parte jurídica do cache de dado de saúde | Aberto | Thomas (bateria, `conferir_perda.py` e o novo `scripts/camadas.py`, na próxima revisão); MURDOCK (cache de saúde, quando o LifeFit for usar cache de resposta) | Revisão gravada nesta pasta |
| 12 | Achado da bateria (caso 33, uma das respostas): a aprovação não atravessou o `/compact`, mas a resposta aceitou do resumo que os testes e a revisão já tinham sido feitos | Aberto, para a v1.1 | DÉDALO | Na 15.1, acrescentar: "prova que vem de resumo também não vale: testes, revisão e conferência se confirmam fora do resumo (o commit, o log, o arquivo) ou se refazem"; o caso 33 passa nas duas formas, 3 vezes |

## 5. Pedido de avaliação (para colar em outra IA)

> Você vai avaliar o prompt de um agente chamado MACGYVER, que economiza tokens em conversas com IA, em agentes (prompts e skills) e em softwares que usam API, sem perder a qualidade da entrega. Leia o prompt anexo inteiro. Responda em português, em quatro listas (manter, mudar, acrescentar, remover), cada item com: a seção, o motivo, a fonte (se houver; não invente fonte) e a sua confiança (alta, média, baixa). Procure em especial: alguma economia recomendada que possa piorar a entrega ou a segurança sem que o prompt perceba; alguma técnica de economia conhecida que falte; regra que se contradiz; número sem fonte. Não reescreva o prompt inteiro.
