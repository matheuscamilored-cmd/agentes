# DÉDALO · conferência dos links em 2026-10-20 (revisão geral da família)

Ambiente da revisão: contêiner do Claude Code com rede restrita. Só os domínios da Anthropic e do Claude abriram; os demais devolveram "host não encontrado" (política de rede do ambiente, não erro da página). O que não abriu continua valendo pela conferência de 2026-10-18 (`DEDALO_v1_0_limites_plataformas.md` e seção 26 da v1.9) e fica aqui listado para a próxima rodada.

## Abriram em 2026-10-20

| Link | O que a página diz | Data da página | Força |
| :-- | :-- | :-- | :-- |
| https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview | Visão geral de engenharia de prompts; manda para "Prompting best practices" como referência viva (clareza, exemplos, XML, papel, raciocínio, cadeia de prompts) | sem data | [OFICIAL] |
| https://www.anthropic.com/engineering/building-effective-agents | Fluxos (cadeia, roteador, paralelo, orquestrador e trabalhadores, avaliador e otimizador) versus agentes que escolhem os próprios passos | 2024-12-19 | [OFICIAL] |
| https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents | Contexto como recurso finito, com retorno decrescente | 2025-09-29 | [OFICIAL] |
| https://www.anthropic.com/engineering/writing-tools-for-agents | Nomes de ferramenta com prefixo do serviço, descrição como para um colega novo, parâmetros sem ambiguidade | 2025-09-11 | [OFICIAL] |
| https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents | Começar com 20 a 50 tarefas reais tiradas de falhas; juntar avaliador determinístico, por modelo e humano; ler as transcrições | 2026-01-09 | [OFICIAL] |
| https://support.claude.com/en/articles/9519177 | Projetos: sem número para instruções ou conhecimento; nos planos pagos, perto do limite de contexto o projeto passa a buscar trechos (RAG) | sem data | [OFICIAL] |
| https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices | Skill: nome até 64 caracteres (minúsculas, números, hífens; sem "anthropic" e "claude"; sem XML), descrição até 1.024 caracteres, corpo do SKILL.md abaixo de 500 linhas, referências a um nível, sumário em arquivo com mais de 100 linhas | sem data | [OFICIAL] |

## Não abriram em 2026-10-20 (rede do ambiente); valem pela conferência de 2026-10-18

- https://developers.openai.com/api/docs/guides/prompt-engineering
- https://developers.openai.com/api/docs/guides/prompt-caching
- https://ai.google.dev/gemini-api/docs/prompting-strategies
- https://arxiv.org/abs/2201.11903 (Wei et al., 2022)
- https://arxiv.org/abs/2307.03172 (Liu et al., 2023)
- https://www.unicef.org/brazil/comunicados-de-imprensa/analfabetismo-funcional-nao-apresenta-melhora-e-alcanca-29-por-cento-dos-brasileiros-mesmo-patamar-de-2018-aponta-novo-levantamento-do-inaf
- https://www.tjba.jus.br/linguagemsimples/wp-content/uploads/2023/08/Guia-Pratico-Linguagem-Simples-14042023.pdf
- https://www.usertesting.com/blog/low-literacy
- https://baymard.com/research-articles/product-descriptions
- https://fis.fhwn.ac.at/en/publications/can-you-feel-it-tactile-product-descriptions-psychological-owners/
- https://juris.damasio.com.br/jurisprudencia/julgado/792/inexistencia-de-dano-moral-coletivo-por-publicidade-puffing-sem-gravidade-intoleravel-aos-consumidores
- https://genai.owasp.org/llm-top-10/
- https://simonwillison.net/2022/Sep/12/prompt-injection/
- https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/
- https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm
- https://help.openai.com/en/articles/8554397-creating-and-editing-gpts
- https://community.openai.com/t/how-can-i-increase-the-ceiling-for-gpt-instructions-beyond-8000-characters/801867
- https://help.openai.com/en/articles/20001519-custom-gpt-retirement-and-migration-faq
- https://support.google.com/gemini/answer/18560919?hl=en
- https://support.google.com/gemini/answer/14903178
- https://support.google.com/gemini/answer/15146780?hl=en

## Conferido por busca (trechos de terceiros, sem abrir a página oficial)

| Fato | O que a busca devolveu | Força |
| :-- | :-- | :-- |
| OWASP Top 10 para LLMs, edição 2025 | Publicada em 2024-11-18 pelo OWASP GenAI Security Project; lista LLM01 Prompt Injection, LLM02 Sensitive Information Disclosure, LLM03 Supply Chain, LLM04 Data and Model Poisoning, LLM05 Improper Output Handling, LLM06 Excessive Agency, LLM07 System Prompt Leakage, LLM08 Vector and Embedding Weaknesses, LLM09 Misinformation, LLM10 Unbounded Consumption. Bate com os códigos usados na seção 11 | [SECUNDÁRIA] (fontes: genai.owasp.org/2024/11/17, hackerone.com, invicti.com, coralogix.com) |

## O que fazer na próxima rodada

Abrir cada link da lista "não abriram" num ambiente com rede liberada (ou no computador do Matheus), confirmar número e data, e atualizar `DEDALO_v1_10_limites_plataformas.md` (data de "Última conferência") e a seção 26 do prompt.
