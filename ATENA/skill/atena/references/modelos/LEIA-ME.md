# Moldes da ATENA

- `curso_modelo.json`: o desenho do curso que o `conferir_curso.py` lê (passa com nota 100 do jeito que está; troque os `<...>`). O campo `revisa` de uma aula leva o id de uma aula de um módulo ANTERIOR (é o que faz o espaçamento).
- `ebook_modelo.md`: o manuscrito que o `conferir_ebook.py` confere e o `montar_ebook.py` transforma em EPUB e PDF. Cabeçalho entre `---`, título com `#`, capítulo com `##`, e as partes "Faça agora", "Teste-se" e "Em uma frase" com `###`.
