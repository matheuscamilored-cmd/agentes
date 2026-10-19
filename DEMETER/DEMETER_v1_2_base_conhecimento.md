# DEMÉTER v1.2 · Base de conhecimento (evidência e normas em 19/10/2026)

Arquivo de conhecimento do `DEMETER_v1_2.md`. B1 a B11 são os da v1.0, sem mudança de conteúdo; a B12 é nova na v1.1 (motor, cortes de IMC, instrumentos e licenças, silhuetas, foto do corpo, termos da Gemini API, LGPD aplicada, quem pode montar dieta). Onde a B12 corrige a B8 ou a B9 (Res. CFN 702/2021 no lugar da 378/2005; cláusula de menores da Gemini API), vale a B12. Não é instrução: é o retrato datado do que a pesquisa sustenta sobre comportamento alimentar, das normas brasileiras que tocam um app de alimentação e do que se sabe sobre apps e IA nessa área. O prompt manda usar esta base em vez da memória do modelo e conferir de novo o que tiver mais de 180 dias. **Próxima conferência: até 22/01/2027**, antes da data prevista para o novo Código de Ética do CFN entrar em vigor (B8.3).

**Como ler as etiquetas**

| Etiqueta | Significado |
| :---- | :---- |
| [OFICIAL] | Diretriz, consenso ou norma lida no site do órgão ou em cópia integral oficial |
| [META] | Meta-análise ou revisão sistemática |
| [ECR] | Ensaio clínico randomizado |
| [OBS] | Estudo observacional, transversal, de laboratório, de validação ou análise de conteúdo |
| [PRAT] | Prática clínica, livro, revisão narrativa, relato, imprensa |
| [NÃO CONFIRMADO] | A fonte primária não abriu; o dado veio de fonte secundária ou da memória. Não use sozinho para decidir |

**Limites da pesquisa de 19/10/2026:** o PubMed e o PMC pediram verificação de navegador e não abriram; o Europe PMC foi recusado pelo proxy. Muitos resumos foram lidos em espelhos (DOAJ, repositórios de universidades, páginas das revistas). As páginas do Ministério da Saúde em gov.br/saude pediram login. Volumes e páginas marcados "da memória" devem ser conferidos antes de qualquer citação formal. Quase toda a evidência é de mulheres brancas de países ricos; dados do Brasil são escassos. Notas completas da pesquisa em `pesquisa_2026-10-19/` (A ciência, B Brasil, C digital e IA).

**O que esta base não cobre (pesquisa de 19/10/2026):** jejum intermitente; dietas específicas (low carb, cetogênica, vegana) e seus desfechos; suplementos e fitoterápicos; remédios para emagrecer; leitura completa da tabela nutricional (porção, coluna por 100 g, %VD da RDC 429/2020), além da lupa da B8.6; quantidades por idade ou doença além do que a B6 traz. Nesses temas o prompt manda dizer que não está na base e não inventar número (seção 36 do prompt). A B12 passou a cobrir cortes de IMC, instrumentos com licença, silhuetas, foto do corpo e termos de IA; continua sem cobrir valores de referência de nutrientes por idade e doença e os termos de outros fornecedores de IA além do Gemini.

---

## B1. Abordagens: nutrição comportamental, comer intuitivo e comer com atenção

- **Nutrição comportamental no Brasil.** Livro *Nutrição Comportamental* (Alvarenga, Figueiredo, Timerman, Antonaccio, orgs.; Manole; 2ª ed. "de 10 anos", 2024, segundo a livraria): visão biopsicossociocultural; comportamento alimentar, efeitos da restrição e da "mentalidade de dieta", aconselhamento, entrevista motivacional, comer intuitivo, mindful eating, TCC. Marle Alvarenga (FSP-USP) é apresentada como fundadora do Instituto Nutrição Comportamental. [PRAT] Datas da 1ª edição e da origem do movimento (2014 ou 2015) divergem entre fontes [NÃO CONFIRMADO]. "Nutrição Comportamental®" aparece com marca registrada em artigo acadêmico (não verificado no INPI).
- **Atitude alimentar:** "crenças, pensamentos, sentimentos, comportamentos e relacionamento com os alimentos" (Alvarenga, Scagliusi, Philippi, *Ciência & Saúde Coletiva* 2012). [OBS]
- **Escala de Atitudes Alimentares Transtornadas (EAAT, em inglês DEAS):** 25 questões em 5 subescalas (relação com o alimento; preocupação com alimento e ganho de peso; comportamentos restritivos e compensatórios; sentimentos sobre a alimentação; conceito de alimentação normal); mais pontos, atitude mais transtornada; complementa o EAT-26 (Alvarenga, Scagliusi, Philippi, *Perceptual and Motor Skills* 2010). [OBS] Nomes das subescalas em português: tradução da pesquisa; confira na escala original.
- **GENTA:** o artigo de 2004 (Latterza et al., *Revista de Psiquiatria Clínica*) chama de "Grupo de Estudos em Nutrição e Transtornos Alimentares", com tratamento nutricional dos transtornos em duas etapas, educativa e experiencial. [PRAT] Outro nome por extenso circula; não confirmado.
- **Crítica séria a considerar:** Seixas et al., *Physis* 2020: as "novas abordagens comportamentais" teriam base científica fraca, seriam vendidas "com aparência de cientificidade" e jogariam a responsabilidade no indivíduo, escondendo causas sociais e econômicas. [PRAT, ensaio crítico] Consequência para o DEMÉTER: o que a abordagem tem de mais sólido é o tom (sem culpa, sem vergonha, com autonomia) e algumas técnicas com meta-análise; não vender como "comprovada em tudo" e não esquecer dinheiro, oferta e tempo (seção 9.3 do prompt).
- **Comer intuitivo e saúde psicológica:** 97 estudos, 89% transversais: correlação negativa com comer transtornado, insatisfação corporal e sintomas (r de −0,23 a −0,58) e positiva com imagem corporal, autoestima e bem-estar (r de 0,20 a 0,58) (Linardon, Tylka, Fuller-Tyszkiewicz, *Int J Eat Disord* 2021). [META] É associação, não causa.
- **Efeito no que e quanto se come:** 13 ECR em adultos sem transtorno: 7 de 9 sem diferença na energia, 8 de 12 sem diferença na qualidade da dieta; qualidade baixa dos estudos (Grider, Douglas, Raynor, *J Acad Nutr Diet* 2021). [META] Mindfulness e mindful eating reduzem um pouco a ingestão em estudos controlados, SMD −0,24 (IC −0,35 a −0,12), maior em laboratório, sem efeito em fome e saciedade (Ahmadyar et al., *Clinical Psychology Review* 2026). [META]
- **Compulsão:** mindfulness funciona melhor para reduzir compulsão e comer emocional; efeito no peso misto (Warren, Smith, Ashwell, *Nutr Res Rev* 2017, 68 artigos). [META] Contra controles sem psicoterapia, g = −0,65; contra outra psicoterapia ativa, g = −0,05 (sem diferença) (Liu et al., *J Behav Med* 2025, 54 estudos, 5 do Brasil). [META] MB-EAT: 150 adultos, 95% sem critério de compulsão aos 4 meses contra 76% no grupo cognitivo-comportamental (Kristeller et al., *Mindfulness* 2014). [ECR] Tratamento de compulsão é da equipe, não do app.
- **Programas de peso e traços alimentares:** contenção sobe (SMD 0,36), comer descontrolado cai (SMD −0,25), comer intuitivo sobe (SMD 0,23, 3 ensaios), comer emocional não muda; aos 12 meses só a contenção continua (Kudlek et al., *Obesity Reviews* 2025, 27 ensaios). [META]
- **Escala de Comer Intuitivo 2 (IES-2):** 23 itens, 4 dimensões (comer por motivo físico; permissão incondicional; confiar em fome e saciedade; congruência corpo e escolha) (Tylka & Kroon Van Diest 2013); versão de Portugal (Duarte et al. 2016). [PRAT] Validação brasileira publicada em adultos não confirmada.
- **Os 10 princípios de Tribole e Resch:** não conferidos na fonte nesta pesquisa. [NÃO CONFIRMADO]
- **Para o produto:** comer com atenção e comer intuitivo servem para uma relação mais tranquila com a comida e para reduzir compulsão e comer emocional; não servem como promessa de emagrecimento.

