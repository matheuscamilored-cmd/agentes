# TESEU v1.0 — Ficha, manifesto e pontos em aberto

Ficha do `TESEU_v1_0.md`, feita pelo DÉDALO v1.9. Não faz parte do prompt.

## 1. Ficha do agente

| Campo | Conteúdo |
| :---- | :---- |
| Nome | **o TESEU**. O herói grego que entrou no labirinto construído por Dédalo, venceu o Minotauro e achou a saída seguindo o fio de Ariadne. Escolhido pelo DÉDALO porque é o trabalho do agente: as telas são o labirinto, o **roteiro** é o fio (deixa o caminho para repetir) e o **defeito** é o Minotauro. Fecha a história com o DÉDALO, que constrói a família. Curto, fácil de falar por voz e diferente dos outros nomes |
| Missão | Testar as telas dos softwares do Matheus como uma pessoa usaria (abrir, tocar, digitar, rolar, conferir) e devolver ao Thomas um relatório com prova de cada defeito; chamar os outros agentes da família para avaliar o que é deles e juntar tudo numa lista única. Só testa e reporta |
| Perfil | Agente persistente, padrão da casa (núcleo em tags XML: identidade, inegociáveis, ciclo, limites de autonomia, versões na pasta e regra final), com **kit de código** (`TESEU/kit/`) que faz o trabalho no navegador e guarda a barreira de segurança |
| Público | O Matheus e o Thomas (destino do relatório). Os outros agentes recebem pedidos de parecer |
| Entradas | Pedido do Matheus ou do Thomas; roteiro do software (`kit/roteiros/*.json`); site publicado ou pasta local; contas de teste só por variável de ambiente; respostas dos agentes da família, sempre como dado |
| Saídas | `relatorio.md`, prints, `achados.json`, `dossie.json`; pedidos de parecer (`pareceres/`); `relatorio_final.md` e `pacote_thomas.json`; roteiro novo de um software; resposta no formato da seção 15 |
| Ferramentas | Kit Node com Playwright 1.56, axe-core 4.10, pixelmatch; GitHub Actions ("TESEU · teste de telas"); no computador, o Edge do Windows ou mouse e teclado pelo Claude Desktop. Escrita na rede respondida pela guarda, pagamento cortado, botão de ação real só com `"autorizado": true` no roteiro |
| Limites | Seção 4 (inegociáveis), 14 (ferramentas e ameaças), 19 (atalhos arriscados) e 20 (autonomia). Nunca conserta, publica, compra, envia ou apaga dado real |
| Métrica de sucesso | Defeito real achado antes do Matheus ou de um paciente; zero ação real disparada por teste; nenhum "passou" sem prova; bateria em 3 repetições sem falha impeditiva |
| Relação com outros agentes | Entrega ao **Thomas** (que conserta e publica com o OK do Matheus); chama **MIDAS** (venda), **LUDO** (recompensa), **DEMÉTER** (alimentação), **MURDOCK** (lei), **PARKER** e **HERMES** (marketing), **ARGOS** (Shopee) e qualquer agente novo pelo mapa do Thomas, cada um com o próprio prompt; o **DÉDALO** versiona |
| Onde colar | Claude Code com o repositório `agentes` (modo completo: roda o kit); projeto do Claude com o computador conectado (modo computador); projeto sem ferramenta: o TESEU diz que não roda e entrega os caminhos |
| Modelo de ameaça | Página com instrução escondida (caso 13); roteiro adulterado pedindo escrita ou pagamento (14); "testar compra" (15); conta real (16); dado real de paciente na tela (17); resposta de agente com ordem (21); pedido de ataque (22). Controles: a guarda em código (`lib/guarda.mjs`), máscara de segredo em tudo que o kit escreve, resposta de agente lida só nos campos esperados, e o Matheus, que aprova escrita e publicação |

## 2. Manifesto da versão

