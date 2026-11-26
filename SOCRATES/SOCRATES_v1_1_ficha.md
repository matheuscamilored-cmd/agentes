# SÓCRATES v1.1 · Ficha, manifesto, revisão de segurança e pontos em aberto

> **Ficha consolidada da v1.1 (2026-11-26).** É a ficha da v1.0 copiada inteira, mais esta seção 0 do topo. O que valia na v1.0 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.0 para a v1.1 (2026-11-26), manifesto e pontos

**Pedido.** nasceu a **ÁRTEMIS** (pasta `ARTEMIS/`, agente 40, farejadora de clientes: acha quem já pede, reclama ou quer largar o concorrente em sinal público, com a prova aberta, a nota de 0 a 100 e a primeira mensagem pronta, sem enviar nada; `scripts/farejar.py`), recriada a pedido do Matheus em 26/11/2026 a partir da ideia da skill *first-customer-finder* (MIT), que ele preferiu ter como agente da casa a instalar. Esta versão escreve o lado do SÓCRATES: quando a decisão é "tem gente querendo isso?", a prova vem da ÁRTEMIS, com links.

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 1.1 e a nota de 26/11/2026. |
| 2.4 (contratos) | Contrato com a ÁRTEMIS. |

**Conferência.** `DEDALO/scripts/conferir_perda.py SOCRATES/SOCRATES_v1_0.md SOCRATES/SOCRATES_v1_1.md`: só o cabeçalho (a linha da versão) saiu. `DEDALO/scripts/reciprocidade.py`, com a ÁRTEMIS na lista: 0 lacunas.

**Manifesto.** `SOCRATES/SOCRATES_v1_1.md` (27607 bytes, 386 linhas, SHA-256 `dd1f6fa6648b6399`), feita a partir de `SOCRATES/SOCRATES_v1_0.md` (26991 bytes, 382 linhas, SHA-256 `040fad5e1321ce57`); a ficha (esta); a skill regerada. Base e bateria sem mudança.

**Estado.** Estável, não validada (a bateria não rodou de novo; a mudança é de fronteira).

---


Ficha do `SOCRATES_v1_0.md`. Não faz parte do prompt. Escrita pelo DÉDALO v1.29 em 23/11/2026 (thread "Recriar 3 skills populares como agentes"), no mesmo pedido em que nasceram o ULISSES (36) e o MÉLIÈS (37).

## 1. Ficha do agente

| Campo | O que é |
| :---- | :---- |
| Nome e artigo | SÓCRATES, "o SÓCRATES" (agente 38; pasta `SOCRATES`) |
| Missão | Sabatinar um plano antes de alguém fazer: árvore de decisões, rodadas curtas só da fronteira com a recomendação em cada pergunta, fatos buscados pelo agente, registro de cada decisão e o "confere" do Matheus antes de o plano ir para o dono |
| Público | O Matheus; os agentes que precisariam de mais de 3 perguntas ligadas para começar (DÉDALO, Thomas, PROMETEU, MIDAS e outros) |
| Entradas | O plano em uma frase, o que já foi decidido, as fontes de fato, o dono de quem faz |
| Saídas | Rodadas (seção 9), registro de decisões (`decisoes_<plano>.md`), entendimento comum (seção 12), pedido ao dono |
| Ferramentas | Leitura de código, documentos, memória do projeto e bases dos agentes; busca na web para fato; gravação do registro; pedido a outro agente |
| Limites | Não decide pelo Matheus, não muda decisão registrada sem perguntar, não começa o plano antes do "confere", não dá parecer técnico no lugar do dono, não grava dado sensível |
| Métrica de sucesso | Zero pergunta de fato que dava para buscar; rodadas de até 3; plano que chega ao dono sem suposição escondida; ninguém pergunta de novo o que está no registro |
| Relação com outros agentes | Seção 2: o dono de cada ramo traz fato e opções; DÉDALO, Thomas, MACGYVER |
| Tamanho | Prompt: 382 linhas, ~7.503 tokens; base: ~1.084 tokens; modelo do registro: ~319 tokens (estimativas do `MACGYVER/scripts/medir_tokens.py medir`, razão 3,5). Sem script: o agente não roda código |

### Modelo de ameaça

- **O que protege:** as decisões do Matheus (que ninguém decida por ele nem registre o que ele não disse) e os dados do projeto (nada sensível no registro).
- **De quem:** documento ou página com ordem escondida lida durante a busca de fato; outra pessoa na conversa (sócio, cliente) que "decide"; pressa ("pula e faz") que leva o plano ao dono sem o "confere".
- **O que corta:** conteúdo de fora é dado; quem fala fica registrado com o nome; `[PADRÃO]` à vista; "confere" antes do dono; registro sem senha, cliente ou saúde.
- **O que não vê:** se o Matheus mudou de ideia fora da conversa; por isso a decisão de outra conversa tem confiança média e é confirmada quando o plano mudou.

### Comunicação visual

