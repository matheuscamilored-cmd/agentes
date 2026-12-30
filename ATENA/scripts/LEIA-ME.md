# Scripts da ATENA (biblioteca padrão do Python 3, sem rede)

| Script | Para quê | Teste |
| :-- | :-- | :-- |
| `conferir_curso.py curso.json [--json] [--publico iniciante]` | Regras C1 a C19 do desenho do curso: promessa, objetivos que se observam (Bloom), alinhamento nos dois sentidos, aula até 6 min, carga de conceitos, prática de lembrar com explicação, revisão espaçada, pré-requisitos, primeira vitória em 15 min, truque que carrega o conteúdo, gancho, projeto final, duração, curso só de vídeo; desde a v1.1, mito de aprendizagem (C14, falha), quiz sem nota mínima ou sem nova tentativa (C15), prática sem exemplo resolvido antes (C16, menos no público avançado), vídeo sem pergunta no fim (C17), análise de tarefa que falta ou em rascunho (C18), teste com gente que falta ou com menos de 3 pessoas (C19) | `--testar` (28) |
| `conferir_ebook.py livro.md [--tipo isca\|pago\|livro] [--alvo 50] [--json]` | Regras E1 a E15 do manuscrito: estrutura, Flesch em português (Martins 1996), frase e parágrafo longos, imagem sem descrição, salto de título, tempo de leitura, "você", Teste-se, links, muletas de texto de máquina, número sem fonte; desde a v1.1, mito de aprendizagem (E13, falha), sigla sem o nome por extenso na primeira vez (E14) e voz passiva em mais de 15% das frases (E15), as duas da Lei 15.263/2025 de linguagem simples | `--testar` (20) |
| `montar_ebook.py livro.md --saida pasta [--pagina A5\|A4\|6x9] [--pdf] [--declarar-conformidade]` | Markdown para EPUB 3 (semântica epub:type + papel ARIA, sumário, metadados de acessibilidade) e HTML de impressão (a capa vem do campo `capa:` do cabeçalho); `--pdf` usa o Chromium do computador (variável `CHROME`) | `--testar` (17) |
| `revisar.py curso.json --saida pasta [--inicio AAAA-MM-DD] [--reter 90] [--ritmo 7]` | Cartões para o Anki (`cartoes.tsv`), calendário de liberação e de revisão espaçada (Cepeda 2008) e os lembretes "responda sem olhar" | `--testar` (9) |

`_atena.py` é a biblioteca comum (sílabas, Flesch, verbos de Bloom e, desde a v1.1, os mitos, a voz passiva e as siglas). Total: 74 testes (28 + 20 + 17 + 9), todos passando em 30/12/2026.

O caçador de mitos não marca quem está desmentindo o mito: se a frase tem "mito", "não existe", "sem base", "derrubad" ou "falso" perto, passa.

Depois de montar, confira com as ferramentas oficiais (no PC ou aqui): `java -jar epubcheck.jar livro.epub` (W3C, BSD-3) e `ace livro.epub` (DAISY, MIT). As duas não vêm no repositório. Na nuvem, como root, o Ace roda pelo `npx ace-puppeteer` com `PUPPETEER_EXECUTABLE_PATH` apontando para o Chromium (o `ace` comum usa o Electron, que recusa root).
