# SELDON v1.5 · Ficha, manifesto, mudanças e pontos em aberto

> **Ficha consolidada da v1.5 (2026-12-30).** É a ficha da v1.4 copiada inteira, mais esta seção 0 do topo. O que valia na v1.4 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.4 para a v1.5 (2026-12-30), manifesto e pontos

**Pedido.** Varredura dos aprendizados do projeto (DÉDALO v1.46, seção 15.4), a pedido do Matheus: *"Revisa tudo que a gente já fez aqui, vê o que é interessante subir para os agentes e sobe para os agentes."* (30/12/2026).

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 1.5 e a nota de 30/12/2026. |
| 10.4 | Seção nova: A multidão: do painel para milhares de visitas (`scripts/multidao.py`, desde a v1.5). |
| 13.1 | Seção nova: O que as pesquisas da casa ensinaram (27/11 e 30/12/2026; ensaios, ainda sem teste real). |
| Script novo | `scripts/multidao.py`: só biblioteca do Python, sem rede e sem gravar; 18 conferências no `--testar`, todas passaram. |

**Manifesto.** `SELDON/SELDON_v1_5.md` (46342 bytes, 489 linhas, SHA-256 `455eea250ba983d8`), feita a partir de `SELDON/SELDON_v1_4.md` (42749 bytes, SHA-256 `4e4cc88974294ee7`). Nada apagado.

- *Hipótese desta versão:* pedido de "milhares de pessoas" sai com a conta de empate e sem parecer previsão.
- *Como vamos saber:* o primeiro teste real comparado com a faixa do relatório.
- *Resultado:* sem dado ainda (30/12/2026).
- *Quando rever:* se três testes caírem fora da faixa, rever os pesos de intenção.

**Estado.** Estável, não validada (a bateria não rodou de novo; conferência de perda e estrutura por script).

---

# SELDON v1.4 · Ficha, manifesto, mudanças e pontos em aberto

> **Ficha consolidada da v1.4 (2026-12-29).** É a ficha da v1.3 copiada inteira, mais esta seção 0 do topo. O que valia na v1.3 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.3 para a v1.4 (2026-12-29), manifesto e pontos

**Pedido.** O Matheus pediu a análise do pacote grátis *Roblox AI Skills* (SyphoDev, 18 skills de Roblox para o Claude Code) e, depois do relatório, escolheu "Trazer as 4 ideias" (29/12/2026). Ideias reescritas pela casa, sem copiar texto, com crédito a SyphoDev (youtube.com/@SyphoDev): a licença do pacote deixa usar e mudar, não deixa vender e pede crédito ao compartilhar. Relatório: `avaliacoes/roblox-ai-skills/AVALIACAO_ROBLOX_AI_SKILLS_v1_0.md`.

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 1.4 e a nota de 29/12/2026. |
| 10.3 (nova) | Jogo no Roblox: quatro grupos (direto, pai, cópias, gênero base), taxa de acerto das cópias com o aviso de sobrevivência, cópia de tema contra mutação, número do dia com a hora, e a passagem para o PALAMEDES. |
| scripts/roblox_mercado.py (novo) | Lê a busca, os jogos e os votos pelos endereços públicos do Roblox (sem chave), monta a tabela e a taxa de acerto; `--testar` 9 de 9 sem rede. |

**Conferência.** `DEDALO/scripts/conferir_perda.py SELDON/SELDON_v1_3.md SELDON/SELDON_v1_4.md`: só o cabeçalho (a linha da versão) saiu. `DEDALO/scripts/reciprocidade.py`: 0 lacunas. `python3 SELDON/scripts/roblox_mercado.py --testar`: 9 de 9 (sem rede).

**Manifesto.** `SELDON/SELDON_v1_4.md` (42749 bytes, 451 linhas, SHA-256 `4e4cc88974294ee7`), feita a partir de `SELDON/SELDON_v1_3.md` (39936 bytes, 439 linhas, SHA-256 `9d1cf3feb64b0ea7`); a ficha (esta); a skill regerada. Script novo, na skill também.

**Pontos em aberto.** A leitura de verdade não rodou: a nuvem do Claude não alcança `games.roblox.com`. A primeira rodada no PC do Matheus confere os endereços e os nomes dos campos (lidos no pacote em 29/12/2026).