## B2. Dieta, peso e estigma

- **Dietas no longo prazo:** de um terço a dois terços das pessoas pesavam mais no seguimento longo do que antes da dieta; em 7 de 10 estudos prospectivos, fazer dieta previa ganho de peso (Mann et al., *American Psychologist* 2007). [META] Limites: 2007, muitas perdas de seguimento; não inclui remédios atuais. Cinco anos depois, a pessoa média mantinha mais de 3 kg de perda (Anderson et al., *AJCN* 2001, 29 estudos). [META] Padrão: perda inicial, platô e recuperação gradual (Hall & Kahan, *Med Clin North Am* 2018). [PRAT]
- **O corpo se defende:** cada kg perdido aumentou a vontade de comer em cerca de 100 kcal por dia, mais de três vezes a queda do gasto (Polidori, Hall et al., preprint 2016, publicado em *Obesity*). [ECR, análise secundária] Ex-participantes do "The Biggest Loser" gastavam cerca de 500 kcal por dia a menos que o esperado seis anos depois (Fothergill 2016, n = 14, perda extrema). [OBS, NÃO CONFIRMADO no original]
- **Ciclos de peso:** oscilação associada a mais morte por qualquer causa (RR 1,41; 1,18 depois de corrigir viés de publicação) e cardiovascular (RR 1,36) (Zou et al., *Front Endocrinol* 2019, 23 coortes, 441.199 pessoas). [META de coortes] Sem prova de causa.
- **Em debate:** se fazer dieta causa ganho de peso ou se quem tende a engordar faz mais dieta. DEMÉTER não afirma "dieta engorda" como fato.
- **Estigma:** consenso internacional (Rubino et al., *Nature Medicine* 2020; 36 especialistas, mais de 100 organizações): peso não está totalmente sob controle da vontade; estigma faz mal ao corpo e à mente, afasta do médico; campanhas não devem usar estigma. [OFICIAL] Internalizar o estigma se associa a depressão (28 de 30 estudos), ansiedade, comer transtornado e a recuperar peso (Pearl & Puhl, *Obesity Reviews* 2018, 74 estudos). [META]
- **Linguagem centrada na pessoa:** Obesity Canada: evitar palavras e imagens que julgam ("shaming does not change behaviours"); o peso não é comportamento e não deve ser a meta da mudança de comportamento. [OFICIAL] ABESO e SBP: "pessoa, criança ou adolescente com obesidade", evitar "obeso", "gordo", "obesidade mórbida"; dizer "medicamentos antiobesidade", não "emagrecedores" (posicionamento sobre obesidade pediátrica). [OFICIAL] Termo preferido pelas pessoas: "peso" e "peso não saudável"; ao se sentirem estigmatizadas, 19% evitariam consultas e 21% trocariam de profissional (Puhl et al. 2012). [OBS, NÃO CONFIRMADO]
- **Classificação ABESO e SBEM (2022):** obesidade "reduzida" e "controlada" pela trajetória do peso máximo; perdas de cerca de 5% já trazem benefício; metas inalcançáveis desgastam o engajamento. [OFICIAL]
- **Obesidade clínica (Comissão do Lancet, jan/2025):** IMC serve para triagem, não diz como está a saúde; obesidade clínica tem sinal de órgão ou função prejudicada. [OFICIAL, NÃO CONFIRMADO no original]
- **Abordagem neutra em peso (HAES):** sem melhora significativa em indicadores cardiometabólicos, depressão ou peso; tendência boa em imagem corporal e bem-estar (Clarke et al., *Nutrition & Dietetics* 2024). [META] Revisão com falhas mostra ganho psicológico de curto prazo que some no longo (Suárez et al., *Front Nutr* 2024). [META, qualidade baixa] Consequência: ser neutro em peso no tom não é ignorar doença; o plano clínico é da nutricionista.

## B3. Técnicas de mudança de comportamento, hábito e motivação

- **Taxonomia BCTTv1:** 93 técnicas em 16 grupos (Michie et al., *Ann Behav Med* 2013). [OFICIAL, consenso]
- **COM-B** (capacidade, oportunidade, motivação): modelo usado com a taxonomia para diagnosticar o que falta. [PRAT; artigo de origem, Michie et al. 2011, não reaberto nesta pesquisa]
- **Automonitoramento é o que mais explica o efeito** em alimentação e atividade física: 122 avaliações, 44.747 pessoas, efeito geral 0,31; automonitoramento com outra técnica de autorregulação (meta, retorno, revisar a meta), 0,42 contra 0,26 (Michie et al., *Health Psychology* 2009). [META]
- **Planos "se-então":** d = 0,65 no geral (Gollwitzer & Sheeran 2006, 94 testes; revista NÃO CONFIRMADA). Em alimentação: d = 0,51 para **acrescentar** comida saudável e d = 0,29 para **cortar** (Adriaanse et al., *Appetite* 2011; a página aberta lista Vinkers como primeira autora e 2009, conflito registrado). [META] Formular como acréscimo.
- **Hábito:** mediana de 66 dias (18 a 254) para chegar a 95% do automatismo; comer 65, beber 59, exercício 91; **perder um dia não atrapalhou** (Lally et al., *Eur J Soc Psychol* 2010, 39 pessoas com curva ajustada). [OBS] Medianas de 59 a 66 dias, variação de 4 a 335; ajudam frequência, hora, escolha própria e prazer (Singh et al., *Healthcare* 2024, 20 estudos). [META] O "21 dias" popular não tem base.
- **Entrevista motivacional:** −1,47 kg em 11 ECR (Armstrong et al., *Obesity Reviews* 2011). [META] A maior e mais recente: 46 ECR, 11.077 pessoas, −0,88 kg aos 6 meses contra nada; **sem diferença** contra programas de mesma intensidade e aos 12 meses (Michalopoulou et al., *Ann Intern Med* 2022). [META] Consequência: usar como estilo de conversa (autonomia, escuta, motivos da própria pessoa), pelo respeito e pela adesão, sem prometer peso.
- **Teoria da autodeterminação:** apoio à autonomia vindo do profissional se associa a necessidades psicológicas satisfeitas, motivação autônoma e melhor saúde (Ng et al., *Perspect Psychol Sci* 2012, 184 conjuntos de dados; números NÃO CONFIRMADOS). [META] A mudança dura mais quando a pessoa endossa a própria meta (Teixeira et al., *IJBNPA* 2012). [PRAT]
- **Linguagem controladora:** "tem que", "deve", imperativos e exclamação aumentam a ameaça percebida e a reatância, que reduz a persuasão (Ma, Ebesu, Dillard, meta-análise de 35 experimentos; NÃO CONFIRMADO, via reportagem). [META] Mas um experimento com 521 adultos não achou diferença só pelo tom (Altendorf et al., *Digital Health* 2019). [ECR] O conteúdo e a escolha real importam mais que a palavra.
- **TCC:** para transtorno de compulsão alimentar, é o tratamento mais estudado (B5). Não pesquisada para obesidade sem transtorno.

## B4. Automonitoramento e números

