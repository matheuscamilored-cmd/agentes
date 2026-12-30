# VITRÚVIO · Base viva de 30/12/2026

> **O que mudou nesta base (30/12/2026):** é a de 10/11/2026 inteira, mais a **parte H** (aluguel, frete, defeito na compra, lava-louças, cadeira de alimentação, onde pesquisar bairro), do projeto Buscador de casa. O item **A2** (bandeira de novembro) venceu em 30/11/2026 e está `[VELHO]`. O resto não foi reconferido e segue com a data que tinha.

## Texto da base de 10/11/2026

Arquivo `VITRUVIO_base_2026_11_10.md`: a **primeira base** do VITRÚVIO, feita pelo DÉDALO v1.24 na criação do agente (prompt `VITRUVIO_v1_0.md`, seções 7.1 e 28), com a pesquisa de 10/11/2026 (o que cada página aberta disse, com a data, está na parte F).

**Como usar:** o VITRÚVIO usa sempre a base de data mais recente da pasta `VITRUVIO/`. Cada atualização gera um arquivo novo (`VITRUVIO_base_AAAA_MM_DD.md`, ou `_b` no mesmo dia), partindo deste inteiro; este arquivo nunca é sobrescrito nem apagado. Item contradito vira `SUBSTITUÍDO em DD/MM/AAAA por [id]`; item que passou da data de reconferir sai `[VELHO]` até ser conferido de novo. Os números que o script usa ficam na parte G (JSON); quem muda um número ali muda o item da parte que ele resume e roda `python3 VITRUVIO/scripts/calcular_casa.py --testar`.

**Legenda de cada item:** `id` · fato · fonte (com a data da publicação ou da atualização da página) · força · conferido em · reconferir até. **Forças:** `[OFICIAL]` página do órgão (ANEEL, Inmetro, prefeitura, ABNT) aberta e lida; `[OFICIAL-TRECHO]` página oficial vista só no resultado da busca; `[SECUNDÁRIA]` imprensa, blog técnico, síndico, fabricante; `[NÃO CONFIRMADO]` uma fonte só e sem dono claro. **Marcas de uso:** `[CONFERIR]` o profissional ou o Matheus conferem antes de decidir; `[PRÁTICA]` costume de obra e de loja, sem fonte única; `[ESTIMATIVA]` número de trabalho do script, trocado pelo da casa assim que existir.

**Estado em 10/11/2026: 0 itens vencidos.** Energia e custo de obra: reconferir até **08/02/2027** (90 dias). Normas, etiqueta, medidas de projeto e Feng Shui: reconferir até **10/11/2027** (12 meses).

**Limite da pesquisa desta base (leia antes de decidir):** as normas da ABNT são pagas e **nenhuma foi lida no texto original**: o que está aqui veio de fonte secundária (síndico, engenharia, fabricante) e o profissional confere na norma. A portaria do Inmetro da etiqueta nova não foi aberta (a página da imprensa recusou a leitura automática). A lista de circuitos que pedem DR ficou `[CONFERIR]` (a página recusou a leitura). Preço de aparelho não entra na base: muda toda semana e sai como "conferir na loja".

---

## A. ENERGIA E CONTA DE LUZ

| id | Fato | Fonte | Força | Conferido | Reconferir até |
| :- | :- | :- | :- | :- | :- |
| A1 | **Tarifa média residencial do Brasil, sem impostos:** a ANEEL estimou **R$ 0,851/kWh para dezembro de 2026** (era R$ 0,786 em dezembro de 2025), alta média de **8,6%** em 2026, com alívio de até 5,8% no Norte e no Nordeste. A tarifa da conta é maior: entram ICMS, PIS/Cofins, bandeira e iluminação pública | Movimento Econômico, 12/06/2026, citando o infoTARIFA nº 5 da ANEEL | [SECUNDÁRIA] | 10/11/2026 | 08/02/2027 |
| A2 | `[VELHO]` **Bandeira de novembro de 2026: verde**, o segundo mês seguido. Na amarela, o acréscimo é de **R$ 1,885 a cada 100 kWh** | Economic News Brasil, 31/10/2026 | [SECUNDÁRIA] | 10/11/2026 | 30/11/2026 (muda todo mês) |
| A3 | **Tarifa de verdade da casa** = valor total da conta ÷ kWh consumidos no mês (já com impostos, bandeira e iluminação pública). É ela que entra no script; sem a conta, o script usa R$ 1,00/kWh marcado como estimativa (A1 mais impostos de uns 20 a 30%, conforme o estado) | Conta (prompt, seção 14.1) | [ESTIMATIVA] | 10/11/2026 | 08/02/2027 |
| A4 | **Energia solar, Lei 14.300 (Fio B):** quem pede ligação depois de 07/01/2023 paga uma parte crescente do "Fio B" sobre a energia que injeta na rede: **15% em 2023, 30% em 2024, 45% em 2025 e 60% em 2026**; depois de 2029 a regra ainda não foi definida. Sistemas homologados até 07/01/2023 ficam isentos até 2045. Por isso a conta de luz **não zera** com placa solar | Canal Solar, publicado 02/01/2026, atualizado 30/09/2026 | [SECUNDÁRIA] | 10/11/2026 | 08/02/2027 |
| A5 | **Consumo de um aparelho:** kWh/mês = potência (W) × horas por dia × dias ÷ 1000. Chuveiro de 5.500 W, 40 minutos por dia, 30 dias = 110 kWh/mês (conta do script) | Física; o script confere | [OFICIAL] (conta) | 10/11/2026 | — |