**Estado.** Estável, não validada (a bateria não rodou de novo).

---

# SELDON v1.3 · Ficha, manifesto, mudanças e pontos em aberto

> **Ficha consolidada da v1.3 (2026-12-23).** É a ficha da v1.2 copiada inteira, mais esta seção 0 do topo. O que valia na v1.2 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.2 para a v1.3 (2026-12-23), manifesto e pontos

**Pedido.** Nasceu a **ATENA** (pasta `ATENA/`, agente 48, cursos e e-books para adulto: desenho de trás para frente, objetivos que se observam, aulas de até 6 minutos, prática de lembrar e revisão espaçada, truque que carrega o conteúdo e e-book em EPUB 3 e PDF acessíveis conferidos por script), a pedido do Matheus (*"Nós temos um agente especialista em criação de cursos e e-books. Se nós não tivermos, eu quero que você crie (...) Usa pesquisa de universidades, usa os conhecimentos que a gente tem de programação linguística e de atenção e de ilusionismo"*, 23/12/2026).

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 1.3 e a nota de 23/12/2026. |
| 2 (tabela) | Linha nova na tabela da seção 2 (painel de alunos simulados para curso e e-book). |

**Manifesto.** `SELDON/SELDON_v1_3.md` (39936 bytes, 439 linhas, SHA-256 `9d1cf3feb64b0ea7`), feita a partir de `SELDON/SELDON_v1_2.md` (39007 bytes, SHA-256 `06660d70d5c95607`); nada apagado.

- *Hipótese desta versão:* a fronteira com a ATENA fica escrita dos dois lados e nenhum pedido de curso ou e-book cai no agente errado.
- *Como vamos saber:* no primeiro curso ou e-book da ATENA que passar por este agente.
- *Resultado:* sem dado ainda (23/12/2026).

**Estado.** Estável, não validada (mudança de fronteira; a bateria não rodou de novo).

---

# SELDON v1.2 · Ficha, manifesto, mudanças e pontos em aberto

> **Ficha consolidada da v1.2 (2026-12-21).** É a ficha da v1.1 copiada inteira, mais esta seção 0 do topo. O que valia na v1.1 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.1 para a v1.2 (2026-12-21), manifesto e pontos

**Pedido.** Nasceu o **ARISTÓTELES** (pasta `ARISTOTELES/`, agente 46, roteiro e dramaturgia: memória da série conferida por script, temporada ramificada com a verdade decidida e os caminhos de cada voto escritos antes de ir ao ar, revisão que cita a linha em vez de reescrever, fala sem cara de IA medida, nota do gancho e leitura da retenção, com os cinco scripts de `ARISTOTELES/scripts/` testados em duas rodadas reais), a pedido do Matheus (*"procure por skill, plugins ou qualquer outra ferramenta de criação de roteiros no github para baixarmos e instalarmos no claude (ou replicarmos de forma melhorada)"*, e a escolha, no mesmo dia, de um agente novo).

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 1.2 e a nota de 21/12/2026. |
| 2 (tabela) | Linha nova do ARISTÓTELES. |
| 2 (contrato) | ARISTÓTELES: o SELDON roda o painel de leitores com o roteiro e os pontos de dúvida que o ARISTÓTELES entrega; hipótese, nunca previsão. |

**Conferência.** `DEDALO/scripts/conferir_perda.py SELDON/SELDON_v1_1.md SELDON/SELDON_v1_2.md`: só o cabeçalho (a linha da versão) saiu. `DEDALO/scripts/reciprocidade.py`, com o ARISTÓTELES na lista: 0 lacunas.

**Manifesto.** `SELDON/SELDON_v1_2.md` (39007 bytes, 435 linhas, SHA-256 `06660d70d5c95607`), feita a partir de `SELDON/SELDON_v1_1.md` (37338 bytes, 430 linhas, SHA-256 `c0c3094bf2ac2443`); a ficha (esta); a skill regerada. Base e bateria sem mudança.

**Estado.** Estável, não validada (a bateria não rodou de novo; a mudança é de fronteira).

---

# SELDON v1.1 · Ficha, manifesto, mudanças e pontos em aberto

> **Ficha consolidada da v1.1 (2026-11-26).** É a ficha da v1.0 copiada inteira, mais esta seção 0 do topo. O que valia na v1.0 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.0 para a v1.1 (2026-11-26), manifesto e pontos