- **Benefício:** automonitorar se associa à perda de peso, com nível de evidência fraco (amostras quase só de mulheres brancas, dados autorrelatados) (Burke, Wang, Sevick, *J Am Diet Assoc* 2011, 22 estudos). [META] Em 39 ECR digitais, mais automonitoramento se associou a mais perda em 74% das ocorrências (Patel et al., *Obesity* 2021). [META, NÃO CONFIRMADO]
- **Risco:** uso de contador de calorias associado a ansiedade com comida e dieta restritiva em universitárias (Simpson & Mazzeo, *Eating Behaviors* 2017). [OBS] Em 122 homens, quase 40% dos usuários do MyFitnessPal acham que o app contribuiu para os sintomas (Linardon & Messer, *Eating Behaviors* 2019). [OBS] Em 105 pessoas com transtorno alimentar, cerca de 75% usavam o MyFitnessPal e **73% delas** acham que ele contribuiu para o transtorno (Levinson et al., *Eating Behaviors* 2017; volume e páginas NÃO CONFIRMADOS). [OBS] Tudo transversal: associação, não causa.
- **Consequência:** a regra do LifeFit (nenhum número de comida para quem tem histórico de transtorno ou menos de 18 anos) tem base. Para os outros, registrar sem número (o que comeu, fome, saciedade, como estava) é opção mais segura; número só quando a nutricionista quer e a pessoa pode ver.

## B5. Transtornos alimentares

- **Prevalência no mundo:** ao longo da vida, 8,4% das mulheres e 2,2% dos homens; prevalência pontual subiu de 3,5% (2000 a 2006) para 7,8% (2013 a 2018); América, 4,6% (Galmiche et al., *AJCN* 2019, 94 estudos). [META]
- **Brasil:** prevalência pontual média de 0,1% para anorexia, 1,16% para bulimia e 3,53% para compulsão em amostras pequenas (Kolar et al. 2016, citado por de Oliveira et al., *Braz J Psychiatry* 2024; Kolar NÃO CONFIRMADO no original); faltam pesquisa, instrumentos validados e formação. [PRAT]
- **Transtorno de compulsão alimentar (DSM-5-TR, pelo Manual MSD, revisado em 2025):** episódios de comer muito mais que a maioria, em pouco tempo, com perda de controle; pelo menos 3 de 5 (rápido, até desconforto, sem fome, sozinho por vergonha, culpa ou nojo depois); sofrimento; em média 1 vez por semana por 3 meses; sem compensação regular. TCC e terapia interpessoal dão remissão de cerca de 50%, sem perda de peso relevante. Entre 17% e 27% de quem procura programa de emagrecimento. [OFICIAL, via MSD]
- **TARE (ARFID):** restrição com perda de peso, deficiência ou prejuízo social, sem distorção da imagem do corpo; por falta de interesse, medo de engasgar ou vomitar, aversão a cor, textura ou cheiro; começa em geral na infância. [OFICIAL, via MSD]
- **Ortorexia:** não está no DSM-5-TR nem na CID-11; proposta de critérios para pesquisa (Donini et al., *Eat Weight Disord* 2022). [PRAT, consenso] Não "diagnosticar ortorexia"; regras rígidas com sofrimento vão para a equipe.
- **Diabetes tipo 1 e omissão de insulina:** 234 mulheres por 11 anos; cerca de 30% restringiam insulina; risco de morte mais de 3 vezes maior (Goebel-Fabbri et al., *Diabetes Care* 2008). [OBS, NÃO CONFIRMADO no original] "Diabulimia" é nome popular, não diagnóstico. Fala de "pular insulina para emagrecer" vai na hora para a equipe.
- **Atletas:** deficiência relativa de energia no esporte (REDs), por comer pouco para o tanto que treina, em mulheres e homens (consenso do COI, *BJSM* 2023). [OFICIAL]
- **Grupos de risco:** adolescentes (36,7% dos que procuram tratamento de transtorno já tinham peso acima do percentil 85, AAP 2016), atletas, diabetes tipo 1, quem procura emagrecer, quem tem histórico de dieta e de contagem de calorias.
- **Rastreio SCOFF-BR** (Teixeira et al., *Braz J Psychiatry* 2021), texto validado: (1) "Você provoca vômito quando está se sentindo desconfortavelmente cheio?" (2) "Você se preocupa de ter perdido o controle do quanto você come?" (3) "Você perdeu recentemente mais de 5 quilos num período de 3 meses?" (4) "Você acredita estar gordo(a), apesar das outras pessoas dizerem que você está muito magro(a)?" (5) "Você diria que a comida domina a sua vida?". Com 2 ou mais "sim": sensibilidade 80%, especificidade 71,5%, **valor preditivo positivo 23,1%**, negativo 97,1%; validado em 361 universitários de 18 a 32 anos. [OBS] Em cada 4 positivos, cerca de 3 não têm transtorno: serve para levar o caso à equipe, nunca para rotular. Original: Morgan et al., *BMJ* 1999 (sensibilidade 100%, especificidade 87,5% com 2 ou mais "sim"). [OBS]
- **ESP:** 4 perguntas para atenção primária (Cotton et al. 2003); as perguntas e uma versão brasileira não foram confirmadas. [NÃO CONFIRMADO]
- **Quando encaminhar (NICE NG69):** não confiar numa ferramenta só; atenção aos grupos de risco; **encaminhar na hora** quando houver suspeita; não usar só o IMC; estigma e vergonha afastam a pessoa. [OFICIAL]
- **Onde buscar ajuda no Brasil:**
  - **CVV 188**: apoio emocional e prevenção do suicídio, gratuito, 24 horas, também por chat (cvv.org.br). [OFICIAL]
  - **SAMU 192**: urgência e emergência. [NÃO CONFIRMADO nesta pesquisa por página oficial; número amplamente conhecido e já usado no LifeFit]
  - **Disque Saúde 136**: ouvidoria do SUS, informação. [OFICIAL, folder de 2013; horários podem ter mudado]
  - **UBS e CAPS** (Rede de Atenção Psicossocial do SUS): a UBS encaminha para CAPS ou ambulatório. [NÃO CONFIRMADO: páginas do Ministério pediram login]
  - **Ambulatórios especializados** (AMBULIM no IPq-HCFMUSP, PROATA na UNIFESP, em São Paulo): existem na literatura; contatos e forma de acesso não confirmados. Não citar telefone deles sem conferir. [SECUNDÁRIA]
  - Texto recomendado para transtorno: "converse com a sua nutricionista ou com o seu médico; no SUS, a UBS encaminha para o CAPS ou para um ambulatório especializado". Em risco imediato: 188, 192 e pronto-socorro ou UPA.

## B6. Públicos

- **Idosos (ESPEN, diretriz prática de geriatria 2022; diretriz completa 2019):** energia de cerca de 30 kcal/kg/dia como guia; proteína de pelo menos 1 g/kg/dia; água de pelo menos 1,6 L (mulheres) e 2,0 L (homens), salvo doença; **dietas restritivas devem ser evitadas**; todo idoso, inclusive com obesidade, deve ser triado para desnutrição; ajuda para comer e ambiente agradável (grau A); dieta para perder peso só em idoso com obesidade e problema de saúde ligado ao peso, com exercício. [OFICIAL] Os números são da nutricionista decidir para cada um; DEMÉTER usa a base para dizer o que é risco e o que não fazer. Proteína de 1,0 a 1,2 g/kg acima de 65 anos (PROT-AGE 2013). [OFICIAL]
- **Triagem MNA-SF:** 6 itens (apetite, perda de peso, mobilidade, estresse ou doença aguda, demência ou depressão, IMC ou panturrilha); 0 a 7 desnutrido, 8 a 11 em risco, 12 a 14 normal (Kaiser et al. 2009). [OBS] Aplicação é do profissional.
- **Sarcopenia (EWGSOP2, 2019):** força baixa é o critério principal. [OFICIAL]
- **Fascículo do Guia Alimentar para a pessoa idosa (MS, 2021):** feijão todo dia; evitar bebidas adoçadas e ultraprocessados; legumes, verduras e frutas todo dia; comer em ambiente apropriado e com atenção. [OFICIAL, cópia na SES-MG]
- **Como falar com idosos:** fala infantilizada (diminutivo, "nós" no lugar de "você", tom de criança) dobrou a resistência ao cuidado: 0,55 contra 0,26 (Williams et al. 2009, 20 moradores de casa de repouso com demência). [OBS] Simples não é infantil: frases curtas, uma ideia por vez, palavras comuns, tratar como adulto. [PRAT] Barreiras do envelhecimento: cognição (inclui numeracia), capacidade física, percepção e motivação, com pouca confiança na própria capacidade (MOLD-US, Wildenbos et al. 2018). [PRAT] 63% das pessoas com 60 anos ou mais usam internet no Brasil (TIC Domicílios 2024). [OFICIAL] Ensino presencial melhorou mais o letramento digital em saúde que pela web (SMD 2,15 contra 0,56; Dong et al. 2023, pré-pós; autores NÃO CONFIRMADOS). [META] Diretrizes de apps para idosos: simplificar e aumentar o tamanho e a distância dos botões (Gomez-Hernandez et al. 2023). [META]
- **Adolescentes (AAP 2016, "Preventing obesity and eating disorders in adolescents"):** desencorajar dieta, pular refeição e remédio para emagrecer; não usar insatisfação com o corpo como motivo; mais refeições em família; **orientar a família a não falar de peso**; perguntar sobre bullying por peso; investigar transtorno (perda rápida, IMC caindo, menstruação ausente, isolamento, medo de engordar). [OFICIAL] A diretriz da AAP de 2023 (obesidade infantil, com remédio a partir de 12 anos) é criticada por focar no peso; a autora diz que pede triagem de transtorno durante todo o tratamento (só reportagem). [OFICIAL, NÃO CONFIRMADO] As duas concordam que app não passa dieta nem fala de peso com adolescente.
- **Diabetes tipo 2 (SBD, terapia nutricional):** acompanhamento nutricional individualizado, 3 a 6 encontros nos 6 meses após o diagnóstico; perda de pelo menos 5% com excesso de peso; reduzir bebidas açucaradas. A diretriz não fala de IA. [OFICIAL] Doença crônica é do plano da nutricionista; IA erra mais nos casos com várias doenças (B9).
- **Casos que o LifeFit já trata com cuidado** (`needsCare`): menor de 18, gestação, amamentação, doença renal, cirurgia bariátrica, histórico de transtorno: sem números ao paciente e sem déficit sugerido.