## B. ETIQUETA DO INMETRO E SELOS

| id | Fato | Fonte | Força | Conferido | Reconferir até |
| :- | :- | :- | :- | :- | :- |
| B1 | **Etiqueta nova (ENCE) desde janeiro de 2026** para **geladeira, freezer e ar-condicionado**: critérios mínimos de eficiência mais duros (MEPS); as classes passaram de A+++ a C para **A a C**; um aparelho que era "A" na etiqueta velha pode ser "B" ou "C" na nova. **Etiqueta nova não se compara com a velha**; a litragem declarada da geladeira pode mudar pelo método novo | Blog da Electrolux ("Inspira"), 13/10/2025 | [SECUNDÁRIA] (fabricante) | 10/11/2026 | 10/11/2027 |
| B2 | **O número da portaria do Inmetro** e o calendário de transição no varejo (até quando a loja pode vender com a etiqueta velha) | Página da Band não abriu (client_error) | `[CONFERIR]` | 10/11/2026 | 10/11/2027 |
| B3 | **O número que vai para a conta é o kWh/mês** da etiqueta (ou kWh por ciclo, na máquina); a letra serve para comparar dentro da mesma etiqueta. Selo Procel marca os mais eficientes da categoria | Prompt, seção 13.4 | [PRÁTICA] | 10/11/2026 | 10/11/2027 |

## C. NORMAS E REGRAS DE OBRA E DE SEGURANÇA

| id | Fato | Fonte | Força | Conferido | Reconferir até |
| :- | :- | :- | :- | :- | :- |
| C1 | **NBR 16280 (reforma em edificações):** antes da obra, o morador entrega ao síndico um **plano de reforma** com o responsável técnico (**ART** do engenheiro ou **RRT** do arquiteto), o que vai ser feito, os materiais, as ferramentas de impacto e a lista de quem vai trabalhar; a responsabilidade é do dono da unidade e do profissional; o síndico guarda e acompanha, e pode barrar o que põe o prédio em risco | SíndicoNet, 27/01/2016 (atualização da NBR 16280) | [SECUNDÁRIA] | 10/11/2026 | 10/11/2027 |
| C2 | **NBR 13103 (aparelhos a gás):** aquecedor a gás **proibido em banheiro e em quarto**, salvo o modelo de **fluxo balanceado (circuito fechado)** com duto que puxa o ar de fora; instalação com ART e certificado; manutenção anual. O risco é o monóxido de carbono | SíndicoNet, 27/06/2022 | [SECUNDÁRIA] | 10/11/2026 | 10/11/2027 |
| C3 | **NBR 5410, tomadas mínimas (pontos de uso geral):** sala e quarto, **1 a cada 5 m de perímetro** ou fração; cozinha, copa, área de serviço e lavanderia, **1 a cada 3,5 m** ou fração, com **pelo menos 2 acima da bancada da pia**; banheiro, **1 perto da pia** (longe do box); varanda, **pelo menos 1**; demais cômodos, **1 até 6 m²** e 1 a cada 5 m de perímetro acima disso. Potência mínima: **600 VA** por ponto até 3 pontos em cozinha, serviço e banheiro; **100 VA** nos outros | Engenharia360, "Quantas tomadas deve ter em cada cômodo" | [SECUNDÁRIA] | 10/11/2026 | 10/11/2027 |
| C4 | **DR (dispositivo diferencial-residual, 30 mA):** a lista de circuitos que a NBR 5410 exige com DR (de costume: banheiro, cozinha, área de serviço, área externa, tomadas que alimentam aparelhos em área externa e tomadas em área molhada) | Página Portal Insights não abriu (client_error); a lista acima é o costume | `[CONFERIR com o eletricista na NBR 5410]` | 10/11/2026 | 10/11/2027 |
| C5 | **NBR 16046 (redes de proteção):** resistência de **500 kg/m²**; vida útil perto de **3 anos ao ar livre e 5 em área coberta**; garantia de 3 anos para proteção de criança; instalada por empresa com CNPJ e certificado; o condomínio **não pode proibir** a rede, mas pode definir cor e malha | SíndicoNet, 26/04/2022 | [SECUNDÁRIA] | 10/11/2026 | 10/11/2027 |
| C6 | **Móvel que tomba:** estante, rack, cômoda e TV se **prendem na parede** antes de decorar; em drywall, a bucha é outra (ou o reforço na estrutura); trava de gaveta não substitui a fixação. Campanha "Anchor It!" da CPSC (agência de segurança de produtos dos EUA) | Tribuna de Jundiaí, 11/08/2026 | [SECUNDÁRIA] | 10/11/2026 | 10/11/2027 |
| C7 | **Outras normas citadas pelo prompt, do conhecimento, sem texto lido nesta base:** NBR 14136 (plugue e tomada, 10 A e 20 A), NBR 15526 (rede de gás), NBR 9575 (impermeabilização), NBR 9050 (acessibilidade), NBR 15220 (desempenho térmico e zonas bioclimáticas; **versão atual a conferir**), NBR 15575 (desempenho de habitações), NBR 14037 (manual do proprietário), NBR ISO/CIE 8995-1 (iluminação), CONAMA 307 (entulho), Código Civil art. 618 (garantia de 5 anos da solidez da obra) e CDC (serviço e produto) | Conhecimento | `[CONFERIR]` (o direito vai ao MURDOCK) | 10/11/2026 | 10/11/2027 |
| C8 | **Janela pelo código de obras:** muitas cidades pedem janela de pelo menos **1/6 da área do piso para iluminar** e **1/12 para ventilar** nos cômodos de permanência; o número e os cômodos mudam de cidade para cidade | Conhecimento | `[CONFERIR o código de obras do município]` | 10/11/2026 | 10/11/2027 |