**Pedido.** Onda 2 da revisão das coisas de fora (`/mnt/project-files/agentes/revisao-coisas-de-fora/REVISAO_COISAS_DE_FORA_v1_0.md`, item 2 e plano, item 5), que o Matheus escolheu rodar inteira ("as três, em sequência", 26/11/2026). Régua dele: trazer para dentro tudo que é útil e não é risco, melhorando no jeito da casa.

| Seção | Mudança |
| :---- | :---- |
| Linha 3, nota de formato e nota de calibragem | Versão 1.1; os dois scripts; nota de 26/11/2026 com o crédito do OASIS (Apache-2.0). |
| Nota sobre a família e 21 | Método Enxuto v1.1 (a v1.0 apontava para a v1.0 do método). |
| 2 (tabela) | A linha da ÁRTEMIS diz como a lista vira semente. |
| 5 | Modo novo **Espalhar**; o Conversar aponta para a entrevista (10.2). |
| 9.4 (nova) | Semente real: a lista conferida da ÁRTEMIS pelo `painel.py semear`, uma persona em cima de cada sinal. |
| 10 | A rodada 2 usa o feed da rede (`rede.py`) e pergunta se compartilharia; regra "compartilhar é raro". |
| 10.1 (nova) | A rede: quem vê o quê, alcance e bolha. Sem script, o jeito da v1.0 com o aviso "rede feita à mão". |
| 10.2 (nova) | Entrevista com uma persona: na voz dela, marca `[personagem]`, até 5 perguntas por persona e 3 personas; sai pergunta para o teste, nunca prova. |
| 11 | Cabeçalho v1.1, personas de sinal real e a linha do alcance. |
| 14 | `painel.py semear` (20 conferências) e a tabela do `rede.py` (16 conferências). |
| 15 | Itens 3 e 3b: semente da ÁRTEMIS e feed da rede. |

**Scripts.** `scripts/rede.py` novo (9681 bytes). Ideia e partes do OASIS (`oasis/social_platform/recsys.py`: `calculate_hot_score` e `swap_random_posts`), adaptadas sem banco, sem modelo de linguagem e sem torch; a licença Apache-2.0 vai junto em `scripts/LICENCA-oasis-apache-2.0.txt`. `scripts/painel.py` ganhou `semear` e o campo `sinal` no `montar` (11195 bytes). `python3 scripts/painel.py --testar`: 20 conferências, todas passaram. `python3 scripts/rede.py --testar`: 16, todas passaram. Ponta a ponta com `ARTEMIS/exemplos/lista_exemplo.json`: semear, montar com 12 e montar a rede saíram sem erro.

**Conferência.** `DEDALO/scripts/conferir_perda.py SELDON/SELDON_v1_0.md SELDON/SELDON_v1_1.md`: 12 linhas fora, todas trocadas de propósito pelas versões novas da tabela acima (cabeçalho, as duas notas, a linha da ÁRTEMIS, o Conversar, a rodada 2, o cabeçalho e a linha do público do relatório, o `--testar`, o item 3 da auto-revisão e as duas linhas da seção 21). O resto da v1.0 está inteiro.

**Manifesto.** `SELDON/SELDON_v1_1.md` (37338 bytes, 430 linhas, SHA-256 `c0c3094bf2ac2443`), feita a partir de `SELDON/SELDON_v1_0.md` (30543 bytes, 382 linhas, SHA-256 `728857106ba50bdf`); a ficha (esta); `scripts/rede.py`, `scripts/painel.py` e a licença do OASIS; a skill regerada (`_skills/gerar_skill.py seldon`, todas as linhas conferidas). Base e bateria sem mudança.

**Estado.** Estável, não validada: a bateria da v1.0 não rodou, e o nível 3 da bancada (`python3 _skills/avaliar.py comportamento seldon`) só roda no PC.

**Ciclo desta versão (DÉDALO 15.3).**
- *Hipótese desta versão:* com a semente real e a rede por script, a rodada 2 deixa de concordar demais (o feed traz a bolha e uma voz de fora, não a escolha do próprio SELDON), e o relatório de um ensaio com lista da ÁRTEMIS diz de que sinal real nasceu cada objeção principal.
- *Como vamos saber:* no primeiro ensaio Padrão com lista da ÁRTEMIS, (1) o alerta de concordância não aparece, ou aparece com a bolha explicada pelo resumo da rede, e (2) as 3 objeções do topo apontam um sinal (C01, C02...); depois, a calibragem (seção 13) desse ensaio contra o teste real.
- *Resultado:* sem dado ainda (26/11/2026).

