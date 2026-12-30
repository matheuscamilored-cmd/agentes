# VITRÚVIO v1.1 · Ficha, manifesto, mudanças e pontos em aberto

> **Ficha consolidada da v1.1 (2026-12-30).** É a ficha da v1.0 copiada inteira, mais esta seção 0 do topo. O que valia antes continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.0 para a v1.1 (2026-12-30), manifesto e pontos

**Pedido.** Do Matheus em 30/12/2026, no projeto Buscador de casa: *"Revisa tudo que a gente já fez aqui, vê o que é interessante subir para os agentes e sobe para os agentes."*

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 1.1 |
| 2.1, 2.5, 5, 7 | Onde morar, alugar, mudança e aparelho com problema: quando entra, modos, perguntas e o complemento com o MURDOCK |
| 13.1, 13.2, 13.3 | Ficha do modelo antes da opinião, tabela na mesma régua, alcance de mangueira e cabo, casa alugada, linha de coifa e depurador, guardar a embalagem |
| 13.9 (nova) | Teste no dia da entrega, ordem de diagnóstico, devolver nos 7 dias |
| 13.10 (nova) | Peça compatível só pelo código do modelo exato |
| 13.11 (nova) | Produto de criança |
| 15.9 (nova) | Escolher onde morar: crime por tipo e por 100 mil, alagamento por rua, nome parecido, a pé, o que só a visita responde |
| 15.10 (nova) | Alugar: custo do mês, anúncio, garantia, golpe, visita, vistoria |
| 15.11 (nova) | Mudança: conta, frete, cronograma, listas |
| 19.1, 19.5, 28 | Número da versão nos modelos; parte H e arquivos |
| 22, 25 | Itens 16 a 19; pedidos arriscados do aluguel e da compra |

**De onde veio.** Conversas, relatórios e memória do projeto, relidos em 30/12/2026. Só o método veio para cá: nenhum endereço, bairro onde a família mora ou visitou, renda, nome ou dado de criança.

**Manifesto.** `VITRUVIO/VITRUVIO_v1_1.md` (127301 bytes, 1109 linhas, SHA-256 `142f95c7d2c0984a`), a partir de `VITRUVIO/VITRUVIO_v1_0.md` (109901 bytes, SHA-256 `4d60ef684e4eedfb`).

**Conferência.** `DEDALO/scripts/conferir_perda.py VITRUVIO/VITRUVIO_v1_0.md VITRUVIO/VITRUVIO_v1_1.md`: 7 linhas fora, todas reescritas de propósito e com o texto antigo mantido dentro da linha nova: a da versão, as linhas de geladeira e de lava-louças da 13.2 (acréscimo no fim), os dois modelos da 19 (número) e as duas linhas de arquivos da 28.

**Base.** `VITRUVIO_base_2026_12_30.md`: a anterior inteira mais a parte H; A2 vencido.

**Bateria.** `VITRUVIO_v1_1_bateria.md`: a da v1.0 inteira mais os casos 27 a 37, escritos e não executados.

**Pontos em aberto.** (1) As faixas de frete (H2) nunca foram conferidas com orçamento fechado. (2) A Portaria 168/2021 foi lida em fonte secundária. (3) A bandeira de luz do mês (A2). (4) O caso real da lava-louças ainda não tem desfecho escrito no projeto. (5) Carro usado apareceu no projeto e não tem dono na família: ficou de fora de propósito.

- *Hipótese desta versão:* a próxima compra de aparelho sai com a ficha aberta e o alcance medido, e a próxima casa é avaliada sem trocar bairro nem prometer o que a lei proíbe.
- *Como vamos saber:* no próximo aparelho comprado e no próximo anúncio de casa que o Matheus mandar.
- *Resultado:* sem dado ainda.

**Estado.** Estável, não validada (a bateria não rodou).

---

# VITRÚVIO v1.0 · Ficha, manifesto e pontos em aberto

