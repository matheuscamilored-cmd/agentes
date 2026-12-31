# Skills do Claude dos agentes

Cada agente tem a sua skill em `<PASTA>/skill/<slug>/`: `SKILL.md` (nome, descrição de quando usar e o prompt inteiro, com um cabeçalho curto) e `references/` (base de conhecimento e arquivos de acompanhamento que o prompt usa). É cópia palavra por palavra; nada é cortado.

- `agentes.json`: para cada agente, a pasta, o nome da skill, a descrição, o prompt da versão em uso e os arquivos de `references/`.
- `gerar_skill.py`: gera a skill de um agente (`python3 _skills/gerar_skill.py ludo`) ou de todos (sem argumento) e confere que cada arquivo de origem está inteiro na skill; termina com erro se faltar uma linha, ou se a descrição passar de 1024 caracteres ou tiver `<` (o envio da skill no claude.ai recusa; caso da ATENA v1.1 em 30/12/2026).
- Thomas e HERMES têm scripts próprios em `THOMAS/skill/` e `HERMES/skill/` (foram os primeiros, em 23/10/2026).

## Versão nova de um agente

1. Troque `prompt` (e `refs`, se a base mudou) do agente em `agentes.json`.
2. `python3 _skills/gerar_skill.py <slug>`.
3. Compacte a pasta `<PASTA>/skill/<slug>/` como `<slug>_vX_Y_skill.zip` (o zip não vai para o GitHub) e deixe no computador do Matheus, em `Projetos ativos\Skills dos agentes`.
4. Ele envia em Configurações > Recursos > Skills > Enviar skill (substitui a anterior).