## D. CUSTO DE OBRA (São Paulo como referência)

| id | Fato | Fonte | Força | Conferido | Reconferir até |
| :- | :- | :- | :- | :- | :- |
| D1 | **CUB de São Paulo, setembro de 2026 (R$/m², construção nova, sem terreno nem projeto):** R1-N (casa de 1 pavimento, padrão normal) **2.690,33**; R8-N (prédio de 8 pavimentos, normal) **2.238,58**; R1-B (casa, padrão baixo) **2.193,39**; PIS (projeto de interesse social) **1.523,85**. Desonerado: R1-B 2.125,84; R1-N 2.595,06; R8-N 2.162,78; PIS 1.477,86. O CUB é custo de construir do zero: serve de teto para comparar, não de preço de reforma | Portal do DORI, 05/10/2026, com a tabela do Sinduscon-SP | [SECUNDÁRIA] (reprodução da tabela oficial) | 10/11/2026 | 08/02/2027 |
| D2 | **Reforma por m² (base São Paulo, mão de obra e material):** leve (cosmética) **R$ 250 a 550**; parcial **R$ 700 a 1.600**; completa **R$ 1.500 a 3.800**; banheiro **R$ 2.500 a 5.500**; cozinha **R$ 2.000 a 4.500**; sala e quartos **R$ 400 a 1.200** | Lar Pontual, atualizado 08/10/2026 | [SECUNDÁRIA] | 10/11/2026 | 08/02/2027 |
| D3 | **Diárias (mesma fonte):** pedreiro em SP **R$ 260 a 400** (Brasil R$ 250 a 425); eletricista **R$ 250 a 550**; pintor **R$ 180 a 350** | Lar Pontual, 08/10/2026 | [SECUNDÁRIA] | 10/11/2026 | 08/02/2027 |
| D4 | **Reserva para imprevisto:** 10 a 15% em obra leve e média; **20 a 30%** em obra com quebra em imóvel antigo (cano, fio e piso que aparecem na hora) | Costume de obra | [PRÁTICA] | 10/11/2026 | 10/11/2027 |

## E. REFERÊNCIAS DE PROJETO

### E1. Cozinha (NKBA, associação americana de cozinha e banho; medidas em polegadas convertidas)

