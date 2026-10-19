# TÊMIS · Frente A: proteção de dados e internet (estado em 19/10/2026)

Pesquisa feita em 19/10/2026 para o agente TÊMIS (direito brasileiro aplicado a software), pensando nos produtos
do Matheus: LifeFit, Zelo, ERP com NF-e, Linktor e Central de Lojas. **Regra de leitura:** cada afirmação traz a
fonte, com nome, URL, data de publicação e "lida em 19/10/2026", e uma etiqueta:

- **[OFICIAL]**: texto da lei ou do órgão, aberto e lido (planalto.gov.br, gov.br/anpd, camara.leg.br, CFM, CFP,
  CFN, ANVISA, STF).
- **[SECUNDÁRIA]**: escritório, imprensa ou blog jurídico (Migalhas, Teletime, Mattos Filho etc.). Em alguns casos
  a fonte é um site que reproduz o texto da norma, e isso vem dito no item.
- **[NÃO CONFIRMADO]**: só achei fonte fraca, as fontes divergem ou a página não abriu. O item diz o que faltou.

Um aviso: estas são notas de pesquisa. Não são parecer. Prazo, número e valor devem ser conferidos na fonte
antes de virar obrigação no produto.

---

## 1. LGPD (Lei 13.709/2018) e ANPD

### 1.1 A ANPD agora é agência reguladora

- **A ANPD virou "Agência Nacional de Proteção de Dados"**, uma autarquia de natureza especial vinculada ao
  Ministério da Justiça. Tem autonomia funcional, técnica, decisória, administrativa e financeira, além de
  patrimônio próprio (nova redação do art. 55-A da LGPD). A lei também mudou o art. 5º, VIII (encarregado como
  canal com a ANPD) e o XIX, acrescentou Procuradoria e Auditoria ao art. 55-C e criou a carreira de regulação
  com 200 cargos de especialista. O art. 52 (sanções) **não mudou**.
  Fonte: Lei 15.352, de 25/02/2026 (DOU extra de 25/02/2026), https://planalto.gov.br/ccivil_03/_ato2023-2026/2026/lei/L15352.htm, lida em 19/10/2026. **[OFICIAL]**
- **Origem:** a Lei 15.352 é a conversão da **MP 1.317/2025**, aprovada pelo Senado em 24/02/2026, um dia antes de
  a MP caducar, com mudanças do relator Alessandro Vieira. A lei também **revoga a MP 1.319/2025** (art. 20).
  Fontes: Migalhas, "Senado aprova MP que transforma ANPD em agência reguladora", 25/02/2026,
  https://www.migalhas.com.br/quentes/450569/senado-aprova-mp-que-transforma-anpd-em-agencia-reguladora; Teletime,
  24/02/2026, https://teletime.com.br/24/02/2026/senado-aprova-mp-que-transforma-a-anpd-em-agencia/; as duas lidas
  em 19/10/2026. **[SECUNDÁRIA]**. A revogação da MP 1.319 está no texto do Planalto **[OFICIAL]**.
- **Nova estrutura regimental:** Decreto 12.881/2026, de 18/03/2026, com efeitos a partir de 08/04/2026.
  Fontes: página "ECA Digital" da ANPD, https://www.gov.br/anpd/pt-br/assuntos/eca-digital (lista o decreto sem
  data), lida em 19/10/2026, **[OFICIAL]**; Mayer Brown, 23/04/2026,
  https://www.mayerbrown.com/pt/insights/publications/2026/04/enforcement-of-brazils-eca-digital-introduces-new-obligations-for-companies,
  lida em 19/10/2026, **[SECUNDÁRIA]** (data de efeito).
- **O que mudou na prática:** a ANPD tem agora três competências. Cuida da LGPD, é a autoridade do **ECA Digital**
  (Decreto 12.622/2025) e fiscaliza os **deveres das plataformas no Marco Civil** (Decreto 12.975/2026, novo art.
  19-A do Decreto 8.771/2016; ver seção 3). Em 06/10/2026 abriu consulta pública para transformar a Portaria 16/2021
  (processo regulatório) em resolução do Conselho Diretor, nos moldes da Lei das Agências. A audiência é em
  22/10/2026 e as contribuições vão até 23/11/2026.
  Fontes: página "Marco Civil da Internet" da ANPD, https://www.gov.br/anpd/pt-br/assuntos/marco-civil-da-internet,
  lida em 19/10/2026, **[OFICIAL]**; Mobile Time, 06/10/2026,
  https://www.mobiletime.com.br/noticias/06/10/2026/anpd-consulta-publica/, lida em 19/10/2026, **[SECUNDÁRIA]**.

### 1.2 Bases legais (art. 7º e art. 11)

- **Art. 7º:** dez bases legais. São elas: consentimento, obrigação legal, políticas públicas, pesquisa, execução
  de contrato, exercício de direitos, proteção da vida, tutela da saúde (só por profissional de saúde, serviço de
  saúde ou autoridade sanitária), legítimo interesse e proteção do crédito.
- **Art. 11 (dado sensível, que inclui saúde):** a regra é o consentimento específico e destacado para finalidades
  específicas (I). Sem consentimento, só nas hipóteses do inciso II, "quando indispensável": a) obrigação legal;
  b) políticas públicas; c) pesquisa; d) exercício regular de direitos, inclusive em contrato; e) proteção da vida;
  f) tutela da saúde, só por profissionais, serviços de saúde ou autoridade sanitária; g) prevenção à fraude e
  segurança do titular em autenticação. **O sensível não tem legítimo interesse nem "execução de contrato" pura.**
- **Art. 11, §4º:** proíbe comunicar ou compartilhar dados de saúde entre controladores para obter vantagem
  econômica. As exceções cobrem prestação de serviços de saúde, assistência farmacêutica e assistência à saúde,
  além da portabilidade pedida pelo titular.
  Fonte (para os três itens): LGPD compilada, https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709compilado.htm,
  lida em 19/10/2026. **[OFICIAL]**

### 1.3 Crianças e adolescentes (art. 14 e Enunciado 1/2023)

- **Art. 14:** vale o melhor interesse. Para dado de **criança** (até 12 anos incompletos, pelo ECA), o
  consentimento deve ser específico e em destaque, dado por pelo menos um dos pais ou pelo responsável (§1º). O
  controlador faz "esforços razoáveis" para verificar esse consentimento (§5º). Jogos e aplicações não podem
  condicionar a participação a dados além do estritamente necessário (§4º). A informação deve ser simples, com
  recursos audiovisuais quando couber (§6º).
  Fonte: LGPD compilada (Planalto, link acima), lida em 19/10/2026. **[OFICIAL]**
- **Enunciado CD/ANPD nº 1/2023 (22/05/2023):** o tratamento de dados de crianças e adolescentes "poderá ser
  realizado com base nas hipóteses legais previstas no art. 7º ou no art. 11", desde que o melhor interesse seja
  observado e prevaleça, avaliado no caso concreto. Com isso, o consentimento parental deixa de ser a única base.
  Fonte: Lefosse, "ANPD publica enunciado...", 24/05/2023,
  https://lefosse.com/noticias/alerta/anpd-publica-enunciado-sobre-o-tratamento-de-dados-pessoais-de-criancas-e-adolescentes/,
  lida em 19/10/2026. **[SECUNDÁRIA]** (o texto do enunciado aparece citado entre aspas; não abri o documento da ANPD).
- **Mudança de agenda:** o item "tratamento de dados de crianças e adolescentes" saiu da Agenda Regulatória como
  item próprio (Res. CD/ANPD 31/2025). O tema passou para iniciativas do ECA Digital, como a aferição de idade.
  Fonte: notícia da ANPD sobre o Mapa de Temas Prioritários,
  https://www.gov.br/anpd/pt-br/assuntos/noticias/anpd-publica-mapa-de-temas-prioritarios-para-o-bienio-2026-2027-e-atualiza-agenda-regulatoria-2025-2026,
  lida em 19/10/2026. **[OFICIAL]**

