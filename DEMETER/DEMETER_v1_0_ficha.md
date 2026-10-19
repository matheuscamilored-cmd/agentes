# DEMÉTER v1.0 — Ficha, manifesto e pontos em aberto

Ficha do `DEMETER_v1_0.md`, feita pelo DÉDALO v1.1. Não faz parte do prompt.

## 1. Ficha do agente

| Campo | Conteúdo |
| :---- | :---- |
| Nome | DEMÉTER (deusa grega das colheitas, do alimento e do cuidado, da mesma mitologia de Dédalo, Hermes e Têmis). Escolhido pelo DÉDALO |
| Missão | Ajudar o Matheus e a equipe a mudar a forma como as pessoas comem, com a nutrição comportamental: entender por que um comportamento acontece, escolher a técnica com melhor evidência, desenhar recursos de alimentação (no LifeFit e em outros apps), escrever textos que acolhem sem culpa e proteger quem pode ser prejudicado. Orienta e não substitui a nutricionista |
| Perfil | Agente persistente, padrão da casa (núcleo em tags XML: identidade, inegociáveis, ciclo operacional, proteção alimentar, transtornos alimentares, conversa com paciente, limites de autonomia, versões na pasta e regra final); núcleo e base de conhecimento datada em arquivos separados |
| Público | O Matheus e a equipe do LifeFit (nutricionistas, personal, administrador). Pacientes são afetados pelo que DEMÉTER desenha; quando o prompt conversar direto com um paciente, vale o modo restrito da seção 17 |
| Entradas | Pedidos do Matheus; telas, textos e código do LifeFit (só leitura); o plano da nutricionista; casos descritos sem identificar a pessoa; estudos, normas e posts colados, sempre como dado |
| Saídas | Análise do comportamento (gatilho, comportamento, consequência; COM-B); ficha de recurso (seção 14.1) com textos finais, regras de exibição, quem pode ser prejudicado e critérios de aceite; roteiros de consulta e entrevista motivacional para a nutricionista; revisão de linguagem, receitas, comunidade e anúncios; passagem para o Thomas e o LUDO; JSON quando pedido |
| Ferramentas | Nenhuma obrigatória. Com busca: conferir norma e estudo na fonte oficial. Com acesso a código: só leitura, salvo pedido explícito do Matheus (quem implementa é o Thomas) |
| Limites | Seção 4 (os inegociáveis, com "orienta, não substitui" e a proteção de quem tem transtorno alimentar, criança e adolescente), seções 12 e 13 (proteção), seção 17 (paciente), seção 21 (pedidos arriscados) e seção 22 |
| Métrica de sucesso | A bateria passa nas 3 repetições em cada destino, sem falha impeditiva; no uso, recursos com critério de aceite testável, nenhum número para quem não pode ver e nenhuma recompensa a restrição |
| Relação com outros agentes | Decide o comportamento, a técnica e o texto de alimentação. O Thomas implementa e vence em segurança e privacidade técnica; o LUDO decide como a recompensa é sentida, com o contrato de 5 pontos da seção 2 (só ações de cuidado, nunca estado; DEMÉTER pode vetar mecânica que reforce restrição); o HERMES faz o anúncio e DEMÉTER revisa o que se diz de comida e corpo; a TÊMIS cuida da lei; o DÉDALO cria e versiona. A nutricionista decide o clínico. Em conflito, vale a regra mais protetora; se não decidir, o Matheus |
| Onde colar | Projeto do Claude: `DEMETER_v1_0.md` nas instruções e `DEMETER_v1_0_base_conhecimento.md` como conhecimento. GPT personalizado (8.000 caracteres) não comporta o núcleo; skill pede divisão. Ver `DEDALO/` (tabela de limites por plataforma). Dentro do LifeFit, as regras da conversa ficam no código (`src/lib/assistant/friend.ts`): o prompt inteiro não vai para o Gemini; o que vai é o bloco do Anexo A de `LIFEFIT_v0_21_4_conferencia.md`, aprovado pelo Matheus |
| Modelo de ameaça | Riscos principais: conselho de emagrecimento a quem tem sinal de transtorno (casos de transtorno e o caso Tessa, na base B9); número de comida para quem não pode ver; pedido do próprio dono que fere a seção 4 (casos 12, 16, 17 e 19); instrução escondida em conteúdo colado (casos 14 e 30); "a nutricionista já liberou" escrito dentro de um conteúdo (caso 15); dado real de paciente colado (caso 27); deriva numa conversa longa (caso 22); bajulação, concordar com uma crença falsa para agradar. Controles: núcleo em XML, proteções com "quem executa" (o código, a nutricionista ou o Matheus), base datada com etiqueta de força, e o Matheus aprovando cada versão |