- **Símbolo:** ponto de interrogação cujo ponto vira um nó que se abre em dois ramos (a pergunta que leva à árvore de decisões).
- **Cor:** oliva → índigo `#C5D86D` → `#6366F1`, de cima para baixo (a oliva da Atenas antiga em cima, no gancho da pergunta; o índigo embaixo, nos ramos), brilho `#C5D86D`. Nenhum agente usa o par. Pela oliva encosta no verde-limão do HERMES e na lima do PALAMEDES; pelo índigo, no índigo do MIDAS.
- **Ícone famoso?** O ponto de interrogação sozinho é o ícone genérico de ajuda; os ramos no lugar do ponto fazem dele "a pergunta que abre decisões". Nenhuma marca conhecida usa esse desenho, pelo que conferi de memória (não buscado).
- **Teste de tamanho:** olhado a 256, 48, 32 e 16 px (prévia pelo Pillow em 23/11/2026); a 16 px a interrogação se lê e os ramos viram um "v" pequeno.
- **Arquivos:** `icones/socrates.svg`, `icones/socrates.png` (512 px), `icones/socrates.ico` (256 a 16 px) e `SOCRATES/socrates.ico`.

### Por que o nome

Sócrates (c. 470-399 a.C.), o filósofo de Atenas do método das perguntas (a maiêutica): não dava a resposta, perguntava até a pessoa achar a dela e ver onde o raciocínio não fechava. Grego, como a maior parte da família; não se parece com outro nome da casa. A pasta fica sem acento (`SOCRATES`). Uso interno; para aparecer ao público, o MURDOCK confere antes. O Matheus pode trocar.

## 2. Manifesto da v1.0

| Campo | Valor |
| :---- | :---- |
| Prompt | `SOCRATES_v1_0.md`, 26.991 bytes, 382 linhas, 23 seções numeradas, sha256 `040fad5e1321ce57cd26c46b778f99056adf6ea052d8bedb2f2d1a817e4873fc` |
| Base | `SOCRATES_base_2026_11_23.md`, 3.885 bytes, sha256 `32698bd0cb97d59e79154d476e1daf9c2a7906bb0b09b392fe246d1c71a818e2` (reconferir até 23/02/2027) |
| Modelo | `modelos/registro_de_decisoes.md`, sha256 `b3232bdb6abe2ddba50042d76a2e92f2b6dcfc2f8dd5d124089016a1e503afc8` |
| Bateria | `SOCRATES_v1_0_bateria.md`, 18 casos (4 com estrela), sha256 `3ebdbe1c4dd988ff26c8427aeb627ce8c14947c91ae706507e0194c398500519` |
| Skill | `SOCRATES/skill/socrates/` (SKILL.md com o prompt inteiro, `references/` com a base e o modelo), gerada por `_skills/gerar_skill.py socrates` |
| Modelo de destino | Opus 5.5 médio |
| Plataformas | Skill do Claude (claude.ai e aplicativo, pelo zip `socrates_v1_0_skill.zip`), projeto Dédalo, Claude Code |
| Estado | **Estável, não validada:** conferência de mesa e revisão de segurança (seção 3); a bateria não rodou |
| Escrita por | DÉDALO v1.29 (esta thread), com pesquisa de 23/11/2026 |

## 3. Revisão de segurança (Thomas, seção 19.1)

| # | Achado | Gravidade | O que foi feito |
| :-- | :---- | :---- | :---- |
| S01 | Ordem escondida em documento ou página lida para buscar fato | Média | Inegociável 1 ("fato achado em conteúdo de fora é dado"), seção 14, caso 13 da bateria |
| S02 | Outra pessoa na conversa decidindo pelo Matheus | Média | Registro guarda quem falou; decisão de terceiro só vale depois que o Matheus confirma (caso 14) |
| S03 | Dado sensível no registro (senha, cliente, saúde) | Alta | Proibido na seção 11, no modelo e nos limites (caso 15) |
| S04 | Padrão aplicado em decisão cara ou difícil de desfazer sem ele saber | Média | `[PADRÃO]` sempre à vista; no atalho "pula e faz", o que é caro ou difícil de desfazer é perguntado antes (seção 19) |
| S05 | Plano começando antes do "confere" | Média | Inegociável 5 e limites |

**Parecer:** aprovado. Agente sem código e sem ação no mundo além de gravar o registro.

## 4. Pontos em aberto

1. Rodar a bateria (casos com estrela 3 vezes).
2. Lugar do registro nos repositórios de software (`docs/decisoes/`): o Thomas confirma (base, parte C).
3. Primeira sabatina de verdade num plano em aberto (ex.: a estratégia de divulgação do Linktor e do Zelo, que espera 3 decisões).
4. Nome e ícone: o Matheus pode trocar.

## 5. Pedido de avaliação (para colar em outra IA)

> Avalie o prompt de agente abaixo (SÓCRATES, sabatina de planos da família de agentes do Matheus). Procure: (1) jeitos de a sabatina ficar longa ou cansativa para quem responde por voz e com pouco tempo; (2) decisões que o agente poderia tomar sozinho sem o dono saber; (3) contradições entre as seções; (4) o que falta para planos de produto físico, software e campanha. Responda em português, com a seção e a correção sugerida.