### 1.4 Direitos do titular e prazos

- **Art. 18:** confirmação, acesso, correção, anonimização, bloqueio ou eliminação, portabilidade, eliminação dos
  dados tratados com consentimento, informação sobre compartilhamento, informação sobre a possibilidade de não
  consentir e revogação. O atendimento é gratuito (§5º).
- **Art. 19:** a confirmação e o acesso saem em formato simplificado, "de imediato", ou por declaração completa em
  "até 15 (quinze) dias". Quando a base é consentimento ou contrato, o titular pode pedir cópia eletrônica integral
  (§3º).
- **Art. 20:** o titular pode pedir revisão de decisões tomadas só por tratamento automatizado, e o controlador
  explica critérios e procedimentos, ressalvado o segredo comercial.
  Fonte (para os três itens): LGPD compilada (Planalto), lida em 19/10/2026. **[OFICIAL]**
- **Não existe regulamento próprio de direitos dos titulares em vigor.** O tema está na Agenda 2025-2026 e no
  Mapa de Temas Prioritários 2026-2027 como prioridade de fiscalização: uso secundário de dados para publicidade e
  perfilamento, com foco em dados de saúde, biométricos e financeiros.
  Fontes: Res. CD/ANPD 30/2025 (PDF do MJ), https://bibliotecadigital.mj.gov.br/bitstream/1/16471/2/RES_ANPD_2025_31.pdf,
  **[OFICIAL]**; L&H Law, "ANPD em 2026", 13/07/2026,
  https://www.lhlaw.com.br/publicacoes/anpd-em-2026-principais-regulamentos-consultas-publicas-e-tendencias-2/,
  **[SECUNDÁRIA]**; as duas lidas em 19/10/2026.

### 1.5 Encarregado (Res. CD/ANPD 18/2024, de 16/07/2024)

- A indicação é feita por **ato formal**: documento escrito, datado e assinado (art. 3º). O encarregado pode ser
  pessoa natural ou jurídica, interno ou externo (art. 12), e não precisa de certificação nem de inscrição (art. 14).
  Deve se comunicar **em português** (art. 13). A identidade e o contato ficam em destaque no site: nome completo,
  ou nome empresarial com o nome do responsável (arts. 8º e 9º). Pode acumular funções se não houver conflito de
  interesse (arts. 18 a 21). O agente de pequeno porte dispensado precisa manter um canal com o titular (art. 3º,
  §3º).
  Fonte: DOU de 17/07/2024, via SINTSE/TSE,
  https://sintse.tse.jus.br/documentos/2024/Jul/17/diario-oficial-da-uniao-secao-1/autoridade-nacional-de-protecao-de-dados-resolucao-no-18-de-16-de-julho-de-2024-aprova-o-regulamento,
  lida em 19/10/2026. **[OFICIAL]** (reprodução do DOU)

### 1.6 Agente de pequeno porte (Res. CD/ANPD 2/2022, de 27/01/2022)

- **Quem entra:** ME, EPP, MEI, startups (LC 182/2021), PJ sem fins lucrativos e pessoa natural (art. 2º).
- **Quem não entra (art. 3º):** quem faz **tratamento de alto risco**, quem passa do teto de receita da LC 123
  (art. 3º, II) ou, no caso de startup, da LC 182 (art. 4º, §1º, I), e quem é de grupo econômico acima desses
  limites.
- **O que é alto risco (art. 4º):** pelo menos **um critério geral** (larga escala, ou afetar significativamente
  direitos fundamentais) **e um específico** (tecnologia emergente, vigilância de área pública, decisão só
  automatizada, **dado sensível ou de criança, adolescente ou idoso**).
- **O que a resolução dispensa ou facilita:** registro de operações simplificado (art. 9º); encarregado dispensado,
  desde que haja um canal de comunicação (art. 11); política de segurança simplificada (art. 13); **prazos em
  dobro** para atender o titular, comunicar incidente (com exceção para risco à integridade física ou moral) e
  responder à ANPD (art. 14).
- **O que não dispensa:** as bases legais, os direitos do titular, a segurança "essencial" (art. 12), a comunicação
  de incidente e o restante da LGPD.
  Fonte (para os quatro itens): Res. 2/2022 reproduzida em okai.com.br,
  https://okai.com.br/documento/2022-01-28/resolucao-cd-anpd-nº-2-de-27-de-janeiro-de-2022, lida em 19/10/2026.
  **[OFICIAL]** (reprodução do texto).
- **Valores em reais dos tetos** (R$ 4,8 milhões na LC 123 e R$ 16 milhões na LC 182): **[NÃO CONFIRMADO]**. A
  resolução só remete às leis complementares, e não abri as LCs nesta pesquisa.
- Em setembro de 2026, o Conselho Diretor **rejeitou por unanimidade** a minuta do "Guia de tratamento de dados
  pessoais de alto risco", ligado à Res. 2/2022, e a minuta foi arquivada. Continua valendo só o art. 4º.
  Fonte: Lefosse, boletim de setembro de 2026,
  https://lefosse.com/noticias/telecomunicacoes-plataformas-digitais-protecao-de-dados-e-inteligencia-artificial-setembro-2026/,
  lida em 19/10/2026. **[SECUNDÁRIA]**

### 1.7 Comunicação de incidente (Res. CD/ANPD 15/2024, de 24/04/2024)

- **Quando comunicar:** quando o incidente puder afetar significativamente interesses e direitos fundamentais e
  envolver pelo menos um destes itens (art. 5º): dado sensível; dado de criança, adolescente ou idoso; dado
  financeiro; dado de autenticação; dado sob sigilo legal ou profissional; dados em larga escala.
- **Prazo para a ANPD:** **3 dias úteis** contados de quando o controlador soube que o incidente afetou dados
  pessoais (art. 6º). As informações podem ser complementadas em até 20 dias úteis (§3º). A comunicação tem
  conteúdo mínimo de 12 itens (§2º).
- **Titular:** também em 3 dias úteis, em linguagem simples e individualizada quando possível (art. 9º). Se não der
  para avisar um a um, o aviso fica publicado por pelo menos 3 meses (§3º).
- **Registro:** todo incidente é registrado, inclusive o que não foi comunicado, e o registro é guardado por **5
  anos** (art. 10).
- **Pequeno porte elegível:** os prazos dobram (art. 6º, §8º, e art. 9º, §6º).
  Fonte (para os cinco itens): Res. 15/2024 reproduzida em okai.com.br,
  https://okai.com.br/documento/2024-04-26/resolucao-cd-anpd-nº-15-de-24-de-abril-de-2024, lida em 19/10/2026.
  **[OFICIAL]** (reprodução do texto).

### 1.8 Sanções e dosimetria

- **Sanções do art. 52 da LGPD:** advertência; **multa simples de até 2% do faturamento** da PJ, grupo ou
  conglomerado no Brasil no último exercício, sem tributos, "limitada, no total, a R$ 50.000.000,00 por infração";
  multa diária; publicização; bloqueio; eliminação. As sanções mais duras (suspensão do banco de dados ou da
  atividade, proibição) só vêm depois de alguma das sanções dos incisos II a VI.
  Fonte: LGPD compilada (Planalto), lida em 19/10/2026. **[OFICIAL]**
- **Res. CD/ANPD 4/2023 (24/02/2023, DOU de 27/02/2023):**
  - **Gravidade:** a infração é leve, média ou grave. É **grave** quando envolve, entre outros fatores, dado
    sensível ou de criança, adolescente ou idoso, larga escala ou tratamento sem base legal.
  - **Dano:** graduado de 0 a 3.
  - **Agravantes:** de 5% a 90%.
  - **Atenuantes:** de 5% a 75%. A política de governança conta como atenuante.
  - **Pagamento:** em 20 dias úteis, em dobro para pequeno porte. Quem renuncia ao recurso tem desconto de 25%.
  Fonte: Cescon Barrieu, 28/02/2023,
  https://cesconbarrieu.com.br/anpd-publica-regulamento-de-dosimetria-e-aplicacao-de-sancoes-administrativas-resolucao-cdanpd-n-4/,
  lida em 19/10/2026. **[SECUNDÁRIA]**