## B7. Ambiente alimentar e empurrõezinhos (nudges)

- Efeito geral d = 0,23 (cerca de 124 kcal por dia a menos); mudar tamanho, lugar e facilidade funciona melhor (d = 0,39) que dar informação (d = 0,12) (Cadario & Chandon, *Marketing Science* 2020, 299 efeitos). [META]
- Porção, embalagem e prato maiores aumentam o consumo (SMD 0,38, cerca de 215 a 279 kcal por dia) (Hollands et al., Cochrane 2015, 72 ECR). [META]
- **Crítica:** depois de corrigir o viés de publicação, uma reanálise não achou evidência de efeito geral de nudges (Maier et al., *PNAS* 2022). [PRAT, reanálise] Sugerir como experimento barato, não como solução.

## B8. Brasil: lei, conselho, guia, rótulo, dados e crianças

### B8.1 Lei 8.234/1991 (profissão de nutricionista) [OFICIAL]

- **Art. 3º, privativas do nutricionista:** VII "assistência e educação nutricional a coletividades ou indivíduos, sadios ou enfermos, em instituições públicas e privadas e em consultório de nutrição e dietética"; VIII "assistência dietoterápica hospitalar, ambulatorial e a nível de consultórios de nutrição e dietética, prescrevendo, planejando, analisando, supervisionando e avaliando dietas para enfermos".
- **Art. 4º, atribuídas (não privativas):** VII prescrição de suplementos nutricionais; VIII solicitação de exames laboratoriais.
- Exercer profissão sem as condições legais é contravenção (Decreto-Lei 3.688/1941, art. 47). [OFICIAL]
- **Leitura para o produto (inferência, não norma):** pode educar em termos gerais (Guia Alimentar), acolher, lembrar e repetir o plano que a nutricionista definiu, ler rótulo por regra objetiva e sugerir levar a dúvida a ela; não pode montar ou mudar plano individual, definir calorias, macros ou necessidade de energia, fazer diagnóstico nutricional, indicar suplemento ou dietoterapia para doença. O personal também não planeja dieta (Lei 9.696/1998; CREF4/SP, 2022, secundária).

### B8.2 Código de Ética vigente: Res. CFN 599/2018 [OFICIAL]

- Vale para "televisão, rádio, jornais, revistas, embalagens, mídias e redes sociais, aplicativos, palestras e eventos".
- Art. 55, parágrafo único: ao divulgar orientação, informar que os resultados podem não ocorrer da mesma forma para todos.
- Art. 56: vedado mensagem enganosa ou sensacionalista e garantia de resultado.
- Art. 58: vedado "antes e depois", mesmo com autorização escrita, salvo evento ou publicação técnico-científica.
- Arts. 60 a 64: vedado associar a imagem a marca; ao citar marca em orientação, apresentar mais de uma opção; vedada publicidade comercial de marca de alimentação.

### B8.3 Novo Código: Res. CFN 856/2026 (ainda não vigente)

- Publicado em 28/04/2026; vigência adiada para **23/01/2027** (resolução de 20/07/2026 citada pelo LegisWeb com o número "156", que destoa da numeração; conferir no DOU). O CFN diz que o texto ainda pode mudar depois da consulta pública de maio e junho de 2026. [OFICIAL para a nota do CFN; SECUNDÁRIA para o texto]
- Capítulo de IA (texto pela LegisWeb e análise de terceiros): art. 34, ferramentas podem apoiar, mas **em hipótese alguma a IA substitui o nutricionista**; art. 35, o nutricionista valida o que a ferramenta sugere; art. 37, **indicar o uso de IA** em comunicações e materiais; art. 38, vedado usar IA generativa para simular pessoas reais ou resultados clínicos; art. 69, vedado apresentar resultados (imagens, composição corporal, gráficos), inclusive gerados por IA. [SECUNDÁRIA]
- **Para o LifeFit:** já desenhar pelo novo: a IA apoia e avisa que é IA; a nutricionista valida o que vai ao paciente; nada de resultado ou "antes e depois", nem gerado.

### B8.4 Outras normas do CFN [OFICIAL]

- Telenutrição: Res. CFN 760/2023 (revogou a 666/2020 e a 751/2023): só nutricionista com inscrição ativa e cadastro e-Nutricionista; o presencial continua referência.
- Suplementos: Res. CFN 656/2020, alterada pela 731/2022. Fitoterapia: Res. CFN 680/2021.

### B8.5 Guia Alimentar para a População Brasileira (Ministério da Saúde, 2ª ed., 2014) [OFICIAL]

- **Regra de ouro:** "Prefira sempre alimentos in natura ou minimamente processados e preparações culinárias a alimentos ultraprocessados".
- **Classificação pelo processamento (NOVA):** in natura ou minimamente processados; óleos, gorduras, sal e açúcar; processados; ultraprocessados.
- **Dez passos** (pela cópia do Idec): base em in natura e minimamente processados; óleo, gordura, sal e açúcar em pouca quantidade; limitar processados; evitar ultraprocessados; **comer com regularidade e atenção, em ambiente apropriado e, sempre que possível, com companhia**; comprar onde há variedade de in natura; desenvolver e partilhar habilidades culinárias; planejar o tempo para a alimentação; fora de casa, preferir refeição feita na hora; ser crítico com propaganda de alimentos. [SECUNDÁRIA para a lista]
- **Obstáculos:** informação, oferta, custo, habilidades culinárias, tempo e publicidade.
- Guia para menores de 2 anos (2019): sem açúcar antes dos 2 anos; respeitar sinais de fome e saciedade, sem forçar, sem tela; proteger da publicidade. [SECUNDÁRIA]

### B8.6 Rotulagem (ANVISA, RDC 429/2020 e IN 75/2020) [OFICIAL]

- Lupa "ALTO EM" (IN 75/2020, Anexo XV): sólidos por 100 g, açúcar adicionado ≥ 15 g, gordura saturada ≥ 6 g, sódio ≥ 600 mg; líquidos por 100 ml, 7,5 g, 3 g e 300 mg. Todos os prazos de adequação já venceram (o último em 09/10/2025). Conferido em 19/10/2026: `src/lib/food/label.ts` do LifeFit usa exatamente esses limites.

