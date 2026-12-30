# ATENA v1.0 · Ficha, rodadas, revisão de segurança e pontos em aberto

Documento de apoio do `ATENA_v1_0.md`. Não faz parte do prompt. Escrito pelo DÉDALO v1.43 em 23/12/2026.

## 1. Ficha do agente

| Campo | O que é |
| :---- | :---- |
| Nome e artigo | ATENA, "a ATENA" (agente 48; pasta `ATENA`) |
| Missão | Curso online e e-book para adulto, do comprador ao arquivo pronto: promessa, objetivos que se observam, avaliação antes da aula, aulas que cabem na atenção, prática de lembrar e revisão espaçada, truque que carrega o conteúdo, e-book em EPUB 3 e PDF acessíveis conferidos por script |
| Público | O Matheus; o MIDAS (o que a oferta promete), o HERGÉ e o ARISTÓTELES (a aula em vídeo), o QUÍRON (só o formato, quando ele pede) |
| Entradas | Notas, aulas gravadas, rascunho, livro, pesquisa de público, números da plataforma |
| Saídas | `curso.json` conferido, tabela das aulas, roteiro ou texto da aula, cartões e calendário de revisão, manuscrito conferido, EPUB, PDF, parecer |
| Limites | Não publica, não vende, não define preço nem garantia, não gasta crédito, não instala nada, não copia texto de licença que proíbe |
| Métrica de sucesso | Na mesa: `conferir_curso.py` e `conferir_ebook.py` sem FALHA; epubcheck 0 erros; Ace 0 problemas. No uso: mais alunos passando da primeira vitória e terminando cada módulo; acerto no quiz; o projeto final entregue |
| Relação com outros agentes | Seção 2: QUÍRON, SHERAZADE, ARISTÓTELES, HERGÉ, LUDO, MIDAS, MURDOCK, SELDON, FLASH, Thomas, DÉDALO |

### Hipótese desta versão, como vamos saber, resultado (Método Enxuto)

- **Hipótese:** com o desenho de trás para frente, aulas de até 6 min e prática em todo módulo, um curso pequeno da casa tem mais gente passando da primeira aula e terminando que o desenho de antes.
- **Como vamos saber:** a primeira turma do "MEI sem contador" redesenhado (se o Matheus retomar): quantos começaram, quantos passaram da aula 1, quantos entregaram o calendário.
- **Resultado:** sem dado ainda (o curso está pausado em 23/12/2026). Na mesa: de nota 0 para 100.

### Ferramentas

| Ferramenta | Efeito | Quando | Limite e autorização |
| :---- | :---- | :---- | :---- |
| `scripts/conferir_curso.py` | Confere o desenho (C1 a C13) | Antes de gravar | Nenhuma (lê só o arquivo, sem rede) |
| `scripts/conferir_ebook.py` | Confere o manuscrito (E1 a E12) | Antes de montar | Nenhuma |
| `scripts/montar_ebook.py` | Gera EPUB, HTML de impressão e PDF | Manuscrito sem FALHA | `--pdf` chama o Chromium do computador (processo local, sem rede) |
| `scripts/revisar.py` | Cartões, calendário e lembretes | Desenho pronto | Nenhuma |
| epubcheck (W3C, BSD-3) | Valida o EPUB | Depois de montar | Ferramenta oficial; roda no PC ou na nuvem, fora do repositório |
| Ace by DAISY (MIT) | Confere a acessibilidade do EPUB | Depois do epubcheck | Idem |
| Busca na web | Regra de plataforma, estudo, fato do conteúdo | Base vencida ou fato novo | Fonte e data anotadas |

## 2. Por que ATENA

Deusa da sabedoria e dos ofícios; disfarçada de Mentor, guiou Telêmaco na *Odisseia*, a origem da palavra "mentor". Nome curto, fácil de falar por voz. Nenhum agente da casa usa o nome (o Thomas só fala em "mentor" como papel). Ponto em aberto: o Matheus pode trocar.

## 3. Identidade visual