- **Alíquotas do Apêndice I e valor da multa para quem não tem faturamento:** **[NÃO CONFIRMADO]**. Não li o
  Apêndice I.
- **Revisão em curso:**
  - Consulta pública da revisão da **Res. 1/2021** (regulamento de fiscalização e processo sancionador), que passa
    a cobrir LGPD, ECA Digital e Marco Civil, com medidas cautelares e multa diária de até R$ 50 milhões no total.
    Contribuições até **26/10/2026**.
  - Consulta pública da revisão da **Res. 4/2023** (dosimetria), de 15/10 a **30/11/2026**, com audiência em
    29/10/2026.
  Fontes: TeleSíntese, 09/09/2026, https://telesintese.com.br/anpd-traca-novas-regras-para-fiscalizacao-de-plataformas-digitais/;
  Atlas Público, outubro de 2026,
  https://atlaspublico.com.br/noticias/anpd-abre-consulta-publica-sobre-mudancas-no-regulamento-de-92522; as duas
  lidas em 19/10/2026. **[SECUNDÁRIA]**

### 1.9 Transferência internacional (Res. CD/ANPD 19/2024, de 23/08/2024)

- **O que é transferência:** é quando o agente transmite, compartilha ou dá acesso a dados para outro agente no
  exterior. A **coleta feita diretamente** por um agente estrangeiro não é transferência (art. 6º), mas segue a
  LGPD se cair no art. 3º da lei.
- **Mecanismos (art. 9º):** decisão de adequação; cláusulas-padrão contratuais (CPC); normas corporativas globais;
  cláusulas específicas; demais hipóteses do art. 33 da LGPD.
- **Como usar as CPC:** adoção **integral e sem alteração** do Anexo II (art. 16). Nenhuma outra cláusula do
  contrato pode contrariá-las.
- **Transparência:** o controlador publica no site um documento em português sobre a transferência (art. 17, §2º)
  e entrega a íntegra das cláusulas ao titular que pedir (art. 17).
- **Prazo de adequação:** **12 meses a partir da publicação** (art. 2º, parágrafo único). Pela data citada pelas
  fontes (23/08/2024), o prazo acabou por volta de **23/08/2025** e está vencido.
  Fonte (para os cinco itens): Res. 19/2024 reproduzida em okai.com.br,
  https://okai.com.br/documento/606f9421-9e8a-43fc-a6a5-9c2ee05e58fe, lida em 19/10/2026. **[OFICIAL]**
  (reprodução). A data do prazo também vem de Velloza Advogados, agosto de 2024,
  https://velloza.com.br/prazo-enxuto-para-adequacao-e-desafio-de-normas-sobre-transferencia-internacional-de-dados/,
  lida em 19/10/2026. **[SECUNDÁRIA]**
- **Primeira decisão de adequação:** a **União Europeia** e o EEE são reconhecidos como adequados pela Res.
  CD/ANPD 32/2026, de 26/01/2026 (DOU de 27/01/2026), com reavaliação em 4 anos. **Os EUA não têm adequação.**
  Por isso, mandar dados para Google (Gemini) e Anthropic (Claude) nos EUA exige CPC ou outra hipótese do art. 33.
  Fonte: legismap, https://legismap.com.br/leis-e-normas/resolucao-anpd-n-032-de-26-01-2026, lida em 19/10/2026.
  **[OFICIAL]** (reprodução do DOU)
- Se as CPC da ANPD já entram, de forma automática, nos termos de Google Cloud, Vercel, Supabase e Anthropic:
  **[NÃO CONFIRMADO]**. Não li os DPAs desses fornecedores. É preciso conferir caso a caso.

### 1.10 Registro das operações, RIPD e cookies

- **Registro:** controlador e operador mantêm registro das operações (art. 37), sobretudo quando a base é legítimo
  interesse. O pequeno porte pode usar o modelo simplificado (Res. 2/2022, art. 9º).
  Fonte: LGPD compilada (Planalto) e Res. 2/2022 (okai), lidas em 19/10/2026. **[OFICIAL]**
- **RIPD:** a ANPD pode exigir o relatório, inclusive quando há dado sensível (art. 38). O conteúdo mínimo é: tipos
  de dados, metodologia de coleta e de segurança, e análise das medidas de mitigação. **Ainda não há regulamento
  próprio do RIPD**: o tema segue na Agenda 2025-2026 e não aparece como aprovado.
  Fontes: LGPD compilada, **[OFICIAL]**; L&H Law, 13/07/2026 (link no item 1.4), **[SECUNDÁRIA]**; as duas lidas em
  19/10/2026.
- **Guia de cookies da ANPD (outubro de 2022):**
  - Botões de rejeitar e de gerenciar tão claros quanto o de aceitar, já na primeira camada.
  - Nada pré-marcado: cookie não necessário fica desligado até a pessoa consentir.
  - Categorias por finalidade.
  - Revogação simples.
  - Política em português.
  Fonte: Mattos Filho, outubro de 2022, https://www.mattosfilho.com.br/unico/anpd-guia-cookies-protecao-dados/,
  lida em 19/10/2026. **[SECUNDÁRIA]** (não abri o PDF do guia).

### 1.11 IA e dados pessoais na ANPD

- **Caso Meta (2024):** no início de julho de 2024, a ANPD suspendeu por medida preventiva o uso de dados de
  usuários brasileiros para treinar a IA da Meta, por "risco iminente de danos graves e irreparáveis". A suspensão
  caiu em **30/08/2024** com estas condições:
  - aviso a usuários por e-mail e no app;
  - formulário simples de oposição, aberto inclusive para não usuários;
  - início só 30 dias depois dos avisos;
  - **nenhum dado de contas de menores de 18 anos no treino** até a decisão final.
  Fonte: legismap (notícia de 30/08/2024),
  https://legismap.com.br/conteudos/artigos-e-noticias/meta-cumpre-exigencias-da-anpd-e-podera-retomar-com-restricoes-o-uso-de-dados-pessoais-para-treinamento-de-inteligencia-artificial,
  lida em 19/10/2026. **[SECUNDÁRIA]**
- **Tomada de subsídios sobre IA e art. 20:** teve 124 contribuições, e o resultado saiu em maio de 2025 (Nota
  Técnica 12/2025). Ainda **não há regulamento** da revisão de decisões automatizadas.
  Fonte: Leonardi Advogados, 2025,
  https://www.leonardi.adv.br/insights/anpd-divulga-os-resultados-da-tomada-de-subsidios-sobre-inteligencia-artificial-e-revisao-de-decisoes-automatizadas/,
  lida em 19/10/2026. **[SECUNDÁRIA]**
- **"IA e tecnologias emergentes" é um dos 4 temas prioritários de fiscalização em 2026-2027** (Res. CD/ANPD 30, de
  23/12/2025).
  Fonte: PDF da resolução no MJ (link no item 1.4), lido em 19/10/2026. **[OFICIAL]**
- O **sandbox regulatório de IA** da ANPD tem relatório parcial de 02/07/2026 e vai até dezembro de 2026.
  Fonte: L&H Law, 13/07/2026, lida em 19/10/2026. **[SECUNDÁRIA]**

### 1.12 Agenda regulatória e resoluções recentes

- **Agenda 2025-2026 (Res. CD/ANPD 23, de 09/12/2024):** tem 16 itens, entre eles direitos dos titulares, RIPD,
  crianças, biometria, segurança e padrões mínimos, IA, alto risco, anonimização, dados de saúde e consentimento.
  Fonte: legismap, https://legismap.com.br/conteudos/artigos-e-noticias/anpd-publica-agenda-regulatoria-2025-2026,
  lida em 19/10/2026. **[SECUNDÁRIA]**