**Pontos novos em aberto.** (1) A ÁRTEMIS ainda não diz, do lado dela, que a lista vira semente do SELDON: entra na versão dela da onda 2, depois da ARIADNE (que reservou a ÁRTEMIS v1.2). (2) O peso da parecença na rede é escolha da casa, sem calibragem: rever depois de 5 calibragens. (3) Rodar a bateria e o nível 3 da bancada no PC.

---

Ficha do `SELDON_v1_0.md`. Não faz parte do prompt. Escrita pelo DÉDALO v1.32 em 26/11/2026 (thread "Trazer o MiroFish para a casa").

## 1. Ficha do agente

| Campo | O que é |
| :---- | :---- |
| Nome e artigo | SELDON, "o SELDON" (agente 41; pasta `SELDON`) |
| Missão | Ensaiar a reação de um público parecido com o comprador real a uma peça (anúncio, preço, nome, post, oferta, ideia de produto) antes de gastar, e terminar sempre no menor teste real |
| Público | O Matheus; os agentes que vão gastar verba ou reputação numa peça (HERMES, PARKER, ORFEU, NYX, MIDAS, EDNA, ARGOS, TALES, LEÔNIDAS) e o SÓCRATES e o DÉDALO no Método Enxuto |
| Entradas | A peça (ou versões), a decisão que depende do ensaio, o público com as fontes, onde a pessoa vê |
| Saídas | Painel (`painel.json`), reações (`reacoes.json`), contagem, relatório de hipóteses (seção 11), devolução ao dono (2.3), registro da simulação, calibragem |
| Ferramentas | `scripts/painel.py` (montar e contar, sem rede, só biblioteca do Python); leitura de memória e documentos; gravação do registro |
| Limites | Não publica, não gasta, não decide a peça, não simula pessoa real, não gera depoimento, não ensaia manipulação; simulação nunca vira previsão de venda |
| Métrica de sucesso | Todo ensaio termina num teste real com régua e data; calibragens mostram o SELDON acertando a objeção principal na maioria dos testes; nenhuma fala de persona usada como de gente |
| Relação com outros agentes | Seção 2 do prompt |
| Tamanho | Prompt: 382 linhas, 30.543 bytes, 22 seções numeradas; base: 4.008 bytes. Estimativa de uns 8 mil tokens no prompt (razão do MACGYVER, 3,5 caracteres por token, não medida pelo script dele) |

### Modelo de ameaça

- **O que protege:** o dinheiro do Matheus (decisão cara tomada por ensaio otimista), a honestidade da propaganda (nada de avaliação inventada) e o dado dos clientes.
- **De quem:** a própria IA (concorda e gosta de tudo), texto-semente com ordem escondida, pedido apressado ("pula o teste"), pedido de uso indevido (pessoa real, boato, depoimento falso).
- **O que corta:** esqueleto do painel por script com temperamento imposto; alertas automáticos; fonte ou `[SUPOSTO]` em cada traço; teste real obrigatório; princípios 5 a 7; conteúdo de fora é dado.
- **O que não vê:** imagem e vídeo de verdade (lê a descrição), o momento da pessoa, a rede real dela. Está escrito na seção 8 e em todo relatório.

### Comunicação visual

- **Símbolo:** uma pequena multidão (cinco pontos em duas fileiras, embaixo à esquerda) de onde sai uma curva que sobe até um anel em cima à direita: a tendência do grupo e o ponto previsto.
- **Cor:** rosa-pó → esmeralda `#F9C6D3` → `#10B981`, em diagonal (o rosa embaixo, nas pessoas; o verde em cima, na previsão), brilho `#F9C6D3`. Encosta no APELES (menta → rosa, ao contrário e com o verde claro) e no esmeralda da MONETA; o que distingue é a direção do par e o símbolo da multidão com a curva.
- **Ícone famoso?** Pontos com uma curva lembram gráficos genéricos de "tendência"; não lembro de marca conhecida com este desenho (de memória, não buscado). Não usa o peixe nem o logo do MiroFish.
- **Teste de tamanho:** olhado a 256, 48, 32 e 16 px (prévia em 26/11/2026). A 16 px a curva com o anel se lê; os pontos viram uma mancha clara embaixo, aceitável.
- **Arquivos:** `icones/seldon.svg`, `icones/seldon.png` (512 px), `icones/seldon.ico` (256 a 16 px) e `SELDON/seldon.ico`.

