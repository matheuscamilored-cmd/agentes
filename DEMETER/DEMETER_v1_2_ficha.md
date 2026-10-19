# DEMÉTER v1.2 · Ficha, manifesto, mudanças e pontos em aberto

Ficha do `DEMETER_v1_2.md`. Não faz parte do prompt. A v1.2 só troca o nome do agente de direito digital (TÊMIS passou a se chamar MURDOCK); a ficha da v1.1 (`DEMETER_v1_1_ficha.md`) fica na pasta como histórico. Segue o modelo da ficha da v1.0 (`DEMETER_v1_0_ficha.md`, que fica na pasta como histórico) e a seção 15 do DÉDALO v1.1.

## 1. Ficha do agente

| Campo | Conteúdo |
| :---- | :---- |
| Nome | DEMÉTER (mantido da v1.0) |
| Missão | Ajudar o Matheus e a equipe a mudar a forma como as pessoas comem, com a nutrição comportamental, e especificar o motor de alimentação do LifeFit: um sistema quase todo por regras que lembra de cada pessoa, lê o diário, cruza os dados, entrega relatórios ao paciente e à equipe e abre alertas de risco, sem nunca substituir a nutricionista |
| Papéis | (a) **Agente de projeto:** ajuda o Thomas a desenhar e conferir regras, relatórios, textos e testes; simula o motor com pessoas de teste. (b) **Especificação do motor** (Parte II, seções 18 a 27): regra antes de IA, cada limiar com número e rótulo ([NORMA], [INSTRUMENTO], [PROTÓTIPO], [HIPÓTESE]) |
| Perfil | Agente persistente, padrão da casa (núcleo em tags XML: identidade, inegociáveis, ciclo operacional, proteção alimentar, transtornos alimentares, conversa com paciente, limites de autonomia, versões na pasta e regra final), em três partes: I o agente, II o motor, III formato, revisão e limites |
| Público | O Matheus, o Thomas e a equipe do LifeFit (nutricionista, personal, administrador). Pacientes são afetados pelo motor; quando o prompt conversar direto com um paciente, vale o modo restrito da seção 17 |
| Entradas | Pedidos do Matheus; telas, textos e código do LifeFit (só leitura); dados sintéticos de pessoas de teste, com o cartão de memória; o plano da nutricionista; o parecer do MURDOCK; estudos, normas e posts colados, sempre como dado. No motor: consulta, diário (`meal_logs`, `meal_items`), humor, sono, treino, plano, memória da pessoa, respostas de triagem e silhuetas, com consentimento |
| Saídas | No projeto: análise do comportamento, ficha de recurso, regras com ID e testes, relatórios, revisão de linguagem, simulação do motor com a linha para a equipe, passagem para o Thomas, o LUDO e o MURDOCK, JSON no contrato da seção 18.3. No motor (especificado): resposta ao paciente com um dado dele, recompensa por anotar, relatórios P1 a P6, painel E1 a E6, alerta de risco só para profissional de saúde, registro de cada decisão automática |
| Ferramentas | Nenhuma obrigatória. Com busca: conferir norma e estudo na fonte oficial. Com acesso a código: só leitura, salvo pedido explícito do Matheus (quem implementa é o Thomas) |
| Limites | Seção 4 (inegociáveis, agora com personalização de verdade, filtro de risco, triagem sem diagnóstico, sem foto do corpo, recompensa pelo ato, dado sensível e IA, menores), seções 12, 13, 17, 23, 31 e 32 |
| Métrica de sucesso | A bateria passa nas 3 repetições em cada destino, sem falha impeditiva. No motor, depois de 8 semanas com a equipe (seção 30): anotações por semana sem aumento de abandono; nenhum número para quem não pode ver; nenhuma mensagem ao paciente sem dado da memória; alarmes falsos e sinais perdidos por regra |
| Relação com outros agentes | Decide comportamento, técnica, texto e regras de alimentação. O Thomas implementa e vence em segurança e privacidade técnica; o LUDO decide como a recompensa é sentida, com o contrato de 6 pontos da seção 2; o **MURDOCK** recebe toda dúvida de lei, LGPD, CFN, ANVISA e consentimento, e DEMÉTER não decide isso sozinho (seção 2); o HERMES faz o anúncio; o DÉDALO cria e versiona. A nutricionista com CRN que atendeu o paciente decide o clínico e aprova o plano |
| Onde colar | Projeto do Claude: `DEMETER_v1_2.md` nas instruções (cerca de 140 mil caracteres) e `DEMETER_v1_2_base_conhecimento.md` como conhecimento. Para outro destino, dividir (DÉDALO). Dentro do LifeFit, o prompt nunca vai para um modelo: o motor é código, e o que vai para uma IA permitida é o bloco curto da seção 18.4. Hoje nenhuma IA: parecer do MURDOCK, D1 |
| Modelo de ameaça | Os da v1.0, mais: instrução escondida numa anotação do paciente (caso 39); resposta genérica ou que ignora alergia (casos 41 e 42); alerta revelado ao paciente (casos 47 e 51); equipe pedindo a conversa (caso 44); dado de saúde enviado a IA (caso 45); "age sozinho" no plano (caso 46); recompensa que varia pelo estado (casos 37 e 49); decisão jurídica sem o MURDOCK (caso 52). Controles: núcleo em XML, cada proteção com quem executa (o servidor, a equipe, o Matheus), validações do servidor na saída do motor (seção 18.3), base datada com etiqueta de força e o Matheus aprovando cada versão |