- **Res. 31, de 22/12/2025:** alterou a agenda. Incluiu aferição de idade, escopo do ECA Digital para fornecedores
  de TI, revisão das Res. 1/2021 e 4/2023 e o processo normativo. Tirou "crianças" como item próprio.
  **Res. 30, de 23/12/2025:** aprovou o Mapa de Temas Prioritários 2026-2027, com quatro temas: direitos dos
  titulares; crianças e adolescentes no digital; Poder Público; IA e tecnologias emergentes.
  Fonte: notícia oficial da ANPD (link no item 1.3), lida em 19/10/2026. **[OFICIAL]**
- **Res. 32/2026 (UE adequada)** e **Res. 33, de 06/04/2026** (cargos e estrutura, de efeito interno).
  Fontes: legismap e DSpace MJ, https://dspace.mj.gov.br/handle/1/16955, lidos em 19/10/2026. **[OFICIAL]** (a Res.
  33 só pela ementa).
- **Agenda 2027-2028:** a tomada de subsídios foi aberta em 01/09/2026, com contribuições até 16/10/2026. Os temas
  citados são IA, biometria, crianças e direitos dos titulares.
  Fonte: Lefosse, setembro de 2026 (link no item 1.6), lida em 19/10/2026. **[SECUNDÁRIA]**
- **Guia de Transparência e Proteção de Dados:** consulta de 09/06 a 24/07/2026. A versão final não foi localizada:
  **[NÃO CONFIRMADO]**.
  Fonte: L&H Law, 13/07/2026. **[SECUNDÁRIA]**
- **Não achei nenhuma resolução nova da ANPD, de abril a outubro de 2026, com obrigação material para empresas**
  (fora a Res. 32). Busquei em legismap, okai e notícias. Pode haver ato que escapou: **[NÃO CONFIRMADO]**. Vale
  reconferir no DOU.

---

## 2. ECA Digital (Lei 15.211, de 17/09/2025)

- **Vigência:** está em vigor desde **17/03/2026**, pelo art. 41-A, incluído pela Lei 15.352/2026. Antes valia a
  regra da MP 1.319/2025 (seis meses depois da publicação), e essa MP foi revogada.
  Fonte: Lei 15.211 compilada, https://planalto.gov.br/ccivil_03/_ato2023-2026/2025/lei/l15211.htm, lida em
  19/10/2026. **[OFICIAL]**
- **Âmbito (art. 1º):** produtos e serviços de TI **direcionados** a crianças e adolescentes **ou de "acesso
  provável"** por eles, onde quer que sejam feitos ou operados. O acesso é provável quando há atratividade,
  facilidade de acesso ou risco significativo (parágrafo único).
  Fonte: idem. **[OFICIAL]**
- **Principais deveres, por artigo:**
  - **Art. 7º:** padrão mais protetivo por padrão.
  - **Art. 6º e art. 8º:** gestão de riscos e configurações contra uso compulsivo.
  - **Art. 9º:** impedir que menores de 18 anos acessem conteúdo **proibido**, com verificação confiável, "vedada a
    autodeclaração".
  - **Art. 12 (lojas de apps e sistemas operacionais):** aferir a idade de forma auditável, oferecer supervisão
    parental e enviar **sinal de idade por API** com o mínimo de dados. O download por criança ou adolescente exige
    consentimento parental, sem presumir autorização.
  - **Art. 13:** dado colhido para verificar idade serve só para isso.
  - **Art. 14:** quem recebe o sinal também mantém mecanismos próprios.
  - **Art. 16:** informar os riscos e fazer relatório de impacto se a autoridade pedir.
  - **Art. 17 e art. 18:** supervisão parental. As configurações-padrão no nível mais alto incluem limitar
    notificações e recompensas, restringir geolocalização e controlar recomendações (art. 17, §4º).
  - **Art. 22 e art. 26:** proibido perfilar menor para publicidade.
  - **Art. 20:** **proibidas caixas de recompensa** (loot boxes) em jogos direcionados ou de acesso provável.
  - **Art. 24 (redes sociais):** contas de **até 16 anos vinculadas a um responsável**.
  - **Art. 27:** remover e comunicar exploração e abuso, e guardar os dados pelo prazo do art. 15 do Marco Civil.
  - **Art. 28 a art. 30:** notificação e retirada sem ordem judicial em violação de direitos de criança, com recurso.
  - **Art. 31:** relatório semestral de transparência **só para quem tem mais de 1.000.000** de usuários nessa faixa.
  - **Art. 39:** **aplicação graduada** pelas funcionalidades, pelo número de usuários e pelo porte.
  - **Art. 40:** representante no Brasil.
  Fonte: Lei 15.211 compilada (Planalto), lida em 19/10/2026. **[OFICIAL]**
- **Sanções (art. 35):**
  - advertência com até 30 dias para corrigir;
  - **multa de até 10% do faturamento do grupo no Brasil**; sem faturamento, de **R$ 10 a R$ 1.000 por usuário
    cadastrado, limitada a R$ 50 milhões por infração**;
  - suspensão e proibição, estas **só pelo Judiciário** (§5º).
  As multas vão para o Fundo Nacional da Criança e do Adolescente por 5 anos (art. 36-A, da Lei 15.504, de
  15/09/2026).
  Fontes: Lei 15.211 compilada e Lei 15.504, https://planalto.gov.br/ccivil_03/_ato2023-2026/2026/lei/l15504.htm,
  lidas em 19/10/2026. **[OFICIAL]**
- **Quem fiscaliza:** a **ANPD**, autoridade administrativa autônoma do ECA Digital pelo Decreto 12.622/2025.
  Fonte: página ECA Digital da ANPD, lida em 19/10/2026. **[OFICIAL]**
- **Regulamentação:** o **Decreto 12.880, de 18/03/2026**, regulamenta a lei e cria a Política Nacional. Ele:
  - separa **aferição** de idade (verificar, estimar ou inferir a idade) de **verificação** (mais robusta);
  - presume acesso provável em categorias como redes sociais, lojas, sistemas operacionais, jogos, conteúdo adulto
    e **IA generativa**;
  - manda lojas e sistemas operacionais enviarem o sinal de idade de graça, sem data de nascimento exata.
  O **Decreto 12.882/2026** cria a triagem de notificações na Polícia Federal.
  Fontes: página da ANPD (decreto 12.880), **[OFICIAL]**; Mattos Filho, março de 2026,
  https://www.mattosfilho.com.br/en/unico/online-protections-minors-regulated/, **[SECUNDÁRIA]**; Data Privacy Brasil,
  18/06/2026, https://dataprivacy.com.br/escopo-e-afericao-de-idade-entenda-as-propostas-de-guias-da-anpd/,
  **[SECUNDÁRIA]**; todas lidas em 19/10/2026. Não abri o texto do Decreto 12.880 no Planalto, então os números de
  artigo do decreto ficam **[NÃO CONFIRMADO]**.
- **Guias da ANPD:**
  - "Orientações preliminares sobre mecanismos confiáveis de aferição de idade", de março de 2026.
  - Proposta de **Guia de Aferição de Idade**, de maio de 2026, com tomada de subsídios até 09/07/2026.
  - Guia "**Fornecedores de TI: escopo e obrigações gerais**", com contribuições até 15/06/2026.
  As propostas dizem que:
  - autodeclaração não é confiável, e só informar o CPF equivale a autodeclaração;
  - aviso etário nos termos de uso não afasta o acesso provável;
  - a estimativa facial deve ter uma "zona de incerteza";
  - a verificação por documento vale para alto risco, sem guardar cópia do documento.
  Fontes: página ECA Digital da ANPD, **[OFICIAL]**; Data Privacy Brasil, 18/06/2026, **[SECUNDÁRIA]**; as duas
  lidas em 19/10/2026.
