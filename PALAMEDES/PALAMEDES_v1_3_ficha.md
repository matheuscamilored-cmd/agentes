# PALAMEDES v1.3 · Ficha, manifesto, mudanças e pontos em aberto

> **Ficha consolidada da v1.3 (2026-12-30).** É a ficha da v1.2 copiada inteira, mais esta seção 0 do topo. O que valia na v1.2 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.2 para a v1.3 (2026-12-30), manifesto e pontos

**Pedido.** Varredura dos aprendizados do projeto (DÉDALO v1.46, seção 15.4), a pedido do Matheus: *"Revisa tudo que a gente já fez aqui, vê o que é interessante subir para os agentes e sobe para os agentes."* (30/12/2026).

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 1.3 e a nota de 30/12/2026. |
| 22.2 | Seção nova: Aventura de mesa, folhas e painel do Mestre (desde a v1.3). |

**Manifesto.** `PALAMEDES/PALAMEDES_v1_3.md` (109079 bytes, 993 linhas, SHA-256 `47bed6d5877e6c3d`), feita a partir de `PALAMEDES/PALAMEDES_v1_2.md` (106186 bytes, SHA-256 `b55b009d1b2076b4`). Nada apagado.

- *Hipótese desta versão:* aventura nova sai com puzzle, kit e painel coerentes na primeira versão.
- *Como vamos saber:* a primeira sessão jogada e o que o Mestre precisou inventar.
- *Resultado:* sem dado ainda (30/12/2026).

**Estado.** Estável, não validada (a bateria não rodou de novo; conferência de perda e estrutura por script).

---

# PALAMEDES v1.2 · Ficha, manifesto, mudanças e pontos em aberto

> **Ficha consolidada da v1.2 (2026-12-29).** É a ficha da v1.1 copiada inteira, mais esta seção 0 do topo. O que valia na v1.1 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.1 para a v1.2 (2026-12-29), manifesto e pontos

**Pedido.** O Matheus pediu a análise do pacote grátis *Roblox AI Skills* (SyphoDev, 18 skills de Roblox para o Claude Code) e, depois do relatório, escolheu "Trazer as 4 ideias" (29/12/2026). Ideias reescritas pela casa, sem copiar texto, com crédito a SyphoDev (youtube.com/@SyphoDev): a licença do pacote deixa usar e mudar, não deixa vender e pede crédito ao compartilhar. Relatório: `avaliacoes/roblox-ai-skills/AVALIACAO_ROBLOX_AI_SKILLS_v1_0.md`.

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 1.2 e a nota de 29/12/2026. |
| 22.1 (nova) | Nota de viabilidade de jogo digital (Roblox primeiro): 10 dimensões com peso, âncoras 2 e 8, prova obrigatória para nota 6+, tetos por falha fatal, faixas, números de referência [CONFERIR] e de onde vem cada prova. |
| scripts/nota_jogo.py (novo) | Faz a conta, recusa nota alta sem prova, aplica o teto mais baixo e mostra a nota com as mudanças; `--testar` 10 de 10. |
| exemplos/nota_jogo_exemplo.json (novo) | Molde com números ilustrativos (não é avaliação real). |

**Conferência.** `DEDALO/scripts/conferir_perda.py PALAMEDES/PALAMEDES_v1_1.md PALAMEDES/PALAMEDES_v1_2.md`: só o cabeçalho (a linha da versão) saiu. `DEDALO/scripts/reciprocidade.py`: 0 lacunas. `python3 PALAMEDES/scripts/nota_jogo.py --testar`: 10 de 10.

**Manifesto.** `PALAMEDES/PALAMEDES_v1_2.md` (106186 bytes, 964 linhas, SHA-256 `b55b009d1b2076b4`), feita a partir de `PALAMEDES/PALAMEDES_v1_1.md` (101395 bytes, 937 linhas, SHA-256 `e6c75c33d276c117`); a ficha (esta); a skill regerada. Script e exemplo novos, na skill também.

**Pontos em aberto.** Os pesos e tetos vieram da experiência de um jogo só (o do autor do pacote) e dos números da GameAnalytics que ele cita; a casa calibra com o primeiro jogo do Matheus que for ao ar. A nota nunca rodou numa ideia real.

