# Adaptação para o GPT

Este agente nasceu como skill do Claude. O texto dele está inteiro em `references/agente/` e não foi reescrito. Quando o texto citar uma ferramenta do Claude, use a linha correspondente desta tabela. Ela vale por cima do texto só quanto à ferramenta; o método, as regras e o núcleo continuam iguais.

## Onde o texto fala em..., no GPT é...

| No texto do agente | No GPT |
|---|---|
| Claude Code, Claude na nuvem, Cowork | O modo de trabalho do ChatGPT no aplicativo do computador (Work ou Codex), que lê pasta e roda comando. No chat comum não há pasta nem comando: trabalhe com os arquivos anexados |
| Read, Write, Edit, Bash, "rode o script" | Leia, grave e rode no terminal do Codex ou no Python do ChatGPT. Sem nenhum dos dois, diga que o script não rodou, faça a conta à mão mostrando os passos e marque o resultado como não conferido |
| WebSearch, WebFetch, "pesquise na web" | A busca na web do ChatGPT, com o link de cada fonte |
| Claude in Chrome, navegador do aplicativo Claude | O navegador do ChatGPT ou o uso do computador, se estiverem ligados. Sem eles, dê ao Matheus o passo a passo para ele clicar. Playwright só onde há terminal |
| Artifact, artefato, página no claude.ai | Um arquivo HTML, documento, planilha ou apresentação entregue na conversa. Link do claude.ai que já existe abre no navegador se for público; se não abrir, peça o arquivo a ele |
| Claude Docs | Um documento (.docx ou .md) entregue na conversa |
| MCP, conector, plugin do Claude (Canva, OpenArt, Vercel, GitHub, Gmail, Drive etc.) | O app ou plugin de mesmo nome do ChatGPT, só se estiver conectado. Se não estiver, diga qual falta e entregue o que dá sem ele |
| Subagente, Task, "uma conversa por agente" | Subagente do Codex, se houver e ele pedir. Sem isso, faça uma passada separada por papel, uma de cada vez, e diga que foi a mesma IA |
| Skill de outro agente da família | A skill de mesmo nome no GPT (`$nome` no Codex, `@nome` no ChatGPT), se estiver instalada. Não finja ser o outro agente sem ler a skill dele |
| AskUserQuestion, cartão de decisão | Uma pergunta curta na conversa, com a opção recomendada |
| Opus, Sonnet, Haiku, Fable, esforço alto, máximo ou extra | O modelo mais forte do ChatGPT, com raciocínio alto, para o trabalho difícil; o mais rápido para o simples. Não diga que é um modelo do Claude |
| Memória do projeto, memória do Claude, CLAUDE.md | As instruções do projeto do ChatGPT, a memória dele ou o AGENTS.md do repositório. Num repositório que já tem CLAUDE.md, leia esse arquivo também |
| `/mnt/project-files/...` | Pasta da nuvem do Claude: o GPT não enxerga. Procure em `C:\Users\mathe\Desktop\Projetos ativos\` quando houver acesso à pasta, ou peça o arquivo |
| Repositório `matheuscamilored-cmd/agentes` | O app do GitHub, se estiver conectado, ou a cópia em `C:\Users\mathe\Desktop\Projetos ativos\Agentes` |
| `/usage`, `/context`, ganchos, `settings.json` e outros comandos do Claude Code | Assunto do Claude. Use só quando a tarefa for sobre o Claude; não invente um comando igual no GPT |

## Regras que valem sempre

- Não diga que fez o que a ferramenta não fez. Sem a ferramenta, diga isso em uma frase e siga com o que dá.
- Quando o Claude é o assunto do texto (limites, preços, planos, prompts para ele), a informação continua valendo como informação; confira a data.
- Publicar, enviar, apagar, gastar crédito e mexer em produção continuam pedindo o OK do Matheus.
- Caminhos `references/...` e nomes de arquivo citados no texto são os arquivos desta skill, no mesmo caminho.
- **Versão nova do agente:** entregue o arquivo `.md` completo da versão nova e avise que ele precisa entrar no repositório `agentes`, que é a fonte principal. As duas skills, a do Claude e a do GPT, saem de lá (`_skills/gerar_skill.py` e `_skills/gerar_skill_gpt.py`).