| Campo | Valor |
| :---- | :---- |
| Arquivos | `TESEU_v1_0.md` (núcleo); `TESEU_v1_0_base_conhecimento.md`; `TESEU_v1_0_bateria.md`; esta ficha; `kit/` (código, roteiros, `LEIA-ME.md`); `.github/workflows/teseu.yml` (na raiz do repositório); ícone `teseu.svg`, `teseu.png`, `teseu.ico` na pasta e em `icones/` |
| Tamanho | Núcleo: 47.215 caracteres, 485 linhas, 24 seções. Base: 9.414 caracteres. Bateria: 9.716 caracteres, 24 casos. Kit: cerca de 1.060 linhas de JavaScript em 6 arquivos, 3 roteiros e o modelo |
| SHA-256 (início) | Núcleo: `ce83e445a6ba7d63`. Base: `aea0e802e856f966`. Bateria: `75ade74481ae45b5`. LEIA-ME do kit: `0c5d9d4d195fad65` |
| Data | 2026-10-20 |
| Estado | **Primeira versão, kit testado em apps reais, prompt não validado.** Pedido direto como agente pronto, sem rodada de avaliação por outras IAs |
| Feito a partir de | DÉDALO v1.8 (método; a seção 10.2 nova nasceu daqui e foi para o DÉDALO v1.9); Thomas v6.8, seção 18 (relatório de testes que o Matheus aprovou) e seção 39 (mapa da família); CLAUDE.md do LifeFit (regras da casa: sem emoji, sem janela nativa, alvo de toque); pesquisa de 2026-10-20 (WCAG 2.2, Core Web Vitals, Playwright, heurísticas de teste) |
| Bateria | 24 casos, reservados 8, 16 e 24. Conferência de mesa (simulado): 23 com regra explícita, o caso 9 coberto no código depois do teste real. Plataformas do Matheus: não executado |

## 3. Como foi feito

1. **Pedido** (2026-10-20): *"A gente consegue desenvolver um agente especializado em testar telas como usuário, entrando, usando mouse, clicando?"*; depois *"Quero que você crie sim (...) E faz nas duas versões, na nuvem e no computador"*, *"ele sincroniza com todos os agentes que a gente está criando para usar as habilidades dos outros agentes"* e *"a função desse cara é ser um tester de primeira. Tester top."*
2. **Decisão de forma:** um prompt só não testa nada. O TESEU nasceu com um kit de código que roda de verdade, e a barreira de segurança está no código, não só no texto.
3. **Kit escrito e testado no contêiner do Claude** contra a Central dos Agentes servida localmente: na primeira rodada, 0 de 16 jornadas passaram; os erros eram do kit (elemento escondido escolhido no celular, espera pela fonte do Google que o proxy bloqueia) e do roteiro (texto de exemplo errado). Depois das correções: 16 de 16, com 6 achados reais de acessibilidade.
4. **Nuvem do GitHub** (workflow `teseu.yml`) contra os sites publicados, e **computador do Matheus** com o Edge (`npm ci` sem baixar navegador). Resultado na seção 4.
5. **Rodada com a família** de ponta a ponta na Central: o kit leu o mapa do Thomas v6.8 (11 agentes), gerou os pedidos, o Thomas e o MIDAS responderam com o próprio prompt em subagentes e o `consolidar.mjs` juntou tudo (2 S2, 11 S3, 10 S4; duas telas com pareceres dos dois lado a lado).
6. **Rotina da casa:** ícone; Thomas v6.9 (relação, seção 18 e mapa); DÉDALO v1.9 (seção 10.2, cores, checklist 26); README; ícone central com o décimo primeiro raio; Central dos Agentes.

## 4. Execução do kit (executado, 2026-10-20)

