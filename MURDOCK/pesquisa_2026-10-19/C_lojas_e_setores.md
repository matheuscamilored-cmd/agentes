# Frente C · Regras das lojas de apps e regulação de setores (TÊMIS)

Pesquisa de 19/10/2026 para o agente TÊMIS, pensando nos produtos do Matheus: LifeFit (PWA de saúde com IA lendo
foto do prato, comunidade de receitas moderada, menores com regras próprias), Zelo (SaaS para psicólogos com vídeo
e prontuário), Linktor (páginas de imóveis para corretores), ERP com NF-e e possíveis apps nativos.

**Regra de leitura.** Cada item traz afirmação, fonte (nome, URL, data ou versão; todas **lidas em 19/10/2026**) e
etiqueta: **[OFICIAL]** página da Apple, do Google, de órgão ou conselho aberta e lida; **[SECUNDÁRIA]** imprensa,
escritório ou blog; **[NÃO CONFIRMADO]** fonte fraca, conflito ou página que não abriu (com o que faltou). Fontes
repetidas usam a sigla definida na primeira vez. É pesquisa, não parecer.

---

## 1. Apple App Store

**[AG]** = App Review Guidelines, https://developer.apple.com/app-store/review/guidelines/, "Last updated October
16, 2026". **[AN]** = Apple Developer News, https://developer.apple.com/news/.

### 1.1 Versão
- Atualização de **16/10/2026**: nova 2.3.14 (materiais criativos), 2.5.19 (recursos escondidos ou
  "bait-and-switch"), 1.2 passa a citar imagem íntima não consentida gerada por IA. Antes: 08/06/2026; 06/02/2026
  (chat aleatório ou anônimo cai na 1.2); 13/11/2025 (idade verificada ou declarada em 1.2.1(a) e 4.7.5; IA de
  terceiros em 5.1.2(i)). Fonte: [AG] e [AN]. **[OFICIAL]**

### 1.2 Privacidade (5.1)
- **5.1.1(i):** política de privacidade com link no App Store Connect **e dentro do app**, dizendo que dados coleta,
  usos, retenção, exclusão e como revogar consentimento. [AG] **[OFICIAL]**
- **5.1.1(v):** "If your app supports account creation, you must also offer account deletion within the app." [AG]
  **[OFICIAL]**
- **5.1.1(ix):** apps de serviços em setores muito regulados, saúde incluída, "should be submitted by a legal entity
  that provides the services, and not by an individual developer". [AG] **[OFICIAL]**
- **5.1.2(i):** "clearly disclose where personal data will be shared with third parties, including with third-party
  AI, and obtain explicit permission before doing so"; rastreamento só com App Tracking Transparency (ATT); não
  exigir push ou localização para usar o app. 5.1.2(ii): sem reaproveitar dado sem novo consentimento. 5.1.2(vi):
  HealthKit nunca para marketing ou publicidade. [AG] **[OFICIAL]**
- **Rótulos (App Privacy Details):** obrigatórios para app novo e atualização; incluem SDKs e parceiros; "Health" e
  "Fitness" são tipos próprios; "tracking" = ligar dados do app a dados de terceiros para anúncio ou medição, ou
  repassar a data broker; corrigíveis sem nova versão. Fonte: https://developer.apple.com/app-store/app-privacy-details/
  (sem data, © 2026). **[OFICIAL]**
- **Privacy Manifest e "required reason APIs":** desde 01/05/2024, app que adiciona SDK da lista de "commonly used
  third-party SDKs" precisa do manifesto do SDK, assinatura válida (SDK binário) e razão aprovada para cada API
  listada; a Apple anunciou extensão futura ao binário inteiro. Fonte: [AN] https://developer.apple.com/news/?id=pvszzano
  (26/04/2024). **[OFICIAL]** — Se a extensão já vigora: **[NÃO CONFIRMADO]** (sem aviso datado encontrado).
- ATT alternativo só na UE a partir do iOS 27.2 ([AN], 16/09/2026); nada para o Brasil. **[OFICIAL]**