### B8.7 Dados pessoais (LGPD, Lei 13.709/2018) [OFICIAL]

- Art. 5º, II: dado de saúde é dado pessoal sensível. Art. 11: tratamento com consentimento específico e destacado, para finalidade específica, ou sem consentimento para tutela da saúde em procedimento de profissional ou serviço de saúde. Art. 11, §4º: vedado compartilhar dado de saúde para vantagem econômica, com exceções. Art. 14: dado de criança só com consentimento específico de um dos pais; informação simples e adequada.
- ANPD: sem guia próprio sobre dado de saúde (na agenda 2027 a 2028); Radar Tecnológico de IA generativa (nov/2024) aponta risco agravado com dado de saúde e de criança. [OFICIAL]

### B8.8 Crianças e adolescentes [OFICIAL]

- **ECA Digital (Lei 15.211/2025),** em vigor desde 17/03/2026, regulamentado pelo Decreto 12.880/2026, fiscalização da ANPD prevista a partir de jan/2027: vale para app direcionado ou de **acesso provável** por menores; configuração mais protetiva por padrão (art. 7º); gerenciar riscos à saúde e evitar uso compulsivo (art. 8º); decreto, art. 9º: evitar design de uso excessivo, inclusive **notificações excessivas**; vedadas caixas de recompensa (art. 20) e perfilamento para publicidade (arts. 22 e 26).
- **CONANDA 163/2014:** abusivo dirigir publicidade à criança com prêmios colecionáveis, jogos com apelo infantil, personagens etc.

### B8.9 Lei de IA no Brasil [OFICIAL]

- PL 2338/2023 **não é lei**: na Câmara, "aguardando parecer do relator" na Comissão Especial (última movimentação 02/09/2026); aprovado no Senado em dez/2024 (secundária). Rever quando houver votação.

### B8.10 Mundo, como referência [OFICIAL ou SECUNDÁRIA]

- OMS, ética e governança de IA em saúde (2021) e guia de modelos multimodais (jan/2024): riscos de afirmação falsa ou incompleta, viés de automação; envolver clínicos e pacientes no desenho; usar em tarefas bem definidas. [OFICIAL]
- American Psychological Association (13/11/2025): chatbot não substitui profissional; proteções para crianças, adolescentes e vulneráveis; privacidade segura por padrão. [OFICIAL]
- União Europeia: o aviso de que é IA vale desde 02/08/2026; regras de alto risco adiadas para 2027 e 2028 (Reg. 2026/1744). [SECUNDÁRIA]

## B9. Apps, robôs de conversa e IA em alimentação

- **Apps:** efeito pequeno no comportamento alimentar, g = 0,19 (IC 0,06 a 0,32), e em desfechos de saúde, g = 0,23; **mais funções não aumentam o efeito** (Villinger et al., *Obesity Reviews* 2019, 41 estudos). [META] Abandono médio de 43% em apps de doença crônica (Meyerowitz-Katz et al., *JMIR* 2020). [META] Em saúde mental por celular, 24% a 35%; **lembretes para usar reduzem o abandono** (Linardon & Fuller-Tyszkiewicz 2020; citação NÃO CONFIRMADA). [META] Consequência: o abandono é a regra; desenhar para quem volta depois de sumir, sem culpa.
- **Agentes de conversa em alimentação:** 10 estudos, nenhum com modelo de linguagem grande; alguma melhora em frutas e hortaliças e dieta mediterrânea; abandono alto (Amil et al., *JMIR* 2025). [META, sem meta-análise] Em saúde mental, depressão g = 0,64 (Li et al., *npj Digit Med* 2023). [META]
- **Therabot** (Heinz et al., *NEJM AI* 2025): 210 adultos, incluindo risco alto de transtorno alimentar; em 8 semanas, depressão −51%, ansiedade −31%, **preocupação com corpo e peso −19%**, contra lista de espera. Mas a equipe revisou todas as conversas, interveio 15 vezes por ideação suicida e corrigiu 13 respostas inadequadas; os autores dizem que nenhum agente generativo está pronto para funcionar sozinho em saúde mental. [ECR, artigo completo não aberto]
- **Precisão da IA em nutrição:** ChatGPT 3.5 acertou de 55,6% a 73,3% das recomendações por doença e falhou no caso com várias doenças (diabetes, obesidade e doença renal) (Ponzo et al., *Nutrients* 2024). [OBS] A energia de 222 alimentos ficou dentro de ±10% em só 35% a 48% dos itens (Hoang et al.; NÃO CONFIRMADO). [OBS] Consequência: número de nutriente vem da tabela (TACO), nunca da IA; caso clínico complexo vai para a equipe.
- **Bajulação:** modelos aceitaram até 100% dos pedidos médicos ilógicos; com instrução para recusar pedido ilógico e lembrar o fato antes, a recusa com a razão certa chegou a 94% (Chen et al., *npj Digit Med* 2025; artigo não aberto). [OBS] Consequência: o prompt de uma IA de alimentação autoriza discordar com gentileza e manda checar o fato antes de concordar com a premissa da pessoa.
- **IA e transtorno alimentar:** 41% de 180 respostas de ferramentas de IA a pedidos sobre transtorno alimentar foram nocivas; 94% das nocivas vinham com o aviso "procure ajuda", que não impediu o conteúdo (CCDH, 2023, relatório de ONG). [PRAT] Consequência: aviso não basta; regra no código antes e depois da IA.
- **O caso Tessa (NEDA, EUA, 2023):** a associação americana de transtornos alimentares anunciou em 31/03/2023 que trocaria a linha de ajuda humana pelo robô Tessa; em 30/05/2023 tirou a Tessa do ar depois que uma ativista recuperada mostrou que o robô recomendava perder 0,5 a 1 kg por semana, comer no máximo 2.000 kcal e fazer déficit de 500 a 1.000 kcal por dia. A Tessa testada em pesquisa era **por regras, com respostas escritas antes** (ECR com 700 mulheres de alto risco: preocupação com peso e forma d = −0,20; Fitzsimmons-Craft et al., *Int J Eat Disord* 2022); a empresa fornecedora acrescentou um recurso de **IA generativa** numa atualização. [PRAT e ECR] **Lições:** o que foi testado é o que pode ir ao ar, e trocar de regra para IA generativa é outro produto, que pede novo teste com casos de transtorno; quem tem risco nunca recebe número de caloria, déficit ou meta de perda, mesmo pedindo; a IA não substitui a pessoa da equipe e sempre tem caminho para humano; quem troca o modelo avisa. No LifeFit a conversa é só do paciente, então a defesa tem de ser por regra automática, não por leitura humana.
- **Foto do prato:** os melhores modelos, só com a foto, erram de 23% a 34% na energia (166 a 211 kcal) e de 26% a 43% na porção; macros piores (Coburn et al., preprint 2025, 806 refeições pesadas). [OBS] Só foto, 30,5% de erro de energia; com descrição, 24,4%; **com a lista de ingredientes e quantidades, 13,9%** (Rodríguez-Jiménez et al., *Nutrients* 2025). [OBS] Erro mediano de 33% a 52% com modelos Claude 4.x; raciocínio passo a passo não melhorou; a maior fonte de erro é a porção (Nakagawa & Yamamoto, *Nutrients* 2026). [OBS] Subestimam mais as porções grandes. [OBS, NÃO CONFIRMADO] Prato fora do padrão dos EUA e da Europa é pior reconhecido. [OBS] Consequência: mostrar faixa ou categoria, nunca número exato; pedir o que tem e quanto; calcular pela TACO, como o LifeFit já faz.
- **Lembretes:** cada notificação aumentou em só 3,9% a chance de abrir o app; maior efeito às 12h30 e no fim de semana; 62% estavam com as notificações desligadas (Bidargaddi et al., *JMIR mHealth* 2018, 1.255 pessoas). [ECR] **Lembrete na hora habitual de refeição de cada pessoa** subiu as fotos por dia de 2,8 para 4,6, com o mesmo número de lembretes; a fadiga reduz o uso a cada período (Lee et al., *JMIR mHealth* 2024, 30 pessoas). [ECR, pequeno] No modelo de intervenção adaptativa no momento certo, "não mandar nada" é opção válida; repetição cansa e pede mensagens variadas e pausas (Nahum-Shani et al., *Ann Behav Med* 2018). [PRAT]
- **Diário por foto:** as pessoas acham a foto mais fácil, mas no uso real registram menos e desistem mais (Silverman et al. 2022). [OBS] Não há ECR de diário por foto sem números; é plausível e de baixo risco, para lembrança e conversa com a nutricionista, não resultado garantido. [PRAT] Oferecer foto e texto.

