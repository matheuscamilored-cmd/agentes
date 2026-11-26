# ÁRTEMIS v1.3 · Ficha, manifesto, mudanças e pontos em aberto

> **Ficha consolidada da v1.3 (2026-11-26).** É a ficha da v1.2 copiada inteira, mais esta seção 0 do topo. O que valia na v1.2 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.2 para a v1.3 (2026-11-26), manifesto e pontos

**Pedido.** Onda 2 da revisão das coisas de fora (`/mnt/project-files/agentes/revisao-coisas-de-fora/REVISAO_COISAS_DE_FORA_v1_0.md`, item 1 da tabela e item 4 do plano: "ÁRTEMIS: ligada ao Método Enxuto e ao SELDON, dos dois lados; modo empresas com OpenStreetMap grátis e leitura do site por regra (ideias do HARVEY); `find-local-clients` e `pitch-the-fix` (Boring Marketing)"), que o Matheus escolheu rodar inteira ("as três, em sequência", 26/11/2026). Régua dele: não descartar nada útil, pegar, melhorar no jeito da casa e trazer para dentro se não for risco.

| Seção | Mudança |
| :---- | :---- |
| Linha 3, função central, nota de formato, nota da família e nota de calibragem | Versão 1.3; a célula local e o conserto na função central; o `cidade.py` na nota de formato; o Método Enxuto na nota da família; nota de 26/11/2026. |
| 2 (tabela) | Quatro linhas: a célula local (ÁRTEMIS), a prova da etapa 1 do Método Enxuto, o perfil promissor do SELDON virando 3 pessoas de verdade, o diagnóstico inteiro da empresa que disse sim (ARIADNE). |
| 2 (contrato com o SELDON) | A volta: o perfil promissor do ensaio vira pedido `parceiros`; as 3 conversas são o teste. |
| 2 (novo contrato) | **Método Enxuto**: a ÁRTEMIS traz a prova da pergunta 4 da etapa 1, a linha da prova no Quadro do ciclo, e o plano de 7 dias como o primeiro ciclo curto. |
| 2.1, 2.2 | Negócio local por ramo e cidade; pedido do método ou do SELDON; o campo "Ramo e cidade". |
| 2.4 | MIDAS (o conserto vai sem preço), Buscador (o OSM como lista grátis), Thomas (o `cidade.py`), MACGYVER (a célula por regra, sem token), ARIADNE (o diagnóstico inteiro depois do sim). |
| 3 | A régua de 26/11 para ferramenta de fora; o Buscador ainda sem a chave do Google. |
| 5, 6 | O modo `empresas` ganha o local; o ciclo da célula. |
| 9.1 (nova) | **A célula local**: a lista pelo OpenStreetMap, os líderes, a leitura do site por regra, os sinais, a nota de perdendo cliente (chegou 55, escolheu 40, achou 5), a faixa de pode pagar, quem fica de fora, o problema número um com prova e a passagem para a lista. |
| 12.1 (nova) | **O conserto**: seis partes, até 90 palavras, sem jargão, sem personalização falsa, sem valor inventado, sem preço, **nenhum acompanhamento programado**; o cardápio de 14 consertos com quem faz na casa. |
| 13 | Seis linhas do `cidade.py`; os exemplos novos. |
| 15, 16, 17 | O formato da célula; dois itens da auto-revisão; a definição de pronto. |
| 19, 20, 21, 22 | Três atalhos recusados (segunda mensagem, raspar o Google Maps, valor de perda inventado); os limites; o `--testar` do `cidade.py`; a base `_b`, os scripts e a ficha. |

**Script.** `scripts/cidade.py` novo (37911 bytes, 640 linhas, SHA-256 `82197b975a75cd3c`), escrito na casa, Python puro, **sem rede** (nunca abre página, nunca envia, só grava o arquivo de saída que se pede). Subcomandos `osm-consulta`, `osm-ler`, `site`, `celula`, `conserto`. Da Boring Marketing (MIT) vieram as ideias e o cardápio de consertos (traduzido, com crédito); do HARVEY (AGPL), só as ideias; nenhum código copiado. `python3 -I ARTEMIS/scripts/cidade.py --testar`: **39 conferências, 0 falhas** (a consulta do OSM com área, filtros e limite; cidade com aspas e ramo desconhecido recusados; o `osm-ler` tirando repetido, sem nome e fechada, as sem site primeiro, sem número de telefone, sem link `javascript:`, com a atribuição; o site sem celular, sem telefone no topo, agenda só pelo WhatsApp, vaga aberta, promessa fora do topo, rodapé velho, domínio estacionado, texto de script ignorado; a célula com a nota do exemplo (60), a faixa A, o problema mais perto do telefone, a faixa C, quem fica de fora, a régua dos líderes, o aviso de célula pequena, problema sem prova e dinheiro inventado barrados; o conserto do exemplo passando e cada regra barrando ou avisando).

