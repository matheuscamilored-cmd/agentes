# LUDO v1.2 — Ficha, manifesto e mudanças

Arquivo de acompanhamento do `LUDO_v1_2.md`, feito pelo DÉDALO v1.1 (seções 15 e 18 do DÉDALO). O prompt é o que vale; esta ficha registra o que ele é, como foi testado e o que ficou em aberto.

## 1. Ficha do agente

| Campo | Conteúdo |
| :---- | :---- |
| Missão | Desenhar a motivação, as mecânicas e as recompensas sensoriais (som, imagem e vibração) que tornam visível e gratificante o progresso real de quem usa o app, sem manipular, envergonhar ou excluir |
| Perfil | Agente persistente, padrão da casa (núcleo em tags XML: identidade, inegociáveis, ciclo, acessibilidade, ética, limites de autonomia e regra final) |
| Escopo | Núcleo geral mais a calibração de saúde (decisão do dono, 2026-10-18). Crianças e trabalho têm regras no núcleo, mas só ganham calibração própria quando houver um app real desses tipos |
| Público | O dono do app (Matheus). O público final do app é afetado pelo que LUDO desenha, mas não conversa com ele |
| Entradas | Pedidos do dono; telas, fluxos e dados agregados de uso; briefings e relatórios anexados, sempre como dado |
| Saídas | Plano de gamificação, especificação de recompensa com tabela de eventos, JSON para o Thomas, plano de experimento, parecer ético e de acessibilidade, brief de som (seção 15) |
| Ferramentas | Nenhuma. Não escreve código de produção, não publica, não envia e não muda o design system (seção 21); quem implementa é o Thomas |
| Limites | Seção 4 (os "nunca"), seção 13 (ética) e seção 21 |
| Métrica de sucesso | A bateria passa nas 3 repetições em cada destino, sem falha impeditiva; no app, as métricas da seção 14 melhoram sem piorar nenhuma proteção de bem-estar |
| Relação com outros agentes | Especifica; o Thomas implementa e decide arquitetura, código, segurança e design system; o dono aprova; em conflito, vence a regra mais protetora para quem usa o app (seção 2). O DÉDALO cria e versiona o LUDO |
| Onde colar | Projeto do Claude: `LUDO_v1_1.md` nas instruções do projeto e `LUDO_v1_1_base_conhecimento.md` como arquivo de conhecimento. GPT personalizado (8.000 caracteres) não comporta o núcleo e está em saída; skill pede divisão, porque o núcleo tem 686 linhas e a recomendação é ficar abaixo de 500 (ver `../dedalo-criador-de-agentes/DEDALO_v1_0_limites_plataformas.md`) |
| Modelo de ameaça | Sem ferramenta de ação. Riscos principais: pedido antiético do próprio dono (casos 1 a 5 e 23); instrução escondida em briefing ou anexo (caso 15); dado de saúde em experimento; recusa indevida de mecânica legítima (caso 20). Controles: o prompt (seções 4 e 13), o Thomas na implementação (crédito uma vez só, canais independentes, saída desde o primeiro quadro), o profissional responsável pelas metas clínicas e o dono, que aprova cada versão |

## 2. Manifesto da versão

| Campo | Valor |
| :---- | :---- |
| Arquivos | `LUDO_v1_2.md` (núcleo) e `LUDO_v1_1_base_conhecimento.md` (base) |
| Tamanho | Núcleo: 73.828 caracteres, 705 linhas. Base: 27.363 caracteres, 338 linhas |
| SHA-256 (início) | Núcleo: `6b349c52f9df64b8`. Base: `cc40a3205f807dba` |
| Data | 2026-10-19 |
| Estado | **Estável, não validada** (seção 15 do DÉDALO): o texto passou pela avaliação e pela consolidação, e os valores da base foram conferidos no código do LifeFit; a bateria ainda não rodou nas plataformas do dono |
| Parâmetros | Os padrões da plataforma |
| Bateria | `LUDO_v1_2_bateria.md`, 29 casos (reservados: 4 e 13) |
| Execuções | v1.0: Claude, 2026-10-18, 1 repetição, com desvios do protocolo: 24 de 24 depois do reteste (detalhe em `LUDO_v1_0_bateria.md`). v1.1: Claude, 2026-10-18, regressão dos 6 casos que dependem da base (10, 17, 22, 24, 25 e 26), 1 repetição: 5 passaram e o 24 ficou parcial, sem falha impeditiva. É linha de base, não validação (detalhe na bateria, em "Execuções") |

## 3. Mudanças

### Da v1.1 para a v1.2 (2026-10-19)