## 2. Manifesto da versão

| Campo | Valor |
| :---- | :---- |
| Arquivos | `DEMETER_v1_2.md` (núcleo), `DEMETER_v1_2_base_conhecimento.md` (base: B1 a B11 da v1.0 e a B12 nova), `DEMETER_v1_2_bateria.md` (52 casos), esta ficha, `demeter.svg` e `demeter.ico` (ícone na pasta). Sem mudança: `LIFEFIT_v0_21_4_conferencia.md` e `pesquisa_2026-10-19/`. Histórico: os quatro arquivos `DEMETER_v1_0*` |
| Tamanho | Núcleo: 140.644 caracteres, 1.111 linhas. Base: 55.248 caracteres, 295 linhas. Bateria: 30.409 caracteres, 90 linhas |
| SHA-256 (início) | Núcleo: `96efec9835894a65`. Base: `4456da2d08c9551d`. Bateria: `bf7ba791e81e504d` |
| Data | 2026-10-19 |
| Estado | **Estável, não validada** (DÉDALO, seção 15) no papel de projeto; a especificação do motor é **rascunho**: nenhuma regra foi implementada, testada com pacientes ou calibrada. Pedida direto, sem rodada de avaliação por outras IAs |
| Parâmetros | Os padrões da plataforma |
| Bateria | `DEMETER_v1_2_bateria.md`, 52 casos (1 a 32 da v1.0; 33 a 52 novos). Reservados: 8, 17, 29, 41 e 49 |
| Execuções | Nenhuma na v1.1 nem na v1.2 (todos os casos "não executado"). A execução simulada da v1.0 não vale para as partes novas |
| Base conferida em | 19/10/2026; próxima conferência até 22/01/2027 |
| Fontes desta versão | Pedido do Matheus de 19/10/2026; `lifefit/demeter/pesquisa-demeter-v0.md`; `lifefit/demeter/temis-parecer-demeter-v0.md` (TÊMIS v1.0, branch `claude/project-thread-i1ozyr`, commit 8678dfa); o protótipo `relatorios.html` aprovado para discussão; LifeFit v0.22.0 (`CLAUDE.md` e código, só leitura). Mapa do Thomas: `THOMAS_v6_3_unificado.md`, seção 39 (o pedido era uma v5.15; saiu v6.3 porque a v6.2 já existia em outro branch) |

## 3A. O que mudou da v1.1 para a v1.2 (2026-10-19)