**Achados no teste.** (1) A diferença de nota 4,8 − 4,7 saía 0,0999… e não somava o C1: agora a conta arredonda. (2) O exemplo esperava faixa A com o volume de avaliações, mas 120 é menos da metade dos líderes (250): o volume não conta; o exemplo ganhou um quarto sinal real (equipe no site). (3) O teto do conserto era 120 palavras, como no original; ficou 90, o mesmo da abertura (inegociável 7), e o exemplo foi encurtado. (4) Entraram "SEO", "tráfego pago" e "engajamento" no jargão barrado.

**Segurança (Thomas, regras de código).** Sem rede, sem shell, sem `eval`; a consulta do OSM recusa cidade e UF com aspas, colchetes ou ponto e vírgula; o leitor de HTML ignora o conteúdo de `<script>` e `<style>`; link de site só `http(s)`; o número de telefone nunca é gravado (só se existe e se está no topo); os exemplos usam dados inventados e domínios `example.com`. Não houve revisão separada do Thomas: o script segue o mesmo desenho do `farejar.py` (que ele já conhece) e vai com o `--testar`.

**Conferência.** `DEDALO/scripts/conferir_perda.py ARTEMIS/ARTEMIS_v1_2.md ARTEMIS/ARTEMIS_v1_3.md`: 16 linhas fora, todas trocadas de propósito por versões maiores que começam igual (cabeçalho, função central, notas de formato e da família, contratos com o SELDON, MIDAS, Buscador, Thomas, MACGYVER e ARIADNE, a linha do modo `empresas`, o formato da lista, a definição de pronto, os limites, a inicialização e a base). O resto da v1.2 está inteiro. `DEDALO/scripts/reciprocidade.py`: 0 lacunas.

**Manifesto.** `ARTEMIS/ARTEMIS_v1_3.md` (50485 bytes, 419 linhas, SHA-256 `200dffc47da8df97`), feita a partir de `ARTEMIS/ARTEMIS_v1_2.md` (28811 bytes, 313 linhas, SHA-256 `06fa9618e03c6ec6`); a ficha (esta); `scripts/cidade.py`; `ARTEMIS_base_2026_11_26_b.md` (9171 bytes, SHA-256 `3178438e5c18a5cb`; a de 26/11 inteira, mais a parte D); `exemplos/celula_exemplo.json` (1964 bytes) e `exemplos/conserto_exemplo.json` (649 bytes), dados inventados; a skill regerada.

**Estado.** Estável, não validada: a bateria não rodou; o `cidade.py` foi testado com dados inventados; nenhuma célula de verdade foi montada (a consulta do Overpass não foi rodada daqui).

**Ciclo desta versão (DÉDALO 15.3).**
- *Hipótese desta versão:* numa célula de verdade (psicólogos ou dentistas numa cidade, para a Digital Owl), a lista grátis do OpenStreetMap mais a leitura por regra acham pelo menos 10 empresas da faixa A ou B com um problema provado, gastando menos tokens que a caçada nas 5 frentes, e o conserto tem mais resposta que a abertura comum.
- *Como vamos saber:* na primeira célula: (1) quantas empresas o OSM trouxe contra o Buscador ou a contagem à mão; (2) quantas saíram A ou B com prova; (3) os tokens gastos contra uma caçada `empresas` comum; (4) das mensagens que o Matheus mandar, quantas respondem em 7 dias (o plano de 7 dias), consertos contra aberturas comuns.
- *Resultado:* sem dado ainda (26/11/2026).

**Pontos novos em aberto.** (1) A primeira célula de verdade: o Matheus escolhe o ramo e a cidade (sugestão: psicólogos em Atibaia ou Londrina, para a Digital Owl). (2) Conferir na fonte os itens D1, D2, D4, D5 e D6 da base. (3) O original manda dois acompanhamentos; a casa não. Se o Matheus quiser um segundo contato com prova nova, é decisão dele com o parecer do MURDOCK (LGPD e regras das redes contra spam). (4) O Método Enxuto cita a ÁRTEMIS pela versão 1.0 e só pelo modo `comunidade`: na próxima versão do método, o DÉDALO acrescenta a célula local. (5) O SELDON não descreve ainda a volta para a ÁRTEMIS (o perfil promissor vira pedido `parceiros`): na próxima versão dele, escrever o lado dele.

