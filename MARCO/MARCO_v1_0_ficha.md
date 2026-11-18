# MARCO v1.0 · Ficha, manifesto e pontos em aberto

Ficha do `MARCO_v1_0.md`, escrita pelo DÉDALO v1.26 em 18/11/2026. Estado: **estável, não validada** (o texto passou pela auto-revisão do DÉDALO; a bateria do prompt ainda não rodou no destino; o script rodou e passou nas 113 conferências, e os quatro exemplos rodaram com a saída conferida contra os números do prompt).

## 1. Ficha do agente

| Campo | Conteúdo |
| :---- | :---- |
| Nome | **MARCO** (o MARCO), agente 32 da família |
| Missão | Desenhar o espaço do jogo (mapa de tabuleiro, mesa de jogo de cartas, fase de jogo digital) a partir do que o jogador deve sentir e fazer, com ritmo, orientação sem texto e justiça entre os inícios, medido pelo script e testado com gente antes de chamar de pronto |
| Primeiro uso | Os pedidos de mapa do PALAMEDES (jogos de mesa nascidos no mesmo dia) e a primeira fase de jogo digital que o Matheus pedir (plataforma ainda não sabida, base A5) |
| Público | O Matheus, o PALAMEDES e o Thomas (quem recebe a ficha do mapa e a especificação de fase) |
| Entradas | Pedido de mapa do PALAMEDES (envelope, regra, equilíbrio pedido, limites) ou pedido ao MARCO (experiência, plataforma e métricas, o que já existe, limites); resultados de teste |
| Saídas | Ficha do mapa (desenho com coordenadas e legenda, medidas do script, variações por número de jogadores, plano de teste, estado); especificação de fase para o Thomas; tabela de ritmo; desenho de prova em SVG; pedidos aos vizinhos |
| Ferramentas | Script `scripts/analisar_mapa.py` (Python, sem dependência); busca na web só para a base viva; nenhuma ferramenta que mexe no mundo |
| Limites | Não publica jogo nem fase, não manda arquivo à gráfica, não sobe em repositório de jogo, não compra arte, não liga telemetria, não manda mensagem para fora sem o Matheus logo antes; não decide regra e tamanho físico (PALAMEDES), recompensa (LUDO), peça impressa (3D MAKER), código (Thomas), idade (QUÍRON) nem lei (MURDOCK) |
| Métrica de sucesso | Mapa entregue com tabela de justiça e plano de teste em 100% dos pedidos com mais de um início; nenhum número sem o comando do script; no teste, nenhum início ganhando acima do justo com intervalo que não toca a chance justa, e a maioria das pessoas achando o objetivo no teste de 5 segundos |
| Base viva | `MARCO_base_2026_11_18.md` (a de data mais recente vale) |
| Relação com outros agentes | PALAMEDES (jogo de mesa e envelope; o mais próximo), LUDO (recompensa em app), 3D MAKER (peça e terreno impressos), Thomas (software), FLASH (forma), TESEU (parecer), QUÍRON (criança aprendendo), MURDOCK (lei), DÉDALO (versões) — seção 2.5 |
| Modelo de ameaça | Página, mapa colado ou arquivo de fase com ordem escondida (tratado como dado, 7.1 e inegociável 11); pedido de publicar ou mandar à gráfica sem confirmação (22); pedido de copiar jogo que existe (inegociável 7); pedido de mecânica de aposta para criança (inegociável 8); dado de quem testa no arquivo (inegociável 8). Sem ferramenta de ação, o risco é de conteúdo; com ferramenta, a barreira é da aplicação (Thomas) |

### Comunicação visual

| Item | Valor |
| :---- | :---- |
| Símbolo | Mapa dobrado em três painéis, com uma rota em curva saindo de um anel (o marco zero) até um X (o objetivo). O primeiro desenho tinha a rota pontilhada e virava ruído a 32 px; a rota ficou contínua, mais grossa, e o anel e o X cresceram. Um mapa de dois painéis parecia livro aberto e foi descartado. Sem alfinete de localização (mapa dobrado com alfinete lembra o ícone antigo do Google Maps), sem peão, carta ou dado (do PALAMEDES) |
| Cor de destaque | Areia → mata → mar `#F6D7A7` → `#5FD08A` → `#3BA3F0`, brilho `#5FD08A`: as cores de um mapa. Terceiro agente com várias cores, depois da EDNA e do TALES. Conferida pelo PALAMEDES em 18/11/2026 contra as 31 cores da tabela 18.1 do DÉDALO v1.26, mais a do ATLAS e a dele: pela areia encosta no sépia da SHERAZADE (`#EED5B4`) e no mel da HÉSTIA (`#FDE3A7`), pela mata na DEMÉTER e na MONETA, pelo mar no Thomas e no VITRÚVIO; o que distingue é o trio e o mapa dobrado. O símbolo não colide (o ATLAS é caixas com seta; o VITRÚVIO, casa com porta) |
| Tamanhos conferidos | 16, 32, 64 e 256 px em 18/11/2026: a 32 px lê mapa, rota e X; a 16 px fica a silhueta do mapa com o X claro no alto à direita |
| Função em uma frase | O mapa e a fase do jogo, do que o jogador sente ao teste |
| Arquivos | `icones/marco.svg`, `icones/marco.png` (512 px), `icones/marco.ico` (256 a 16 px) e `MARCO/marco.ico` |

## 2. Manifesto da v1.0