| id | Fato | Fonte | Força | Conferido | Reconferir até |
| :- | :- | :- | :- | :- | :- |
| E1.1 | **Triângulo de trabalho** (pia, fogão, geladeira): cada lado de **1,2 a 2,7 m** (4 a 9 pés); soma **até 7,9 m** (26 pés); um lado não corta uma ilha em mais de 30 cm | The WC Supply, "Kitchen design guidelines" | [SECUNDÁRIA] | 10/11/2026 | 10/11/2027 |
| E1.2 | **Corredor de trabalho:** **1,07 m** para uma pessoa cozinhando e **1,22 m** para duas; passagem que não é de trabalho, **0,91 m**; **53 cm** livres ao lado da lava-louças para quem está de pé | idem | [SECUNDÁRIA] | 10/11/2026 | 10/11/2027 |
| E1.3 | **Apoio ao lado de cada ponto:** geladeira **38 cm** (15 pol.) do lado da maçaneta; fogão **30 cm de um lado e 38 do outro**; pia **60 cm de um lado e 45 do outro**. **Coifa:** 60 cm acima do fogão em superfície protegida e **76 cm** se o material for combustível (ou o que o manual da coifa disser) | idem | [SECUNDÁRIA] | 10/11/2026 | 10/11/2027 |

### E2. Iluminação (lux por ambiente)

| id | Fato | Fonte | Força | Conferido | Reconferir até |
| :- | :- | :- | :- | :- | :- |
| E2.1 | **Lux:** sala e quarto 100 a 200 de luz geral e 300 a 500 para ler; cozinha 200 a 300 de geral e 500 a 750 na bancada; banheiro 200 a 300 e 300 a 500 no espelho; escritório 300 a 500 e 500 a 700 na mesa; corredor 100 a 200 | CIDESP, 18/05/2026, citando a NBR ISO/CIE 8995-1 | [SECUNDÁRIA] | 10/11/2026 | 10/11/2027 |
| E2.2 | **Conta de lúmens do script:** lúmens = área × lux ÷ 0,6 (fator de aproveitamento, que desconta parede escura, luminária e altura); watts de LED = lúmens ÷ 100 lm/W. É estimativa: a lâmpada diz os lúmens na caixa | Costume de projeto | [ESTIMATIVA] | 10/11/2026 | 10/11/2027 |

### E3. Ar-condicionado (BTU)

| id | Fato | Fonte | Força | Conferido | Reconferir até |
| :- | :- | :- | :- | :- | :- |
| E3.1 | **Regra de bolso:** **600 BTU por m²**, mais **600 por pessoa** além da primeira e mais 600 por aparelho que esquenta (TV, computador); **10 a 20% a mais** com sol forte ou muito eletrônico. A tabela da própria fonte não bate com a fórmula (dá menos): o script usa a fórmula e +15% para sol da tarde. O instalador confere a carga térmica | Canaltech, 26/01/2026 | [SECUNDÁRIA] | 10/11/2026 | 10/11/2027 |
| E3.2 | **Tamanhos comerciais** de split: 7.000 (pouco comum), 9.000, 12.000, 18.000, 24.000, 30.000 e 36.000 BTU | Costume de loja | [PRÁTICA] | 10/11/2026 | 10/11/2027 |

### E4. Capacidade de aparelho pela família (ponto de partida para conversar)

| id | Fato | Fonte | Força | Conferido | Reconferir até |
| :- | :- | :- | :- | :- | :- |
| E4.1 | **Geladeira:** perto de 100 a 150 litros por pessoa da casa, mais folga para quem cozinha muito ou compra o mês de uma vez; casal com uma criança, uns 350 a 450 L | Costume de loja | [PRÁTICA] `[CONFERIR]` | 10/11/2026 | 10/11/2027 |
| E4.2 | **Máquina de lavar:** 1 a 2 pessoas, 8 a 11 kg; 3 a 4 pessoas, 11 a 13 kg; 5 ou mais, 13 kg ou mais (edredom pede mais) | Costume de loja | [PRÁTICA] `[CONFERIR]` | 10/11/2026 | 10/11/2027 |
| E4.3 | **Air fryer:** 3 a 4 L para 1 ou 2 pessoas; 5 a 6 L para 3 ou 4; acima disso, forno ou duas cestas | Costume de loja | [PRÁTICA] | 10/11/2026 | 10/11/2027 |

### E5. Feng Shui e tradições afins (prompt, seção 12.7)

