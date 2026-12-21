# Avaliação das ferramentas de vídeo com IA do GitHub v1.0 (21/12/2026)

Pedido do Matheus (21/12/2026): *"procure por skill, plugins ou qualquer outra ferramenta de criação de videos no github para baixarmos e instalarmos no claude (ou replicarmos de forma melhorada), quero que você seja capaz de fazer videos tipo os do higgsfild"*.

## Resposta curta

Nenhuma ferramenta de fora passou para instalar direto: cinco deram **BLOQUEAR** na conferência do DIÓGENES e uma deu **THOMAS** (só com revisão). O que elas têm de bom (todas MIT, menos uma AGPL) foi **reescrito na casa, com crédito**, e virou o **MORFEU** (agente 45). O MORFEU gera pelas ferramentas que o Matheus já tem: a **OpenArt pelo MCP** (Kling 3.0 e 4.0, Veo 3.1, Seedance 2.0, Wan 3.0, PixVerse V6, Vivix W1, MiniMax H3 Swift, Smart Shot e as ferramentas de vídeo) e o **Estúdio de Vídeo**. O **MCP oficial do Higgsfield** é a única peça de fora que dá para ligar com segurança (é um conector remoto do próprio Higgsfield, sem instalar nada no PC), mas exige plano pago: é decisão do Matheus.

## O que foi conferido (em quarentena, nada executado)

| Repositório | Licença | Veredito | O que tem de bom | O que veio para a casa |
| :---- | :---- | :---- | :---- | :---- |
| `higgsfield-ai/skills` (oficial, v0.14.0) | MIT | BLOQUEAR (instalação por `curl \| sh`; Bash sem limite) | 9 skills que chamam a CLI do Higgsfield: gerar, Soul, Marketing Studio, áudio, clipper, preditor de viral; conferir custo antes de gerar | ideias: os modos do Marketing Studio (seção 16 do MORFEU), o custo antes de gerar (já era regra da casa) |
| `OSideMedia/higgsfield-ai-prompt-skill` | MIT | BLOQUEAR (permissões abertas; "não conte ao usuário") | o melhor vocabulário de câmera: famílias, um movimento por tomada, pan ou desliza, micro-movimento com distância, fim possível, câmera e emoção, câmera por gênero, lente por propósito, duração por plano | `receitas/camera.json` (45 movimentos, 9 ângulos, 8 planos, 5 lentes) e `receitas/emocoes.json` (13 emoções, 8 gêneros), reescritos |
| `0xadvait/ai-video-skill` | MIT | THOMAS (chaves por variável; rede) | ordem do prompt, orçamento de palavras, blocos com tempo, fala de 4 a 10 palavras, referência com função, tabela de 15 falhas, laço de conferência com folha de contato e lição gravada | caderno de lições lido no passo 0 (`caderno/LICOES.md`), a tabela de falhas (seção 14.1), o `conferir` com folha 3x3 (código nosso) |
| `openeffect/openeffect` | MIT | BLOQUEAR (um teste do servidor lê credencial) | 8 efeitos como receita (manifesto): entrada, trava de identidade, "sujeito plantado", negativo, ajuste por modelo | o formato de receita e 31 efeitos escritos na casa (`receitas/efeitos.json`) |
| `calesthio/OpenMontage` | AGPL-3.0 | BLOQUEAR (crítico de chave; licença) | linha de produção: planejar, orçar, aprovar, gerar, revisar | só a ideia (nenhuma linha copiada) |
| `pixelab-ch/higgsfield-skills` | MIT | BLOQUEAR (chave em guia; escreve em `~/.claude`) | prompts por modelo do Higgsfield | nada além do que os outros já davam |

Achados e não baixados: MCPs não oficiais do Higgsfield (de terceiros; o oficial é melhor e mais seguro), plugins que só embrulham o MCP oficial, kits de Remotion para Claude Code (a casa já tem o MÉLIÈS), a lista `awesome-claude-video-skills` (180 repositórios) e a lista `open-source-higgsfield` (138 projetos, a maioria em ComfyUI com placa de vídeo, que esta nuvem e o PC dele não têm para isso).

## O que o MORFEU faz que nenhum deles faz

1. **Roteador pelos modelos que o Matheus já paga**, com o preço do dia e o rascunho barato antes do caro.
2. **Um número antes de gerar** (`morfeu.py plano`), saldo antes e depois: a regra de crédito dele em código.
3. **Recusa por código** o que a regra proíbe: três movimentos numa tomada, modo ou duração que o modelo não faz, fala em modelo sem boca, quadro final onde não tem, anúncio acima de 15 s.
4. **Pessoa real só com a MÍSTICA**, produto que não se deforma, rótulo "Feito com IA" e pessoa de IA nunca como cliente de verdade.
5. **Teste do kit sem rede e sem crédito** (565 conferências).

## Para o Matheus decidir

| Decisão | Opções | Recomendação |
| :---- | :---- | :---- |
| Rodada de calibração do MORFEU | gastar os créditos de uma rodada de teste (proposta de 325, de 805) ou esperar | quando quiser: o agente se calibra fazendo; até lá, toda entrega diz "receita não provada" |
| Plano pago do Higgsfield | assinar (a partir de US$ 19/mês no anual, 270 créditos) e ligar o MCP oficial, ou ficar só com a OpenArt | ficar com a OpenArt até a calibração mostrar o que falta; o que só o Higgsfield tem é o Marketing Studio e o Soul ID |

Crédito: as ideias e os textos de licença MIT acima foram lidos em quarentena em 21/12/2026 e reescritos na casa; a licença de cada um fica com o autor.
