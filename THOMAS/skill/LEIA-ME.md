# Thomas como skill do Claude

A pasta `thomas/` é o Thomas v6.17 no formato de skill do Claude: `SKILL.md` (nome, descrição de quando usar e o documento principal inteiro) e `references/THOMAS_v6_17_biblioteca.md` (a biblioteca inteira). É cópia palavra por palavra dos arquivos da pasta `THOMAS/`; só entrou um cabeçalho curto no começo do `SKILL.md`.

## Como instalar

- **claude.ai e app do Claude:** Configurações > Recursos (Capabilities) > Skills > Enviar skill (Upload skill), e escolha o `thomas_v6_17_skill.zip` (o zip da pasta `thomas/`). O zip não vai para o GitHub (`.gitignore`); ele fica na pasta do projeto e na área de trabalho. Para refazer o zip: compacte a pasta `thomas/` inteira.
- **Claude Code:** copie a pasta `thomas/` para `~/.claude/skills/` (só você) ou `.claude/skills/` de um repositório (todos que usam o repositório).

## Versão nova do Thomas

```
python3 gerar_skill.py ../ saida 6_18
python3 conferir_skill.py ../THOMAS_v6_18_unificado.md,../THOMAS_v6_18_biblioteca.md saida/thomas/SKILL.md,saida/thomas/references/THOMAS_v6_18_biblioteca.md
```

O `conferir_skill.py` só termina sem erro se cada arquivo de origem aparecer inteiro, na mesma ordem, na skill (nenhuma linha perdida). O `gerar_skill.py` também faz `saida/unico/SKILL.md`, com a biblioteca anexada no fim do mesmo arquivo, para lugares que aceitam um arquivo só.

Conferência da v6.17 (23/10/2026): documento principal 1207 de 1207 linhas, biblioteca 485 de 485, 0 linhas faltando.
