# Modo Jarvis em tudo · LEIA-ME v1.0 (26/11/2026)

Dono: DÉDALO (v1.35, seções 5.1 e 5.2). O processo: **DÉDALO decide quem faz → MACGYVER decide como gastar o mínimo → o agente escolhido executa com o próprio prompt**, tudo por trás e em silêncio (pedido do Matheus: nada do processo à mostra; aparece só quando ele pergunta "quem fez isso?").

## Onde vai cada texto (ordem de instalar)

| # | Porta | Arquivo | Onde colar | Alcance |
| :- | :---- | :------ | :--------- | :------ |
| 1 | Preferências pessoais do claude.ai | `preferencias_claude_ai.md` | Configurações > Perfil > preferências pessoais | Toda conversa da conta: chat novo, projetos, celular, computador |
| 2 | Skills da conta | zip `dedalo_v1_35_skill.zip` (e o do MACGYVER quando sair a v1.6) | Configurações > Recursos > Skills, enviar o zip (substitui o anterior) | Onde as skills da conta valem; dá ao Claude a tabela inteira e o prompt de cada agente |
| 3 | Claude Code no computador | `CLAUDE_global.md` | `C:\Users\mathe\.claude\CLAUDE.md` | Toda sessão do Claude Code no PC, em qualquer pasta ou repositório |
| 4 | Projetos do claude.ai (novos e antigos) | `instrucao_de_projeto_modelo.md` | Instruções do projeto, no topo | Aquele projeto; o projeto Dédalo já tem |
| 5 | Repositórios (Claude Code na nuvem) | `CLAUDE_repositorio_trecho.md` | Fim do `CLAUDE.md` de cada repositório | Sessões do Claude Code na nuvem naquele repositório |

## O que fica garantido e o que não fica

**Fica garantido**
- Onde um destes textos estiver carregado, o Claude recebe a regra em toda resposta: nas preferências (toda conversa da conta), no CLAUDE.md global (toda sessão do Claude Code no PC), nas instruções de cada projeto e no CLAUDE.md de cada repositório.
- O agente escolhido segue o prompt dele quando a skill dele está instalada ou quando o repositório `agentes` está ligado ao projeto (ou o clone está no PC).
- A economia nunca corta segurança, testes, leitura antes de publicar, fonte ou confirmação: está escrito em todas as portas.

**Não fica garantido (e por quê)**
- **O Claude só segue o que está carregado.** Ele não tem memória entre lugares: conversa, projeto ou sessão que não tem nenhum destes textos não conhece o processo. Por isso são cinco portas.
- **É instrução, não trava.** Ele segue quase sempre, mas pode esquecer numa conversa muito longa ou quando outra instrução mais forte manda outra coisa. Como o processo é silencioso, para conferir pergunte "quem fez isso e como você economizou?".
- **Skill só entra se estiver instalada.** Em 26/11/2026, nove agentes não aparecem nas skills da conta: ARACNE, GEPETO, PALAMEDES, MARCO, VITRÚVIO, HEFESTO, NYX, ÁRTEMIS e SELDON (os zips estão em `/mnt/project-files/agentes/skills/`). Sem a skill, o Claude diz que o dono não foi carregado e faz com as regras da casa.
- **Instrução de projeto antigo pode mandar outra coisa.** Ela vale por cima das preferências. Nos projetos antigos, cole o modelo no topo.
- **Fora do Claude não vale:** ChatGPT, Gemini e a IA dentro dos softwares (o Gemini do LifeFit, a Venice do Estúdio de Vídeo) não leem nada disto.
- **Custo (medido com `MACGYVER/scripts/medir_tokens.py`):** a instrução que o Claude lê por trás (preferências ou CLAUDE.md; não aparece na conversa) custa uns 500 a 600 tokens por conversa, e o processo em silêncio não gasta nada a mais por resposta. O que pesa é carregar a skill inteira de um agente (DÉDALO uns 70 mil tokens, Thomas uns 95 mil). Por isso a escolha sai dos atalhos do próprio texto, sem abrir o DÉDALO, e a skill do dono só entra quando a tarefa é trabalho de verdade no assunto dele; pergunta rápida não carrega nada.

## Como conferir (3 minutos por porta)

Em cada porta, mande três pedidos e, depois de cada resposta, pergunte "quem fez isso e como você economizou?". O dono tem que estar certo:
1. "Corrige o botão de login que não funciona no celular" → Thomas.
2. "Quanto cobrar pelo kit de 3 puxadores?" → MIDAS.
3. "Acha 20 lojas que podem querer meu produto" → ÁRTEMIS.
