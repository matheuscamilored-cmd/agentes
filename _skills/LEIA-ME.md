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

## Skills do GPT (desde 01/01/2027)

`python3 _skills/gerar_skill_gpt.py <saída> [slug ...]` gera, a partir de cada `<PASTA>/skill/<slug>/`, a versão para o ChatGPT e o Codex, com um zip por agente (`<slug>_vX_Y_gpt.zip`). As pastas geradas não vão para o GitHub.

- O Codex corta o `SKILL.md` acima de 8.000 bytes. Por isso ele é só a porta de entrada (diz o que ler sempre, o que ler por assunto e o que ler antes de entregar) e o prompt vai inteiro, em partes de até 24 KB, em `references/agente/`. Uma linha única maior que isso fica inteira. O script só termina se as partes juntas derem byte a byte o texto original.
- `gpt/adaptacao.md`: o que usar no GPT onde o texto cita ferramenta do Claude. Cada skill leva a tabela e a lista dos trechos dela.
- `gpt/curtas.json`: a frase curta (25 a 64 caracteres) que aparece na lista do ChatGPT. **Agente novo ganha uma linha aqui**, senão o script para.
- A descrição não pode ter `<` nem `>` (regra do validador do Codex); o script troca ` > ` por vírgula.