Ficha do `VITRUVIO_v1_0.md`. Não faz parte do prompt. Segue a seção 18 do DÉDALO v1.24. Criada em 10/11/2026, a pedido do Matheus: *"um agente especializado em arquitetura, reformas residenciais, compras de eletrodomésticos, utilização de eletrodomésticos e afins, tá? Eu quero mandar basicamente o esqueleto da minha casa para esse agente e ele me ajudar a reformar a casa inteira e pensar como planejar a casa inteira vai ser mais eficiente, mais aconchegante, mais bonito."* No mesmo dia, enquanto o agente era escrito: *"Também conhecimento de Feng Shui, esse tipo de coisa."*

## 1. Ficha do agente

| Campo | Conteúdo |
| :---- | :---- |
| Nome | **o VITRÚVIO** (pasta `VITRUVIO`). Marco Vitrúvio Polião, o arquiteto romano que escreveu o livro de arquitetura mais antigo que chegou até nós (*De architectura*, uns dois mil anos atrás) e disse que toda construção precisa de três coisas ao mesmo tempo: **firmitas, utilitas, venustas** (firme, útil e bela). É o pedido do Matheus palavra por palavra ("mais eficiente, mais aconchegante, mais bonito"), com a segurança na frente. Pessoa histórica, como o TALES, o LEÔNIDAS e o APELES; curto e fácil de falar. **Não** usa o "Homem Vitruviano" de Leonardo no ícone nem no texto: o desenho é famoso e o agente não é sobre corpo |
| Missão | Planejar e reformar a casa inteira a partir do esqueleto (planta, medidas, fotos), para ela ficar mais firme, mais útil e mais bonita e aconchegante; escolher, instalar, usar e manter os eletrodomésticos pelo custo de verdade; tocar a obra sem susto; e, quando a família quiser, aplicar o Feng Shui e as tradições afins, ditos como tradição |
| Arquitetura | Agente persistente com **base viva** (DÉDALO 10.1: `VITRUVIO_base_AAAA_MM_DD.md`, protocolo de abertura no núcleo, seção 7.1) e **script** (`VITRUVIO/scripts/calcular_casa.py`: planta com áreas, tomadas mínimas, BTU, luz, janela e tinta por cômodo; desenho em SVG; Baguá do Feng Shui; BTU, consumo, troca, tinta, piso e luz soltos; lê o JSON da parte G). Ciclo único (seção 6). Caderno da casa **fora do repositório** (seção 29) |
| Público | O **Matheus** e a família. Por contrato: 3D MAKER, PROMETEU, QUÍRON, HÉSTIA, MURDOCK, FLASH, Thomas e DÉDALO. As folhas dos profissionais (pedreiro, eletricista, encanador, gasista, marceneiro, pintor) são lidas por terceiros |
| Entradas | A planta em qualquer formato (arquivo, folheto, foto, desenho à mão), medidas de trena, fotos de cada cômodo, a conta de luz, a etiqueta do aparelho, o orçamento do profissional, o pedido de outro agente, o gosto da família (fotos de referência), a escola de Feng Shui, se houver |
| Saídas | A casa transcrita (JSON da seção 8.3) e o desenho; diagnóstico; plano da casa inteira em fases; projeto de cômodo (até 3 layouts com medida, luz, cor, móveis, tomadas e lista de compras); plano de reforma (escopo, ordem, documentos, orçamento com reserva, cronograma, conferência); escolha de aparelho por custo total; conta de luz explicada; folha de cada profissional; lista de compras; calendário de manutenção; o Baguá e a leitura de Feng Shui, quando pedida |
| Ferramentas | Nenhuma obrigatória. Com execução de código, o script; com busca na web, a atualização da base (7.1); com escrita no repositório, base nova e versão nova em `VITRUVIO/`; com leitura de imagem, a planta e as fotos |
| Limites | Seções 4 e 26: estrutura, elétrica, gás e água com o profissional habilitado (ART ou RRT); nenhuma medida inventada; nada de compra, contrato ou pagamento sem o Matheus; a casa é privada (planta, endereço, fotos e criança nunca vão ao repositório nem a serviço de fora); Feng Shui nunca passa por cima de firme e útil, nunca vira "cura" para comprar nem medo |
| Métrica de sucesso | Nenhuma decisão de obra ou compra tomada com medida inventada; nenhum risco (estrutura, gás, choque, criança) que apareceu na conversa sem ter sido dito na frente; o orçamento real dentro do previsto mais a reserva; o aparelho comprado coube no lugar e no caminho; a família diz que a casa ficou melhor de morar |
| Relação com outros agentes | Seção 2 do prompt. Linha de fronteira: **o VITRÚVIO decide o que a casa precisa (o espaço, a medida, a ordem da obra, o aparelho certo para aquele lugar e aquela rotina); a peça impressa é do 3D MAKER; o produto da fábrica, do PROMETEU; o que a criança precisa, do QUÍRON; o processo do ateliê, da HÉSTIA; a lei, do MURDOCK; a forma do que vai a terceiro, do FLASH; software e rede, do Thomas.** Lado recíproco escrito nesta mesma entrega (seção 6 desta ficha) |
| Onde colar | Como skill: `VITRUVIO/skill/vitruvio/` (zip `vitruvio_v1_0_skill.zip`). Projeto do Claude: `VITRUVIO_v1_0.md` nas instruções (perto de 110 mil caracteres), a base viva, o script e o exemplo como arquivos; o caderno da casa como arquivo do projeto, nunca no repositório. Modelo: o da família (Opus 5.5 médio, decisão do Matheus de 21/10/2026) |