| id | Fato | Fonte | Força | Conferido | Reconferir até |
| :- | :- | :- | :- | :- | :- |
| E5.1 | **As promessas do Feng Shui** (sorte, dinheiro, saúde) **não foram demonstradas pela pesquisa**; testes diretos são raros. A matéria o descreve como prática cultural e espiritual, e diz que boa parte dos conselhos de arrumação (entrada livre, menos coisa no chão) se justifica por conta própria | WFTV (Cox Media), 23/10/2026, "Can feng shui lower stress? What the research on clutter actually shows" | [SECUNDÁRIA] (imprensa, resumindo estudos) | 10/11/2026 | 10/11/2027 |
| E5.2 | **Cama vendo a porta (posição de comando):** estudo de 2010 na *Evolutionary Psychology*, com 138 pessoas arrumando móveis numa planta: a maioria (83%) pôs a cama de onde se vê a porta; uma repetição de 2023 achou o mesmo padrão, não em todo mundo. **Mede preferência, não sono nem saúde** | WFTV, 23/10/2026 (resumo dos estudos) | [SECUNDÁRIA] | 10/11/2026 | 10/11/2027 |
| E5.3 | **Bagunça e bem-estar:** estudo de 2010 na *Personality and Social Psychology Bulletin* (Saxbe e Repetti): esposas que descreviam a casa com mais palavras de bagunça tinham o cortisol do dia mais "achatado" e mais humor deprimido; estudo de 2016 no *Journal of Environmental Psychology* (cerca de 1.400 adultos; Ferrari é coautor): bagunça ligada a sentir-se pior em casa. **São correlações**: não provam que arrumar baixa o estresse | WFTV, 23/10/2026; a página da revista (SAGE) não abriu | [SECUNDÁRIA] | 10/11/2026 | 10/11/2027 |
| E5.4 | **Ensaio de 2024 na *PLOS ONE*** (558 pessoas que já tinham sido internadas, vendo quartos de hospital virtuais): o quarto arrumado pelo Feng Shui foi achado **mais agradável**, mas **não baixou a ansiedade** diretamente; um dos autores declarou ligação com a International Feng Shui Association | WFTV, 23/10/2026 | [SECUNDÁRIA] | 10/11/2026 | 10/11/2027 |
| E5.5 | **Número da casa:** em Vancouver, em uns 117 mil vendas, endereço terminado em 4 vendeu 2,2% mais barato e terminado em 8, 2,5% mais caro, nos bairros com mais moradores chineses. Mostra que a crença mexe no preço onde muita gente acredita; não mostra efeito do número em quem mora | WFTV, 23/10/2026 | [SECUNDÁRIA] | 10/11/2026 | 10/11/2027 |
| E5.6 | **Escolas:** na escola da porta (BTB), o Baguá se deita pela porta de entrada e **o hemisfério não muda nada**; nas escolas da bússola (clássica, Estrelas Voadoras), o Baguá segue o norte ("o norte continua norte") | Anjie Cho, blog "Holistic Spaces", 19/09/2021 | [SECUNDÁRIA] (praticante) | 10/11/2026 | 10/11/2027 |
| E5.7 | **Hemisfério sul: há quem inverta o Baguá** (o caminho do sol, o clima, as correntes) e a maioria da escola da bússola **não inverte**; o autor chama a inversão de ideia com "pouco apoio e muita controvérsia" e diz que olhar para o norte no Brasil põe sol na frente da casa (questão de forma, não de bússola). **Não há consenso** | Feng Shui Today (Tyler J. Rowe), 07/10/2017 | [SECUNDÁRIA] (praticante) | 10/11/2026 | 10/11/2027 |
| E5.8 | **Baguá da escola da porta**, de quem está na porta olhando para dentro: linha da porta Conhecimento (terra), Carreira (água), Pessoas prestativas e viagens (metal); meio Família (madeira), Centro (terra), Filhos e criatividade (metal); fundo Prosperidade (madeira), Fama (fogo), Relacionamento (terra). Cores dos elementos: madeira verde; fogo vermelho e laranja; terra amarelo, terracota e bege; metal branco, cinza e metálico; água preto e azul-escuro | Conhecimento da tradição (várias escolas descrevem igual) | [PRÁTICA] | 10/11/2026 | 10/11/2027 |
| E5.9 | **Ponte com a ciência:** a teoria da "perspectiva e refúgio" (Jay Appleton, *The Experience of Landscape*, 1975: a gente prefere lugares de onde vê sem ser visto) e o **design biofílico** (luz do dia, verde, materiais naturais) explicam parte das regras de forma do Feng Shui. Tamanho do efeito do biofílico em bem-estar | Conhecimento | `[CONFERIR numa próxima rodada de pesquisa]` | 10/11/2026 | 10/11/2027 |
| E5.10 | **Tampa do vaso:** a descarga com a tampa aberta lança gotículas no ar do banheiro (pesquisa da Universidade do Colorado, 2022, com vaso sem tampa); fechar a tampa diminui, mas não zera | Conhecimento | `[CONFERIR]` | 10/11/2026 | 10/11/2027 |

## F. FONTES, O QUE ABRIR E REGISTRO

### F1. Páginas lidas nesta base (10/11/2026)