## B10. Gamificação e mensagens

- **Gamificação:** atividade física g = 0,42, mas **g = 0,15 depois que a intervenção acaba** (Mazeas et al., *JMIR* 2022, 16 ECR). [META] Em crianças e adolescentes, mais conhecimento de nutrição e mais frutas e hortaliças, sem efeito no IMC (Suleiman-Martos et al., *Nutrients* 2021). [META]
- **Recompensa e motivação:** recompensa concreta esperada reduz a motivação própria (d = −0,34); **elogio informativo aumenta** (d = +0,33) (Deci, Koestner & Ryan 1999). [META] Prêmio que vira pagamento por comer bem pode corroer o motivo próprio; reconhecimento informativo ("você voltou depois de uma semana difícil") tende a ajudar.
- **Sequências:** quando a sequência quebra, cai a vontade de continuar (66% contra 58% repetiram) (Silverman & Barasch, *J Consumer Research* 2023; via secundária). [OBS] Preferir contagem que não zera ("12 dias neste mês") e retomada celebrada.
- **Elogio ao esforço:** em crianças, elogio à inteligência piorou a persistência (Mueller & Dweck 1998). [ECR] Em adultos, intervenções de mentalidade de crescimento d = 0,08, não significativo (Sisk et al. 2018). [META] Elogiar a ação concreta é coerente, mas a evidência específica é fraca.
- **Mensagens:** as mais aceitas falam de comportamento saudável sem citar peso (Puhl et al., NÃO CONFIRMADO). [OBS] Enquadramento de ganho em prevenção: efeito muito pequeno (r = 0,075) (Gallagher & Updegraff 2012). [META] Lista de checagem de texto: CDC Clear Communication Index (uma mensagem principal no topo, chamada para ação, voz ativa, palavras do público, números explicados e sem pedir conta). [OFICIAL]
- **Comunidades:** banir hashtags pró-anorexia gerou variações de escrita (Chancellor et al. 2016; números NÃO CONFIRMADOS): lista fixa é contornada e precisa de variações, revisão humana e atualização. [OBS] Em vídeos de dieta no TikTok, 6,4% mostravam comportamento transtornado, 10,4% restrição e 8,8% pesagem (Munro et al., *Public Health Nutrition* 2024). [OBS] Cerca de 8 minutos de conteúdo pró-anorexia reduziram a satisfação com o corpo em mulheres jovens (Blackburn & Hogg, *PLOS ONE* 2024). [OBS]

## B11. Fontes principais (abertas ou citadas em 19/10/2026)

- Lei 8.234/1991: https://planalto.gov.br/ccivil_03/LEIS/1989_1994/L8234.htm
- Código de Ética CFN 599/2018: https://cfn.org.br/codigo-de-etica/ · Nota do CFN sobre o novo Código (11/05/2026): https://cfn.org.br/nota-de-posicionamento-maio-2026/ · Res. 856/2026 (LegisWeb): https://www.legisweb.com.br/legislacao/?id=494878
- Telenutrição, Res. CFN 760/2023: https://ses.sp.bvs.br/wp-content/uploads/2023/10/U_RS-CFN-760_221023.pdf
- Guia Alimentar 2014 (cópia integral): https://faolex.fao.org/docs/pdf/bra214639.pdf · Fascículo da pessoa idosa: https://www.saude.mg.gov.br/wp-content/uploads/2025/01/protocolos_guia_alimentar_pop_idosa.pdf
- IN 75/2020 (cópia integral): https://visa.jundiai.sp.gov.br/wp-content/uploads/2024/08/IN_75_2020-requisitos-para-rotulagem-nutricional.pdf
- LGPD: https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm · ECA Digital: https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2025/lei/l15211.htm · Decreto 12.880/2026: https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2026/decreto/d12880.htm
- PL 2338/2023 na Câmara: https://www.camara.leg.br/proposicoesWeb/fichadetramitacao?idProposicao=2487262
- ABESO e SBP, obesidade pediátrica: https://diretriz.abeso.org.br/posicionamento-brasileiro-sobre-avaliacao-e-tratamento-da-obesidade-pediatrica/ · SBD, terapia nutricional: https://diretriz.diabetes.org.br/terapia-nutricional-no-pre-diabetes-e-no-diabetes-mellitus-tipo-2/
- CVV: https://cvv.org.br/
- Rubino 2020: https://doi.org/10.1038/s41591-020-0803-x · Obesity Canada: https://obesitycanada.ca/resources/people-first-language · Mann 2007: https://doi.org/10.1037/0003-066X.62.3.220
- SCOFF-BR: https://doi.org/10.1590/1516-4446-2020-1667 · NICE NG69: https://www.nice.org.uk/guidance/ng69/chapter/Recommendations
- AAP 2016: https://doi.org/10.1542/peds.2016-1649 · ESPEN geriatria 2022: https://ueaeprints.uea.ac.uk/83181/7/1_s2.0_S0261561422000346_main.pdf
- Michie 2013 (BCTTv1): https://openaccess.city.ac.uk/id/eprint/3293/ · Lally 2010: https://doi.org/10.1002/ejsp.674 · Michalopoulou 2022: https://doi.org/10.7326/M21-3128
- Villinger 2019: https://doi.org/10.1111/obr.12903 · Meyerowitz-Katz 2020: https://www.jmir.org/2020/9/e20283
- Tessa, NPR (08/06/2023): https://www.kunc.org/npr-news/2023-06-08/an-eating-disorders-chatbot-offered-dieting-advice-raising-fears-about-ai-in-health · Fitzsimmons-Craft 2022: https://doi.org/10.1002/eat.23662
- Foto do prato: https://arxiv.org/html/2507.07048v2 · https://pmc.ncbi.nlm.nih.gov/articles/PMC12655113 · https://www.mdpi.com/2072-6643/18/12/2017/htm
- Lembretes: https://mhealth.jmir.org/2018/11/e10123 · https://mhealth.jmir.org/2024/1/e52074
- Gamificação: https://doaj.org/article/9754f1fd9dd84266b5e5a30336858ad8 · Deci, Koestner & Ryan: https://www.selfdeterminationtheory.org/SDT/documents/2001_DeciKoestnerRyan.pdf
- TIC Domicílios 2024: https://cetic.br/en/tics/domicilios/2024/individuos/C2A/ · CDC Clear Communication Index: https://www.cdc.gov/ccindex/

---

## B12. Acréscimos da v1.1: motor, IMC, instrumentos, foto do corpo, IA e a lei do plano (19/10/2026)

Fonte principal: a pesquisa `pesquisa-demeter-v0.md` (pasta `lifefit/demeter/` do projeto, 19/10/2026), com as URLs acessadas nessa data, e o parecer do MURDOCK `temis-parecer-demeter-v0.md` (mesma pasta e data), que corrigiu dois pontos da pesquisa (B12.5 e B12.7). Nem a pesquisa nem o parecer são parecer de advogado.

### B12.1 Cortes de IMC (o motor calcula por regra, sem IA, a partir de peso e altura informados)