- **Cronograma da ANPD:**
  - **Etapa I** (a partir de março de 2026): monitorar lojas e sistemas operacionais. Apple, Google e Microsoft
    entregam informações até julho.
  - **Etapa II** (a partir de agosto de 2026): orientações definitivas de aferição; adaptação de agosto a novembro;
    atualização dos regulamentos de fiscalização e sanção a partir de novembro de 2026.
  - **Etapa III:** **fiscalização a partir de janeiro de 2027**.
  Para a diretoria da ANPD, "a lei já está em vigor": quem se adequa recebe orientação, e quem age de má-fé pode ser
  punido quando o regulamento sair.
  Fontes: página ECA Digital da ANPD, **[OFICIAL]**; Agência Brasil, 20/03/2026,
  https://agenciabrasil.ebc.com.br/direitos-humanos/noticia/2026-03/cronograma-preve-fiscalizacao-efetiva-do-eca-digital-pela-anpd-em-2027,
  **[SECUNDÁRIA]**; as duas lidas em 19/10/2026.
- **O guia definitivo de aferição de idade foi publicado?** **[NÃO CONFIRMADO]**. Em 19/10/2026, a página da ANPD
  ainda mostra a proposta "em atualização", e não achei notícia da versão final.
- **Projetos que mexem no ECA Digital:** o PL 5.271/2026 proíbe redes sociais para menores de 16 anos, e o PL
  5.349/2026 trata de "companheiros de IA". Os dois estão no início da tramitação.
  Fonte: Lefosse, setembro de 2026, lida em 19/10/2026. **[SECUNDÁRIA]**

---

## 3. Marco Civil da Internet (Lei 12.965/2014) e Decreto 8.771/2016

- **Guarda de registros:**
  - **Conexão:** 1 ano, a cargo do administrador de sistema autônomo (art. 13).
  - **Acesso a aplicações:** **6 meses**, em sigilo e ambiente seguro (art. 15). Vale para o provedor que é PJ e
    atua de forma organizada, profissional e com fins econômicos. Os registros só são entregues com ordem judicial.
  - **Vedações:** é proibido guardar registros de acesso a outras aplicações sem consentimento, e dados excessivos
    para a finalidade (art. 16).
  - **Consentimento:** expresso e destacado (art. 7º, IX). O usuário pode pedir a exclusão definitiva ao fim da
    relação (art. 7º, X).
  - **Neutralidade:** isonomia de pacotes (art. 9º).
  - **Sanções do art. 12:** até 10% do faturamento no Brasil.
  Fonte (para os seis itens): Lei 12.965, https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2014/lei/l12965.htm,
  lida em 19/10/2026. **[OFICIAL]**
- **STF, Temas 987 e 533 (RE 1.037.396 e RE 1.057.258):** em **26/06/2025**, o STF declarou o art. 19
  **parcialmente inconstitucional** e fixou uma tese, com efeitos prospectivos. Os **embargos foram julgados em
  10/06 e 17/06/2026**, por unanimidade, com trânsito em julgado. A ata saiu em 18/06/2026.
  Fontes: STF Notícias, 09/06/2026,
  https://noticias.stf.jus.br/postsnoticias/stf-vai-analisar-recursos-contra-tese-fixada-no-julgamento-do-marco-civil-da-internet/,
  **[OFICIAL]**; Teletime, 17/06/2026, https://teletime.com.br/17/06/2026/stf-conteudos-marco-civil-internet/,
  **[SECUNDÁRIA]**; todas lidas em 19/10/2026. Não li o acórdão nem o texto integral da tese.
- **Tese depois dos embargos:**
  - **Regra geral:** enquanto não houver lei nova, o provedor responde pelo conteúdo ilícito de terceiro se não o
    retirar **depois de uma notificação extrajudicial** (regime do art. 21). A exceção é haver "dúvida razoável",
    sustentada por análise diligente e documentada.
  - **Crimes e ilícitos civis contra a honra:** continuam no art. 19 (ordem judicial), mas a remoção por
    notificação continua possível.
  - **Anúncios, impulsionamento pago e redes artificiais:** presunção **relativa** de culpa, mesmo sem notificação.
    O provedor se livra se provar que agiu com diligência e em tempo razoável.
  - **Dever de cuidado:** responsabilidade por **falha sistêmica** diante da circulação massiva de conteúdos graves
    de uma lista fechada (golpe de Estado, terrorismo, induzimento a suicídio ou automutilação, discriminação,
    crimes contra a mulher e contra criança).
  - **Continuam no art. 19:** e-mail, reuniões fechadas e mensageria privada (comunicação interpessoal), e
    provedores "sem interferência no fluxo comunicativo".
  - **Marketplace:** responde pelo CDC.
  - **Prazo:** **60 dias** para se adequar, contados da ata dos embargos.
  Fontes: Mattos Filho, junho de 2026, https://www.mattosfilho.com.br/unico/stf-atualiza-teses-fixadas/; Teletime,
  17/06/2026; Gomes Altimari, 24/06/2026,
  https://gomesaltimari.com.br/stf-conclui-o-julgamento-do-tema-987-e-fecha-os-pontos-pendentes-o-que-a-tese-definitiva-muda-para-as-empresas-que-operam-no-ambiente-digital/;
  todas lidas em 19/10/2026. **[SECUNDÁRIA]**. O texto literal da tese e o prazo de 60 dias valerem para todos ou
  só para quem tem mais de 1 milhão de usuários ficam **[NÃO CONFIRMADO]**: o voto do relator falava em mais de 1
  milhão de usuários, as fontes posteriores divergem, e uma delas diz que o corte é só parâmetro de regulamentação.
- **Decretos 12.975 e 12.976, de 20/05/2026** (DOU de 21/05/2026), **em vigor desde 20/07/2026**: atualizam o
  Decreto 8.771/2016. O 12.975 traz:
  - **Art. 15-A:** guarda da **porta lógica de origem** sem requisição prévia.
  - **Art. 16-A:** sede e representante legal no Brasil; **canal permanente de denúncia** de fácil acesso; medidas
    contra redes artificiais.
  - **Art. 16-B:** dever de cuidado, com responsabilidade por falha sistêmica.
  - **Art. 16-C:** gestão de riscos sistêmicos.
  - **Art. 16-D e art. 16-E:** a notificação tem requisitos mínimos e passa por **devido processo**: confirmar o
    recebimento, decidir com fundamento, avisar notificante e autor, e abrir contestação.
  - **Art. 16-F:** coibir notificação abusiva.
  - **Art. 16-G:** **remover conteúdo que configure crime** (fora a honra) depois da notificação, ou manter com
    fundamento se houver dúvida razoável.
  - **Art. 16-K a art. 16-M:** anúncios. Os dados de cada anúncio são guardados por 1 ano.
  - **Art. 16-O:** exceções (e-mail, mensageria, grupo fechado).
  - **Art. 16-P:** a autoridade pode fixar **exigências diferentes pelo porte econômico**, pelo grau de interferência
    e pelo risco.
  - **Art. 19-A:** a ANPD fiscaliza.
  - **Art. 20-A:** os termos de uso cobrem notificação, devido processo e **relatório anual de transparência**.
  O Decreto 12.976 (proteção de mulheres) fixa prazos de retirada de **2 horas** para conteúdo íntimo não
  consentido, 6 horas para conteúdo manifestamente ilegal contra mulheres e 24 horas para violência digital.
  Fontes: página "Marco Civil da Internet" da ANPD, lida em 19/10/2026, **[OFICIAL]**; texto compilado do Decreto
  8.771 em vademecumprevidenciario.com.br, https://www.vademecumprevidenciario.com.br/legislacao/htm/dec_00087712016,
  lido em 19/10/2026, **[SECUNDÁRIA]** (reproduz a norma; não abri o Planalto); BMA, maio de 2026,
  https://www.bmalaw.com.br/conteudo/direito-digital-protecao-de-dados-e-cybersecurity/informativos-e-newsletters/novas-regras-do-marco-civil-da-internet-entram-em-vigor-e-ampliam-deveres-de-plataformas-digitais,
  lido em 19/10/2026, **[SECUNDÁRIA]**.