### 1.3 Saúde (1.4.1 e 5.1.3)
- **1.4.1:** escrutínio maior; quem alega precisão divulga dados e metodologia; medir raio-x, pressão, temperatura,
  glicose ou oxigênio "using only the sensors on the device" é proibido; lembrar a pessoa de consultar médico; com
  aprovação regulatória, mandar o link. [AG] **[OFICIAL]**
- **5.1.3:** dado de saúde e fitness não vai para publicidade, marketing ou mineração; declarar quais dados de saúde
  coleta; não gravar dado falso no HealthKit nem guardar informação pessoal de saúde no iCloud; pesquisa exige
  consentimento completo e comitê de ética. [AG] **[OFICIAL]**

### 1.4 Conteúdo de usuário e IA (1.2 e 4.7)
- **1.2:** UGC, redes sociais e "AI content creation apps" precisam de filtro, denúncia com resposta rápida,
  bloqueio de usuário abusivo e contato publicado; chat aleatório ou anônimo pode sair sem aviso. [AG] **[OFICIAL]**
- **4.7:** o desenvolvedor responde por chatbots e software não embutido; 4.7.1 exige filtro, denúncia, bloqueio e as
  regras de privacidade; 4.7.3 proíbe passar dados ou permissões sem consentimento explícito a cada vez; 4.7.5 exige
  restrição por idade verificada ou declarada. Não há seção própria de "apps de IA". [AG] **[OFICIAL]**

### 1.5 Pagamentos (3.1) e funcionalidade mínima (4.2)
- **3.1.1:** recurso ou conteúdo digital = compra dentro do app (IAP). **3.1.1(a):** link para comprar fora só com o
  "StoreKit External Purchase Link Entitlement" nas regiões aprovadas. [AG] **[OFICIAL]**
- **3.1.3:** (a) "reader apps" com link informativo ("External Link Account Entitlement"); (b) multiplataforma se o
  item também estiver no IAP; (c) serviços vendidos só a organizações; **(d) serviço pessoa a pessoa em tempo real
  entre dois indivíduos** ("medical consultations, real estate tours, or fitness training") pode cobrar fora; "one-to-few
  and one-to-many" exigem IAP; (e) bens e serviços consumidos fora do app; (f) app companheiro gratuito de ferramenta
  web (VoIP, e-mail, nuvem, hospedagem) sem venda. [AG] **[OFICIAL]**
- **4.2:** o app deve ir além de "a repackaged website"; 4.2.2 veta app que seja só marketing ou coleção de links.
  [AG] **[OFICIAL]**

### 1.6 Idade e Kids
- **1.3 / 5.1.4:** na categoria Kids, sem links, compras ou distrações sem "parental gate", sem dados a terceiros, em
  regra sem analytics ou anúncios de terceiros; app que trata dado de menor precisa de política e cumprir a lei
  local; "parental gate" não é consentimento parental. [AG] **[OFICIAL]**
- Questionário etário com perguntas de rede social obrigatório desde 09/2026; apps com recursos sociais recebem o
  descritor "Social Media" ([AN], 09/07/2026). **[OFICIAL]**
- "Age requirements for apps distributed in Brazil, Australia, Singapore, Utah, and Louisiana" ([AN], 24/02/2026),
  com a Declared Age Range API (mundial no iOS 26+). **[OFICIAL]** — O que exatamente se exige do desenvolvedor no
  Brasil: **[NÃO CONFIRMADO]** (aviso não lido na íntegra).

### 1.7 Brasil: CADE x Apple
- **Processo** nº 08700.009531/2022-04 (denúncia de Mercado Livre/Ebazar, 2022); **TCC** nº 08700.006953/2025-62.
  Compromissos: ofertas externas por texto e link acionável, pagamento alternativo no app, lojas alternativas, taxas
  novas e separadas; implantação em até 105 dias (+ transição de até 120); vigência de 3 anos; multa de até R$ 5 mi
  por obrigação principal e até R$ 150 mi por descumprimento total; auditor de monitoramento. Fonte: CADE, voto do
  Conselheiro Victor Oliveira Fernandes (EN), https://cdn.cade.gov.br/portal-ingles/Publica%C3%A7%C3%B5es%20institucionais/Guias/Application%20No.%2008700.006953202562%20%20(Apple)%20-%20Opinion%20(EN).pdf
  (fatos até 11/12/2025). **[OFICIAL]**