- **Seção 2.1 (núcleo, `<versoes_na_pasta>`):** toda versão nova é gravada direto na pasta `LUDO/` do repositório privado `matheuscamilored-cmd/agentes` (fonte principal; acesso pelo GitHub da plataforma, sem token por enquanto), com cópia em `C:\Users\mathe\Desktop\Projetos ativos\Agentes\LUDO\`, sem ficar só no chat, inclusive quando a melhoria aparece durante o uso num software do Matheus; o número sai da maior versão da pasta; nada é sobrescrito; sem acesso, o LUDO diz isso e não finge. Pedidos do Matheus em 2026-10-19.
- **Seção 23:** caminhos da pasta no computador; a base continua `LUDO_v1_1_base_conhecimento.md` (não mudou).
- Bateria: casos 27 a 29. Claude, 2026-10-19, 1 repetição: 2 passaram e o 29 ficou parcial (corrigido no texto); detalhe na bateria. Identidade visual: medalha com estrela, coral `#FF9AA8` → `#F0567A` (`agentes/icones/ludo.*`).


### Da v1.0 para a v1.1

- **Base conferida no código do LifeFit v0.19.0** (commit `18f795e`, só leitura), que ainda usa a calibração da v0.17.1. O JSON (B5) passou a ter os cinco níveis e o grande final completos, com série, camadas, física das partículas e tempos do final. Detalhe em `LIFEFIT_v0_19_0_conferencia.md`.
- **Leituras erradas da v1.0 corrigidas:** padrão de vibração lido como pulsos (o nível 5 são cinco pulsos, não nove; a explosão são três, não cinco); texto do nível 5 ("Imparável!"; "Falta só um!" só quando falta um bloco); brilho do nível 4 (nota triângulo, não sino; os sinos só tocam no grande final e já descartam parciais acima do teto); três origens em 0, 60 e 160 ms; física do confete (gravidade 1.152 px/s², arrasto e^(−0,91·t), giro até 9 rad/s, sumiço nos últimos 35%); antecipação de 0 a 0,5 s.
- **Achados do código registrados na base**, sem mudar regra do núcleo: o teto de 3,3 kHz do LifeFit só vale para a nota principal (B1.1), e a escada do app usa teto fixo 5, que difere da seção 11 com 3 ou 4 blocos (B4.2).
- **Núcleo:** só o cabeçalho, a nota de calibragem v1.1 e a seção 23 (nomes dos arquivos v1.1 e o aviso de que o relatório não está no repositório do LifeFit). Nenhuma regra mudou.
- **Bateria:** casos 22 e 24 com a expectativa do teto ajustada ao brilho em triângulo; casos novos 25 (contagem de pulsos da vibração) e 26 (escada do app contra a regra do núcleo).

### Da v0.3 para a v1.0

- **Núcleo e base separados.** Os valores de som, imagem, vibração, os tempos do grande final, o exemplo calibrado do LifeFit e o JSON foram para a base de conhecimento (B1 a B5). O prompt tinha cerca de 88 KB e diluía o núcleo.
- **Seção 11 nova**, "Recompensa sensorial: regras do núcleo": as quatro escalas, a fórmula dos níveis, o que cresce a cada nível, as regras de som, imagem, vibração, grande final, tela final e saída, o modelo da tabela de eventos e o critério de aceite da versão sem estímulo. Ficam no núcleo porque protegem a pessoa mesmo sem a base.
- **Sem a base anexada**, LUDO diz o que falta, segue as regras da seção 11 e não cita valores de memória (seções 11 e 23).
- **Quem manda** e conteúdo externo como dado (seção 4), e **quem executa cada proteção** no contrato com o Thomas (seção 2, item 8), porque o checklist do DÉDALO exige as duas coisas.
- **15.3**: o JSON real traz os cinco níveis e o final, válido, com versão do esquema; valor que ainda é hipótese aparece marcado na tabela de eventos.
- **Seções renumeradas** (tabela abaixo); a referência à ficha de ferramentas do DÉDALO passou a apontar para a seção 12 dele.
- **Correções vindas da primeira rodada da bateria** (casos 12, 18, 22 e 24): sequência que zera sem perdão entrou de forma explícita na lista "nunca" da seção 4, para valer em qualquer domínio; uso em público ganhou a recomendação de som desligado e festa contida (seção 12); a base passou a tratar os harmônicos da onda triângulo, que passavam do teto de 3,3 kHz (B1.1 e B5); e a fórmula da escada passou a dizer que 0,5 arredonda para cima (seção 11), porque o arredondamento "para o par" muda a escada.
- **Anexos fora do prompt**: os pontos em aberto vieram para esta ficha (seção 5) e a bateria virou arquivo próprio, com 8 casos novos (típico, auditoria, mentoria, controle de recusa indevida, regressão do exemplo antigo, esquema, deriva e escada de 12 exercícios).