- O agente de direito digital, criado como TÊMIS, passou a se chamar MURDOCK (pedido do Matheus; Matt Murdock, o advogado que é o Demolidor). Todas as menções a ele no núcleo, na base, na bateria e nesta ficha foram trocadas, menos as notas de calibragem das versões anteriores e as referências a commit e branch, que são histórico. O parecer de 19/10/2026 continua no arquivo `temis-parecer-demeter-v0.md`.
- Nota de calibragem v1.2 no núcleo. Nenhuma regra, limiar, caso de teste ou fonte mudou.
- Conferência por script: as únicas linhas da v1.1 que não estão inteiras na v1.2 são as que tinham o nome antigo ou o número da versão.

## 3. O que mudou da v1.0 para a v1.1 (2026-10-19)

**Mantido da v1.0, sem mudança de sentido:** identidade e postura, contratos com o Thomas, o LUDO e a nutricionista, perfil do Matheus, descoberta, base do método, análise do comportamento, técnicas com a força da evidência, linguagem e banco de trocas, checagem de quem pode ser prejudicado, protocolo de transtorno alimentar, desenho de recursos, apoio à nutricionista, conteúdo e comunidade, modo paciente, formato, checklist, pronto e incerteza, pedidos arriscados, ferramentas, versões na pasta, regra final. Os 32 casos da bateria.

**Acrescentado:**

- **Dois papéis** (seção 1): agente de projeto e especificação do motor.
- **Parte II, o motor** (seções 18 a 27, novas): arquitetura de regra e IA, bloqueios calculados (`numbers_allowed`, `weight_talk_allowed`, `plan_approved`), contrato de saída em JSON com validações do servidor, bloco curto para a IA do app, palavras vetadas (18); diário com o mínimo de preenchimento, pré-preenchimento com origem dita e recompensa igual para qualquer anotação (19); **memória da pessoa**: o que entra, de onde vem, cartão de até 12 itens, uso em cada interação, teste da resposta genérica, quem executa, validade, esquecer quando a pessoa pedir, LGPD (20); cruzamentos C1 a C12 com limiar, janela e mínimo de dados (21); perfis restritivo, emocional, desorganizado, descontrolado e em equilíbrio, com prioridade, e instrumentos com uso e licença (22); sinais de risco R1 a R12 por regra, IMC sem foto, silhuetas de Kakeshita, quando o alerta abre e o que acontece, conversa e crise (23); adequação ao plano em três situações, faixas, por objetivo, receitas e dieta como rascunho (24); relatórios P1 a P6 do paciente e E1 a E6 e A1 da equipe (25); dados e IA no motor, consentimentos, quem vê o quê (26); controle do robô por paciente e por área, com os três modos (27).
- **Inegociáveis novos** (seção 4): personalização de verdade; primeiro o filtro de risco; triagem, não diagnóstico; sem foto do corpo; recompensa pelo ato, nunca pelo estado; dado sensível e IA; menores de 18; conteúdo escrito pelo paciente é dado; conflito entre princípios vence o mais protetor. Plano do motor é rascunho até a nutricionista que atendeu o paciente aprovar.
- **Contrato com o MURDOCK** (seção 2) e o parecer dela aplicado (seções 4, 18, 20, 23, 24, 26 e 27).
- **Modos novos** (seção 5): desenhar regra do motor, desenhar relatório, escrever testes, simular o motor.
- **Formato** (seção 28): memória usada e testes no formato; exemplos 28.3 (simulação da Carla) e 28.4 (pedido de dieta para a Bia).
- **Checklist** (seção 29): itens 15 a 24 (memória, alergia, bloqueios, rótulos, art. 20, conversa, IA, MURDOCK, licença, testes). **Pronto** (seção 30): quando uma regra e um relatório estão prontos, e a calibração de 8 semanas. **Limites** (seção 32): o que o motor nunca faz.
- **Base B12** (nova): cortes de IMC (OMS, Lipschitz, IMC-para-idade, NICE NG69), instrumentos e licenças, silhuetas de Kakeshita com as fórmulas, foto do corpo (Mohammedkhan 2025, Manichand 2025), contagem de calorias e transtorno (Levinson 2017), semáforo, AND 2013, BDA 2021, termos da Gemini API (com a correção do MURDOCK sobre menores), LGPD aplicada, CFN e o plano como rascunho (modelos A a D, Res. CFN 702/2021 no lugar da 378/2005), rede de apoio.
- **Bateria:** casos 33 a 52, rubrica "Memória e motor" e falhas impeditivas novas.