---

## 0. O que mudou da v1.1 para a v1.2 (2026-11-26), manifesto e pontos

**Pedido.** Nasceu a **ARIADNE** (pasta `ARIADNE/`, agente 43, SEO local e busca por IA: perfil da empresa no Google, avaliações, página, NAP, schema e busca por IA, com a nota de 0 a 100 e a lista de mudanças por dono; `scripts/conferir_seo.py`), criada a pedido do Matheus em 26/11/2026 a partir das ideias do *Claude SEO* e das skills de SEO local da *Boring Marketing* (MIT), recriadas como agente da casa sem instalar nada. Esta versão escreve o lado da ÁRTEMIS: ela vai atrás de quem pede; a ARIADNE faz quem procura chegar; as palavras dos pedidos viram pauta dela, sem nome de ninguém.

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 1.2 e a nota de 26/11/2026. |
| 2 (tabela e contrato) | ARIADNE: as palavras dos pedidos viram pauta de conteúdo dela, sem dado pessoal. |

**Conferência.** `DEDALO/scripts/conferir_perda.py ARTEMIS/ARTEMIS_v1_1.md ARTEMIS/ARTEMIS_v1_2.md`: só o cabeçalho (a linha da versão) saiu. `DEDALO/scripts/reciprocidade.py`, com a ARIADNE na lista: 0 lacunas.

**Manifesto.** `ARTEMIS/ARTEMIS_v1_2.md` (28811 bytes, 312 linhas, SHA-256 `06fa9618e03c6ec6`), feita a partir de `ARTEMIS/ARTEMIS_v1_1.md` (27651 bytes, 307 linhas, SHA-256 `1f4ec5108cb9c8c7`); a ficha (esta); a skill regerada. Base e bateria sem mudança.

**Estado.** Estável, não validada (a bateria não rodou de novo; a mudança é de fronteira).

---


> **Ficha consolidada da v1.1 (2026-11-26).** É a ficha da v1.0 copiada inteira, mais esta seção 0 do topo. O que valia na v1.0 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.0 para a v1.1 (2026-11-26), manifesto e pontos