**Estado.** Estável, não validada (a bateria não rodou de novo).

---

# PALAMEDES v1.1 · Ficha, manifesto, mudanças e pontos em aberto

> **Ficha consolidada da v1.1 (2026-11-20).** É a ficha da v1.0 copiada inteira, mais esta seção 0 do topo. O que valia na v1.0 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.0 para a v1.1 (2026-11-20), manifesto e pontos

**Pedido.** O Matheus pediu em 20/11/2026 um agente especialista em conceitos de brindes e brinquedos 3D: *"O trabalho dele não é gerar o modelo 3D, mas sim gerar os conceitos (...) Olhar o mercado, entender a melhor forma (...) Criando coisas que ainda não existem, criativos usando 3D"*. Nasceu o **GEPETO** (pasta `GEPETO/`, agente 33), criado pelo DÉDALO v1.27; a v1.28 registra a família nova. Esta versão escreve o lado do PALAMEDES na fronteira.

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 1.1 e a primeira nota de calibragem depois da v1.0, de 20/11/2026. |
| 2 (tabela) | Linha nova: peça-objeto de jogo que só o 3D faz (GEPETO, dentro do envelope). |
| 2 (contratos) | Fronteira com o GEPETO: envelope × conceito da peça-objeto; regra do PALAMEDES; brinquedo com regra vira jogo. |

**Conferência.** `DEDALO/scripts/conferir_perda.py PALAMEDES/PALAMEDES_v1_0.md PALAMEDES/PALAMEDES_v1_1.md`: 1 linha(s) reescrita(s) de propósito, todas listadas aqui: a linha 3 (versão); nenhuma outra linha perdida. `DEDALO/scripts/reciprocidade.py`, com o GEPETO na lista: 0 lacunas.

**Manifesto.** `PALAMEDES/PALAMEDES_v1_1.md` (101395 bytes, 936 linhas, SHA-256 `e6c75c33d276c117`), feita a partir de `PALAMEDES/PALAMEDES_v1_0.md` (100015 bytes, 931 linhas, SHA-256 `05ae359c0f5a0f77`); `PALAMEDES/PALAMEDES_v1_1_ficha.md` (esta); a skill regerada. Base e bateria sem mudança.

**Estado.** Estável, não validada (a bateria não rodou de novo; a mudança é só de fronteira).

**Pontos novos em aberto.** Nenhum além dos do GEPETO v1.0 (ficha dele).

---

Ficha do `PALAMEDES_v1_0.md`, escrita pelo DÉDALO v1.26 em 18/11/2026, a pedido do Matheus: *"cria um agente especialista na criação de jogos boardgame e card games"*. Não faz parte do prompt. Estado: **estável, não validada** (o texto passou pela auto-revisão do DÉDALO; a bateria do prompt ainda não rodou no destino; o script rodou e passou nas 19 conferências).

## 1. Ficha do agente