- Tribunal do CADE aprovou o TCC em **23/12/2025**. Fonte: IstoÉ Dinheiro, 23/12/2025,
  https://istoedinheiro.com.br/cade-firma-acordo-para-apple-oferecer-outras-formas-de-pagamento-e-lojas-alternativas-de-apps.
  **[SECUNDÁRIA]** (nota em gov.br/cade não encontrada).
- **Em vigor desde 18/06/2026 (iOS 26.5+):** lojas alternativas (apps notarizados; loja precisa de autorização da
  Apple); pagamento alternativo **lado a lado com o IAP**; ofertas fora do app com ou sem link. Taxas: comissão
  **21%** (inclusive com pagamento alternativo) ou **10%** (Small Business, Mini Apps, Video, News e assinatura após o
  1º ano); **+5%** de processamento só quando paga pelo IAP; oferta fora do app **15%** (ou 10%) sobre compras até 7
  dias após o toque; **CTC 5%** em lojas alternativas. Menores de 18: pagamento alternativo atrás de "parental gate"
  e **oferta fora do app proibida**. Relato mensal à Apple (até dia 15) e tributos por conta do desenvolvedor; aceite
  do contrato (Anexo 12) até 06/07/2026. Fonte: https://developer.apple.com/support/app-distribution-in-brazil/ e
  [AN] 18/06/2026. **[OFICIAL]** Confirmação da data: Poder360, 18/06/2026. **[SECUNDÁRIA]**
- **Epic x Apple (EUA), uma linha:** proibida em 04/2025 a comissão sobre compra por link (desacato), mantida pelo 9º
  Circuito; Suprema Corte negou suspensão (05/2026) e aceitou revisar o desacato em 30/06/2026; a juíza vai fixar a
  comissão possível. Fonte: Courthouse News, 11/08/2026,
  https://www.courthousenews.com/apples-fight-over-commissions-for-linked-out-app-store-purchases-continues-in-district-court/.
  **[SECUNDÁRIA]**

---

## 2. Google Play

**[PH]** = Play Console Help, https://support.google.com/googleplay/android-developer/answer/<número> (páginas
sem data visível).

- **Data safety (10787469):** todo app em faixa fechada, aberta ou produção preenche, **mesmo sem coletar nada**, com
  política de privacidade; coleta = dado sai do aparelho (inclusive por SDK); compartilhar = transferir a terceiro
  (exceto prestador, obrigação legal, ação do usuário, anonimizado); declarar criptografia em trânsito e meio de
  exclusão; "Health info" e "Fitness info" são tipos próprios; declaração falsa leva a bloqueio ou remoção. **[OFICIAL]**
- **Exclusão de conta (13327111):** pedido **dentro do app** e **link web** que funcione sem reinstalar; apagar os
  dados ligados à conta, pedindo o mesmo aos prestadores; explicar retenção legal. Prazo final: 31/05/2024. **[OFICIAL]**
- **Saúde (16679511, "Health Content and Services"):** **todos** preenchem a declaração de apps de saúde;
  dispositivo médico declara, ganha selo "Medical Device" e prova aprovação sob pedido; app de saúde que não é
  dispositivo médico diz na descrição que "is not a medical device and does not diagnose, treat, cure, or prevent
  any medical condition" e manda procurar profissional; política em URL pública (não PDF); proibidos alegação
  enganosa, desinformação de saúde e substâncias não aprovadas (hCG para emagrecer, efedra); serviço clínico regulado
  não usa o Play Billing. **[OFICIAL]**