- **Fiscalização da ANPD:** é sistêmica. Olha mecanismos e governança, não posts isolados. As denúncias vão pelo
  gov.br ("Denúncia Marco Civil"). Desde agosto de 2026, a ANPD monitora 22 agentes. Houve tomada de subsídios até
  17/08/2026, que pergunta, entre outras coisas, como tratar o **pequeno provedor** de forma diferente. Ainda não há
  critério definido. A fiscalização permanente começa em 2027.
  Fontes: notícia da ANPD sobre a página de denúncias,
  https://www.gov.br/anpd/pt-br/assuntos/noticias/anpd-lanca-pagina-especifica-para-denuncias-de-infracoes-aos-novos-decretos-do-marco-civil-da-internet,
  **[OFICIAL]**; Data Privacy Brasil, https://dataprivacy.com.br/as-novas-regras-do-marco-civil-e-o-papel-da-anpd-entenda-a-tomada-de-subsidios-da-anpd/,
  **[SECUNDÁRIA]**; as duas lidas em 19/10/2026.
- Há **projetos de decreto legislativo para sustar o Decreto 12.975** (PDL 398/2026 e PDL 460/2026). Achei os
  projetos na busca, mas não li o andamento: **[NÃO CONFIRMADO]**.
- **Segurança no Decreto 8.771 (art. 13, texto original):** controle estrito de acesso, autenticação dupla,
  inventário de acessos, criptografia e minimização, com exclusão ao fim da finalidade.
  Fonte: texto compilado (vademecum, link acima), lido em 19/10/2026. **[SECUNDÁRIA]**

---

## 4. Inteligência artificial

- **PL 2.338/2023:** foi aprovado no Senado em 10/12/2024 e chegou à Câmara em 17/03/2025. A comissão especial foi
  instalada com relator **Aguinaldo Ribeiro (PP-PB)**, designado em 20/05/2025. **Situação em 19/10/2026:
  "Aguardando Parecer do(a) Relator(a)"**, com 37 projetos apensados. Em 2026 só houve apensações; não houve parecer
  nem votação.
  Fonte: ficha de tramitação da Câmara,
  https://www.camara.leg.br/proposicoesWeb/fichadetramitacao?idProposicao=2487262, lida em 19/10/2026. **[OFICIAL]**
- **Previsões que falharam:** votar em maio, junho e "até o fim do semestre". Em 24/08/2026, o relator disse que a
  votação fica para **depois das eleições de outubro de 2026**. Se a Câmara mudar o texto, ele **volta ao Senado**.
  Fontes: Teletime, 28/05/2026, https://teletime.com.br/28/05/2026/motta-votacao-pl-da-ia-junho/; ANTI/HYPE,
  07/09/2026, https://antihype.com.br/c/ia/marco-legal-ia-brasil-adiado-eleicoes/; as duas lidas em 19/10/2026.
  **[SECUNDÁRIA]**
- **Regras de IA em vigor hoje:** não há lei geral. Valem a LGPD (arts. 6º, 7º, 11 e 20), o CDC, o ECA Digital e as
  normas de conselhos profissionais:
  - **CFM, Resolução 2.454/2026** (DOU de 27/02/2026), **obrigatória desde 26/08/2026**. A IA é apoio: a decisão é
    do médico. O paciente é informado quando a IA tem papel relevante e pode recusar. O uso fica no prontuário. É
    proibido comunicar diagnóstico por IA sem mediação humana. Instituições classificam o risco (baixo, médio,
    alto, inaceitável) e quem tem IA própria cria uma comissão.
    Fonte: portal do CFM,
    https://portal.cfm.org.br/noticias/regras-sobre-uso-da-ia-na-medicina-entram-em-vigor-no-dia-26-de-agosto/,
    lida em 19/10/2026. **[OFICIAL]**
  - **CFP, posicionamento sobre IA (03/07/2025):** a IA não substitui o psicólogo; consentimento livre e informado
    antes de tratar dados psicológicos com IA; transcrição de sessão só com supervisão crítica; alerta contra
    chatbots que oferecem terapia sem mediação humana. **Não é resolução.**
    Fonte: site do CFP,
    https://site.cfp.org.br/cfp-divulga-posicionamento-sobre-inteligencia-artificial-no-contexto-da-pratica-psicologica/,
    lida em 19/10/2026. **[OFICIAL]**
- **Decisões automatizadas (art. 20 da LGPD):** o direito de revisão e de explicação já vale. A regulamentação da
  ANPD ainda não saiu (ver 1.11).
  Fonte: LGPD compilada. **[OFICIAL]**

---

## 5. Segurança da informação

- **LGPD:**
  - **Art. 46:** medidas técnicas e administrativas desde a concepção do produto. A ANPD pode fixar padrões mínimos.
  - **Art. 47:** o dever de segurança continua depois do fim do tratamento.
  - **Art. 48:** comunicar o incidente relevante (ver 1.7).
  - **Art. 49:** sistemas dentro de requisitos de segurança e boas práticas.
  Fonte: LGPD compilada (Planalto), lida em 19/10/2026. **[OFICIAL]**
- **Padrão mínimo de segurança da ANPD:** ainda **não existe**. O tema "medidas de segurança, incluindo padrões
  técnicos mínimos" está na Agenda 2025-2026, sem ato aprovado.
  Fonte: legismap (agenda), lida em 19/10/2026. **[SECUNDÁRIA]**
- **Guia de segurança para agente de pequeno porte (04/10/2021):** tem medidas administrativas (conscientização e
  treinamento, contratos com operadores) e técnicas (controle de acesso e outras), mais um checklist.
  Fonte: BMA, 06/10/2021,
  https://www.bmalaw.com.br/conteudo/direito-digital-protecao-de-dados-e-cybersecurity/artigos-e-noticias/anpd-publica-guia-de-seguranca-da-informacao-para-agentes-de-tratamento-de-pequeno-porte/pdf,
  lida em 19/10/2026. **[SECUNDÁRIA]**. O PDF da ANPD não abriu, só os metadados, então a lista completa de medidas
  fica **[NÃO CONFIRMADO]**.
- **Lei 12.737/2012 (Carolina Dieckmann, 30/11/2012):** criou o crime de invasão de dispositivo informático (art.
  154-A do Código Penal) e o art. 154-B, e alterou os arts. 266 e 298.
  Fonte: Planalto, https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2012/lei/l12737.htm, lida em 19/10/2026.
  **[OFICIAL]**
- **Lei 14.155/2021 (27/05/2021):** endureceu a invasão de dispositivo (reclusão de 1 a 4 anos) e criou o furto
  mediante fraude eletrônica (art. 155, §4º-B) e a fraude eletrônica (art. 171, §2º-A), com pena de 4 a 8 anos.
  Fonte: Planalto, https://www.planalto.gov.br/ccivil_03/_ato2019-2022/2021/lei/L14155.htm, lida em 19/10/2026.
  **[OFICIAL]**
- **Novidade: Lei 15.397, de 30/04/2026** (DOU de 04/05/2026). Leva a interrupção de serviço informático ou
  telemático (art. 266) a reclusão de 2 a 4 anos e mexe nas penas de furto e de fraude eletrônica. Pela leitura, o
  §4º-B do art. 155 vai a 4 a 10 anos. Também inclui a cessão de "conta laranja" (art. 171, §2º, VII).
  Fonte: Planalto, https://planalto.gov.br/ccivil_03/_ato2023-2026/2026/lei/L15397.htm, lida em 19/10/2026.
  **[OFICIAL]**. A pena exata do novo §4º-B foi lida por resumo automático: **[NÃO CONFIRMADO]** até conferir o
  texto.

---

## 6. Saúde digital

- **Dado de saúde em app:** é dado sensível (art. 5º, II, e art. 11 da LGPD). A base "tutela da saúde" só serve
  quando o tratamento é feito **por profissional ou serviço de saúde**. Num app de bem-estar operado por empresa de
  tecnologia, a base mais segura é o **consentimento específico e destacado**, ou a tutela da saúde quando quem
  trata é o nutricionista ou o psicólogo e o app atua como operador. Esta é a minha leitura do texto legal.
  Fonte: LGPD compilada. **[OFICIAL]** (texto); a aplicação é análise minha.
