# r3 · E-books livres por dentro (23/12/2026)

Lidos pelo GitHub (os sites deles não abrem na nuvem): só a estrutura, nada de texto copiado.

## Standard Ebooks · `standardebooks/marcus-aurelius_meditations_george-long` (produção CC0; ferramenta GPL-3.0)

- Pasta: `mimetype`, `META-INF/container.xml`, `epub/content.opf`, `epub/toc.xhtml`, `epub/css/` (core, se, local),
  `epub/images/` (capa e folha de rosto em SVG) e `epub/text/` com um arquivo por parte.
- Ordem: capa, folha de rosto (titlepage), créditos (imprint), os 12 livros (chapter), notas no fim (endnotes),
  colofão (colophon) e licença (uncopyright).
- Cada capítulo é uma `<section epub:type="chapter">` com o título em `<h2>`; nota de rodapé vira link
  `epub:type="noteref"` para `endnotes.xhtml`.
- Metadados de acessibilidade completos: `dcterms:conformsTo` "EPUB Accessibility 1.1 - WCAG 2.2 Level AA",
  certificado por eles, `accessMode textual`, `accessModeSufficient textual`, recursos `alternativeText`,
  `displayTransformability`, `readingOrder`, `structuralNavigation`, `tableOfContents`, `unlocked`; risco `none`.
- O que veio para a ATENA: a ordem das partes, a semântica (epub:type + papel ARIA) e os metadados no
  `montar_ebook.py`, sem a parte de declarar conformidade sem conferir.

## OpenStax · `openstax/osbooks-prealgebra-bundle` (CC BY-NC-SA 4.0; a OpenStax pede que o texto não alimente IA)

- 270 módulos lidos só pelas classes (contagem por script, nenhum parágrafo lido para reuso).
- O livro aberto é um curso em forma de livro. As caixas que mais se repetem:
  "Try It" (4.734: depois de cada exemplo resolvido, um parecido para a pessoa fazer), "Be Prepared" (555: um
  teste curto do pré-requisito antes da seção), "How To" (298: passo a passo numerado), "Key Concepts" (205),
  "Practice Makes Perfect" (204), "Writing Exercises" (205: explicar com as próprias palavras), "Everyday Math"
  (139: a conta no dia a dia), "Self Check" (46: a pessoa avalia o que já sabe fazer), "Review Exercises" e
  "Practice Test" no fim do capítulo.
- O que veio para a ATENA (ideia, não texto): exemplo resolvido + um parecido logo depois; teste do
  pré-requisito no começo; "Faça agora" e "Teste-se" em todo capítulo; a autoavaliação no fim.