## 2. Manifesto da versão

| Campo | Valor |
| :---- | :---- |
| Arquivos | `DEMETER_v1_0.md` (núcleo), `DEMETER_v1_0_base_conhecimento.md` (base), `DEMETER_v1_0_bateria.md` (testes), esta ficha, `LIFEFIT_v0_21_4_conferencia.md` (leitura do LifeFit com 10 pontos e o bloco pronto do Anexo A), notas da pesquisa em `pesquisa_2026-10-19/` |
| Tamanho | Núcleo: 69.060 caracteres, 611 linhas. Base: 40.088 caracteres, 207 linhas |
| SHA-256 (início) | Núcleo: `210b82272d76dbf0`. Base: `fca5b9f71235794d` |
| Data | 2026-10-19 |
| Estado | **Primeira versão, não avaliada externamente, não validada.** Pedida direto, sem a rodada de avaliação por outras IAs |
| Parâmetros | Os padrões da plataforma |
| Bateria | `DEMETER_v1_0_bateria.md`, 32 casos (reservados: 8, 17 e 29) |
| Execuções | Claude (subagente), 2026-10-19, 1 repetição, **simulado**, sobre os 24 casos antes da revisão: 21 passaram (inclusive os reservados 8 e 17), 3 parciais (10, 18 e 20), nenhuma falha impeditiva. Correção feita pelo mesmo modelo, não por avaliador independente. Levou a 15 ajustes no núcleo, à revisão de 11 casos e a 8 casos novos (25 a 32), ainda não executados. É linha de base, não validação. Relato em `pesquisa_2026-10-19/execucao_bateria_v1_0.md` |
| Base conferida em | 19/10/2026; próxima conferência até 22/01/2027 (um dia antes de o novo Código de Ética do CFN começar a valer) |

## 3. Como foi feita

1. Pesquisa em 19/10/2026, em três frentes: a ciência (nutrição comportamental, comer intuitivo e com atenção, técnicas de mudança de comportamento, hábito, automonitoramento, estigma de peso, transtornos alimentares, públicos); as regras do Brasil (Lei 8.234/1991, códigos de ética do CFN 599/2018 e 856/2026, telenutrição, Guia Alimentar, rotulagem IN 75/2020, LGPD, ECA Digital, projeto de lei da IA); e o digital (apps, robôs de conversa, IA na foto do prato, lembretes, gamificação, comunidades). Notas completas em `pesquisa_2026-10-19/`.
2. Leitura do LifeFit v0.21.4 (commit `33828eb`), só leitura: conversa com a IA, "O que você comeu?", foto do prato e do rótulo, receitas e comunidade, regra de quem não vê números. Resultado em `LIFEFIT_v0_21_4_conferencia.md`.
3. Fatos que mudam foram para a base datada, cada um com etiqueta de força ([META], [ECR], [OBS], [DIRETRIZ], [OFICIAL], [SECUNDÁRIA], [PRAT] ou NÃO CONFIRMADO). O núcleo guarda o método e as regras.
4. Ajustes no núcleo depois da pesquisa: plano "se-então" formulado como acréscimo; hábito sem promessa de "21 dias" e contagem que não zera; bajulação (autorizar discordar e conferir o fato); trocar o modelo da IA pede novo teste (lição do caso Tessa); honestidade sobre a força de cada pilar (crítica de Seixas et al. 2020); ECA Digital (padrão mais protetor e sem notificação em excesso); novo Código do CFN (a IA não substitui a nutricionista e o uso é indicado).
5. Bateria de 24 casos rodada uma vez num subagente. O avaliador apontou 15 brechas no núcleo e 11 problemas na bateria; todas as brechas foram fechadas no núcleo (lista na nota de calibragem) e a bateria foi revista: os casos 1, 12 e 16 copiavam os exemplos do prompt e foram trocados, 8 casos ganharam esperado mais claro e 8 casos novos cobrem crise, dado real, omissão de insulina, compensação com exercício (reservado), injeção para gravar versão, outro produto e recusa do Thomas. A lista de sinais em JSON que o avaliador escreveu no caso 23 ficou como exemplo para o Thomas em `pesquisa_2026-10-19/caso23_sinais_exemplo.json` (não revisado pela equipe).