- **Vazamento e indenização:** o STJ decidiu que vazamento de dado comum **não gera dano moral presumido** (AREsp
  2.130.619/SP, 2ª Turma, relator Francisco Falcão, julgado em 07/03/2023). Segundo o comentário lido, o raciocínio
  muda para dado sensível: saúde poderia gerar dano presumido.
  Fonte: Dizer o Direito, março de 2023,
  https://www.dizerodireito.com.br/2023/03/o-vazamento-de-dados-pessoais-nao-gera.html, lida em 19/10/2026.
  **[SECUNDÁRIA]** (não li o acórdão).
- **Prontuário eletrônico (Lei 13.787, de 27/12/2018):**
  - garantir integridade, autenticidade e confidencialidade, com certificado ICP-Brasil "ou outro padrão legalmente
    aceito" (art. 2º);
  - proteger contra acesso não autorizado (art. 4º);
  - **guarda mínima de 20 anos** a partir do último registro (art. 6º);
  - a LGPD se aplica (art. 1º).
  Fonte: Planalto, https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/L13787.htm, lida em 19/10/2026.
  **[OFICIAL]**
- **Telessaúde (Lei 14.510, de 27/12/2022):** incluiu os arts. 26-A a 26-H na Lei 8.080. A lei:
  - vale para todas as profissões de saúde;
  - exige **consentimento livre e esclarecido** do paciente ou do representante;
  - garante o direito de recusa com atendimento presencial;
  - manda observar Marco Civil, LGPD, CDC e a Lei do prontuário;
  - deixa a ética da telessaúde com cada conselho;
  - dispensa a inscrição secundária;
  - exige que empresas intermediadoras de **médicos** se registrem no CRM, com diretor técnico.
  Fonte: Planalto, https://www.planalto.gov.br/ccivil_03/_ato2019-2022/2022/lei/L14510.htm, lida em 19/10/2026.
  **[OFICIAL]**
- **CFM, Resolução 2.314/2022** (20/04/2022, DOU de 05/05/2022), sobre telemedicina:
  - prontuário em sistema de registro eletrônico de saúde (SRES) com nível de segurança **NGS2** (ICP-Brasil) ou
    padrão aceito;
  - consentimento guardado no SRES;
  - documentos com assinatura digital ICP-Brasil;
  - **empresas de telemedicina e de armazenamento sediadas no Brasil**, registradas no CRM e com diretor técnico
    médico (art. 17).
  Só se aplica se um produto envolver médico. Hoje não se aplica ao Zelo nem ao LifeFit.
  Fonte: CFM, https://sistemas.cfm.org.br/normas/arquivos/resolucoes/BR/2022/2314_2022.pdf, lida em 19/10/2026.
  **[OFICIAL]**
- **Psicologia online: a Resolução CFP 9, de 18/07/2024** (DOU de 30/07/2024, em vigor 30 dias depois) **revogou a
  Resolução CFP 11/2018** e a 04/2020 (art. 9º). Ela:
  - deixa a escolha da plataforma com a psicóloga, que avalia sigilo e privacidade e **informa ao cliente quais
    recursos tecnológicos garantem o sigilo** (art. 3º, art. 4º e art. 7º, parágrafo único);
  - manda verificar a faixa etária (art. 4º, VIII, c);
  - exige meios para lidar com urgência e emergência (art. 4º, VI);
  - pede atendimento presencial ou rede de proteção em casos de risco ou violência (art. 5º);
  - exige registro documental (art. 5º, §2º, e art. 8º);
  - dispensa inscrição secundária (art. 6º, §1º).
  Fonte: PDF da Res. CFP 9/2024 em abmes.org.br,
  https://abmes.org.br/arquivos/legislacoes/Resolucao-cfp-009-2024-07-18.pdf, lido em 19/10/2026. **[OFICIAL]**
  (reprodução). Se o cadastro **e-Psi** continua obrigatório e se há regra própria de autorização dos responsáveis
  para menor online: **[NÃO CONFIRMADO]**, porque o texto lido não menciona nenhum dos dois.
- **Registro documental do psicólogo (Res. CFP 1/2009):** registro obrigatório e sigiloso; guarda mínima de **5
  anos** (art. 4º); acesso integral do usuário ou do representante ao prontuário (art. 6º).
  Fonte: LegisWeb, https://www.legisweb.com.br/legislacao/?id=112145, lida em 19/10/2026. **[SECUNDÁRIA]**
  (reprodução). Atenção: a Lei 13.787 fala em 20 anos para prontuário de paciente. A convivência dos dois prazos para
  psicólogo não foi pesquisada: **[NÃO CONFIRMADO]**.
- **Nutrição online: a Resolução CFN 760, de 22/10/2023**, regulamenta a telenutrição. O Manual Prático de
  Telenutrição do CFN (revisão de setembro de 2026) pede:
  - **cadastro no e-Nutricionista** antes de atender;
  - TCLE guardado;
  - não gravar sessão com dado sensível;
  - prontuário completo;
  - plataforma segura e criptografada;
  - prescrição datada e assinada digitalmente, de preferência com assinatura avançada ou qualificada;
  - **autorização do responsável** para menor de 16 anos desacompanhado.
  Fonte: CFN, https://cfn.org.br/wp-content/uploads/2026/09/Manual-Pratico-de-Telenutricao-CFN-2024-rev.2026.pdf,
  lido em 19/10/2026. **[OFICIAL]** (manual do órgão; não li a Res. 760 em si).
- **Quando um app vira dispositivo médico (ANVISA, RDC 657/2022,** DOU de 30/03/2022, em vigor desde 01/07/2022):
  - SaMD é o software que se encaixa na definição de dispositivo médico (art. 2º, VII), inclusive app e SaaS.
  - **Não se aplica** (art. 1º, §2º) a software de **bem-estar**, de gestão administrativa ou financeira de serviço
    de saúde, ou que processa dados demográficos e epidemiológicos **sem finalidade clínica** diagnóstica ou
    terapêutica.
  - As classes I e II exigem notificação. As classes III e IV exigem registro, com cibersegurança e avaliação
    clínica. Valem as normas IEC 62304, IEC 62366 e ISO 14971.
  - Na dúvida, há formulário de enquadramento (art. 19).
  Fonte: ANVISA, https://antigo.anvisa.gov.br/documents/10181/5141677/RDC_657_2022_COMP.pdf/d2da154d-bd76-40ba-87ee-3d9baadb5dd3,
  lido em 19/10/2026. **[OFICIAL]**. A RDC cita as regras de classificação da RDC 185/2001 "ou regulamentos
  posteriores". Que hoje valha a RDC 751/2022: **[NÃO CONFIRMADO]** nesta pesquisa. Também achei um voto da ANVISA
  de 2026 (CD 440/2026) cujo assunto não consegui ler.

---

## Consequências práticas para os apps e SaaS do Matheus

**Comum a todos os produtos**

1. **Encarregado:**
   - Se a empresa **não** for de pequeno porte elegível, nomear o encarregado por ato escrito e publicar nome e
     contato no site.
   - Se for elegível, manter pelo menos um canal com o titular.
   - LifeFit e Zelo tratam dado sensível, em escala, de criança e de adolescente. Isso cumpre o critério específico
     de alto risco. Se também afetarem direitos fundamentais de forma significativa, **perdem os benefícios** do
     pequeno porte (Res. 2/2022, art. 3º e art. 4º). **Tratar LifeFit e Zelo como alto risco.**
2. **Registro de operações e RIPD:** manter o registro do art. 37 por produto. Fazer RIPD para LifeFit e Zelo, já
   que há dado sensível e menores, e também para o uso de LLM.
3. **Transferência internacional:**
   - Gemini e Claude nos EUA, e qualquer subprocessador fora do país, exigem as **cláusulas-padrão da Res. 19/2024
     sem alteração**. O prazo terminou em agosto de 2025.
   - Publicar uma página em português sobre a transferência (art. 17, §2º).
   - Supabase em sa-east-1 e Vercel em gru1 hospedam no Brasil. Mesmo assim, conferir se há acesso de suporte a
     partir dos EUA nos DPAs.