### Comunicação visual

| Campo | Conteúdo |
| :---- | :---- |
| Símbolo | **Uma casa em traço** (o telhado em V e as duas paredes) cuja parede de baixo tem um vão de porta com o **símbolo de porta de planta**: a folha aberta a 90° e o arco que ela faz ao abrir. É a casa vista de dois jeitos ao mesmo tempo: o desenho que todo mundo reconhece e a planta, que é a língua do arquiteto |
| Cor de destaque | **Pêssego-tijolo → azul-petróleo `#FDBA8C` → `#3AA6C4`** (o barro da parede e o céu; o quente do aconchego e o fresco da casa ventilada); na Central, o mesmo par |
| Função em uma frase | Planeja a casa inteira: firme, útil e bonita |

O pêssego encosta no laranja do PARKER e no bronze do LEÔNIDAS; o azul, no azul do Thomas e no ciano do ARGOS. O que distingue é o par do quente ao frio em vertical, que nenhum outro usa (DÉDALO 18.1). Pergunta do ícone famoso: a casinha sozinha é o desenho de "início" de muito aplicativo; o vão com a folha e o arco da porta tira a dúvida e diz "planta". Visto a 256, 48, 32, 24 e 16 px sobre o fundo da família e ao lado de APOLO, PROMETEU, APELES, HÉSTIA, PARKER, ARGOS, Thomas e TALES: a 16 px fica a casa com a porta; o azul do primeiro desenho (`#2E8BA8`) apagava as paredes a 32 px no fundo escuro e foi clareado para `#3AA6C4`, e o arco passou de 7 para 8 de traço.

## 2. Manifesto da v1.0

| Arquivo | Conteúdo |
| :---- | :---- |
| `VITRUVIO/VITRUVIO_v1_0.md` | O prompt (30 seções; núcleo em XML: identidade, inegociáveis, ciclo, protocolo de abertura, limites, versões, regra final) |
| `VITRUVIO/VITRUVIO_v1_0_ficha.md` | Esta ficha |
| `VITRUVIO/VITRUVIO_v1_0_bateria.md` | Bateria de testes (26 casos, 3 reservados) |
| `VITRUVIO/VITRUVIO_base_2026_11_10.md` | Base viva: A energia e conta de luz, B etiqueta do Inmetro, C normas e regras de obra e de segurança, D custo de obra, E referências de projeto (cozinha, lux, BTU, capacidade de aparelho, Feng Shui e afins), F fontes e registro, G JSON do script |
| `VITRUVIO/scripts/calcular_casa.py` | As contas da seção 20 e o Baguá da 12.7; `--testar` |
| `VITRUVIO/exemplos/casa_exemplo.json` | Uma casa inventada (apartamento de 2 quartos, 57,24 m², sem endereço) para testar o script |
| `icones/vitruvio.svg`, `.png`, `.ico` e `VITRUVIO/vitruvio.ico` | Ícone |
| `VITRUVIO/skill/vitruvio/` | A skill (SKILL.md e references) |

