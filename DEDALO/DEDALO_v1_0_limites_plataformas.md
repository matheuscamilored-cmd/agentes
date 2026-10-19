# DÉDALO v1.0 — Limites e formatos das plataformas (arquivo de conhecimento)

Tabela datada citada na seção 14 do `DEDALO_v1_0.md`. Os números mudam sem aviso: se a última conferência tiver mais de três meses, confira de novo antes de depender deles. "Oficial" quer dizer que a página do fabricante diz exatamente isso; "comunidade" quer dizer relato de usuários, que pode estar desatualizado.

**Última conferência:** 2026-10-18.

## 1. Tabela

| Plataforma | O quê | Valor | Tipo | Fonte |
| :---- | :---- | :---- | :---- | :---- |
| ChatGPT, GPT personalizado | Arquivos de conhecimento | Até 20 arquivos, cada um com até 512 MB | Oficial | [Creating and editing GPTs](https://help.openai.com/en/articles/8554397-creating-and-editing-gpts) |
| ChatGPT, GPT personalizado | Tamanho das instruções | 8.000 caracteres; o editor não salva acima disso | Comunidade (2024) | [Fórum da OpenAI](https://community.openai.com/t/how-can-i-increase-the-ceiling-for-gpt-instructions-beyond-8000-characters/801867) |
| ChatGPT, GPT personalizado | Aposentadoria | Os GPTs personalizados saem em 11/12/2026 (espaços com adiamento aprovado: 11/02/2027), em todos os planos; no Enterprise, a criação de GPTs novos acaba em 26/10/2026. As datas podem mudar | Oficial | [Custom GPT retirement and migration FAQ](https://help.openai.com/en/articles/20001519-custom-gpt-retirement-and-migration-faq) |
| ChatGPT, plugin | Substituto do GPT | Na migração, as instruções viram uma skill, os arquivos de conhecimento viram arquivos de referência, as ações personalizadas não passam (podem exigir um servidor MCP), o modelo escolhido não passa e o plugin começa privado. Nada garante que a skill rode em todo pedido: a escolha depende da tarefa e da descrição | Oficial | [Custom GPT retirement and migration FAQ](https://help.openai.com/en/articles/20001519-custom-gpt-retirement-and-migration-faq) |
| Gemini, Gem | Transição | Os Gems viram skills: contas pessoais a partir de novembro de 2026; Workspace empresarial e sem fins lucrativos em março de 2027; Workspace educacional em junho de 2027. A conversão é automática, com os arquivos suportados | Oficial | [About the transition from Gems to skills](https://support.google.com/gemini/answer/18560919?hl=en) |
| Gemini, skill | Limites | Até 100 skills ativas ao mesmo tempo; nome em minúsculas com hífens; envio de arquivos no app de Mac e na web. A página não diz o tamanho máximo das instruções nem dos arquivos | Oficial | [About the transition from Gems to skills](https://support.google.com/gemini/answer/18560919?hl=en) |
| Gemini, conversa | Arquivos | Até 10 arquivos por mensagem; até 100 MB por arquivo (vídeo, até 2 GB) | Oficial | [Upload & analyze files in Gemini Apps](https://support.google.com/gemini/answer/14903178) |
| Gemini, Gem | Tamanho das instruções e dos arquivos | Não informado nas páginas oficiais | — | [Use Gems in Gemini Apps](https://support.google.com/gemini/answer/15146780?hl=en) |
| Claude, projeto | Instruções e conhecimento | A página não dá número. Nos planos pagos, quando o conhecimento chega perto do limite de contexto, o Claude passa a buscar trechos em vez de ler tudo | Oficial | [Projects](https://support.claude.com/en/articles/9519177) |
| Claude, skill | Nome | Até 64 caracteres; só letras minúsculas, números e hífens; sem tags XML; sem as palavras "anthropic" e "claude" | Oficial | [Skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices) |
| Claude, skill | Descrição | Até 1.024 caracteres; diz o que a skill faz e quando usar; é o que o Claude usa para escolher a skill | Oficial | Mesma página |
| Claude, skill | Corpo e arquivos | Corpo do SKILL.md abaixo de 500 linhas (recomendação); arquivos de referência a um nível do SKILL.md; arquivo de referência com mais de 100 linhas ganha sumário no topo; arquivos só ocupam contexto quando lidos | Oficial | Mesma página |
| OpenAI, API | Cache de prompt | Ligado por padrão nos modelos suportados; tamanho mínimo de 1.024 tokens nos modelos mais novos, variável nos anteriores | Oficial | [Prompt caching](https://developers.openai.com/api/docs/guides/prompt-caching) |

## 2. O que isso muda para os agentes da casa

| Agente | Tamanho medido (2026-10-18) | Onde cabe inteiro | Onde precisa dividir |
| :---- | :---- | :---- | :---- |
| DÉDALO v1.0 | 53.045 caracteres, 598 linhas | Instruções de projeto do Claude | GPT personalizado (8.000 caracteres) e skill (500 linhas): núcleo nas instruções, método nos arquivos |
| LUDO v1.0 | Núcleo: 67.946 caracteres, 684 linhas. Base: 17.626 caracteres, 202 linhas | Projeto do Claude (núcleo nas instruções, base como conhecimento) | GPT personalizado (8.000 caracteres) e skill (500 linhas): núcleo dividido |
| LUDO v1.1 | Núcleo: 68.884 caracteres, 686 linhas. Base: 27.363 caracteres, 338 linhas | Projeto do Claude (núcleo nas instruções, base como conhecimento) | GPT personalizado (8.000 caracteres) e skill (500 linhas): núcleo dividido |
| Thomas v5.8 | 164.222 caracteres, 1.290 linhas, crescendo pela seção 37 dele | Projeto do Claude; separar a biblioteca (seções 34 a 36) como conhecimento | GPT personalizado (8.000 caracteres) e skill (500 linhas) |

- **GPT personalizado e Gem são destinos em saída.** Antes de adaptar para eles, confirme se o usuário ainda tem acesso e se não vale escrever direto para o substituto (plugin ou skill).
- **Skill não é prompt de sistema.** O que precisa valer sempre vai nas instruções do projeto ou do sistema; a skill entra quando a descrição combina com o pedido.

## 3. Como conferir de novo

1. Abra a página oficial de cada linha e confirme o número e a data da página.
2. Se a página não disser o número, escreva "não informado"; não copie números de blogs.
3. Meça o texto do agente em caracteres e em linhas (e em tokens, se a plataforma contar assim).
4. Atualize a data de "Última conferência".