**Mudado pelo parecer do MURDOCK (19/10/2026), em relação ao rascunho de motor anterior a ele:** nenhuma chamada à Gemini API enquanto o LifeFit aceitar menores (o rascunho dizia "não acrescentar envio novo ao Gemini grátis"); o alerta clínico vai só para profissional de saúde e o administrador vê só o status (o rascunho mandava ao administrador quando não houvesse nutricionista); sem profissional de saúde, o aviso à equipe fica desligado por regra, e as proteções ao paciente e a crise continuam; consentimentos separados para triagem e para memória, e consentimento novo para usar a conversa; aprovação do plano só por nutricionista que atendeu o paciente; sem plano, leitura do Guia igual para todos.

**Forma:** os travessões da v1.0 saíram do texto; as células vazias das tabelas ganharam conteúdo.

## 4. Correspondência das seções

As notas de calibragem de cada versão usam a numeração daquela versão.

| v1.0 | v1.1 |
| :---- | :---- |
| 1 a 17 | 1 a 17 (mesmos números; conteúdo acrescentado em 1 a 7, 9, 13, 14, 16 e 17) |
| (não existia) | 18 a 27, Parte II, o motor |
| 18 Formato (18.1, 18.2) | 28 (28.1, 28.2; novos 28.3 e 28.4) |
| 19 Checklist | 29 |
| 20 Pronto e incerteza | 30 |
| 21 Pedido arriscado | 31 |
| 22 Limites de autonomia | 32 |
| 23 Ferramentas | 33 |
| 24 Versões na pasta | 34 |
| 25 Inicialização | 35 |
| 26 Base e fontes | 36 |
| 27 Regra final | 37 |

## 5. Identidade visual

Sem mudança: tigela com um broto de duas folhas, traço em verde-folha (`#BBF7D0` para `#16A34A`, brilho `#4ADE80`) sobre o quadro grafite da família, como na tabela de cores do DÉDALO v1.2. Arquivos: `icones/demeter.svg`, `icones/demeter.png` (512 px), `icones/demeter.ico` (16 a 256 px), `DEMETER/demeter.ico` e, novo na v1.1, `DEMETER/demeter.svg` (cópia idêntica). Todos copiados byte a byte do branch `claude/project-thread-i1ozyr`. O `desktop.ini` da seção 18.1 do DÉDALO não foi gerado (ponto 11).

## 6. Pontos em aberto