- **Health Connect:** dado pessoal e sensível com exigências extras; acesso a registros de saúde só com uso
  justificado (anúncio de 05/03/2025, https://support.google.com/googleplay/android-developer/announcements/13412212).
  **[OFICIAL]**
- **UGC (9876937):** aceite dos termos antes de publicar; termos definem o proibido; denúncia e bloqueio no app
  (rede pública: os dois); moderação contínua. **[OFICIAL]**
- **IA generativa (13985936):** chatbots e geradores devem impedir conteúdo restrito e ter **denúncia ou sinalização
  dentro do app, sem sair dele**. **[OFICIAL]** — Página "Declaring AI-generated content in Play Console"
  (17262077) não aberta: **[NÃO CONFIRMADO]** se há declaração nova obrigatória.
- **Families (9893335):** se o público inclui crianças: declarar com exatidão; app só infantil sem AAID e sem
  localização; anúncios só de SDKs autocertificados, sem personalização; público misto exige "neutral age screen".
  Desde 15/07/2026, proibido chat anônimo voltado a crianças. **[OFICIAL]**
- **Age Signals API:** desde **17/03/2026** devolve sinais de idade de usuários no Brasil para o ECA Digital (faixas
  0-12, 13-15, 16-17, 18+); dado só para experiência adequada à idade no próprio app (regra de 01/01/2026). Fonte:
  https://developer.android.com/google/play/age-signals/use-age-signals-api. **[OFICIAL]**
- **Cobrança (10281818):** digital = Play Billing; exceções: bens e serviços físicos, pagamento entre pessoas, apps
  só de consumo, **serviço pago 1:1 online entre dois indivíduos sem replay**, serviço clínico regulado. **[OFICIAL]**
  **Brasil (13821247):** piloto de **user choice billing** só para apps que não são jogos, taxa 4 pontos menor quando
  o usuário paga pelo sistema alternativo; APIs obrigatórias desde 13/03/2024. **[OFICIAL]** — Links externos e
  "external payments" aparecem só para EEE e EUA; programa brasileiro de link externo não encontrado: **[NÃO
  CONFIRMADO]**. CADE abriu investigação do Google Play em 12/2024 (Jovem Pan, 05/12/2024) **[SECUNDÁRIA]**;
  desfecho: **[NÃO CONFIRMADO]**.
- **Verificação de desenvolvedor:** 08/2026 APIs e contas de distribuição limitada (até 20 aparelhos, sem documento
  e sem taxa); **30/09/2026: começa no Brasil, Indonésia, Singapura e Tailândia** para instalações em aparelhos
  certificados Android 7+ vindas de "participating stores"; global em 2027; o Play registra sozinho 99% dos apps.
  Fonte: https://developer.android.com/developer-verification. **[OFICIAL]** — Taxa para quem distribui só fora do
  Play: **[NÃO CONFIRMADO]** (FAQ não lido).
- **Conta pessoal nova (14151465):** criada depois de 13/11/2023 precisa de teste fechado com **12 testadores
  inscritos sem interrupção por 14 dias**. Conta de organização fica fora. **[OFICIAL]**

---

## 3. PWA e web (sem loja)

- Sem loja, nada das seções 1 e 2 se aplica (são contratos privados); continuam LGPD (saúde é dado sensível), CDC,
  Marco Civil, ECA, ECA Digital e as regras dos conselhos (seção 4); pagamento direto não paga comissão de loja.
  Empacotado (TWA, WebView), passa a valer tudo, inclusive a 4.2 da Apple. (Análise sobre as fontes lidas.)
- **ECA Digital, uma linha:** a Lei 15.211, de 17/09/2025, em vigor desde **17/03/2026** (Lei 15.352/2026), manda
  lojas e sistemas operacionais aferir idade de forma "proporcionais, auditáveis e tecnicamente seguras", entregar
  sinal de idade por API e exigir consentimento dos pais para download por criança (art. 12), e o app deve se
  preparar para receber o sinal (art. 14) — no PWA não há sinal, a aferição é do próprio serviço. Fonte: Planalto,
  https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2025/lei/L15211.htm. **[OFICIAL]**

---

## 4. Profissões e setores

### 4.1 Nutrição (CFN)
- **Res. CFN 760, de 22/10/2023** (DOU 24/10/2023) **revogou a 666/2020** e a 751/2023: CRN ativo; cadastro no
  **e-Nutricionista antes do primeiro atendimento**; ambiente privado; informar nome, profissão e **CRN**; **TCLE antes
  do primeiro atendimento**, guardando a prova; proibido gravar ou compartilhar sessão com dado pessoal (art. 9, VII);
  documentos datados e assinados eletronicamente (de preferência avançada ou qualificada); presencial é "padrão de
  referência", não pré-requisito. Fonte: DOU, https://ses.sp.bvs.br/wp-content/uploads/2023/10/U_RS-CFN-760_221023.pdf.
  **[OFICIAL]**
- **Res. CFN 856, de 25/04/2026** (novo Código de Ética; revoga a 599/2018; vigência 90 dias após o DOU, art. 117):
  IA só como apoio, nunca substitui o nutricionista (art. 34); validar o que a IA diz (35); LGPD e cuidado com dado de
  criança (36); **declarar uso de IA** em materiais (37); proibida IA generativa simulando pessoas ou resultados
  clínicos (38); **proibido divulgar resultados de si ou de terceiros, mesmo autorizados** — imagens, composição
  corporal, exames, gráficos (art. 69 §2º: fim do "antes e depois"), imagem de pessoa por IA que engane (§4º),
  garantia de resultado (§6º); ambiente virtual é extensão da prática (art. 3º §2º); vínculo a marcas restrito, com
  declaração de conflito (73-77). Fonte: Regoola, https://legislacao.regoola.io/resolucao-cfn-no-856-de-25-de-abril-de-2026.
  **[SECUNDÁRIA]** (PDF do DOU não abriu). Data de publicação em conflito (DOU nº 78 de fim de abril x 04/05/2026),
  então vigência exata (fim de julho ou início de agosto de 2026) **[NÃO CONFIRMADO]**; em 06/2026 o CFN abriu consulta
  e disse que a norma seguia válida (Rádio Fandango, 12/06/2026) **[SECUNDÁRIA]**; mudança posterior do texto **[NÃO
  CONFIRMADO]**.

### 4.2 Educação física (CONFEF)
- **Res. CONFEF 542, de 05/08/2024:** atendimento remoto por TIC; registro ativo; empresa precisa de profissional
  **responsável técnico**; ferramenta segura e LGPD; **TCLE**; teleconsulta (prescrição por até 30 dias), teleaula,
  teleconsultoria, metadados; plano com anamnese e assinatura; **oferta online com nome e CREF "de forma visível"**
  (art. 11); exercício sem registro é infração "mesmo em ambiente virtual" (art. 12). Fonte: Normas Brasil,
  https://www.normasbrasil.com.br/norma/resolucao-542-2024_463073.html. **[SECUNDÁRIA]** (site do CONFEF bloqueou a
  leitura). Res. CONFEF 636, de 10/08/2026, assunto desconhecido (LegisWeb fechado): **[NÃO CONFIRMADO]**.