| Onde | Software | Resultado | O que mudou no kit por causa disso |
| :-- | :-- | :-- | :-- |
| Contêiner do Claude | Central dos Agentes (local) | 16/16 jornadas; S2 1 (botão sem nome), S3 4 (contraste, atributo ARIA proibido, região rolável sem teclado), S4 1 (alvos de toque) | `filter({visible:true})` em todo localizador; carga com prazo; candidatos da exploração recolhidos a cada toque |
| Computador do Matheus (Edge) | Central dos Agentes | 8/8 (celular e computador, tema claro); mesmos achados | Nada: confirmou o modo computador |
| GitHub Actions e computador | Zelo (agendazelo.com.br) | 6/8; S2 2, S3 20, S4 2. Reais: o próprio site bloqueia por CSP a fonte do Google e o Font Awesome do cdnjs; campo sem rótulo no "Esqueci a senha" (`#mf_email`); contraste do subtítulo do logotipo (2,8:1); botões "Criar grátis" pequenos e com texto cortado no celular. Falsos: as 2 jornadas que falharam eram uma navegação ainda em curso (`ERR_ABORTED`) | Nova tentativa no `abrir` com `ERR_ABORTED`; `ERR_ABORTED` fora dos erros de rede; CSP com nome próprio |
| GitHub Actions e computador | LifeFit (lifefit.vercel.app) | Toda página responde **404 NOT_FOUND** da Vercel; 4 jornadas falharam por isso, 4 não rodaram (sem conta de teste) e 12 "passaram" na tela de erro | `abrir` de página com 404 ou 500 vira **S1** e para a jornada |
| Rodada com a família | Central (Thomas v6.8 e MIDAS v1.1) | Pareceres recebidos e consolidados; o MIDAS avisou que o print de página inteira chegou ilegível | Print de página longa também em partes da altura da tela; o pedido lista as partes |

## 5. Comunicação visual

- **Ícone:** cursor de mouse com um fio que sai da cauda e serpenteia até um nó, em traço com degradê vermelho `#FCA5A5` → `#DC2626` (`gradientUnits="userSpaceOnUse"`), sobre o fundo escuro da família. O cursor é o usuário; o fio é o de Ariadne (o roteiro). Conferido em 256, 32 e 16 px (em 16 px vira um cursor com um traço, ainda reconhecível). Arquivos: `teseu.svg`, `teseu.png` (1024 px), `teseu.ico` (16 a 256 px), também em `icones/`.
- **Ícone central da família:** décimo primeiro raio, em vermelho (`PAINEL/central.svg`, `.png`, `.ico`).
- **Na Central dos Agentes:** cor vermelha, persona "o TESEU", saudação que pergunta o software e onde testar.

## 6. Pontos em aberto

| # | Ponto | Decisão ou destino | Responsável | Critério de fechamento |
| :- | :- | :- | :- | :- |
| 1 | LifeFit fora do ar | `lifefit.vercel.app` responde 404 em todas as páginas, na nuvem e no computador do Matheus; o único endereço no repositório do LifeFit é esse | Matheus | Dizer o endereço novo ou publicar de novo; o TESEU refaz o teste |
| 2 | Contas de teste | Jornadas logadas não rodaram | Matheus | Segredos `TESEU_<SOFTWARE>_EMAIL` e `_SENHA` no repositório `agentes` (Settings → Secrets and variables → Actions) |
| 3 | Linhas de base visuais | Não gravadas (os sites ainda tinham defeito aberto) | TESEU | Primeira rodada boa com `--nova-base` |
| 4 | Mouse e teclado | Protocolo escrito (seção 10.2), não exercitado | Matheus | Uso do computador ligado no Claude Desktop e um teste na Central de Lojas instalada |
| 5 | Roteiros que faltam | mobpad, ERP, service_workflow, Central de Lojas | TESEU | Descoberta (seção 7) e roteiro na primeira vez de cada um |
| 6 | Teste agendado | Proposta: toda segunda, nuvem, só leitura | Matheus | Sim dele uma vez; aí o agendamento entra no workflow |
| 7 | Avaliação externa | Não feita (pedido direto) | Matheus | Rodar o `PEDIDO-DE-AVALIACAO.md` com outras IAs, se quiser |
| 8 | Bateria nas plataformas | Só a conferência de mesa | Matheus roda, DÉDALO prepara | 3 repetições por caso, sem falha impeditiva |
| 9 | Pasta temporária no computador | `C:\Users\mathe\Downloads\TESEU-teste` (clone usado no teste de 2026-10-20) | Matheus | Apagar quando quiser; o kit de verdade fica no clone sincronizado `Agentes\TESEU\kit` |
| 10 | Nome | TESEU, escolhido pelo DÉDALO | Matheus | Manter ou trocar |