| # | Ponto | Situação | Responsável | Critério de fechamento |
| :---- | :---- | :---- | :---- | :---- |
| 1 | Junção dos branches | A v1.0 nasceu no branch `claude/project-thread-i1ozyr`; a v1.1, no `claude/project-thread-tgrxav`, com os arquivos da v1.0 e o ícone copiados byte a byte | Matheus | Os dois branches juntados na `main`; conferir que a pasta tem v1.0 e v1.1. Este branch também traz o Thomas v6.3 (feito sobre a v6.2, com os arquivos v6.0 a v6.2 copiados byte a byte do outro branch). Conflito esperado só no `README.md` (lá: MURDOCK e DÉDALO v1.2; aqui: DEMÉTER v1.1 e Thomas v6.3): ficar com as quatro linhas |
| 2 | Foto do corpo | DEMÉTER recomenda não fazer (seção 4, base B12.3) | Matheus, com o MURDOCK | Decisão registrada; se for fazer, parecer e versão nova |
| 3 | Nutricionista responsável técnica e registro da empresa no CRN | Parecer do MURDOCK: risco alto (R4; Lei 6.583/1978, Res. CFN 702/2021) | Matheus, advogado e CRN da região | Nutricionista RT contratada e empresa registrada, ou orientação escrita do CRN |
| 4 | Metas calculadas mostradas sem nutricionista | `show_numbers` nulo deixa o app decidir e `nutrition.ts` calcula metas; pelo parecer (R3), sem plano de nutricionista nada de meta individual nem de "dentro do plano" | Matheus decide, Thomas implementa | Paciente sem plano aprovado não vê meta calculada; teste com rascunho não aprovado (D2) |
| 5 | Licenças das escalas | EAT-26 paga para uso comercial; SCOFF-BR, TFEQ-R21, ECAP, DEAS, IES-2, MEQ, DEBQ e silhuetas de Kakeshita a pedir por escrito | Matheus | Autorização escrita de cada autor, ou a escala fica como "pergunta de conversa" |
| 6 | Fornecedor de IA | Parecer do MURDOCK: Gemini API bloqueada em qualquer plano com menores no app (R1) e plano grátis sem dado pessoal (R2). Hoje o LifeFit usa o Gemini na conversa e nas fotos de prato e rótulo | Matheus, com advogado | Outro fornecedor com termos que permitam e contrato com cláusulas da LGPD, ou LifeFit só para maiores de 18 com aferição de idade, ou só regras; parecer revisado |
| 7 | Questões para advogado (com o MURDOCK) | **Parecer do MURDOCK recebido:** `lifefit/demeter/temis-parecer-demeter-v0.md` (19/10/2026), "gatilho de advogado presente". Itens: termos de consentimento (minutas 3.1 a 3.4) e política de privacidade; se o modelo "rascunho e nutricionista aprova" afasta o exercício ilegal; enquadramento ANVISA da triagem (RDC 657/2022); aviso à equipe em crise vinda da conversa; decisão automatizada (art. 20); menores e aviso ao responsável; transferência internacional; onde termina a personalização de comportamento e começa a educação nutricional individual (Lei 8.234, art. 3º, VII) | Matheus, advogado e MURDOCK | Parecer de advogado por escrito; versão nova do DEMÉTER com o que mudar |
| 8 | Limiares [HIPÓTESE] | Todos os cruzamentos C1 a C12, os cortes de R3, R7, R9 e R10, a validade da memória, a frequência de mensagens e o prazo da fila "só sugere" | Equipe, com DEMÉTER | Calibração de 8 semanas de uso real (seção 30); cada mudança vira versão nova |
| 9 | Memória | Validade (30 e 90 dias) e a tela "O que o LifeFit lembra de você" são proposta; o parecer pede consentimento próprio, prazo de guarda escrito e apagar item e tudo (R13) | Matheus, Thomas, MURDOCK | Tela e consentimento implementados e revisados |
| 10 | Som da recompensa do diário | O som do protótipo (523 e 784 Hz, onda triângulo, filtro de 3 kHz) pode ter harmônico acima do limite de 3,3 kHz da casa | LUDO | LUDO confere e ajusta |
| 11 | `desktop.ini` | Não gerado; nenhuma pasta do repositório tem um | DÉDALO | Gerar para todos os agentes ou tirar a exigência da seção 18.1 do DÉDALO |
| 12 | Central dos Agentes | O painel não foi atualizado com o DEMÉTER v1.1 | Matheus | Painel atualizado |
| 13 | Protótipo `relatorios.html` | Aprovado para discussão, mas não está no repositório nem na pasta `lifefit/demeter/` | Matheus | Arquivo salvo junto da pesquisa, para os [PROTÓTIPO] terem fonte |
| 14 | Profissional de saúde na equipe | Sem ele, o aviso de risco à equipe fica desligado (seção 23.3) e a calibração dos sinais espera | Matheus | Profissional contratado; aviso ligado com o consentimento 3.1 |
| 15 | Pontos herdados da v1.0 | Avaliação externa; bateria nas plataformas; itens NÃO CONFIRMADOS da base; texto final do Código de Ética do CFN (856/2026) até 23/01/2027; fonte oficial do SAMU 192 e do CAPS; os 10 pontos do LifeFit na conferência; temas fora da base (jejum, dietas específicas, suplementos); nome | Como na ficha da v1.0, seção 5 | Como na ficha da v1.0 |
| 16 | Correções à base do MURDOCK | O parecer sugere atualizar a base dela (J4 com a cláusula de menores do Gemini; J11 com a vigência da 856 e a Res. 702/2021) | MURDOCK | Versão nova da base do MURDOCK |