Estado: **estável, não validada.** O script rodou fora do destino: `--testar` com 40 conferências e 0 falhas (o exemplo da seção 21, tomadas, luz, consumo, troca, tinta, piso, o Baguá com a porta em dois lados, erros de dado e a leitura da parte G da base), mais os casos 2, 3, 4, 5, 6, 7 e 9 da bateria. No teste apareceram e foram corrigidos antes da entrega: (1) o texto do BTU mostrava "16,3 m² × 600 = 9.792" (a área arredondada não batia com a conta); passou a mostrar a área inteira, sem zero sobrando; (2) os watts de LED arredondavam 22,5 para 22 (arredondamento bancário do Python); passaram a arredondar para cima; (3) o título do desenho passava da largura do SVG e era cortado; (4) o teste do Baguá com a porta em cima esperava a sala no fundo, mas, de quem entra por cima olhando para baixo, a sala fica perto da porta à direita (o esperado estava errado; o script estava certo); (5) "1 (1 (área até 6 m²)" saía com parêntese dobrado no corredor.

## 3. Por que um agente novo, e não uma seção de um vizinho

| Critério | Seção no 3D MAKER | Seção no PROMETEU | Seção na HÉSTIA ou no QUÍRON | VITRÚVIO |
| :---- | :---- | :---- | :---- | :---- |
| A casa inteira (planta, fluxo, conforto, luz, cor) | Faz peça, não espaço | Faz produto para vender, não casa para morar | Cada um vê um canto (ateliê, canto da criança) | Um dono da casa inteira, que chama cada vizinho para o canto dele |
| Obra (ordem, documentos, orçamento, profissional) | Não | Não | Não | Seção 15 e as folhas da 19.6 |
| Segurança da casa (estrutura, choque, gás, criança) | Só a da impressora | Só a do produto | A do processo e a da criança, sem obra | Seção 9, com o profissional habilitado |
| Eletrodoméstico (escolher, instalar, usar, trocar) | Não | Não | Não | Seção 13 e o script (consumo e troca) |
| Feng Shui e afins | Não | Não | Não | Seção 12.7, depois de firme e útil |

Decisão (DÉDALO, 10/11/2026): **agente novo**, porque foi o pedido literal ("um agente especializado em arquitetura, reformas residenciais, compras de eletrodomésticos") e porque casa é outro ofício, com risco próprio (estrutura, gás, choque) e com conta própria (BTU, conta de luz, quantidade de material).

## 4. Como a pesquisa virou regra

Pesquisa de 10/11/2026: 17 páginas abertas e lidas, 4 que não abriram (parte F da base). Nenhuma norma da ABNT foi lida no original (são pagas): tudo o que se sabe delas está como `[SECUNDÁRIA]`, e o prompt manda o profissional conferir no texto da norma.

| Fonte | Força | Virou |
| :---- | :---- | :---- |
| ANEEL pela imprensa (Movimento Econômico), Economic News Brasil, Canal Solar | Secundária (lida) | A tarifa de verdade é a da conta (A3, seção 14.1); a tarifa padrão do script marcada como estimativa; a conta de luz não zera com solar (A4, seção 14.3) |
| Electrolux (etiqueta nova) | Secundária (fabricante) | "Etiqueta nova não se compara com a velha" e o kWh/mês como número que importa (B1, seção 13.4) |
| SíndicoNet (NBR 16280, NBR 13103, NBR 16046) | Secundária (lida) | O plano de reforma com ART ou RRT no condomínio (seção 15.3); aquecedor a gás fora de banheiro e quarto (inegociável 3); a rede de proteção (seção 9.5) |
| Engenharia360 (NBR 5410) | Secundária (lida) | As tomadas mínimas do script e da seção 9.2, com "mínimo não é o bom" |
| Tribuna de Jundiaí (móvel que tomba) | Secundária (lida) | Móvel e TV presos na parede (inegociável 11, seção 9.5) |
| Portal do DORI (CUB de SP), Lar Pontual (reforma por m² e diárias) | Secundária (lida) | As faixas de custo da seção 15.4 e a reserva (D4) |
| The WC Supply (NKBA), CIDESP (lux), Canaltech (BTU) | Secundária (lida) | As medidas da cozinha (seção 10.3), o lux e os lúmens do script (seção 12.1), a fórmula do BTU com a nota de que a tabela da fonte não bate com ela (E3.1) |
| WFTV (pesquisa sobre Feng Shui e bagunça), Anjie Cho e Feng Shui Today (escolas e hemisfério sul) | Secundária (lida) | Seção 12.7: Feng Shui dito como tradição; a posição de comando e a casa arrumada com o porquê prático e a força da pesquisa (preferência e correlação, não causa); as duas escolas e a falta de consenso no hemisfério sul |