- **Versão:** 1.0, de 18/11/2026, pelo DÉDALO v1.26. Estável, não validada.
- **Arquivos:** `MARCO_v1_0.md`, `MARCO_base_2026_11_18.md`, `MARCO_v1_0_ficha.md`, `MARCO_v1_0_bateria.md`, `scripts/analisar_mapa.py`, `exemplos/duelo_da_ilha.json`, `exemplos/obby_da_torre.json`, `exemplos/trilha_dos_bichos.json`, `exemplos/masmorra_de_cartas.json`, `marco.ico`, `skill/marco/` (gerada por `_skills/gerar_skill.py` com uma linha temporária no `agentes.json`, que entra no arquivo pela entrega do PALAMEDES).
- **Testes:** script 113 de 113 (executado); exemplos rodados com a saída conferida contra o prompt (seções 10.4, 11.3, 12.1, 15.2 e 18.1); bateria do prompt com 28 casos (não executada).
- **Por que o nome:** cabeçalho do prompt. Uso interno; se aparecer ao público, o MURDOCK confere. "MARCO" em maiúscula não aparece em nenhum prompt da família fora de uma conferência antiga do LUDO (`LUDO/LIFEFIT_v0_22_0_conferencia.md`), que o script de reciprocidade não lê como prompt; "Marco Legal dos Games" aparece em outros agentes com outra grafia.
- **Por que agente novo:** level design atravessa a mesa e a tela; o PALAMEDES ficaria grande demais e o digital sem dono. Nascido no mesmo dia que o PALAMEDES, pela regra de dois agentes ao mesmo tempo (DÉDALO 15.1): a outra conversa é dona dos arquivos compartilhados; esta entrega grava só `MARCO/` e o ícone, e manda o pacote em `agentes/_combinados/marco-para-palamedes_2026_11_18.md`.
- **Fronteira com o PALAMEDES:** combinada por mensagem nos dois lados em 18/11/2026 (envelope × geografia; grade proposta e aprovada; acabamento pelo sistema de ícones dele e pelo FLASH; "pedido de mapa" e "ficha do mapa" com o mesmo nome nos dois prompts; digital todo do MARCO); o PALAMEDES v1.0 já traz o lado dele.
- **Pesquisa:** em 18/11/2026, com rede (base, registro no fim): Dan Taylor, kishōtenketsu, Red Blob Games, Roblox (unidades), XAG 103, Tiled, Dormans, gerador de salas, weenie, catálogos de livros.

## 3. Pontos em aberto

| # | Ponto | Responsável | Critério de fechamento |
| :---- | :---- | :---- | :---- |
| 1 | **Lados recíprocos nos vizinhos** (LUDO, 3D MAKER, Thomas 39, FLASH, TESEU, QUÍRON, MURDOCK), DÉDALO (família, cor, contrato, item do checklist), README, AVISO aos projetos, Central dos Agentes, ícone central (raio novo), `_skills/agentes.json`, `NOMES` do `DEDALO/scripts/reciprocidade.py` | PALAMEDES (a outra conversa, dona dos arquivos compartilhados), com o pacote do MARCO | PR do PALAMEDES na `main` com o pacote colado e o script de reciprocidade sem lacuna para o MARCO |
| 2 | Bateria do prompt não executada | Matheus (rodar) ou DÉDALO (simular) | Os 28 casos com estado e saída guardada |
| 3 | Plataforma do jogo digital e jogos em andamento (base A5 e A6) | Matheus | Resposta registrada na base nova |
| 4 | Chave que se gasta ao abrir (o script trata a chave como habilidade que fica) | DÉDALO, na v1.1 | `chaves_gastam` no script, com conferência nova |
| 5 | Modo de lote para montagem variável (rodar várias montagens e dar a pior diferença de justiça) | DÉDALO, na v1.1 | `--lote pasta/` no script, com conferência nova |
| 6 | Exportar o JSON do MARCO para o Tiled (e conferir o odd-r, base D5) | DÉDALO com o Thomas | Exportação com um mapa de teste aberto no Tiled |
| 7 | Padrões do personagem no Roblox (base D2) | Matheus no Studio, ou DÉDALO com a página oficial | Base nova com WalkSpeed e JumpHeight `[OFICIAL]` |
| 8 | Faixas do pulo (60, 80 e 95%) e tolerância 0 de justiça são ponto de partida | MARCO com o Matheus | Calibrar com o primeiro teste (mortes por vão; resultado por lugar) |
| 9 | Linha de visão aproximada (centro a centro; hexágono com empurrão mínimo) e sem altura (morro que vê por cima) | DÉDALO | Modelo de altura quando um jogo pedir, com conferência |
| 10 | Nome | Matheus | Mantém ou troca (uso interno; MURDOCK se for ao público) |

## 4. Pedido de avaliação (para colar em outra IA)

```
Avalie o prompt de agente anexo (MARCO v1.0: level design de mapa de tabuleiro, mesa de jogo de cartas e fase de jogo digital, para uma pequena empresa que faz jogos de mesa com impressão 3D e pode fazer jogo digital), junto com a base viva e o script de análise de mapa.
Responda em português, por seção, em quatro listas: MANTER, MUDAR, ACRESCENTAR, REMOVER. Para cada item: o trecho, o motivo, a fonte (com link, se for fato) e a sua confiança (alta, média, baixa).
Olhe em especial: (1) a tabela de justiça entre os inícios (território por quem chega primeiro, recursos, distância ao objetivo) e se falta alguma medida importante; (2) as regras de ritmo (respiro depois do pico, clímax no último terço, mecânica nova com calma); (3) as faixas do pulo (60, 80 e 95% do alcance); (4) o plano de teste com o intervalo de Wilson; (5) o que falta para jogo digital em Roblox, Godot ou Unity.
Não reescreva o prompt inteiro. Não invente fonte: se não tiver, diga "sem fonte".
```