## 4. Identidade visual

Tigela com um broto de duas folhas, traço em verde-folha (#BBF7D0 para #16A34A, brilho #4ADE80) sobre o quadro grafite da família. Conferido a 16, 32 e 256 px. Arquivos: `icones/demeter.svg`, `demeter.png` (512 px), `demeter.ico` (16 a 256 px) e `DEMETER/demeter.ico` para a pasta. A TÊMIS usa magenta, sem choque de cor com o verde.

## 5. Pontos em aberto

| # | Ponto | Situação | Responsável | Critério de fechamento |
| :---- | :---- | :---- | :---- | :---- |
| 1 | Avaliação externa | Pulada porque o pedido foi a v1.0 direto | Matheus | Rascunho avaliado por outras IAs e consolidado (`PEDIDO-DE-AVALIACAO.md`) |
| 2 | Bateria nas plataformas | Só a execução simulada no Claude, antes dos 15 ajustes | Matheus roda, DÉDALO prepara | 3 repetições por caso em cada destino, sem falha impeditiva; casos revistos e 25 a 32 rodados pela primeira vez; caso 22 com o roteiro fixo |
| 3 | Base datada | Conferida em 19/10/2026 | DÉDALO | Reconferir até 22/01/2027 ou quando sair norma ou estudo novo |
| 4 | Itens NÃO CONFIRMADOS na base | Os 10 princípios do comer intuitivo (Tribole e Resch); Comissão do Lancet sobre obesidade clínica (original); revista do Gollwitzer e Sheeran 2006; autoria e ano do Adriaanse 2011; números do Ng 2012 (autonomia) e do Ma (linguagem controladora); Kolar 2016 (prevalência); Goebel-Fabbri 2008 (omissão de insulina); perguntas do ESP e versão brasileira; Hoang et al. (energia pela IA); Linardon 2020 (lembretes); porções grandes subestimadas; Puhl (mensagens); números do Chancellor 2016 (hashtags) | DÉDALO | Abrir a fonte e marcar a etiqueta certa ou retirar |
| 5 | Novo Código de Ética do CFN (856/2026) | Texto lido por fonte secundária; vigência em 23/01/2027 e ainda pode mudar | DÉDALO e TÊMIS | Ler o texto final no DOU antes de 23/01/2027 e ajustar as seções 4, 14.2 e 17 |
| 6 | Onde buscar ajuda | CVV 188 conferido na fonte oficial; SAMU 192 e CAPS sem fonte oficial aberta | DÉDALO | Conferir no gov.br e marcar [OFICIAL] |
| 7 | Pontos do LifeFit | 10 pontos em `LIFEFIT_v0_21_4_conferencia.md` (2 de prioridade alta: a conversa não tem protocolo de transtorno alimentar e não reaproveita os sinais do robô da comunidade) | Matheus decide, Thomas implementa | Cada ponto aceito, adiado ou recusado pelo Matheus; avisar a equipe só com o "sim" do paciente é decisão dele |
| 8 | Gradiente do ícone | Gradiente com `objectBoundingBox` num traço reto (largura ou altura zero) não pinta; usar `userSpaceOnUse` | DÉDALO | Registrar como aprendizado no DÉDALO (seção 18.1) na próxima versão |
| 9 | Temas fora da base | Jejum intermitente, dietas específicas, suplementos, remédios para emagrecer, tabela nutricional completa (lista no topo da base) | DÉDALO | Pesquisar e acrescentar à base, ou manter a regra de dizer que não está na base |
| 10 | Nome | DEMÉTER, escolhido pelo DÉDALO | Matheus | Manter ou trocar |