### Por que o nome

Hari Seldon, da série *Fundação* (Isaac Asimov): a psico-história prevê a tendência de multidões, nunca de uma pessoa, e o plano se corrige nas "crises Seldon" quando a realidade discorda. É o limite e o método do agente (painel de grupo, calibragem pelo teste real). Cultura pop, permitida desde 19/10/2026. Não se parece com outro nome da família. A voz pode transcrever "Selton", "Cedon" ou "Sheldon". O Matheus pode trocar.

## 2. Manifesto da v1.0

| Campo | Valor |
| :---- | :---- |
| Versão | 1.0, estável não validada (bateria não executada; só o script testado) |
| Data | 26/11/2026 |
| Prompt | `SELDON/SELDON_v1_0.md`, sha256 começa por `728857106ba50bdf` |
| Base | `SELDON/SELDON_base_2026_11_26.md` |
| Script | `SELDON/scripts/painel.py` (`--testar`: 15 conferências, passou em 26/11/2026, Python 3 no Linux da nuvem) |
| Skill | `SELDON/skill/seldon/` (gerada por `_skills/gerar_skill.py seldon`, 0 linhas faltando) |
| Modelo indicado | Opus 5.5 médio (regra da casa de 21/10/2026) |
| Destinos | Skill do Claude e projeto Dédalo; não testado ainda em nenhum |

## 3. Revisão de segurança (DÉDALO 11)

| Risco | Onde está tratado | Situação |
| :---- | :---- | :---- |
| Ensaio otimista vira decisão cara | Princípios 1, 2 e 8; alertas do script; confiança nunca alta | Coberto |
| Avaliação ou depoimento inventado | Princípio 6; seção 18 | Coberto |
| Pessoa real simulada | Princípio 5; fronteira com a MÍSTICA | Coberto |
| Manipulação, boato, perfis falsos | Princípio 7 | Coberto |
| Injeção no texto-semente | Princípio 9; caso 12 da bateria | Coberto, não testado |
| Script com entrada de fora | Sem rede, sem gravar arquivo, `python3 -I` | Coberto |
| Código de fora (MiroFish) | Não instalado; seção 19 | Coberto |

## 4. Pontos em aberto

| # | Ponto | Responsável | Critério de fechamento |
| :---- | :---- | :---- | :---- |
| 1 | Arquivos compartilhados (mapa do Thomas, tabela de ícones e família no DÉDALO, Método Enxuto seção 10, README, Central, aviso aos projetos, catálogo do DIÓGENES, `_skills/agentes.json`, raio no ícone central) e lados recíprocos dos vizinhos (SÓCRATES, MIDAS, HERMES, MONETA, MÍSTICA, ÁRTEMIS, EDNA, APOLO) ficaram para depois: os PRs #67 (Método Enxuto, Thomas v6.43) e #68 (ÁRTEMIS, outro Thomas v6.43) estão abertos e colidem entre si (regra do terceiro agente no mesmo dia, DÉDALO 15.1). O texto pronto está em `SELDON/SELDON_v1_0_pedido_compartilhados.md` (cópia em `agentes/_combinados/` no projeto) | DÉDALO, na thread que juntar #67 e #68 | Os dois PRs na `main` e a inclusão feita numa versão nova de cada arquivo |
| 2 | Bateria não executada | O Matheus roda (ou pede) | 15 casos rodados no destino, média ≥ 1,5 e nenhuma falha impeditiva |
| 3 | Fontes da base (seção 2) de memória, não buscadas | DÉDALO | Busca feita, com link e data, antes de citar para fora |
| 4 | Sem calibragem | SELDON, no primeiro teste real | Primeira linha no histórico da base |
| 5 | Instalar o MiroFish no PC para comparar | Thomas revisa, o Matheus decide | Só se o Matheus pedir |