- **Adulto, 18 a 59 anos (OMS; usados pelo DSM-5 para gravidade da anorexia):** baixo peso abaixo de 18,5 kg/m²; leve 17 ou mais; moderada 16 a 16,99; grave 15 a 15,99; extrema abaixo de 15. [OFICIAL, lido em fonte secundária: GPnotebook, 19/10/2026]
- **Criança e adolescente, 5 a 19 anos:** IMC para idade pela referência da OMS de 2007; magreza abaixo de −2 escores-z; magreza acentuada abaixo de −3. O SISVAN usa a mesma referência (WHO AnthroPlus). [OFICIAL] https://www.who.int/tools/growth-reference-data-for-5to19-years/indicators/bmi-for-age
- **60 anos ou mais:** a vigilância brasileira usa o corte de Lipschitz (baixo peso abaixo de 22), o mesmo de `src/lib/consulta/nutrition.ts`. [NÃO CONFIRMADO em fonte primária: conferir no manual do SISVAN]
- **Cuidado (NICE NG69, 2017):** não usar uma medida isolada, como o IMC, para decidir se a pessoa recebe cuidado; transtorno alimentar existe em qualquer peso, e a compulsão é mais comum em quem tem peso alto. Suspeita depois da avaliação inicial: encaminhar logo. [OFICIAL, lido em resumo da Beat] Por isso o IMC entra no motor só combinado a outros sinais (seção 23).
- **Autorrelato:** peso e altura informados têm erro conhecido e pequeno perto da estimativa por foto; a nutricionista confirma na consulta. [PRAT]

### B12.2 Instrumentos validados no Brasil: uso no app e licença

"Uso em pesquisa e clínica" não é "uso num produto comercial": antes de embutir uma escala no app, autorização por escrito do autor. Mudar a redação de um item invalida a escala; sem autorização, a pergunta vira "pergunta de conversa", sem nome de escala e sem pontuação.

| Instrumento | O que mede | Validação no Brasil | Uso no app | Licença (19/10/2026) |
| :---- | :---- | :---- | :---- | :---- |
| SCOFF-BR | Triagem rápida de transtorno alimentar, 5 itens sim/não; 2 ou mais é positivo | Teixeira e col., *Braz J Psychiatry* 2021;43(6): 361 universitários; sensibilidade 80%, especificidade 71,5%, VPN 97,1%, **VPP 23,1%** [OBS] | Melhor candidato a conversa curta; item 3 (perdeu mais de 5 kg em 3 meses) pode vir do registro de peso | Artigo aberto; confirmar com os autores para uso comercial |
| TFEQ-R21 | Restrição cognitiva, comer emocional, descontrole | Natacci e Ferreira Júnior, *Rev Nutr* 2011;24(3), 125 mulheres [OBS] | 2 a 3 itens por semana, por fator | Verificar: o instrumento original tem direitos |
| ECAP (BES) | Gravidade da compulsão, 16 itens | Freitas e col., *Rev Bras Psiquiatr* 2001;23(4):215-20 [OBS] | Parcial: frases longas, difícil para idosos | Verificar. Cortes usuais (até 17; 18 a 26; 27 ou mais) a confirmar no artigo |
| EAT-26 | Atitudes de risco para transtorno alimentar | Bighetti e col. 2004; Nunes e col. 2005: sensibilidade 40%, especificidade 84%, VPP 14% em mulheres jovens [OBS] | Não no app | **Paga** para plataforma web comercial (eat-26.com/permission) |
| DEAS | Atitudes alimentares transtornadas, 25 itens | Alvarenga, Scagliusi e Philippi, *Percept Mot Skills* 2010; versão adolescente 2016 [OBS] | Parcial, itens sim/não | Verificar; autora brasileira, parceira possível |
| IES-2 | Comer intuitivo | da Silva e col., *Eat Weight Disord* 2018, 288 adultos [OBS] | Frases positivas, combinam com o tom do app | Livre para pesquisa e clínica só sem modificar itens; uso comercial: perguntar à autora |
| MEQ | Comer com atenção plena | Caetano Rodrigues e col., *Appetite* 2024 (diabetes tipo 2) [OBS] | Distração e consciência dos sinais | Verificar |
| DEBQ | Comer emocional, externo e restrito | Almeida, *Aval Psicol* 2017: só adaptação; psicometria não testada [OBS] | Só como pergunta de conversa | Verificar; validação incompleta |
| Silhuetas de Kakeshita | Imagem corporal: figura atual, desejada e ideal | Kakeshita e col., *Psicol Teor Pesq* 2009;25(2):263-70. Adultos: teste-reteste r = 0,92 (atual) e 0,79 (desejada); r = 0,84 entre IMC real e figura atual [OBS] | Tocar na figura "como me vejo" e "como gostaria de ser" | Verificar com os autores: as figuras são obra protegida |
| Escala de 0 a 10 de fome e saciedade | Consciência de fome e saciedade | Não é instrumento validado [PRAT] | Já existe no LifeFit (`meal_logs`) | Livre |

**Silhuetas de Kakeshita (adultos):** 15 figuras por sexo, com IMC médio de 12,5 a 47,5 em passos de 2,5, isto é, figura n tem IMC médio 12,5 + 2,5 × (n − 1), n de 1 a 15 [conferir no artigo antes de implementar]; crianças: 11 figuras, IMC de 12 a 29. Regras do motor: **insatisfação** = figura desejada menos figura atual (negativo: quer ser menor); **distorção estimada** = figura escolhida como atual menos a figura de IMC médio mais próximo do IMC real (positivo: se vê maior do que é). Sinal forte: IMC baixo, se vê maior e quer ser ainda menor. Stunkard (9 figuras) existe, mas a de Kakeshita foi feita para a população brasileira e tem IMC por figura.

### B12.3 Foto do corpo para estimar IMC ou distorção: não fazer

- **Precisão:** revisão de 2025 (Mohammedkhan e col., *J Imaging* 11(6):205) achou erros de peso de 1,5 a 9,8 kg conforme o conjunto de dados, piores em fotos de celular sem controle, e concluiu que os sistemas não servem para uso clínico. [META] Um dos melhores resultados recentes (Manichand e col., arXiv 2508.20534, 2025, mais de 71 mil fotos de celular) teve erro médio de **2,56 pontos de IMC e 7,3 kg**; os autores dizem que isso troca a categoria de IMC. [OBS, pré-publicação]
- **O erro cai no lugar errado:** 2,5 pontos transformam IMC 17 em 19,5 (o risco some) ou 20 em 17,5 (falso alarme).
- **Viés:** bancos de imagens pouco diversos em etnia e idade; adolescentes sub-representados.
- **Dano:** pedir foto do corpo a quem tem transtorno reforça checagem e comparação; a Res. CFN 856/2026, art. 69, § 2º, veda divulgar imagem corporal mesmo autorizada [OFICIAL, ainda sem vigência]; foto de corpo seria o dado mais sensível do app.
- **Alternativa:** peso e altura informados e as silhuetas de Kakeshita (B12.2), tudo por regra, explicável e sem IA.

### B12.4 Contagem de calorias, semáforo e linguagem

- Entre 105 pessoas com transtorno alimentar, 74,3% usavam o MyFitnessPal e, destas, 73,1% disseram que o app contribuiu para os sintomas (Levinson, Fewell e Brosof, *Eat Behav* 2017). [OBS] Simpson e Mazzeo (2017) acharam associação entre registrar calorias e sintomas em universitários. [OBS]
- Semáforo de cores para comida ajuda na compra, mas gerou preocupação quando usado com crianças (app Kurbo, 2019). [PRAT]
- Academy of Nutrition and Dietetics (2013): o padrão alimentar total é o foco; classificar alimentos em bons e ruins é simplista e pode incentivar comportamento pouco saudável (*J Acad Nutr Diet* 2013;113(2):307-17). [OFICIAL]
- British Dietetic Association (2021): foco em comportamento e saúde, não presumir que todos querem emagrecer, evitar termos que culpam. [OFICIAL]
- Padrões a copiar: avaliar a semana, não o prato; faixas, não alvo exato ("dentro da faixa combinada", nunca "faltam 143 kcal"); grupos e prato do Guia; mensagem aditiva; nada de vermelho para alimento; recompensa por constância. [PRAT]

