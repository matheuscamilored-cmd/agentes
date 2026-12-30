# HERMES como skill do Claude

A pasta `hermes/` é o HERMES v1.24 no formato de skill do Claude: `SKILL.md` (nome, descrição de quando usar e o prompt inteiro) e `references/HERMES_v1_9_base_conhecimento.md` (a base de conhecimento inteira, sem mudança desde a v1.9) e, desde a v1.20, `references/scripts/` (os scripts da pasta `HERMES/scripts/`, hoje o `medir.py`). É cópia palavra por palavra dos arquivos da pasta `HERMES/`; só entrou um cabeçalho curto no começo do `SKILL.md`.

## Como instalar

- **claude.ai e app do Claude:** Configurações > Recursos (Capabilities) > Skills > Enviar skill, e escolha o `hermes_v1_24_skill.zip` (o zip da pasta `hermes/`). O zip não vai para o GitHub (`.gitignore`); ele fica na pasta do projeto e na área de trabalho.
- **Claude Code:** copie a pasta `hermes/` para `~/.claude/skills/` ou `.claude/skills/` de um repositório.

## Versão nova do HERMES

```
python3 gerar_skill.py ../ saida 1_10 1_9
python3 conferir_skill.py ../HERMES_v1_10.md,../HERMES_v1_9_base_conhecimento.md saida/hermes/SKILL.md,saida/hermes/references/HERMES_v1_9_base_conhecimento.md
```

O último número do `gerar_skill.py` é a versão da base que o prompt novo usa (seção 24 dele). O `conferir_skill.py` só termina sem erro se cada arquivo de origem aparecer inteiro, na mesma ordem, na skill.

Conferência da v1.8 (23/10/2026): prompt 815 de 815 linhas, base 228 de 228, 0 linhas faltando.

Conferência da v1.9 (24/10/2026): prompt 818 de 818 linhas, base 251 de 251, 0 linhas faltando.

Conferência da v1.10 (28/10/2026): prompt 823 de 823 linhas, base 251 de 251, 0 linhas faltando.

Conferência da v1.11 (03/11/2026): prompt 831 de 831 linhas, base 251 de 251, 0 linhas faltando.

Conferência da v1.12 (09/11/2026): prompt 836 de 836 linhas, base 251 de 251, 0 linhas faltando.

Conferência da v1.13 (11/11/2026): prompt 841 de 841 linhas, base 251 de 251, 0 linhas faltando.

Conferência da v1.14 (20/11/2026): prompt 846 de 846 linhas, base 251 de 251, 0 linhas faltando.

Conferência da v1.15 (23/11/2026): prompt 851 de 851 linhas, base 251 de 251, 0 linhas faltando.

Conferência da v1.17 (26/11/2026): prompt 871 de 871 linhas, base 251 de 251, 0 linhas faltando. Feita a partir da v1.16 (a da ÁRTEMIS), com a seção 13.1 nova (Método Enxuto do DÉDALO v1.34).

Conferência da v1.19 (26/11/2026): prompt 881 de 881 linhas, base 251 de 251, 0 linhas faltando. Feita a partir da v1.18 (lado do SELDON), com a fronteira da ARIADNE (SEO local e busca por IA) na seção 2.

Conferência da v1.20 (26/11/2026): prompt 943 de 943 linhas, base 251 de 251, 0 linhas faltando. Desde a v1.20 o `gerar_skill.py` copia a pasta `HERMES/scripts/` para `references/scripts/` e o cabeçalho da skill diz onde ela está.

Conferência da v1.23 (30/12/2026): prompt 960 de 960 linhas, base 251 de 251, 0 linhas faltando. Feita a partir da v1.21, com a seção 9.6 nova (rascunho no Gerenciador).

Conferência da v1.24 (30/12/2026): prompt 1006 de 1006 linhas, base 251 de 251, 0 linhas faltando. Feita a partir da v1.23 (rascunho no Gerenciador), com a 9.7 (Google Pesquisa para serviço) e a 13.4 (SaaS pequeno sem sinal).