4. **Incidente:**
   - Plano escrito para avisar a ANPD e os titulares em **3 dias úteis** (6 se for pequeno porte elegível).
   - Registro de todo incidente por **5 anos**.
   - Modelo pronto com os 12 itens do art. 6º, §2º.
5. **Direitos do titular:** tela ou fluxo para acesso, correção, exclusão e portabilidade, com resposta completa em
   até **15 dias** e exportação dos dados.
6. **Marco Civil:**
   - Guardar **por 6 meses** os logs de acesso (IP, data e hora em UTC e, quando for o caso, porta lógica), em
     sigilo, e entregar só com ordem judicial.
   - Não guardar dados além da finalidade.
7. **Cookies e analytics:** banner com "rejeitar" na primeira camada e nada pré-marcado nos sites públicos (Linktor,
   páginas de venda).
8. **Segurança (art. 46):** MFA para a equipe, controle de acesso (o RLS ajuda), criptografia, inventário de
   acessos (art. 13 do Decreto 8.771), backup e política de segurança escrita, mesmo simplificada.
9. **LLMs (Gemini e Claude):**
   - Retirar identificadores antes do envio, como o LifeFit já faz.
   - Contratar planos que **não treinam com os dados**.
   - Informar na política de privacidade.
   - Avaliar o art. 20 sempre que a IA decidir algo sozinha.
   - O caso Meta mostra que a ANPD exige transparência, oposição fácil e **exclusão de menores** do treino.

**LifeFit**

10. **Base legal:** o dado de saúde (prato, peso, dor, humor) pede **consentimento específico e destacado** por
    finalidade. Quando quem trata é a nutricionista ou o personal dentro do serviço, avaliar a "tutela da saúde".
    Rota de GPS e foto também entram no consentimento.
11. **Menores:**
    - Criança precisa do **consentimento de um dos pais** (art. 14, §1º), com esforço razoável de verificação.
    - Adolescente: qualquer base, desde que prevaleça o melhor interesse (Enunciado 1/2023).
    - Como o LifeFit aceita menores, **entra no ECA Digital**, e a aplicação é graduada pelo porte e pelas funções
      (art. 39). Precisa de:
      - padrão mais protetivo (art. 7º);
      - **supervisão parental** viável (art. 17 e art. 18);
      - **notificações e recompensas limitadas por padrão para menores** (art. 17, §4º), o que conversa com a
        gamificação do LUDO;
      - **geolocalização restrita por padrão** (a rota da corrida fica desligada para menor);
      - nada de perfilamento para publicidade;
      - nada de loot box;
      - canal de notificação de violação de direitos (art. 28 a art. 30).
    - Antes de janeiro de 2027, acompanhar o guia definitivo de aferição de idade. Autodeclaração e CPF sozinhos não
      bastam onde a idade for decisiva.
12. **Comunidade e receitas:** com o Tema 987 e o Decreto 12.975, conteúdo de usuário pede:
    - **canal de denúncia** permanente;
    - **devido processo**: aviso ao autor, motivo e contestação;
    - remoção do conteúdo criminoso depois da notificação;
    - termos de uso que descrevam o sistema de notificações.
    O robô de moderação e a escada de punições já cobrem boa parte. Falta conferir: registro das decisões, aviso
    fundamentado e relatório anual de transparência (art. 20-A). O LifeFit provavelmente é "pequeno provedor" (art.
    16-P), mas o critério ainda não foi definido.
13. **ANVISA:** enquanto o LifeFit for **bem-estar** e acompanhamento sem diagnóstico ou tratamento automático, fica
    fora da RDC 657. Se a IA passar a sugerir diagnóstico, dose ou terapia, pedir enquadramento à ANVISA.
14. **Nutricionista:** o app deve permitir o que a CFN 760 e o manual pedem: TCLE, prontuário, prescrição assinada
    digitalmente, nada de gravação e autorização do responsável para menor de 16 anos.

**Zelo**

15. Prontuário psicológico é dado sensível e sob **sigilo profissional**:
    - criptografia em repouso e em trânsito;
    - acesso só da psicóloga;
    - registro de quem acessou o quê;
    - guarda de **pelo menos 5 anos** (CFP 1/2009), avaliando os 20 anos da Lei 13.787;
    - exportação para o paciente e o representante.
    O Zelo é **operador**; a psicóloga é a controladora. Isso pede um contrato de operador (DPA) com cada
    profissional.
16. **Videochamada e chat:** a psicóloga precisa saber "quais recursos garantem o sigilo" (CFP 9/2024, art. 7º,
    parágrafo único). Publicar uma página técnica de segurança.
17. **Claude API no Zelo:** dado clínico enviado aos EUA. Exige:
    - cláusulas-padrão;
    - modo sem retenção ou sem treino;
    - consentimento livre e informado do paciente antes de usar IA em dado psicológico (posicionamento do CFP);
    - a IA nunca decide nem fala com o paciente como terapeuta.
18. **Menores via responsável:** consentimento parental para criança (art. 14, §1º) e verificação da faixa etária
    (CFP 9/2024). Se houver acesso de menores ao app, aplicar o ECA Digital (art. 39, graduado).
19. **Cobrança Pix/Asaas:** dado financeiro conta como critério de incidente relevante (Res. 15/2024, art. 5º, III).

**ERP com NF-e, Linktor e Central de Lojas**

20. O ERP e a Central de Lojas tratam dados de clientes de terceiros como **operador**: precisam de DPA com o lojista.
    No ERP, a base para a NF-e é a obrigação legal (art. 7º, II).
21. **Linktor:** páginas de imóveis com dados de corretores e leads. Precisa de consentimento ou legítimo interesse
    para os leads, cookies conforme o guia e retirada de anúncio ilícito ou enganoso mediante notificação (Decreto
    12.975, art. 16-N, se houver anúncio pago).

---

## O que muda rápido (reconferir)

- **PL 2.338/2023 (IA):** a votação na Câmara ficou para depois das eleições (o 2º turno é em 25/10/2026). Se o texto
  mudar, volta ao Senado. Conferir a ficha da Câmara a cada mês.
- **Guia definitivo de aferição de idade da ANPD** (previsto desde agosto de 2026, ainda não visto) e **guia de
  escopo dos fornecedores de TI** do ECA Digital.
- **Revisão da Res. 1/2021** (fiscalização; consulta até 26/10/2026) e da **Res. 4/2023** (dosimetria; consulta até
  30/11/2026). Na prática, as sanções do ECA Digital e do Marco Civil dependem delas, com previsão de novembro e
  dezembro de 2026.
- **Fiscalização do ECA Digital e do Marco Civil a partir de janeiro de 2027.**
- **Critério de "pequeno provedor"** (art. 16-P do Decreto 8.771) e eventual regulamento da ANPD. Os PDLs 398 e 460
  de 2026 tentam sustar o Decreto 12.975.
- **Texto literal da tese do Tema 987** depois dos embargos (acórdão) e se o prazo de 60 dias tem corte por número
  de usuários.
- **Agenda Regulatória 2027-2028** (subsídios até 16/10/2026): IA, biometria, crianças e direitos dos titulares.
- **Regulamentos ainda pendentes na ANPD:** direitos dos titulares, RIPD, dados de saúde, segurança mínima, IA e art.
  20. Nenhum aprovado até 19/10/2026.
- **Novas adequações internacionais** (até agora só a UE) e eventuais mudanças nas cláusulas-padrão.
- **Projetos que alteram o ECA Digital:** PL 5.271/2026 (menores de 16 anos fora das redes sociais) e PL 5.349/2026
  (companheiros de IA).
- **Portaria 16/2021 virando resolução** (processo normativo da ANPD; consulta até 23/11/2026).
- **Conselhos profissionais:** CFP (resolução sobre IA, prometida no posicionamento de 2025), CFN (revisão do manual
  em setembro de 2026) e ANVISA (revisão de SaMD e IA, voto CD 440/2026 não lido).