### 4.3 Psicologia (CFP)
- **Res. CFP 9, de 18/07/2024** (publicada 30/07/2024, vigência em 30 dias) **revogou a 11/2018 e a 04/2020**:
  avaliar se a tecnologia serve (sigilo, risco, identidade, idade); em risco à vida, violência ou emergência,
  considerar presencial ou rede de proteção e registrar (art. 5); só território brasileiro, sem inscrição secundária
  (art. 6); contrato diz a tecnologia e como protege o sigilo (art. 7). Fonte: Normas Brasil,
  https://www.normasbrasil.com.br/norma/resolucao-9-2024_462577.html. **[SECUNDÁRIA]**
- **e-Psi:** o texto da 9/2024 não o exige; blog afirma que acabou (Contabilidade Zen, 15/07/2026). **[NÃO
  CONFIRMADO]** — falta página do CFP (a encontrada é de 25/05/2020).
- **Res. CFP 001/2009:** registro documental obrigatório; **guarda mínima de 5 anos** (art. 4º §1º) em local com
  sigilo; acesso integral do usuário ao prontuário (art. 5º, II); registro "em papel ou informatizado". Fonte: CRP-SP,
  https://www.crpsp.org/uploads/legislacao/1514/x2FGTbFDQCxbeCfLswwYF9gL224qLaq_.pdf. **[OFICIAL]** — Alteração pela
  Res. 05/2010 não conferida: **[NÃO CONFIRMADO]**.