- Movimento Econômico, tarifa de energia sobe 8,6% em 2026 (12/06/2026): https://movimentoeconomico.com.br/economia/energia/2026/06/12/tarifa-de-energia-sobe-86-em-2026-com-alivio-de-ate-58-no-norte-e-nordeste/
- Economic News Brasil, bandeira verde em novembro (31/10/2026): https://economicnewsbrasil.com.br/2026/10/31/tarifa-de-energia-eletrica-novembro-bandeira-verde/
- Canal Solar, 60% do Fio B em 2026 (02/01/2026, atualizado 30/09/2026): https://canalsolar.com.br/consumidores-60-do-fio-b-2026/
- Electrolux, mudança na etiqueta de eficiência energética (13/10/2025): https://loja.electrolux.com.br/inspira/blog/mudanca-na-etiqueta-de-eficiencia-energetica
- SíndicoNet, atualização da NBR 16280 (27/01/2016): https://www.sindiconet.com.br/Informese/13725/ABNT-16280/Atualizacao-da-NBR-16280-sobre-reformas-em-apartamentos
- SíndicoNet, aquecedor a gás (27/06/2022): https://www.sindiconet.com.br/informese/aquecedor-de-agua-a-gas-quais-as-regras-para-instalacao-e-uso-para-moradores-manutencao
- SíndicoNet, tela de proteção em janelas (26/04/2022): https://www.sindiconet.com.br/informese/tela-de-protecao-em-janelas-o-que-voce-precisa-saber-para-instalar-para-moradores-seguranca
- Engenharia360, quantas tomadas em cada cômodo: https://engenharia360.com/quantas-tomadas-deve-ter-em-cada-comodo/
- Tribuna de Jundiaí, fixar móvel antes de decorar (11/08/2026): https://tribunadejundiai.com.br/noticias/o-detalhe-de-seguranca-que-deve-vir-antes-da-decoracao-ao-instalar-estante-rack-ou-comoda/
- Portal do DORI, CUB de SP de setembro de 2026 (05/10/2026): https://portaldori.com.br/2026/10/05/sinduscon-divulga-tabelas-de-custo-unitario-basico-no-estado-de-sao-paulo-referencia-setembro-de-2026/
- Lar Pontual, custo de reforma por m² (08/10/2026): https://larpontual.com.br/portal/custo-de-reforma-por-m2
- The WC Supply, medidas da NKBA: https://www.thewcsupply.com/pages/kitchen-design-guidelines-standard-clearances
- CIDESP, tabela de lux por ambiente (18/05/2026): https://cidesp.com.br/conteudo/tabela-de-lux-por-ambiente-guia-pratico-e-completo
- Canaltech, BTU do ar-condicionado (26/01/2026): https://canaltech.com.br/eletro/como-calcular-os-btus-do-ar-condicionado-para-sua-casa-veja-uma-tabela-simples/
- WFTV, Feng Shui e a pesquisa sobre bagunça (23/10/2026): https://www.wftv.com/news/can-feng-shui-lower/IPIY6OU5J46TBAFD7ZOGXPNWJI/
- Anjie Cho, o Baguá no hemisfério sul (19/09/2021): https://www.anjiecho.com/holistic-spaces-blog/qa-sunday-laying-the-feng-shui-bagua-in-the-southern-hemisphere
- Feng Shui Today, Feng Shui no hemisfério sul (07/10/2017): https://fengshuitoday.com/southern-hemisphere-feng-shui/

### F2. Páginas que não abriram (abrir no navegador do Matheus e colar, se o assunto aparecer)

- Band, Inmetro e a regra nova das geladeiras (client_error): https://www.band.com.br/ciencia-e-tecnologia/inmetro-aperta-regra-para-refrigeradores-em-2026-e-pode-baixar-gasto-de-luz
- Portal Insights, quais circuitos devem passar pelo DR (client_error): https://www.portalinsights.com.br/perguntas-frequentes/quais-circuitos-devem-passar-pelo-dr
- Buscapé, potência do ar-condicionado (o site recusa leitura automática: não se contorna): https://www.buscape.com.br/ar-condicionado/conteudo/como-calcular-a-potencia-do-ar-condicionado
- SAGE, o artigo de Saxbe e Repetti, 2010 (client_error): https://journals.sagepub.com/doi/10.1177/0146167209352864

### F3. Onde procurar na próxima atualização (em ordem)

1. **Dinheiro:** a bandeira do mês (ANEEL) e a conta de luz do Matheus; o CUB do mês (Sinduscon-SP ou o da cidade da casa); custo de reforma por m².
2. **Etiqueta:** a portaria do Inmetro da ENCE nova e o calendário do varejo (B2).
3. **Normas:** a lista de DR da NBR 5410 (C4), a versão atual da NBR 15220 (C7) e o código de obras da cidade da casa (C8), quando o Matheus disser a cidade.
4. **Feng Shui e afins:** o tamanho do efeito do design biofílico (E5.9) e a pesquisa da tampa do vaso (E5.10).

### F4. Registro das atualizações