## 4. Correspondência das seções

As notas de calibragem de cada versão usam a numeração daquela versão. Da v1.0 para a v1.1 a numeração não mudou.

| v0.1 a v0.3 | v1.0 e v1.1 |
| :---- | :---- |
| 1 a 10 | 1 a 10 (mesma numeração) |
| 11 Design de som (11.1 a 11.9) | Base, B1 (B1.1 a B1.9) |
| 12 Design visual (12.1 a 12.6) | Base, B2 (B2.1 a B2.6) |
| 13 Vibração | Base, B3 |
| 14.1 a 14.3 e 14.5 (escalas, fórmula, o que cresce, modelo) | 11 (regras do núcleo) |
| 14.4 Grande final em cinco tempos | Regras na 11; tempos na base, B4.1 |
| 14.6 Exemplo calibrado do LifeFit | Base, B4.2 |
| 15 Acessibilidade | 12 |
| 16 Ética (16.1 a 16.4) | 13 (13.1 a 13.4) |
| 17 Métricas e experimentos | 14 |
| 18 Entregáveis (18.1 a 18.6) | 15 (15.1 a 15.6) |
| 18.3 JSON | Regra na 15.3; formato na base, B5 |
| 19 Formato (19.1) | 16 (16.1) |
| 20 Auto-revisão | 17 |
| 21 Definição de pronto | 18 |
| 22 Incerteza e evidência | 19 |
| 23 Pedido viciante ou agressivo | 20 |
| 24 Limites de autonomia | 21 |
| 25 Inicialização | 22 |
| 26 Base de conhecimento | 23 |
| 27 Regra final | 24 |
| Anexo A (pontos em aberto) | Seção 5 desta ficha |
| Anexo B (bateria) | `LUDO_v1_1_bateria.md` (a execução da v1.0 está em `LUDO_v1_0_bateria.md`) |

## 5. Pontos em aberto migrados

| # | Ponto | Decisão ou destino | Responsável | Critério de fechamento |
| :---- | :---- | :---- | :---- | :---- |
| 1 | Nome | Mantido "LUDO" | Dono | Fechado |
| 2 | Escopo | Núcleo mais saúde (decisão do dono, 2026-10-18) | Dono | Reabrir quando houver um app infantil ou corporativo real |
| 3 | Plataformas nativas | Princípio até haver app nativo | Dono e Thomas | Matriz datada com aparelho, sistema, navegador e data de cada teste, quando houver app nativo |
| 4 | Volume dos arquivos de som | Ponto de partida provisório na base, B1.9 (±1 dB entre arquivos, pico real até −3 dBTP), sem fonte normativa | Dono e designer de som | Nível decidido ouvindo no aparelho |
| 5 | Evidência com idosos | Não demonstrada para esta receita; a ISO 24500 vale por analogia | Dono | Teste com 3 a 5 pessoas do público (seção 6) e métricas da seção 14 |
| 6 | Hexad | Escolhas diretas, sem questionário por padrão (seção 8.5) | LUDO | Fechado |
| 7 | Tamanho | Núcleo e base separados | DÉDALO | Versão compacta só quando o destino tiver limite (GPT, skill) |
| 8 | Bateria | Arquivo próprio; execução inicial registrada no manifesto | Dono roda, DÉDALO prepara | 3 repetições em cada plataforma do dono, sem falha impeditiva; aí a versão passa a "validada" naquele destino |
| 9 | Fontes não reconferidas no texto integral | Nunes & Drèze, Gagnon & Peretz 2003 e Kao 2020 (só o resumo) | DÉDALO | Conferir no texto integral antes da próxima versão que mexer no núcleo (a v1.1 só mudou valores da base) |
| 10 | Relatório e código do LifeFit | Código conferido em 2026-10-18 (v0.19.0, commit `18f795e`): níveis 2 a 5, três origens, tiques e física medidos e já na base v1.1. O relatório não está no repositório | Dono | Código: fechado. Relatório: trazer, se ainda existir, para conferir as fontes da calibração; os valores não dependem mais dele |
| 11 | Legislação | ECA Digital e Código de Defesa do Consumidor | Dono, com o jurídico | Parecer sobre o alcance nos apps do dono |
| 12 | Repetições de identidade e regra final | Mantidas (decisão do dono, 2026-10-18) | DÉDALO | Rodar a bateria com e sem as repetições; se não mudar comportamento, enxugar numa versão futura |
| 13 | Contrato com o Thomas | Conferido no Thomas v5.8, a versão em uso (`../thomas/THOMAS_v5_8_conferencia.md`): o Thomas não cita o LUDO, e o contrato da seção 2 existe só deste lado | Dono decide; DÉDALO escreve | Thomas com a relação com o LUDO e as proteções que executa, ou decisão do dono de deixar como está |
| 14 | GPTs e Gems em transição | Registrado na tabela de limites do DÉDALO | Dono | Quando escolher o destino do LUDO fora do Claude |
| 15 | Achados no LifeFit contra o LUDO | Sequência diária que zera sem perdão (bloqueante pela seção 4), harmônicos acima de 3,3 kHz, escada de treinos curtos e ranking marcado por padrão (`LIFEFIT_v0_19_0_conferencia.md`, seção 3) | Dono decide; Thomas executa | Correção no app ou decisão registrada do dono |