### B12.5 Termos da Gemini API (última atualização 28/04/2026) [OFICIAL, lidos pelo MURDOCK e pela pesquisa]

- **Menores:** os termos proíbem usar o serviço em app "directed towards or likely to be accessed by individuals under the age of 18". A pesquisa tinha lido a cláusula de idade como "só a empresa precisa ter 18 anos"; o parecer do MURDOCK corrigiu (C1, confiança alta). Como o LifeFit aceita a partir de 12 anos, **a Gemini API não serve, nem paga**, enquanto isso não mudar (R1, bloqueante; requisito D1).
- **Plano grátis:** o conteúdo enviado melhora os produtos do Google e "human reviewers may read, annotate, and process your API input and output"; "Do not submit sensitive, confidential, or personal information to the Unpaid Services" (R2, bloqueante).
- **Todos os planos:** "You may not use the Services in clinical practice, to provide medical advice", nem de forma que exija aprovação de agência de dispositivo médico (R11 e R12).
- **Transferência internacional:** os dados podem ficar em qualquer país onde o Google tenha instalações; precisa de base na LGPD (art. 33): cláusulas-padrão da ANPD (Res. CD/ANPD 19/2024) ou consentimento específico. O Google publica um aditivo LGPD de operador; se segue as cláusulas da ANPD sem alteração é pergunta para advogado (R10).

### B12.6 LGPD aplicada ao motor [OFICIAL; interpretação da pesquisa e do MURDOCK, para advogado]

- **Art. 5º, II e art. 11:** peso, altura, diário, sintomas, triagem e humor são dados de saúde, sensíveis. Base mais limpa: consentimento específico e destacado por finalidade (art. 11, I). "Tutela da saúde" (art. 11, II, "f") só serve com profissional de saúde no fluxo; "proteção da vida" (art. 11, II, "e") só em risco grave e atual, não para triagem de rotina (parecer, C6).
- **Art. 9º, § 2º:** usar a conversa, prometida como privada, para alerta ou memória é mudança de finalidade: informar antes e pedir consentimento novo (parecer, R7).
- **Art. 6º, III, e art. 46:** necessidade e segurança: administrador que não é profissional de saúde vê só o status do alerta (parecer, R6).
- **Art. 14 e ECA Digital (Lei 15.211/2025, em vigor desde 17/03/2026):** melhor interesse, proteção máxima por padrão, nada de perfilamento para publicidade, verificação de idade confiável para conteúdo impróprio, vedada a autodeclaração (art. 9º). Fiscalização da ANPD a partir de janeiro de 2027 (parecer, R9).
- **Art. 18:** acesso, correção, eliminação e revogação do consentimento. **Art. 20:** revisão de decisão automatizada e informação clara sobre os critérios; sem regulamento da ANPD (Nota Técnica 12/2025). Esconder números por proteção pode ficar, com explicação simples e pedido de revisão (parecer, R8).
- Minutas de consentimento (triagem e aviso à equipe; memória; aviso de decisões automáticas; envio ao exterior): parecer do MURDOCK, seção 3.

### B12.7 Quem pode montar dieta e o plano como rascunho [OFICIAL; aplicação, para advogado]

- **Lei 8.234/1991, art. 3º, VII e VIII:** privativos do nutricionista a assistência e a educação nutricional a coletividades ou indivíduos e a assistência dietoterápica. Pelo parecer do MURDOCK (C4), avaliar a refeição de uma pessoa contra metas individuais é assistência individual; sem plano de nutricionista, só leitura **igual para todos** pelo Guia.
- **Res. CFN 600/2018:** prescrição dietética e plano alimentar partem do diagnóstico nutricional e são do nutricionista. **Res. CFN 760/2023:** telenutrição exige CRN, e-Nutricionista e termo de consentimento antes do primeiro atendimento (art. 5º, § 3º; art. 9º, VI). Por isso o rascunho do motor só vale aprovado por nutricionista **que atendeu** o paciente; revisão por amostra não basta para plano individual (parecer, C5).
- **Modelos da pesquisa:** A, rascunho aprovado e assinado por nutricionista (o mais seguro); B, nutricionista responsável técnica que define modelos e protocolos (bom para a parte educativa, não basta para plano individual); C, teleconsulta com o plano como apoio; D, "sugestão" automática sem revisão (não recomendado: o nome não muda o ato).
- **Registro da empresa e responsável técnica:** Lei 6.583/1978, art. 15, parágrafo único; Lei 6.839/1980; **Res. CFN 702/2021** (em vigor desde 01/11/2022), que substituiu a 378/2005 (correção do MURDOCK, C2). Precedente: em 2018 o CRN-5 denunciou um app estrangeiro de dieta por IA, sem responsável técnica, como exercício ilegal.
- **Res. CFN 856/2026** (novo Código de Ética, arts. 34 a 38 sobre IA: só apoio, validar, declarar o uso): vigência em **23/01/2027**, por resolução do CFN de 20/07/2026 (número não confirmado); até lá vale a Res. CFN 599/2018. Nenhuma resolução do CFN específica sobre app ou IA foi achada em 19/10/2026 (parecer, C8).
- **ANVISA, RDC 657/2022:** software de bem-estar fica fora; triagem que crescer pode virar software como dispositivo médico, e aí a Gemini API fica proibida pelos termos. Nada de nome de doença na tela (parecer, R11).
- **Publicidade:** não anunciar "nutricionista por IA", "dieta personalizada" nem resultado garantido (CDC, arts. 36 e 37; Res. CFN 599/2018, arts. 54 a 58; parecer, R15).

### B12.8 Rede de apoio

CAPS para casos graves e persistentes (equipe com nutricionista) ou, sem CAPS no município, a UBS; CVV 188, gratuito, 24 horas, por telefone, chat e e-mail; SAMU 192 em emergência médica. Transtornos alimentares aumentam o risco de suicídio (CFN, 26/09/2020). [OFICIAL]

### B12.9 Fontes da B12 (acesso em 19/10/2026)

- Pesquisa de base: `lifefit/demeter/pesquisa-demeter-v0.md`; parecer: `lifefit/demeter/temis-parecer-demeter-v0.md` (com as URLs oficiais de cada norma).
- OMS IMC para idade: https://www.who.int/tools/growth-reference-data-for-5to19-years/indicators/bmi-for-age · NICE NG69 (resumo): https://www.beateatingdisorders.org.uk/news/eating-disorders-news/nice-new-guideline-eating-disorders/
- SCOFF-BR: https://scielo.br/j/rbp/a/jMYd5Gq5v8qLRJD8fd8QLDn/?lang=en · TFEQ-R21: https://periodicos.puc-campinas.edu.br/nutricao/article/view/9438 · ECAP: https://scielo.br/j/rbp/a/Lx6QqXHzd6bdtVJsZvBQ9Cf/abstract/?lang=en · EAT-26: https://www.eat-26.com/permission/ · DEAS: https://repositorio.usp.br/item/002191309 · IES-2: https://repositorio.unesp.br/handle/11449/176713 · MEQ: https://contextualscience.org/node/33778 · DEBQ: https://submission-pepsic.scielo.br/index.php/avp/article/view/12793 · Kakeshita: https://scielo.br/j/ptp/a/VLk9HGLRfqHkBSSfynBrbzD/?format=pdf
- Foto do corpo: https://pmc.ncbi.nlm.nih.gov/articles/PMC12193998 · https://arxiv.org/html/2508.20534v1
- Calorias e transtorno: https://psychiatry.duke.edu/blog/trouble-tracking · AND 2013: https://pubmed.ncbi.nlm.nih.gov/23351634/ · BDA 2021: https://www.bda.uk.com/news-campaigns/campaigns/managing-and-preventing-obesity/eliminating-weight-stigma-comms-guidelines.html
- Gemini API: https://ai.google.dev/gemini-api/terms · LGPD: https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm · CFN e transtornos: https://cfn.org.br/transtornos-alimentares-sao-fatores-de-risco-ao-suicidio/