| Data | O que mudou | Quem |
| :- | :- | :- |
| 30/12/2026 | Parte H nova; A2 marcado `[VELHO]`; prompt v1.1 | Sessão do projeto Buscador de casa |
| 10/11/2026 | Primeira base, com o prompt v1.0; a parte E5 (Feng Shui) entrou no mesmo dia, a pedido do Matheus | DÉDALO v1.24 |

## G. O QUE O SCRIPT LÊ (JSON)

Os padrões de `VITRUVIO/scripts/calcular_casa.py` (seção 20 do prompt). Quem muda um número aqui muda o item da parte que ele resume (A3, C3, C8, E2, E3) e roda `python3 VITRUVIO/scripts/calcular_casa.py --testar`. A tarifa é estimativa: a da conta da casa vence sempre (`--tarifa`).

<!-- JSON_VITRUVIO_INICIO -->
```json
{
  "base_data": "2026-12-30",
  "tarifa_kwh": 1.00,
  "tarifa_nota": "estimativa: média nacional sem impostos perto de R$ 0,85/kWh (ANEEL, dez/2026) mais impostos e bandeira; use o total da conta dividido pelos kWh do mês",
  "btu": {"por_m2": 600, "por_pessoa_extra": 600, "por_aparelho": 600, "sol_fator": 0.15,
          "sol_que_soma": ["tarde", "muito", "oeste"],
          "comerciais": [7000, 9000, 12000, 18000, 24000, 30000, 36000],
          "tipos": ["sala", "quarto", "escritorio", "atelie", "outro"]},
  "luz": {"lux": {"sala": 150, "quarto": 150, "cozinha": 300, "banheiro": 250, "servico": 250,
                  "escritorio": 400, "circulacao": 150, "varanda": 100, "atelie": 500, "outro": 150},
          "fator_aproveitamento": 0.6, "lm_por_w_led": 100},
  "tomadas": {"m_perimetro_sala_quarto": 5.0, "m_perimetro_cozinha_servico": 3.5, "min_bancada": 2,
              "area_pequena_m2": 2.25, "area_media_m2": 6.0},
  "janela": {"iluminar": 0.16666666666666666, "ventilar": 0.08333333333333333,
             "iluminar_tipos": ["sala", "quarto", "escritorio", "cozinha", "atelie"],
             "ventilar_tipos": ["sala", "quarto", "escritorio", "cozinha", "atelie", "banheiro", "servico"]},
  "tinta": {"rendimento_m2_l_demao": 10.0, "demaos": 2, "latas_l": [18.0, 3.6], "desconto_porta_m2": 1.68},
  "piso": {"perda_pct": 10.0},
  "pe_direito_padrao": 2.60
}
```
<!-- JSON_VITRUVIO_FIM -->

## H. ONDE MORAR, ALUGUEL, MUDANÇA E COMPRA (nova em 30/12/2026)

### H1. Aluguel residencial (Lei 8.245/1991, texto compilado do Planalto, aberto em 30/12/2026)

| id | Fato | Fonte | Força | Conferido | Reconferir até |
| :- | :- | :- | :- | :- | :- |
| H1.1 | Garantias: caução, fiador, seguro-fiança ou cessão de quotas de fundo; **mais de uma no mesmo contrato é nula** | Art. 37 e parágrafo único | [OFICIAL] | 30/12/2026 | 30/12/2027 |
| H1.2 | Caução em dinheiro: **até 3 meses de aluguel**, em caderneta de poupança; o rendimento é do inquilino | Art. 38, § 2º | [OFICIAL] | 30/12/2026 | 30/12/2027 |
| H1.3 | Aluguel antecipado só na temporada e no contrato **sem nenhuma garantia** (até o sexto dia útil do mês que começa) | Arts. 20 e 42 | [OFICIAL] | 30/12/2026 | 30/12/2027 |
| H1.4 | Cobrar além do aluguel e encargos, exigir mais de uma garantia ou cobrar adiantado fora do H1.3 é contravenção | Art. 43 | [OFICIAL] | 30/12/2026 | 30/12/2027 |
| H1.5 | São do proprietário: taxa de administração e intermediação, com a consulta de cadastro; impostos e seguro contra fogo, **salvo se o contrato disser o contrário**; despesa extraordinária de condomínio. Condomínio comum, luz, água e gás são do inquilino | Arts. 22 e 23 | [OFICIAL] | 30/12/2026 | 30/12/2027 |
| H1.6 | O inquilino pode sair antes do prazo pagando a multa **proporcional** ao tempo que falta; mudança de cidade pelo empregador, com aviso escrito de 30 dias, dispensa a multa | Art. 4º | [OFICIAL] | 30/12/2026 | 30/12/2027 |

### H2. Frete de mudança (estimativa da casa para uma casa de 2 a 3 quartos, caminhão baú 3/4 e 2 ajudantes, sem embalar; outubro e novembro de 2026)