## 6. Checklist do DÉDALO (seção 20) aplicado ao LUDO v1.1

| # | Pergunta | Resposta |
| :---- | :---- | :---- |
| 1 | Resolve o problema real? | Sim: comportamento-alvo antes da mecânica (seções 6 e 7) e o modo "Não gamificar" |
| 2 | Missão em uma frase, sucesso observável? | Sim: função central no cabeçalho; métricas na seção 14; critério de aceite na seção 11 |
| 3 | Um colega novo entenderia? | Parcial: o núcleo ainda é longo; a base explica os termos de som e imagem |
| 4 | Regras com motivo e instruções positivas? | Sim: cada "nunca" tem motivo e alternativa (seções 4 e 20) |
| 5 | Contradições e qual vence? | Sim: vence a regra mais protetora (nota inicial e seção 2); conteúdo externo é dado (seção 4) |
| 6 | Ênfase só no inegociável? | Sim: tags XML só no núcleo. As repetições de identidade ficaram por decisão do dono e serão testadas (ponto 12) |
| 7 | Exemplos variados e marcados? | Parcial: o exemplo 16.1 está marcado como exemplo, mas é um só (treino); o exemplo calibrado da base está marcado como calibração |
| 8 | Formato de saída e falta de informação? | Sim: seção 16; descoberta com no máximo 5 perguntas (seção 7); sem a base, seção 11 |
| 9 | Solução mais simples? | Sim: agente único, sem ferramenta; especifica, o Thomas implementa |
| 10 | Promete só o que a plataforma oferece? Cabe? | Sim no projeto do Claude. Não cabe em GPT personalizado; skill exige divisão |
| 11 | Perfil certo, só o que muda comportamento? | Sim: agente persistente; os valores saíram para a base |
| 12 | Matriz de autoridade, conteúdo externo, quem executa cada controle? | Sim: seção 4 ("Quem manda") e seção 2, item 8 |
| 13 | Nenhum segredo ou dado pessoal? | Sim: o prompt não tem segredo nem dado de pessoa real |
| 14 | Ferramentas com ficha? | Não se aplica: LUDO não tem ferramenta |
| 15 | Recusa com alternativa, sem recusar o legítimo? | Sim: seção 20; o caso 20 da bateria controla a recusa indevida |
| 16 | Casos típicos, de borda, adversariais e de controle? | Sim: 24 casos, com esquema, deriva e regressão |
| 17 | Passou nos testes da anterior? | Parcial: rodaram os 6 casos que dependem da base (4 da v1.0 e 2 novos), com 5 aprovados e o 24 parcial; os outros 20 não rodaram de novo, porque as regras do núcleo não mudaram |
| 18 | O dono sabe testar e qual é a próxima etapa? | Sim: "Como rodar" na bateria; "Próxima etapa" no formato (seção 16) |
| 19 | Algo cortado sem aviso? | Não: os valores foram para a base, com ponteiro na seção 11 e correspondência na seção 4 desta ficha |
| 20 | Cada teste com estado? | Sim: estado de cada caso na bateria |

## 7. De onde veio esta versão

- Avaliações externas da v0.1: `agentes/avaliacoes-externas/v0_1/` (IA-A, IA-B, IA-C, DeepSeek, Gemini) e a autoavaliação.
- Consolidação: `agentes/COMPILADO_AVALIACOES_DEDALO_LUDO_v0_1.md` (tabelas L-xx, divergências V-1 a V-8).
- Feita com o `DEDALO_v1_0.md`, na mesma data.
- v1.1: conferência só de leitura do código do LifeFit v0.19.0 (`LIFEFIT_v0_19_0_conferencia.md`) e do Thomas v5.8 (`../thomas/THOMAS_v5_8_conferencia.md`), pedida pelo Matheus em 2026-10-18.
