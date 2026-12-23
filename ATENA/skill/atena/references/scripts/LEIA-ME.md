# Scripts da ATENA (biblioteca padrão do Python 3, sem rede)

| Script | Para quê | Teste |
| :-- | :-- | :-- |
| `conferir_curso.py curso.json [--json] [--publico iniciante]` | Regras C1 a C13 do desenho do curso: promessa, objetivos que se observam (Bloom), alinhamento nos dois sentidos, aula até 6 min, carga de conceitos, prática de lembrar com explicação, revisão espaçada, pré-requisitos, primeira vitória em 15 min, truque que carrega o conteúdo, gancho, projeto final, duração, curso só de vídeo | `--testar` (19) |
| `conferir_ebook.py livro.md [--tipo isca\|pago\|livro] [--alvo 50] [--json]` | Regras E1 a E12 do manuscrito: estrutura, Flesch em português (Martins 1996), frase e parágrafo longos, imagem sem descrição, salto de título, tempo de leitura, "você", Teste-se, links, muletas de texto de máquina, número sem fonte | `--testar` (16) |
| `montar_ebook.py livro.md --saida pasta [--pagina A5\|A4\|6x9] [--pdf] [--declarar-conformidade]` | Markdown para EPUB 3 (semântica epub:type + papel ARIA, sumário, metadados de acessibilidade) e HTML de impressão (a capa vem do campo `capa:` do cabeçalho); `--pdf` usa o Chromium do computador (variável `CHROME`) | `--testar` (17) |
| `revisar.py curso.json --saida pasta [--inicio AAAA-MM-DD] [--reter 90] [--ritmo 7]` | Cartões para o Anki (`cartoes.tsv`), calendário de liberação e de revisão espaçada (Cepeda 2008) e os lembretes "responda sem olhar" | `--testar` (9) |

`_atena.py` é a biblioteca comum (sílabas, Flesch, verbos de Bloom). Total: 61 testes, todos passando em 23/12/2026.

Depois de montar, confira com as ferramentas oficiais (no PC ou aqui): `java -jar epubcheck.jar livro.epub` (W3C, BSD-3) e `ace livro.epub` (DAISY, MIT). As duas não vêm no repositório.