- **Res. CFP 6, de 29/03/2019:** declaração, atestado, relatório, laudo, parecer; **guarda de 5 anos** do documento e
  do material que o fundamentou, físico ou digital (art. 15). Fonte: UFSCar,
  https://www.sepsi.ufscar.br/arquivos/regulamentacao/resolucaocfp-06-2019.pdf. **[SECUNDÁRIA]** (cópia do texto).
- Norma do CFP sobre IA: não encontrada. **[NÃO CONFIRMADO]**

### 4.4 Medicina (CFM) e telessaúde
- **Res. CFM 2.314/2022** (DOU 05/05/2022): prontuário eletrônico com **NGS2**; documentos com ICP-Brasil; TCLE;
  **plataformas e guarda de dados com sede no Brasil, inscritas no CRM e com diretor técnico médico** (art. 17);
  presencial ao menos a cada 180 dias em doença crônica. Fonte: https://sistemas.cfm.org.br/normas/arquivos/resolucoes/BR/2022/2314_2022.pdf.
  **[OFICIAL]**
- **Res. CFM 2.454/2026** (DOU 27/02/2026, vigência em 180 dias): IA só apoio, palavra final do médico, IA não
  comunica diagnóstico, paciente informado, quatro níveis de risco, comitê de IA nas instituições. Fonte:
  https://portal.cfm.org.br/noticias/cfm-normatiza-uso-da-ia-na-medicina. **[OFICIAL]** Vigência em 26/08/2026
  (Legismap). **[SECUNDÁRIA]**
- **Lei 14.510, de 27/12/2022** (arts. 26-A a 26-H da Lei 8.080): telessaúde para **todas** as profissões de saúde;
  consentimento; direito a recusar e ter presencial; autonomia; LGPD, Marco Civil e CDC (26-G); conselhos normatizam
  a ética (26-D). Fonte: https://www.planalto.gov.br/ccivil_03/_ato2019-2022/2022/lei/l14510.htm. **[OFICIAL]**

### 4.5 Corretores (COFECI/CRECI)
- **Lei 6.530, de 12/05/1978**, uma linha: intermediar imóvel é do corretor inscrito, e o art. 20, III proíbe
  "anunciar publicamente proposta de transação a que não esteja autorizado através de documento escrito". Fonte:
  https://www.planalto.gov.br/ccivil_03/leis/l6530.htm. **[OFICIAL]**
- **Res. COFECI 1.065/2007:** anúncio, inclusive em site e rede social, com **número do CRECI** junto do nome, letra
  **F** ou **J**, em fonte de **ao menos 25%** do nome; sem apelido; lançamento com o registro da incorporação. Fontes:
  CRECI-RJ, https://creci-rj.gov.br/divulgacao-de-imoveis-fique-por-dentro-das-diretrizes-legais/ e CRECI-ES,
  https://crecies.gov.br/resolucao-do-cofeci-estabelece-regras-de-divulgacao-para-corretores-de-imoveis/ (17/03/2017).
  **[OFICIAL]** (regionais; texto da 1.065 não aberto). CONAR Anexo D (imóveis) não lido: **[NÃO CONFIRMADO]**.

