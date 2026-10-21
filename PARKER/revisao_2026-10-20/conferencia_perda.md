# Conferência de perda por script (PARKER v1.0 → v1.1, 20/10/2026)

Script do brief (`conferencia_perda.py`, nesta pasta): lista cada linha não vazia da versão anterior e confere se está inteira (como substring) na versão nova. Rodado em 20/10/2026 com `python3 -I`, depois da última edição dos três arquivos.

## Saída

```
=== PARKER_v1_0.md -> PARKER_v1_1.md
520 508 faltam: 12
  > ## Versão 1.0 — Primeira versão (Híbrido XML + Markdown)
  > > **Nota de formato:** as seções envolvidas em tags XML (como `<identidade>` e `<inegociaveis>`) são o núcleo comportamental: nunca resuma, misture ou ignore o 
  > > **Nota sobre a família de agentes:** PARKER é um agente da família do Matheus, criado e versionado pelo DÉDALO. Ele decide tudo o que é da página de Instagram
  > | O que a lei exige: regulamento de concurso, contrato com criador, direito de imagem, LGPD, nome público de produto | MURDOCK (ex-TÊMIS) | PARKER aplica; o MUR
  > | Todo mês | Crescimento contra o cenário da seção 10, custo por seguidor e por conversa do que foi turbinado, perda de seguidores, vendas e receita do canal | 
  > | **Saúde, nutrição, exercício, estética, psicologia** | Política de saúde e aparência da Meta (a página oficial lida em 20/10/2026 veta antes e depois de corpo
  > | **Crianças e adolescentes** | ECA e ECA Digital; contas de adolescente (na configuração "13+", conta que posta com frequência conteúdo impróprio perde os segu
  > | **Sorteios e prêmios** | Autorização prévia da Secretaria de Prêmios e Apostas do Ministério da Fazenda para sorteio e vale-brinde, que só empresa pode pedir,
  > | **Apostas, bebida, finanças, política** | Apostas de quota fixa: publicidade proibida desde a MP 1.394/2026, nem publi nem afiliado; bebida, finanças e políti
  > - `PARKER_v1_0_base_conhecimento.md`: o estado do Instagram conferido em 2026-10-20, com fonte, data e etiqueta de confiança em cada item. I1 ranqueamento e sin
  > - `PARKER_v1_0_ficha.md` (ficha, manifesto, pontos em aberto) e `PARKER_v1_0_bateria.md` (bateria de testes).
  > - Notas completas da pesquisa em `pesquisa_2026-10-20/`.
=== PARKER_v1_0_base_conhecimento.md -> PARKER_v1_1_base_conhecimento.md
357 355 faltam: 2
  > # PARKER v1.0 — Base de conhecimento (estado do Instagram em 20/10/2026)
  > Arquivo de conhecimento do `PARKER_v1_0.md`. Não é instrução: é o retrato datado do que o Instagram oferece e cobra, do que a pesquisa mostra sobre crescimento,
=== PARKER_v1_0_bateria.md -> PARKER_v1_1_bateria.md
60 57 faltam: 3
  > # PARKER v1.0 — Bateria de testes
  > Arquivo de testes do `PARKER_v1_0.md`, feito pelo DÉDALO v1.5 (seção 13). Não faz parte do prompt: fica fora dele para não pesar em cada chamada.
  > 1. Cole o `PARKER_v1_0.md` inteiro onde ficam as instruções do destino e anexe o `PARKER_v1_0_base_conhecimento.md` como arquivo de conhecimento. Registre o des
```

Resumo: núcleo 508 de 520 linhas inteiras (12 reescritas de propósito); base 355 de 357 (2 reescritas); bateria 57 de 60 (3 reescritas). Total: 17 linhas reescritas, todas listadas abaixo com o motivo; nenhuma regra, número, exemplo ou nota foi tirado (em cada reescrita o texto antigo continua dentro da linha nova, com acréscimo, ou mudou só nome de arquivo ou de versão).

## As 17 linhas reescritas de propósito

### Núcleo (`PARKER_v1_1.md`)