| id | Distância | Faixa | Força | Reconferir até |
| :- | :- | :- | :- | :- |
| H2.1 | Até cerca de 100 km | R$ 900 a 2.500 (carreto); R$ 1.800 a 3.500 (empresa, com embalagem de móveis, montagem e seguro) | [NÃO CONFIRMADO] | 30/01/2027 |
| H2.2 | 130 a 150 km | R$ 1.800 a 3.500 | [NÃO CONFIRMADO] | 30/01/2027 |
| H2.3 | 300 a 500 km | R$ 3.000 a 6.000 | [NÃO CONFIRMADO] | 30/01/2027 |
| H2.4 | Mais de 1.000 km | R$ 6.000 a 10.000 ou mais | [NÃO CONFIRMADO] | 30/01/2027 |

Nenhuma dessas faixas foi confirmada com orçamento fechado: servem para reservar dinheiro, e o orçamento com a lista de itens vence.

### H3. Compra com defeito (Código de Defesa do Consumidor, texto compilado do Planalto, aberto em 30/12/2026)

| id | Fato | Fonte | Força | Conferido | Reconferir até |
| :- | :- | :- | :- | :- | :- |
| H3.1 | Compra fora da loja física (internet): **7 dias** para desistir, contados da assinatura ou do **recebimento**, com devolução do que foi pago | Art. 49 | [OFICIAL] | 30/12/2026 | 30/12/2027 |
| H3.2 | Defeito: o fornecedor tem até **30 dias** para resolver; depois, o consumidor escolhe troca, dinheiro de volta ou abatimento. Escolha imediata se o produto é essencial ou se trocar a peça compromete o produto | Art. 18, §§ 1º e 3º | [OFICIAL] | 30/12/2026 | 30/12/2027 |
| H3.3 | Prazo para reclamar de defeito em produto durável: **90 dias** da entrega; no defeito oculto, de quando ele aparece | Art. 26 | [OFICIAL] | 30/12/2026 | 30/12/2027 |

### H4. Lava-louças de 8 serviços: um manual lido como exemplo (Brastemp BLF08, versão digital, 30/12/2026)

Vale para aquele modelo; em outro, abra o manual dele. `[SECUNDÁRIA]` (fabricante). Tomada de 20 A, três pinos, aterrada, com circuito e disjuntor só dela; **extensão, T, benjamim e adaptador proibidos**; não é bivolt; torneira com rosca de 3/4"; pressão de 20 a 800 kPa; cano de saída com pelo menos 5 cm de diâmetro e a ponta da mangueira a **no máximo 19 cm** de altura, senão a água usada volta. O manual não diz o comprimento da mangueira nem do cabo e não traz tabela de luzes: as duas coisas se perguntam à assistência **antes** de comprar. A altura da saída muda de modelo para modelo, e alguns pedem altura mínima.

### H5. Cadeira de alimentação infantil

Certificação e registro no Inmetro **obrigatórios** (Portaria 168/2021, em vigor desde 03/05/2021; carga de referência de 23 kg na cadeira alta e 15 kg na de encaixar na mesa). Fonte: ABCP Certificação, lida em 30/12/2026. `[SECUNDÁRIA]`; a portaria não foi aberta. Reconferir até 30/12/2027.

### H6. Onde pesquisar cidade e bairro (o que abriu e o que não abriu entre outubro e dezembro de 2026, no ambiente de nuvem)

| Para quê | Abriu | Não abriu (pedir à pessoa que abra; nunca contornar) |
| :- | :- | :- |
| Crime | crimebrasil.com.br, páginas de cidade e de bairro (dados da SSP) | ssp.sp.gov.br |
| Anúncio | Listagens da OLX e da Mitula; sites das imobiliárias locais | ZAP, VivaReal, Imovelweb, página individual da OLX, Facebook (pede login) |
| Escola | escol.as; QEdu só para número de matrículas | download.inep.gov.br; a nota do Ideb no QEdu |
| Mapa e CEP | Endereço e coordenada citados em página pública | OpenStreetMap e Overpass, ViaCEP, BrasilAPI: a distância a pé fica `[MEDIR no mapa]` |
| Alagamento | Imprensa local e site da prefeitura, com busca pelo nome da rua e do córrego | |

Fontes desta parte: https://planalto.gov.br/ccivil_03/leis/L8245compilado.htm · https://planalto.gov.br/ccivil_03/leis/L8078compilado.htm · https://whirlpool.vteximg.com.br/arquivos/Brastemp_Lava_loucas_BLF08BS_Manual_Vers%C3%A3o_Digital.pdf · https://abcpcertificacao.com.br/blog/portaria-inmetro-168-2021-cadeiras-alimentacao-criancas/