### 4.6 ANVISA: quando o app é dispositivo médico
- **RDC 657, de 24/03/2022** (vigência 01/07/2022): SaMD inclui app e SaaS. **Fora da RDC** (art. 1º §2º): software
  "para bem-estar" (hábitos saudáveis, sem finalidade de prevenção, diagnóstico, tratamento, reabilitação ou
  contracepção), lista de não regulados, gestão administrativa e financeira, dados epidemiológicos sem fim clínico,
  embarcado. Classes I e II: **notificação**; III e IV: **registro**; parecer de enquadramento pelo art. 19. Fonte:
  https://antigo.anvisa.gov.br/documents/10181/5141677/RDC_657_2022_COMP.pdf/d2da154d-bd76-40ba-87ee-3d9baadb5dd3.
  **[OFICIAL]**
- **RDC 751/2022** (DOU 21/09/2022, vigência 01/03/2023): substituiu a RDC 185/2001 e classifica SaMD (II: apoio a
  decisão ou monitoramento fisiológico; III: decisão que pode piorar gravemente ou monitora parâmetro vital; IV: risco
  de morte). Fonte: KLA, https://www.klalaw.com.br/anvisa-atualiza-regulamentacao-de-dispositivos-medicos-e-estabelece-classificacao-de-risco-para-samds/.
  **[SECUNDÁRIA]** Dia de assinatura: **[NÃO CONFIRMADO]**. Norma nova da Anvisa para IA em SaMD: **[NÃO CONFIRMADO]**.

---

## 5. Publicidade

- **CONAR, Código (anexos A a X):** **G** (saúde, inclusive tratamento de **emagrecimento**: seguir o conselho, sem
  testemunho de leigo, sem prometer cura nem "devolução", sem diagnóstico a distância); **H** (alimentos: não vender
  como substituto de refeição sem respaldo, não estimular excesso, alegação de saúde só dentro do registro oficial,
  sem criança muito acima ou abaixo do peso); **I** (isentos de prescrição e, item 14, dietéticos: sem sugerir cura ou
  prevenção); **Q** (testemunhais); art. 27 (alegação precisa de prova); art. 37 (sem apelo imperativo a criança).
  Fonte: https://www.conar.org.br/codigos?section=codigo. **[OFICIAL]**
- **Guia de Publicidade por Influenciadores, 2ª ed.:** publicado 12/05/2026, aplicação desde 01/06/2026, substitui o
  de 2021; vale para avatar, personagem e conteúdo por IA; prefere a ferramenta de "conteúdo pago" da plataforma a
  #publi; "#recebido" para mimos; menor só com autorização dos pais e alvará. Fonte: KLA,
  https://www.klalaw.com.br/conar-atualiza-guia-de-publicidade-com-influenciadores/. **[SECUNDÁRIA]** (PDF oficial
  em conar.wpenginepowered.com não aberto). Guia de publicidade infantil online (05/2026) não lido: **[NÃO CONFIRMADO]**.
- **Suplementos:** só alegações da **lista positiva da IN 28/2018**; tratar, curar ou prevenir doença é alegação
  medicamentosa, vedada; vale também para propaganda em pelo menos um caso explícito. Fonte: Anvisa, Perguntas e
  Respostas Suplementos, 9ª ed., 16/01/2025,
  https://www.gov.br/anvisa/pt-br/centraisdeconteudo/publicacoes/alimentos/perguntas-e-respostas-arquivos/suplementos-alimentares.pdf/@@display-file/file.
  **[OFICIAL]** — CP 1.325/2025 (mudança na RDC 243/2018 e IN 28/2018) sem resultado conhecido, e lista de termos
  proibidos ("termogênico", "anabolizante") não lida: **[NÃO CONFIRMADO]**.
- **O que um app de saúde não diz:** garantia de resultado (CFN 856; CONAR G); "antes e depois" de paciente (CFN
  856 art. 69); curar, tratar ou prevenir doença por alimento, suplemento ou app de bem-estar (CONAR H e I; Anvisa;
  e deixaria de ser "bem-estar" na RDC 657); medir sinal vital só com sensores do celular (Apple 1.4.1); pessoa
  gerada por IA que engane (CFN 856); testemunho de leigo em emagrecimento (CONAR G); apelo de compra a criança (CONAR
  37); desinformação de saúde (Google Play).