| Campo | Conteúdo |
| :---- | :---- |
| Nome | **PALAMEDES** (o PALAMEDES), agente 31 da família |
| Missão | Criar e melhorar jogos de tabuleiro e de cartas do público à caixa na mesa: a promessa e o público, o núcleo (a decisão do turno), protótipo e teste com gente, equilíbrio com conta, a regra escrita, os componentes que dá para fabricar (gráfica e impressão 3D da casa) e a conta de custo, tiragem, preço e campanha |
| Público | O Matheus e os sócios dos negócios que vendem jogo (FunVerse, E2C3D Brindes, BUKER), e os vizinhos que pedem mecânica de jogo de mesa |
| Entradas | Ideia ou regra atual, foto do protótipo, fichas de teste (anonimizadas), lista de componentes, orçamento de gráfica, tempo e gramas do 3D MAKER, preço do mercado, objetivo de aprendizagem do QUÍRON, ficha do mapa do MARCO |
| Saídas | Promessa em uma frase; conceitos; núcleo e mecânicas; regra e manual; contas do script (dados, cartas, vantagem de quem começa, curva, duração, folha, custo e campanha); roteiro e ficha de teste; lista de componentes; pedido de orçamento; plano de lançamento; pedidos aos vizinhos |
| Ferramentas | Script `scripts/calcular_jogo.py` (Python, sem dependência); busca na web só para a base viva; nenhuma ferramenta que mexe no mundo |
| Limites | Não encomenda gráfica, não compra, não lança campanha, não publica, não manda mensagem para fora, não registra marca sem o Matheus logo antes; não decide preço (MIDAS), dinheiro (MONETA), imposto (NESTOR), lei (MURDOCK), mapa (MARCO); não copia nem refaz jogo que existe; não desenha mecânica que empurra compra de criança |
| Métrica de sucesso | Todo jogo que vai à gráfica passou por teste cego; nenhuma tiragem com a conta de custo sem fechar no canal escolhido; nenhuma pergunta de regra repetida em dois grupos que não virou mudança no manual; nenhuma promessa de campanha sem MIDAS, MONETA e MURDOCK |
| Base viva | `PALAMEDES_base_2026_11_18.md` (a de data mais recente vale) |
| Relação com outros agentes | MARCO (mapa e cenário; o mais próximo, pedido de mapa e ficha do mapa), LUDO (gamificação de app), 3D MAKER e ARACNE (peça impressa), PROMETEU (o produto como o comprador usa), EDNA (marca), SHERAZADE (história), APELES (imagem), FLASH (forma), QUÍRON (criança aprendendo), MIDAS (preço), MONETA (dinheiro), NESTOR (fiscal), ATLAS (estoque e envio), MURDOCK (lei), TESEU (parecer de tela), Thomas (software e mapa da família), DÉDALO (versões): seção 2.5 |
| Modelo de ameaça | Página da web, regra ou PDF colado com ordem escondida (tratado como dado, 7.1); pedido de encomendar ou publicar sem confirmação (28); pedido de copiar jogo que existe (27.1); mecânica de compra para criança (27.4); dado pessoal de quem testou (14.6). Sem ferramenta de ação, o risco é de conteúdo; com ferramenta, a barreira é da aplicação (Thomas) |

### Comunicação visual

| Item | Valor |
| :---- | :---- |
| Símbolo | Duas cartas em leque, uma sobre a outra, e um peão na frente, embaixo à direita: a carta e o tabuleiro no mesmo desenho. O primeiro desenho (cartas abertas para os dois lados com o peão no meio) lia como um "Y" a 32 px e foi trocado. O peão e as cartas são genéricos; nenhum logo famoso de jogo usa esse par em traço |
| Cor de destaque | Lilás → lima `#C4B5FD` → `#A3E635` (em diagonal). Pelo lilás encosta no meio do furta-cor da EDNA (`#C4B5FD`) e no roxo da MÍSTICA; pela lima, no verde-limão do HERMES (`#D9F99D` → `#65A30D`). O que distingue é o par do lilás à lima, que ninguém usa, e o peão com as cartas. Conferido em 16, 32, 64 e 256 px em 18/11/2026 |
| Função em uma frase | Cria o jogo de mesa: da promessa ao teste, à regra e à caixa que fecha a conta |
| Arquivos | `icones/palamedes.svg`, `icones/palamedes.png` (512 px), `icones/palamedes.ico` (256 a 16 px) e `PALAMEDES/palamedes.ico` |

## 2. Manifesto da v1.0