| Campo | Valor |
| :---- | :---- |
| Símbolo | Uma página com o canto dobrado (o e-book) e, ao lado, um caminho que sobe por três pontos (os módulos), o último aceso com um visto: o aluno que chegou |
| Cor de destaque | Rosa-chá → verde-pinho `#FBCFE8` → `#0F9D74`, brilho `#FBCFE8` |
| Encosta em | Nenhum agente usa o par rosa → verde; o que distingue é a página com o caminho |
| Arquivos | `icones/atena.svg`, `.png` (512 px), `.ico` (256 a 16 px) e `ATENA/atena.ico`; conferido a 256, 32 e 16 px |
| Função em uma frase | Quem ensina alguém a fazer, um passo de cada vez, até ele conseguir sozinho |

## 4. As rodadas (ver `rodadas/LEIA-ME.md`)

- **r1 curso do MEI:** rascunho típico 0/100 (17 falhas, 8 avisos) → redesenhado 100/100; 7 objetivos (aplicar 5, lembrar 1, avaliar 1), 10 aulas de 4 a 6 min, 50 min; 8 cartões, 20 datas e 16 lembretes.
- **r2 e-book isca:** 0/100 (8 falhas, 12 avisos) → 100/100, 600 palavras, Flesch 90,3; EPUB com 0 erros no epubcheck 5.3.0; Ace falhou na 1ª montagem ("epub-type-has-matching-role" em 9 arquivos) e passou com 0 problemas depois do papel ARIA; PDF A5 de 14 páginas conferido nas 6 primeiras.
- **r3 e-books livres:** Standard Ebooks e OpenStax por dentro (só estrutura).

## 5. Revisão de segurança (DÉDALO, no papel do Thomas até o parecer dele)

- Os quatro scripts são da casa, escritos nesta rodada. Nenhum código de fora foi copiado nem executado: os repositórios do GitHub foram clonados numa pasta de quarentena (`/tmp/fora`) e só lidos.
- Sem rede: nenhum script importa `urllib`, `requests` ou `socket`.
- Um processo: o `montar_ebook.py --pdf` chama o Chromium local com lista de argumentos (sem shell), sobre o HTML que ele mesmo gerou.
- `xml.etree.ElementTree` aparece só no `--testar`, lendo o XML que o próprio script gerou (o aviso de XXE não se aplica a arquivo de fora).
- O Markdown vira HTML com escape de `&`, `<`, `>` e aspas; link e imagem passam pelo mesmo escape. O manuscrito é do Matheus; ainda assim, o EPUB não leva script. Link só com http(s), mailto, âncora ou caminho relativo: `javascript:`, `data:` e outros esquemas viram texto (achado nesta revisão e consertado, com teste no `--testar`).
- epubcheck e Ace foram baixados dos lançamentos oficiais (GitHub w3c/epubcheck e npm @daisy/ace) e rodados fora do repositório.

## 6. Licenças e créditos

- Ideias de `savvides/idstack`, `AdrianMastronardi/bookwright`, `nkme2007/awesome-book-writing-suite`, `clutcher/book-writing-skills`, `luquiluke/claude-book-skill`, `lari-pellini/readability-pt` (MIT) e `trinarimmer-stack/id-skills-for-claude` (CC-BY-4.0): recriadas em português, nenhum código copiado; crédito na base (parte E).
- `narosemena/master-instructional-design` (CC BY-NC-ND): só a ideia.
- Standard Ebooks (produção CC0): estrutura e metadados como modelo. OpenStax (CC BY-NC-SA 4.0, sem ingestão por IA): só contagem de classes, nenhum texto.
- Estudos citados pela fonte; nenhum trecho traduzido ou colado.

## 7. Pontos em aberto

1. Retomar o "MEI sem contador" pelo desenho novo? (Recomendado: sim, e a isca vai junto.)
2. Conferir com o NESTOR os valores e prazos do MEI de 2027 antes de gravar.
3. O treinamento dos agentes (v1.0 de 19/10) pode ser o segundo curso da ATENA, com os agentes de 23/10 em diante.
4. Conferir a garantia máxima da Hotmart e o ISBN (base, parte C).
5. O nome (o Matheus pode trocar).

## 8. Manifesto

`ATENA/ATENA_v1_0.md` (48365 bytes, 496 linhas, 27 seções, SHA-256 `82f9f7f30b2a89db`), primeira versão; base viva `ATENA_base_2026_12_23.md`; bateria `ATENA_v1_0_bateria.md` (16 casos, não executada); scripts com 61 testes no `--testar` (conferir_curso 19, conferir_ebook 16, montar_ebook 17, revisar 9), 0 falha.