---

## Consequências práticas para os produtos do Matheus

**LifeFit**
1. Como PWA, sem comissão nem regra de loja; aferição de idade é do próprio app (sem sinal de loja): documentar como
   a idade é aferida e manter "menor de 18 não vê números de comida".
2. Nas lojas: conta de **pessoa jurídica** (Apple 5.1.1(ix)); exclusão de conta no app e por link web; Data safety e
   rótulos com Health/Fitness; declaração de saúde no Play com o aviso "não é dispositivo médico"; descritor "Social
   Media" pela comunidade.
3. Foto para o Gemini: aviso e **permissão explícita antes** (Apple 5.1.2(i)). Conversa com IA e comunidade:
   denúncia dentro do app, filtro, **bloqueio de usuário** (conferir se a comunidade já bloqueia) e contato publicado.
4. Não publicar o PWA num WebView sem recursos nativos (Apple 4.2).
5. Ficar como **bem-estar** (RDC 657): sem diagnóstico nem promessa clínica; alerta clínico futuro pede análise de
   enquadramento na Anvisa.
6. Profissionais: **CRN** e **CREF** visíveis; TCLE antes do primeiro atendimento; responsável técnico com CREF se a
   empresa vende treino online; marcar o que foi feito com IA; **bloquear "antes e depois"** em receitas, vitrine e
   perfis; não gravar telenutrição.
7. Assinatura nativa = IAP (ou pagamento alternativo no Brasil, 21%, com regras para menores) / Play Billing ou user
   choice billing; consulta 1:1 ao vivo pode ser cobrada fora; grupo não.

**Zelo**
1. Prontuário e documentos por **5 anos no mínimo**, acesso integral do paciente; excluir a conta não apaga
   prontuário no prazo: explicar a retenção na política.
2. Contrato com a tecnologia e o sigilo (CFP 9/2024 art. 7); fluxo de urgência e encaminhamento (art. 5).
3. Nativo: conta PJ; sessão 1:1 ao vivo fora do IAP; assinatura do SaaS dentro do app é digital (ou app companheiro
   sem venda).
4. Se atender médicos: sede no Brasil, CRM e diretor técnico (CFM 2.314 art. 17), NGS2 e ICP-Brasil; IA informada
   ao paciente (CFM 2.454).

**Linktor**
1. Campo obrigatório de CRECI (F ou J) e regra de 25% do tamanho do nome; sem apelido.
2. Declaração do corretor de que tem **autorização escrita** do proprietário (Lei 6.530 art. 20, III).
3. App nativo precisa de função própria (Apple 4.2.2); visita 1:1 ao vivo pode ser cobrada fora (3.1.3(d)).

**ERP com NF-e**
1. Apple 3.1.3(c) se vendido só a empresas; no Google, "cloud software" vendido no app usa Play Billing.
2. Exclusão de conta respeita a guarda fiscal; explicar a retenção.

**Todos os nativos:** Android exige desenvolvedor verificado no Brasil desde 30/09/2026; usar conta de
**organização** no Play (evita os 12 testadores por 14 dias); na Apple, contrato brasileiro só se usar pagamento
alternativo.

## O que muda rápido (reconferir)
- Apple Guidelines (última 16/10/2026) e News; taxas brasileiras (TCC vale 3 anos); Epic na Suprema Corte dos EUA.
- Google: cobrança alternativa e links no Brasil, investigação do CADE, verificação de desenvolvedor (global em 2027)
  e taxas, Age Signals.
- ECA Digital: decreto e orientações da ANPD sobre aferição de idade (não lidos aqui).
- CFN 856/2026 (vigência exata e ajustes); CFP (fim do e-Psi; IA); CONFEF 636/2026.
- Anvisa: revisão de RDC 243 e IN 28 (CP 1.325/2025); IA em SaMD.
- CONAR: guia de influenciadores (2026) e guia infantil online.