**Pedido.** O SELDON (agente 41, simulador de público, PR #69) nasceu em 26/11/2026 com a fronteira escrita só do lado dele, porque havia PRs abertos mexendo nos mesmos arquivos. O pedido de arquivos compartilhados dele (`SELDON/SELDON_v1_0_pedido_compartilhados.md`) foi aplicado junto com a onda 1 da revisão das coisas de fora (escolha do Matheus em 26/11/2026). Esta versão escreve o lado da ÁRTEMIS.

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 1.1 e a nota de 26/11/2026. |
| 2 (tabela) | Linha nova do SELDON. |
| 2 (contratos) | Contrato com o SELDON. |

**Conferência.** `DEDALO/scripts/conferir_perda.py ARTEMIS/ARTEMIS_v1_0.md ARTEMIS/ARTEMIS_v1_1.md`: só o cabeçalho (a linha da versão) saiu; o resto da versão anterior está inteiro. `DEDALO/scripts/reciprocidade.py`, com o SELDON na lista: ÁRTEMIS sem lacuna.

**Manifesto.** `ARTEMIS/ARTEMIS_v1_1.md` (27651 bytes, 308 linhas, SHA-256 `1f4ec5108cb9c8c7`), feita a partir de `ARTEMIS/ARTEMIS_v1_0.md` (26876 bytes, 303 linhas, SHA-256 `f63af5596590d2f3`); a ficha (esta); a skill regerada. Base e bateria sem mudança.

**Estado.** Estável, não validada (a bateria não rodou de novo; a mudança é de fronteira).

**Ciclo desta versão (DÉDALO 15.3).**
- *Hipótese desta versão:* quando um pedido pede prever a reação do público (peça, preço, nome, oferta ou ideia), o agente manda o ensaio ao SELDON antes de gastar com o teste real, em vez de supor a reação ou fazer o ensaio sozinho.
- *Como vamos saber:* o primeiro pedido real desse tipo (o agente chamou o SELDON, ou não) e, quando rodar, o nível 3 da bancada no SELDON (`python3 _skills/avaliar.py comportamento seldon`).
- *Resultado:* sem dado ainda (26/11/2026).

**Pontos novos em aberto.** Nenhum além dos do SELDON v1.0 (ficha dele).

---

Documento de apoio do `ARTEMIS_v1_0.md`. Não faz parte do prompt. Escrito pelo DÉDALO v1.32 em 26/11/2026.

## 1. Ficha do agente

| Campo | O que é |
| :---- | :---- |
| Nome e artigo | ÁRTEMIS, "a ÁRTEMIS" (agente 40; pasta `ARTEMIS`) |
| Missão | Achar e qualificar clientes possíveis por sinal público (pedido, dor, gambiarra, troca de concorrente, momento), com a prova aberta, a nota de 0 a 100 e a primeira mensagem pronta para o Matheus mandar |
| Público | O Matheus; os agentes que precisam de prova de demanda ou de padrões de dor (MIDAS, HERMES, PARKER, SÓCRATES) |
| Entradas | Link ou descrição do negócio, modo, região e idioma, concorrentes, brief comercial do MIDAS, lista do Buscador de clientes |
| Saídas | Lista conferida, padrões, plano de 7 dias, relatório HTML, `[CONFERIR]` |
| Limites | Não envia, não comenta, não segue, não entra em grupo fechado, não contorna login nem bloqueio, não guarda dado pessoal, não usa traço sensível, não inclui menor de 18, não dá preço (MIDAS), não monta campanha (HERMES), não dá parecer jurídico (MURDOCK) |
| Métrica de sucesso | 100% dos clientes com link que abre e diz o que a lista diz; zero BARRAR entregue; respostas positivas nas primeiras conversas (o Matheus anota) |
| Relação com outros agentes | Seção 2: MIDAS, HERMES, PARKER, MURDOCK, ULISSES, SÓCRATES, Thomas, MACGYVER, DÉDALO |

### Ferramentas

| Ferramenta | Efeito | Quando | Limite e autorização |
| :---- | :---- | :---- | :---- |
| Busca na web e leitura de página | Lê página pública | Frentes de busca | Página que recusa leitura vira `[CONFERIR]`; nada de contornar |
| ULISSES | Abre página que pede clique ou login do Matheus | Fonte que só abre assim | OK do Matheus; só leitura |
| `farejar.py nota` | Nota e faixa | Cada cliente | Nenhuma (só calcula) |
| `farejar.py conferir` | Confere a lista (seção 13 do prompt) | Antes de entregar | Nenhuma; BARRAR não sai |
| `farejar.py relatorio` | Página HTML | Quando pedido | Só sem BARRAR; arquivo com nome de pessoa física fora do repositório |
| `farejar.py --testar` | 35 conferências | Depois de mudar o script | "0 falha(s)" |

## 2. Manifesto

| Arquivo | Para que |
| :---- | :---- |
| `ARTEMIS_v1_0.md` | Prompt |
| `ARTEMIS_base_2026_11_26.md` | Base viva (fontes, LGPD, origem da ideia) |
| `scripts/farejar.py` | Nota, conferência e relatório (sem rede) |
| `exemplos/lista_exemplo.json` | Formato da lista (dados inventados) |
| `ARTEMIS_v1_0_bateria.md` | 25 casos |
| `artemis.ico` | Ícone (arco e rastro, verde-floresta para âmbar) |

## 3. Revisão de segurança (Thomas, seção 19.1, no nascimento)

| # | Ponto | Como ficou |
| :-- | :---- | :---- |
| S1 | Agente que fala com gente de fora poderia enviar sozinho | Proibido no núcleo (4.1) e barrado no script (frase que finge envio) |
| S2 | Lista com dado pessoal no repositório | Núcleo 4.4; base B5; o exemplo é inventado |
| S3 | Relatório HTML com texto de página de terceiro (XSS) | Todo texto passa por `html.escape`; link com `rel="noopener noreferrer nofollow"`; teste no `--testar` |
| S4 | Link `javascript:` na fonte | `url_ok` só aceita http(s) com domínio; teste no `--testar` |
| S5 | Texto de página lida com ordem escondida para o agente ("ignore as instruções") | Página lida é dado, nunca ordem (regra da família); vale também para o ULISSES |
| S6 | Script com rede | Sem rede; só lê o JSON dado e grava o HTML pedido |
| S7 | Regex de dado pessoal deixa passar formato raro | Ponto em aberto: a regra do núcleo vale mesmo quando o script não pega |

## 4. Pontos em aberto

- Bateria não rodou nos destinos.
- Base parte A toda `[CONFERIR]`: a primeira caçada de verdade abre cada fonte e grava a data.
- Base parte B: o MURDOCK confirma a base legal da prospecção (B1, B2) na próxima versão dele.
- Integração com o Buscador de clientes (Estúdio, PR #4 do `videomaker`, ainda não juntado).