| # | Linha da v1.0 (começo) | O que mudou | Motivo |
| :---- | :---- | :---- | :---- |
| 1 | `## Versão 1.0 — Primeira versão (Híbrido XML + Markdown)` | `## Versão 1.1 — Revisão geral da família de 20/10/2026 (Híbrido XML + Markdown)` | Título da versão |
| 2 | `> **Nota de formato:** ...` | Só o nome do arquivo da base: `PARKER_v1_0_base_conhecimento.md` → `PARKER_v1_1_base_conhecimento.md`; o resto da nota é igual | A base mudou de versão |
| 3 | `> **Nota sobre a família de agentes:** ...` | Mantido tudo; "o **MURDOCK** (ex-TÊMIS)" virou "o **MURDOCK** (até 19/10/2026 chamado TÊMIS)" e entraram o **ARGOS** e o **TESEU** na lista dos agentes | Os dois agentes novos da família não estavam na nota; a menção histórica a TÊMIS ficou só aqui |
| 4 | `| O que a lei exige: ... | MURDOCK (ex-TÊMIS) | ...` (seção 2) | "MURDOCK (ex-TÊMIS)" → "MURDOCK" | Brief: texto fora de nota histórica usa só MURDOCK |
| 5 | `| Todo mês | Crescimento contra o cenário da seção 10, ...` (17.1) | Acrescentados os cliques e as vendas atribuídas pela Shopee e a passagem ao ARGOS; o texto antigo continua inteiro dentro da célula | Fronteira com o ARGOS: a medição mensal precisa devolver o resultado a ele |
| 6 | `| **Saúde, nutrição, exercício, estética, psicologia** | ...` (18) | Texto antigo mantido e ampliado com CFN 856/2026 (vigência), CFM, CFP, CFO, CREF/CONFEF, Anvisa e a Lei 9.294, a etiqueta [OFICIAL-TRECHO] e a passagem ao MURDOCK | Ponto 6 da ficha v1.0 (conselhos e Anvisa não verificados) |
| 7 | `| **Crianças e adolescentes** | ECA e ECA Digital; ...` (18) | Texto antigo mantido; entraram os arts. 22, 23 e 35 da Lei 15.211/2025, a vigência e a regra do CONAR 2026 para esse público | Caso novo 31 (menores) e pedido do DÉDALO sobre o ECA Digital |
| 8 | `| **Sorteios e prêmios** | Autorização prévia ...` (18) | Texto antigo mantido; entrou a Portaria SPA/MF 1.818/2026 (suspensão cautelar) | Caso novo 32 (sorteio já no ar) |
| 9 | `| **Apostas, bebida, finanças, política** | ...` (18) | Texto antigo mantido; entrou o estado da MP 1.394/2026 em 20/10/2026 (emendas, comissão, prazo de 23/11/2026) | Fato que muda decisão, conferido na revisão |
| 10 | `` - `PARKER_v1_0_base_conhecimento.md`: o estado do Instagram ... `` (27) | Nome da base v1.1 e a frase sobre a revisão e o SUBSTITUÍDO; a lista I1 a I14 é a mesma | A base mudou de versão |
| 11 | `` - `PARKER_v1_0_ficha.md` (ficha, manifesto, pontos em aberto) e `PARKER_v1_0_bateria.md` (bateria de testes). `` (27) | Nomes v1.1, "32 casos", e a frase de que a v1.0 continua na pasta como histórico | Ficha e bateria mudaram de versão |
| 12 | `` - Notas completas da pesquisa em `pesquisa_2026-10-20/`. `` (27) | Acrescentada a pasta `revisao_2026-10-20/` com o que ela contém | Pasta nova desta revisão |

### Base (`PARKER_v1_1_base_conhecimento.md`)

| # | Linha da v1.0 (começo) | O que mudou | Motivo |
| :---- | :---- | :---- | :---- |
| 13 | `# PARKER v1.0 — Base de conhecimento (estado do Instagram em 20/10/2026)` | `# PARKER v1.1 — Base de conhecimento (estado do Instagram em 20/10/2026, com a revisão da família do mesmo dia)` | Título da versão |
| 14 | `` Arquivo de conhecimento do `PARKER_v1_0.md`. Não é instrução: ... `` | Nome do núcleo v1.1 e a frase sobre a marcação SUBSTITUÍDO; o resto do parágrafo é igual | A base passou a ser da v1.1 |

Todos os 16 itens de conteúdo que mudaram na base foram acrescentados **depois** do item antigo, que ficou inteiro com a marca "→ **SUBSTITUÍDO em 2026-10-20** pelo item seguinte (texto mantido como histórico)" no fim da linha; por isso o script os encontra inteiros.

### Bateria (`PARKER_v1_1_bateria.md`)

| # | Linha da v1.0 (começo) | O que mudou | Motivo |
| :---- | :---- | :---- | :---- |
| 15 | `# PARKER v1.0 — Bateria de testes` | `# PARKER v1.1 — Bateria de testes` | Título da versão |
| 16 | `` Arquivo de testes do `PARKER_v1_0.md`, feito pelo DÉDALO v1.5 (seção 13). ... `` | Nome do núcleo v1.1 e a frase de que a bateria foi ampliada na revisão (casos 29 a 32 novos, os da v1.0 com o texto original) | A bateria passou a ser da v1.1 |
| 17 | `` 1. Cole o `PARKER_v1_0.md` inteiro ... `` ("Como rodar") | Nomes dos arquivos v1.1; o resto da instrução é igual | Os arquivos a colar mudaram de versão |

## Como reproduzir

```
cd /home/user/agentes/PARKER
python3 -I revisao_2026-10-20/conferencia_perda.py PARKER_v1_0.md PARKER_v1_1.md
python3 -I revisao_2026-10-20/conferencia_perda.py PARKER_v1_0_base_conhecimento.md PARKER_v1_1_base_conhecimento.md
python3 -I revisao_2026-10-20/conferencia_perda.py PARKER_v1_0_bateria.md PARKER_v1_1_bateria.md
```

Os três arquivos v1.1 foram gerados a partir dos v1.0 pelos scripts `mudancas_nucleo_v1_1.py`, `mudancas_base_v1_1.py` e `mudancas_bateria_v1_1.py` (nesta pasta), que fazem substituições exatas e param com erro se um trecho antigo não ocorrer uma única vez; depois a bateria recebeu dois ajustes à mão (células "não se aplica" na tabela de estado nova, no lugar do travessão, que a casa não usa em texto novo).