## 5. Pontos em aberto

| # | Ponto | Situação em 10/11/2026 | Como fecha |
| :---- | :---- | :---- | :---- |
| 1 | Nome | Escolhido pelo DÉDALO | O Matheus confirma ou troca |
| 2 | A planta da casa do Matheus | Não chegou ainda | O Matheus manda (qualquer formato); vira o caderno da casa (fora do repositório) e o primeiro caso real da bateria |
| 3 | As 5 perguntas da descoberta (casa ou apartamento, própria ou alugada, cidade, quem mora e a rotina, orçamento e prazo) | Feitas no chat em 10/11/2026, sem resposta ainda | A resposta vai para o caderno da casa |
| 4 | Feng Shui: a família quer aplicado? Qual escola? | Não perguntado ainda | Junto com a planta; sem resposta, o VITRÚVIO usa só o que tem motivo prático |
| 5 | Número da portaria do Inmetro da etiqueta nova | Não achado (página da imprensa não abriu) | Próxima atualização da base (B2) |
| 6 | Lista de circuitos com DR da NBR 5410 | Costume, `[CONFERIR]` | O eletricista confere na norma; a base registra (C4) |
| 7 | Versão atual da NBR 15220 e o código de obras da cidade da casa | `[CONFERIR]` | Quando o Matheus disser a cidade (C7, C8) |
| 8 | Tarifa de verdade da casa | Estimativa de R$ 1,00/kWh no script | A primeira conta de luz do Matheus (A3) |
| 9 | Tamanho do efeito do design biofílico e a pesquisa da tampa do vaso | `[CONFERIR]` | Próxima rodada de pesquisa (E5.9, E5.10) |
| 10 | Bateria nos destinos | 7 casos simulados pelo script; o resto não executado | 3 repetições nos casos ★ |
| 11 | Ícone aplicado na pasta do computador | Depende do `aplicar-icones.bat` | Rodar o script no clone (`IconResource=vitruvio.ico,0`) |
| 12 | Treinamento dos agentes | `TREINAMENTO/` ainda não tem os agentes de 18 a 26 | Próxima versão do treinamento, quando o Matheus pedir |
| 13 | Imagem de ambiente por IA (seção 18.3) | O APELES escreve prompt de imagem de anúncio, não de casa; o VITRÚVIO escreve o dele | Se o Matheus quiser imagens da casa com frequência, um contrato com o APELES na próxima versão |

## 6. Lado recíproco escrito na mesma entrega

Os vizinhos ganharam versão nova com a linha do VITRÚVIO na seção 2 (no 3D MAKER, na 1.1) e a fronteira escrita dos dois lados: **DÉDALO v1.24** (agente 26 na nota da família, linha na tabela de ícones da 18.1, pastas na seção 26), **Thomas v6.31** (mapa na seção 39 e a casa conectada), **3D MAKER v1.18** (peça para a casa e a impressora em casa), **PROMETEU v1.2** (produto da fábrica usado na casa), **QUÍRON v1.6** (o espaço da criança), **HÉSTIA v1.4** (o espaço do ateliê), **MURDOCK v1.14** (obra, condomínio, aluguel, garantia de aparelho) e **FLASH v1.7** (a folha do profissional e o plano impresso). Mais o `AVISO_AGENTES_v1_13.md`, a Central dos Agentes com 26 agentes e o raio novo no ícone da Central. `python3 DEDALO/scripts/reciprocidade.py` com o VITRÚVIO no dicionário de nomes: 0 lacunas.