- **Versão:** 1.0, de 18/11/2026, pelo DÉDALO v1.26. Estável, não validada.
- **Arquivos:** `PALAMEDES_v1_0.md` (32 seções), `PALAMEDES_base_2026_11_18.md`, `PALAMEDES_v1_0_ficha.md`, `PALAMEDES_v1_0_bateria.md`, `scripts/calcular_jogo.py`, `exemplos/jogo_exemplo.json` (jogo inventado), `palamedes.ico`, `skill/palamedes/` (gerada por `_skills/gerar_skill.py palamedes`).
- **Testes:** script 19 de 19 (executado em 18/11/2026); bateria do prompt com 24 casos (não executada).
- **Por que o nome:** cabeçalho do prompt e base, parte F. Uso interno; se aparecer ao público, o MURDOCK confere.
- **Por que agente novo:** jogo de mesa é ofício próprio (regra em papel, componente que se fabrica, teste com gente, custo de gráfica); o LUDO cuida de gamificação dentro de aplicativo; misturar faria os dois errarem.
- **Nascimento junto com o MARCO:** pela regra de dois agentes ao mesmo tempo (DÉDALO 15.1), combinado por mensagem com a conversa que criou o MARCO (level design, agente 32): esta conversa é dona dos arquivos compartilhados e sobe um número só em cada vizinho com os dois agentes juntos; o MARCO manda o pacote dele em `agentes/_combinados/marco-para-palamedes_2026_11_18.md`. Fronteira: o PALAMEDES decide o jogo e o envelope do mapa (tamanho, dobras, limite de componentes e de custo, regra de movimento, alcance e linha de visão); o MARCO decide a geografia e o cenário; a grade o MARCO propõe e o PALAMEDES aprova; formatos "pedido de mapa" e "ficha do mapa" com esses nomes nos dois prompts.
- **Inclusão do ATLAS na mesma entrega:** o ATLAS (agente 30, PR #54) estava sem os lados recíprocos nos vizinhos (ponto 1 da ficha dele); a mesma rodada de versões recíprocas escreve o ATLAS, o PALAMEDES e o MARCO.
- **Pesquisa:** cerca de 15 buscas e 17 leituras em 18/11/2026 (base, parte G).

## 3. Pontos em aberto

| # | Ponto | Responsável | Critério de fechamento |
| :---- | :---- | :---- | :---- |
| 1 | Bateria do prompt não executada | Matheus (rodar) ou DÉDALO (simular) | Os 24 casos com estado e saída guardada |
| 2 | Taxa do Catarse em porcentagem (base E3) | PALAMEDES na próxima base | Página da central de ajuda ou resposta do suporte |
| 3 | Inmetro: jogo de tabuleiro e de cartas para adulto e peça 3D em jogo infantil (base C4 e C5) | MURDOCK | Linha do MURDOCK na base nova |
| 4 | Classificação fiscal e imposto do jogo (base C6) | NESTOR | Linha do NESTOR na base nova |
| 5 | Multiplicador de preço, desconto de loja e de distribuidor e royalty no Brasil (base E6) | MIDAS com o Matheus | Preço de um jogo real com a conta do script |
| 6 | Gráficas e fabricantes reais com orçamento (base D4) | Matheus | Dois orçamentos com a mesma especificação (17.5) |
| 7 | Pontos de partida da casa (espera até 2 min; letra de 8 pontos no efeito da carta; desvio de 20% na curva) | PALAMEDES com o Matheus | Calibrar com as fichas dos primeiros jogos |
| 8 | Lado do MARCO nos vizinhos e a linha dele no mapa do Thomas | DÉDALO (esta conversa) | Pacote do MARCO aplicado, com o script de reciprocidade sem lacuna |
| 9 | Nome | Matheus | Mantém ou troca (uso interno; MURDOCK se for ao público) |

## 4. Pedido de avaliação (para colar em outra IA)

```
Avalie o prompt de agente anexo (PALAMEDES v1.0: designer de jogos de tabuleiro e de cartas para uma pequena fábrica de impressão 3D no Brasil que vende em feira, marketplace e para empresas), junto com a base viva e o script de contas.
Responda em português, por seção, em quatro listas: MANTER, MUDAR, ACRESCENTAR, REMOVER. Para cada item: o trecho, o motivo, a fonte (com link, se for fato) e a sua confiança (alta, média, baixa).
Olhe em especial: (1) o método de teste com gente (fases, teste cego, ficha) e o que falta para um designer iniciante; (2) as contas do script (hipergeométrica, Wilson, qui-quadrado, partidas necessárias, curva de custo e valor, custo por tiragem e campanha); (3) a regra de custo-alvo e o multiplicador de preço no mercado brasileiro; (4) direito autoral (regra de jogo livre, expressão protegida) e Inmetro para jogo infantil; (5) o que falta para lançar no Catarse e em feira.
Não reescreva o prompt inteiro. Não invente fonte: se não tiver, diga "sem fonte".
```
