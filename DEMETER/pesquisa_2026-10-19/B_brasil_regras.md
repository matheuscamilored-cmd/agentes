# B · Regras e diretrizes no Brasil para um agente de IA de nutrição comportamental (LifeFit)

Pesquisa feita em 2026-10-19 (data de acesso de todos os links). Etiquetas:
- **[OFICIAL]**: lido no site do órgão (ou cópia integral do DOU/da norma hospedada por órgão público, indicada como "cópia oficial").
- **[SECUNDÁRIA]**: lido em terceiros (escritório, imprensa, revista, site de legislação).
- **[NÃO CONFIRMADO]**: não abri a fonte, ou ela não carregou; vem de conhecimento prévio.

Nenhum número de norma foi inventado; onde não confirmei, está dito.

---

## Resumo para o produto (o que muda no agente)

1. **Prescrever dieta, fazer diagnóstico nutricional e planejar dieta para doente é privativo do nutricionista** (Lei 8.234/1991, art. 3º, VII e VIII). O agente pode educar, acolher, lembrar e repetir o plano que a nutricionista definiu; não pode montar cardápio, calcular VET ou metas individuais por conta própria, nem "diagnosticar".
2. **O Código de Ética que vale hoje é a Res. CFN 599/2018.** O novo (Res. CFN 856/2026, com capítulo de IA) foi publicado, mas teve a vacância prorrogada: **só passa a valer em 23/01/2027** e ainda pode mudar (consulta pública em maio-junho de 2026). Vale já desenhar o app pelo novo: IA como apoio, nunca substituta; validação pelo nutricionista; aviso de uso de IA; nada de resultado/"antes e depois", nem gerado por IA.
3. **Telenutrição:** Res. CFN 760/2023 (revogou a 666/2020). Exige cadastro e-Nutricionista para quem atende remoto.
4. **Dado de saúde é sensível (LGPD art. 5º II, art. 11);** criança só com consentimento de um dos pais (art. 14 §1º).
5. **ECA Digital (Lei 15.211/2025) vale desde 17/03/2026**, regulamentado pelo Decreto 12.880/2026, fiscalizado pela ANPD (fiscalização prevista a partir de jan/2027). Se o app for de "acesso provável" por menores: configuração mais protetiva por padrão, evitar uso compulsivo, sem perfilamento para publicidade, sem caixas de recompensa (loot boxes), supervisão parental.
6. **Marco legal de IA (PL 2338/2023) não é lei**: aprovado no Senado (dez/2024), parado na Comissão Especial da Câmara aguardando parecer (última movimentação oficial 02/09/2026).
7. **Linguagem:** ABESO/SBP recomendam "pessoa com obesidade" e evitar "obeso", "obesidade mórbida", "emagrecedores".
8. **Lição Tessa/NEDA (2023):** chatbot de TA ganhou IA generativa e passou a dar meta de déficit calórico. Regra para o LifeFit: resposta sensível vem de regra, não de geração livre; quem tem TA nunca recebe números.

---

## 1. Atos privativos do nutricionista

### 1.1 Lei nº 8.234, de 17/09/1991 [OFICIAL]
Link: https://planalto.gov.br/ccivil_03/LEIS/1989_1994/L8234.htm (acesso 2026-10-19)

**Art. 3º — "São atividades privativas dos nutricionistas:"**
- I – direção, coordenação e supervisão de cursos de graduação em nutrição;
- II – planejamento, organização, direção, supervisão e avaliação de serviços de alimentação e nutrição;
- III – planejamento, coordenação, supervisão e avaliação de estudos dietéticos;
- IV – ensino das matérias profissionais dos cursos de graduação em nutrição;
- V – ensino das disciplinas de nutrição e alimentação nos cursos de graduação da área de saúde e outras afins;
- VI – auditoria, consultoria e assessoria em nutrição e dietética;
- **VII – "assistência e educação nutricional a coletividades ou indivíduos, sadios ou enfermos, em instituições públicas e privadas e em consultório de nutrição e dietética";**
- **VIII – "assistência dietoterápica hospitalar, ambulatorial e a nível de consultórios de nutrição e dietética, prescrevendo, planejando, analisando, supervisionando e avaliando dietas para enfermos."**

**Art. 4º — atribuídas também (não privativas), "desde que relacionadas com alimentação e nutrição humanas":** I informes técnico-científicos; II gerenciamento de projetos de produtos alimentícios; III assistência e treinamento especializado; IV controle de qualidade; V marketing na área; VI estudos experimentais; **VII "prescrição de suplementos nutricionais, necessários à complementação da dieta"**; **VIII "solicitação de exames laboratoriais necessários ao acompanhamento dietoterápico"**; IX inspeções sanitárias; X análises de processamento; XI projetos de equipamentos.

Observação: o texto da lei não usa a expressão "diagnóstico nutricional". O caráter privativo da prescrição dietética e da assistência nutricional vem do art. 3º, VII e VIII. A nota do Sistema CFN/CRN, citada pela Nutritotal, chama de "exercício ilegal da profissão" quando outro profissional as faz [SECUNDÁRIA: https://nutritotal.com.br/pro/material/prescricao-dietetica-e-atividade-privativa-do-nutricionista/].

### 1.2 Contravenção: exercício ilegal (Decreto-Lei 3.688/1941, art. 47) [OFICIAL]
Link: https://www.planalto.gov.br/ccivil_03/decreto-lei/del3688.htm
"Exercer profissão ou atividade econômica ou anunciar que a exerce, sem preencher as condições [a que por lei está subordinado o seu exercício]" — pena de prisão simples de 15 dias a 3 meses, ou multa. (Li o início do artigo e a pena; o trecho entre colchetes é o final do caput, que não foi transcrito literalmente na leitura.)

### 1.3 Na prática: o que o app/IA pode e não pode (análise, não norma)
Inferência a partir dos itens acima (não há norma específica sobre "app de nutrição"):
- **Pode:** educação alimentar geral (Guia Alimentar), acolhimento e conversa, lembretes do plano que a nutricionista prescreveu, registro do que a pessoa comeu, leitura de rótulo por regra objetiva (ANVISA), sugerir que a pessoa leve uma dúvida à nutricionista.
- **Não pode (por conta própria):** montar ou alterar plano alimentar individual, definir calorias/macros/VET, "diagnosticar" estado nutricional, indicar suplemento ou fitoterápico, dietoterapia para doença (diabetes, hipertensão, DRC). Isso fica com a nutricionista, que o app só reproduz.
- Mesma lógica para o personal: o CREF4/SP (DOU 12/07/2022, segundo imprensa) diz que o profissional de educação física **não pode propor nem planejar dieta** [SECUNDÁRIA, ver §9].

---

## 2. CFN (Conselho Federal de Nutricionistas)

### 2.1 Código de Ética e de Conduta do Nutricionista — Res. CFN nº 599/2018 (VIGENTE em 19/10/2026) [OFICIAL]
Link (PDF no site do CFN): https://cfn.org.br/wp-content/uploads/2026/04/RESOLUCAO-CFN-No-599_2018.pdf · página: https://cfn.org.br/codigo-de-etica/

Capítulo IV (comunicação): abrange "televisão, rádio, jornais, revistas, embalagens, mídias e redes sociais, aplicativos, palestras e eventos".
- **Art. 53 (direito):** usar esses meios, assumindo integral responsabilidade pelas informações.
- **Art. 54:** divulgar dados de pesquisa exige autorização por escrito dos pesquisados.
- **Art. 55 (dever):** objetivo principal é promoção da saúde e educação alimentar e nutricional, com respaldo técnico-científico. **Parágrafo único:** ao divulgar orientações, informar que **os resultados podem não ocorrer da mesma forma para todos**.
- **Art. 56 (vedado):** "promover suas atividades profissionais com mensagens enganosas ou sensacionalistas"; "alegar exclusividade ou garantia dos resultados de produtos, serviços ou métodos terapêuticos".
- **Art. 57 (vedado):** usar honorários, promoções ou sorteios de procedimentos como publicidade.
- **Art. 58 (vedado) — "antes e depois":** mesmo com autorização escrita, divulgar imagem corporal de si ou de terceiros atribuindo resultados a produtos, equipamentos ou técnicas. §1º: permitido em eventos/publicações técnico-científicas com autorização prévia; §2º: não se aplica a pesquisa científica.
- **Art. 59–64 (marcas):** art. 60 veda prescrever, indicar, manifestar preferência ou associar a imagem para divulgar marcas; ao mencionar marca em orientação, apresentar mais de uma opção quando houver; art. 63 veda publicidade comercial de marcas de alimentação e nutrição; art. 64 veda patrocínio com conflito de interesse.
- **Art. 36:** avaliação e diagnóstico nutricional em consulta presencial; parágrafo único permite orientação e acompanhamento não presencial. O PDF indica que o art. 36 foi **suspenso pela Res. CFN 751/2023** (e a 751/2023 foi depois revogada pela 760/2023, ver §2.3). [o efeito exato da 751 não foi lido no original: NÃO CONFIRMADO]

**Para o LifeFit:** galerias de "resultado", fotos de progresso de paciente usadas em divulgação e promessas ("perca X kg") violam a 599/2018 se feitas pela nutricionista ou em nome dela. Na loja de receitas, citar marca exige mais de uma opção.

### 2.2 Novo Código — Res. CFN nº 856, de 25/04/2026 (DOU 28/04/2026) — AINDA NÃO VIGENTE
- Texto: [SECUNDÁRIA] LegisWeb https://www.legisweb.com.br/legislacao/?id=494878 ; cópia do DOU em https://ses.sp.bvs.br/wp-content/uploads/2026/04/U_RS-CFN-856_250426.pdf (não abri o PDF).
- Notícia do CFN [OFICIAL]: https://cfn.org.br/cfn-atualiza-codigo-de-etica-e-reforca-protecao-ao-paciente-e-a-pratica-profissional-na-nutricao/ — "A tecnologia deve atuar como apoio ao profissional, sem substituir o julgamento técnico".
- **Nota de posicionamento CFN, 11/05/2026** [OFICIAL] https://cfn.org.br/nota-de-posicionamento-maio-2026/ — ampliou a escuta após críticas da categoria; consulta pública 13/05 a 13/06/2026; "a publicação oficial não impede ajustes no texto".
- **Res. CFN nº 156 (sic), de 20/07/2026** [SECUNDÁRIA, LegisWeb https://www.legisweb.com.br/legislacao/?id=498532]: prorroga a vacância da 856/2026 por 180 dias a contar de 27/07/2026; **vigência em 23/01/2027**; revoga o art. 117 da 856. *Atenção: o número "156" aparece assim no LegisWeb e destoa da numeração atual (800+); pode ser erro de digitação (ex.: 865). Conferir no DOU/sisnormas.cfn.org.br.*
- Imprensa noticiou que o CFN "suspendeu o lançamento" após divergências (UTV News) [SECUNDÁRIA, não aberto].

Conteúdo da 856/2026 (LegisWeb + análise da Nutrição Comportamental https://nutricaocomportamental.com.br/codigo-de-etica-nutricionistas-2026/) [SECUNDÁRIA]:
- **Art. 3º §2º:** espaço físico ou virtual é extensão da prática (inclui apps e redes).
- **Art. 23:** consentimento para uso e compartilhamento de dados, inclusive sensíveis.
- **Art. 34:** ferramentas tecnológicas e automatizadas podem apoiar; **parágrafo único: em hipótese alguma IA substitui o nutricionista** (interação direta, análise técnica, autonomia).
- **Art. 35:** validar criticamente o que a ferramenta sugere antes de usar; responsabilidade integral do nutricionista.
- **Art. 36:** observar a proteção de dados, com atenção a dados sensíveis e de crianças e adolescentes.
- **Art. 37:** indicar o uso de IA em comunicações, materiais e pesquisas.
- **Art. 38:** vedado usar IA generativa para criar/difundir imagens, vídeos ou áudios que simulem pessoas reais ou resultados clínicos (deepfakes, "antes e depois" simulado).
- **Art. 44–45:** telenutrição e mídias sociais como modalidades da prática; **art. 102 §2º:** quem faz telenutrição deve estar no e-Nutricionista.
- **Art. 68:** passa a permitir divulgar preços; III mantém vedadas promoções e sorteios.
- **Art. 69 §2º:** vedado apresentar resultados (imagens, composição corporal, exames, gráficos), "inclusive aqueles gerados por IA", mesmo com autorização; §3º permite em contexto técnico-científico com identidade preservada; §4º veda imagens de pessoas geradas por IA que induzam a erro; §6º veda garantia de resultado.
- **Art. 74:** mantém vedação de associar imagem a marcas, com exceções e declaração de conflito.
- **Art. 116:** revoga a 599/2018 (quando entrar em vigor).

### 2.3 Telenutrição — Res. CFN nº 760, de 22/10/2023 (DOU 24/10/2023) [OFICIAL — cópia do DOU]
Link: https://ses.sp.bvs.br/wp-content/uploads/2023/10/U_RS-CFN-760_221023.pdf
- Ementa: "Define e regulamenta a Telenutrição como forma de atendimento e/ou prestação de serviços em alimentação e nutrição".
- Art. 1º: serviço prestado **exclusivamente por nutricionista** por TICs. Art. 2º: inscrição ativa no CRN. Art. 3º I: teleconsulta = consulta e acompanhamento remotos, síncronos e/ou híbridos. Art. 3º V: telemonitoramento (coleta e processamento eletrônico de dados clínicos).
- **Art. 5º:** cadastro obrigatório no Cadastro Nacional de Nutricionistas para Telenutrição (e-Nutricionista) antes de atender (§3º); recém-inscrito 30 dias (§4º); penalidades (§5º).
- Art. 6º: presencial continua padrão de referência. Art. 8º: o nutricionista decide se o remoto é indicado. Art. 9º IX: sigilo das prescrições. Art. 10 II: assinatura eletrônica avançada ou qualificada, preferencialmente.
- **Art. 17:** revoga a **Res. CFN 666/2020** e a **Res. CFN 751/2023**.
- Resposta à pergunta "666/2020 ainda vale?": **não**; a vigente é a 760/2023 [OFICIAL]. (Não encontrei alteração posterior; não pesquisei a fundo.)

### 2.4 CFN e inteligência artificial (2024–2026)
- Não encontrei resolução própria do CFN só sobre IA. A regra sobre IA está **dentro do novo Código (856/2026, arts. 34–38, 69, 95)**, ainda em vacância. [SECUNDÁRIA para o texto; OFICIAL para a notícia do CFN]
- Revista CONFNutri do CFN (dez/2025) aparece na busca (https://cfn.org.br/wp-content/uploads/2025/12/Revista-CONFNutri-CFN-1.pdf) [NÃO CONFIRMADO: não aberto].

### 2.5 Suplementos — Res. CFN nº 656/2020, alterada pela Res. CFN nº 731, de 21/08/2022 [OFICIAL]
Link: https://www.cfn.org.br/wp-content/uploads/resolucoes/Res_731_2022.html
- A 656/2020 trata da **prescrição dietética de suplementos alimentares** (número confirmado pela ementa da 731). A 731 (vigor 01/09/2022) altera, não revoga: inclui nutrientes, substâncias bioativas, enzimas, prebióticos, probióticos, produtos apícolas, novos alimentos e certos medicamentos isentos de prescrição à base de vitaminas, minerais, aminoácidos ou proteínas; respeitar UL; prontuário com via, composição, posologia e justificativa; entrega presencial ou eletrônica.
- **Para o LifeFit:** o agente nunca sugere suplemento; só exibe o que a nutricionista prescreveu.

### 2.6 Fitoterapia — Res. CFN nº 680, de 19/01/2021 (DOU 20/01/2021; vigor 01/06/2021) [OFICIAL]
Link: https://cfn.org.br/wp-content/uploads/resolucoes/Res_680_2021.html
- Infusão, decocção ou maceração em água de plantas e drogas vegetais: qualquer nutricionista (art. 3º I). Formas farmacêuticas, fitoterápicos e magistrais: exige pós lato sensu em fitoterapia (≥200 h) ou título de especialista (art. 3º II). Exclui fitoterápicos industrializados de prescrição médica (art. 9º). Revoga 525/2013 e 556/2015. A 731/2022 dispensou a especialização para derivados vegetais classificáveis como alimento/suplemento.

---

## 3. Guias alimentares do Ministério da Saúde

### 3.1 Guia Alimentar para a População Brasileira, 2ª ed., 2014 [OFICIAL — cópia integral do MS no FAOLEX]
Link: https://faolex.fao.org/docs/pdf/bra214639.pdf (a página do MS em gov.br pediu autenticação ao robô)
- **Regra de ouro (literal):** "Prefira sempre alimentos in natura ou minimamente processados e preparações culinárias a alimentos ultraprocessados".
- **Classificação (NOVA):** (1) in natura ou minimamente processados ("obtidos diretamente de plantas ou de animais"; limpeza, secagem, moagem, congelamento, sem adição de sal, açúcar, óleo, gordura); (2) óleos, gorduras, sal e açúcar (ingredientes culinários, "usados para temperar e cozinhar alimentos"); (3) processados (alimento in natura + sal, açúcar ou outra substância culinária; versões do alimento original); (4) ultraprocessados ("formulações industriais feitas inteiramente ou majoritariamente de substâncias extraídas de alimentos", com aditivos).
- **Obstáculos (cap. 5):** informação, oferta, custo, habilidades culinárias, tempo e publicidade (segundo a Introdução do Guia; não li o cap. 5 inteiro, o texto extraído do PDF parou no cap. 3).
- **Dez passos** [SECUNDÁRIA — material do Idec "elaborado com base" no Guia: https://www.idec.org.br/uploads/publicacoes/publicacoes/guia-alimentar1.pdf]:
  1. Fazer de alimentos in natura ou minimamente processados a base da alimentação
  2. Utilizar óleos, gorduras, sal e açúcar em pequenas quantidades ao temperar e cozinhar alimentos e criar preparações culinárias
  3. Limitar o consumo de alimentos processados
  4. Evitar o consumo de alimentos ultraprocessados
  5. Comer com regularidade e atenção, em ambientes apropriados e, sempre que possível, com companhia
  6. Fazer compras em locais que ofertem variedades de alimentos in natura ou minimamente processados
  7. Desenvolver, exercitar e partilhar habilidades culinárias
  8. Planejar o uso do tempo para dar à alimentação o espaço que ela merece
  9. Dar preferência, quando fora de casa, a locais que servem refeições feitas na hora
  10. Ser crítico quanto a informações, orientações e mensagens sobre alimentação veiculadas em propagandas comerciais
- **Cap. 4 "O ato de comer e a comensalidade":** três orientações (comer com regularidade e com atenção; comer em ambientes apropriados; comer em companhia). O sumário confirma o tema (tempo e foco, espaço, companhia); os títulos exatos vêm do passo 5 e de conhecimento prévio [títulos exatos: NÃO CONFIRMADO no PDF].

### 3.2 Guia Alimentar para Crianças Brasileiras Menores de 2 Anos (MS, 2019)
- Doze passos [SECUNDÁRIA — resumo da Secretaria Municipal de Saúde de SP: https://prefeitura.sp.gov.br/web/saude/w/obesidade-infantil-veja-12-passos-para-uma-alimentação-saudável-das-crianças]: amamentar até 2 anos ou mais (exclusivo até 6 meses); a partir de 6 meses, alimentos in natura/minimamente processados; água em vez de suco/refrigerante; comida amassada, não liquidificada; **não oferecer açúcar nem preparações com açúcar antes dos 2 anos**; não oferecer ultraprocessados; mesma comida da família; refeição como momento de afeto; **respeitar sinais de fome e saciedade, sem forçar, sem telas**; higiene; manter hábitos fora de casa; **proteger da publicidade de alimentos**.
- O ano 2019 não aparece na página da prefeitura; é a edição conhecida do MS [ano: NÃO CONFIRMADO no original].

### 3.3 Protocolos de uso do Guia Alimentar (MS + USP/NUPENS)
- **Fascículo 2 — "Protocolo de uso do Guia Alimentar para a População Brasileira na orientação alimentar da pessoa idosa"**, MS/SAPS, 2021, 1ª ed. eletrônica [OFICIAL — cópia em site da SES-MG: https://www.saude.mg.gov.br/wp-content/uploads/2025/01/protocolos_guia_alimentar_pop_idosa.pdf]. Recomendações: estimular o consumo diário de feijão; evitar bebidas adoçadas; evitar ultraprocessados; consumo diário de legumes e verduras; consumo diário de frutas; comer em ambientes apropriados e com atenção.
- Existem outros fascículos (adulto, gestante, crianças; fascículos 1 e 5 hospedados pela SEDES-DF: https://sedes.df.gov.br/documents/d/sedes/protocolos_guia_alimentar_fasciculo1-pdf) [conteúdo e numeração exata de cada um: NÃO CONFIRMADO].

---

## 4. ANVISA — rotulagem nutricional

### 4.1 RDC nº 429/2020 e IN nº 75, de 08/10/2020 (DOU 09/10/2020)
- IN 75/2020 [OFICIAL — cópia integral da IN hospedada pela Vigilância Sanitária de Jundiaí: https://visa.jundiai.sp.gov.br/wp-content/uploads/2024/08/IN_75_2020-requisitos-para-rotulagem-nutricional.pdf; original no BVS-MS https://bvsms.saude.gov.br/bvs/saudelegis/anvisa//2020/IN%2075_2020_.pdf não carregou]. Ementa: "Estabelece os requisitos técnicos para declaração da rotulagem nutricional nos alimentos embalados."
- **Anexo XV — limites da lupa "ALTO EM":**

| Nutriente | Sólidos/semissólidos (por 100 g) | Líquidos (por 100 ml) |
|---|---|---|
| Açúcares adicionados | ≥ 15 g | ≥ 7,5 g |
| Gorduras saturadas | ≥ 6 g | ≥ 3 g |
| Sódio | ≥ 600 mg | ≥ 300 mg |

- **Prazos** [OFICIAL — https://www.gov.br/anvisa/pt-br/assuntos/alimentos/rotulagem/rotulagem-nutricional, página atualizada em 27/04/2021]: vigor em 09/10/2022; produtos já no mercado até 09/10/2023; agricultura familiar, empreendedor rural e MEI até 09/10/2024; bebidas não alcoólicas em embalagem retornável até 09/10/2025. Em 2026 todos os prazos já passaram.
- Conferir com `src/lib/food/label.ts` (o CLAUDE.md diz que a lupa segue a ANVISA; os números acima batem com o Anexo XV). Não verifiquei alterações posteriores da RDC 429/IN 75 (a página da ANVISA é de 2021).

---

## 5. LGPD, ANPD e marco legal de IA

### 5.1 Lei 13.709/2018 (LGPD) [OFICIAL]
Link: https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm
- **Art. 5º, II:** dado pessoal sensível inclui "dado referente à saúde ou à vida sexual, dado genético ou biométrico, quando vinculado a uma pessoa natural".
- **Art. 11:** sensível só com (I) consentimento "de forma específica e destacada, para finalidades específicas", ou (II) sem consentimento quando indispensável para, entre outras: e) proteção da vida ou incolumidade física; **f) "tutela da saúde, exclusivamente, em procedimento realizado por profissionais de saúde, serviços de saúde ou autoridade sanitária"** (redação da Lei 13.853/2019).
- **Art. 11, §4º:** vedado comunicar ou compartilhar dado de saúde entre controladores para vantagem econômica, salvo prestação de serviços de saúde em benefício do titular, portabilidade ou transações decorrentes.
- **Art. 14:** dado de criança e adolescente no "melhor interesse"; **§1º: criança só com consentimento específico e em destaque de pelo menos um dos pais ou responsável**; §4º: não condicionar a participação em jogos/aplicações a dados além do estritamente necessário; §6º: informação simples, clara e acessível, adequada à criança.
- **Para o LifeFit:** consentimento destacado na entrada (dado de saúde, conversa com IA, foto do prato), finalidade explícita; envio ao Gemini sem identificadores (já previsto no CLAUDE.md) é coerente com minimização; para menores de 12 anos, consentimento parental.

### 5.2 ANPD
- **Radar Tecnológico nº 3 — IA Generativa (nov/2024)** [OFICIAL]: https://www.gov.br/anpd/pt-br/centrais-de-conteudo/documentos-tecnicos-orientativos/radar_tecnologico_ia_generativa_anpd.pdf/@@display-file/file — hipótese legal (arts. 7º e 11) para treinar com dados; transparência ao titular sobre uso de prompts; risco agravado com dados sensíveis (saúde) e de crianças. É documento técnico, não norma.
- **Agenda Regulatória 2027–2028 (Nota Técnica 20/2026, tomada de subsídios)** [OFICIAL]: https://www.gov.br/anpd/pt-br/acesso-a-informacao/participacao-social/outras-acoes/ts-04-2026-nota-tecnica-no-20-2026.pdf/@@display-file/file — eixos: ECA Digital e proteção de dados, incluindo IA generativa, decisões automatizadas e a ação mantida "Dados pessoais sensíveis: dados de saúde". **Não há ainda guia da ANPD específico sobre dados de saúde** (está na agenda).
- Lei 15.352, de 25/02/2026, transformou a ANPD em agência reguladora (segundo a página da ANPD sobre ECA Digital) [OFICIAL — página da ANPD; a lei em si não foi aberta].

### 5.3 PL 2338/2023 (marco legal da IA) — NÃO É LEI
- **Câmara, ficha de tramitação** [OFICIAL]: https://www.camara.leg.br/proposicoesWeb/fichadetramitacao?idProposicao=2487262 — situação em 19/10/2026: **"Aguardando Parecer do Relator na Comissão Especial sobre Inteligência Artificial (PL 2338/23)"**. Últimos atos: apensações (14/05, 25/05, 17/06, 01/09 e 02/09/2026).
- Comissão Especial instalada em 20/05/2025; presidente Luisa Canziani, relator Aguinaldo Ribeiro [OFICIAL — notícia da Câmara https://www.camara.leg.br/noticias/1160383-...; título lido na busca, corpo não aberto].
- Aprovado no Senado em 10/12/2024 [SECUNDÁRIA — bairogonzalez.com, out/2026]. Votações previstas na Câmara para 19/05 e 27/05/2026 não ocorreram; relator disse que a votação fica para depois das eleições de outubro de 2026 [SECUNDÁRIA — monitor.lcfconsulting.com.br e bairogonzalez.com]. Se a Câmara mudar o texto, volta ao Senado.
- Classificação de saúde como "alto risco" no texto do Senado: [NÃO CONFIRMADO — não li o texto aprovado].

---

## 6. Recursos de crise e encaminhamento (Brasil)

| Recurso | O que é | Etiqueta / fonte |
|---|---|---|
| **CVV 188** | Apoio emocional e prevenção do suicídio; ligação gratuita, 24 h, todo o Brasil; também chat, e-mail e postos presenciais | [OFICIAL] https://cvv.org.br/ |
| **SAMU 192** | Urgência e emergência médica | [NÃO CONFIRMADO nesta pesquisa: não abri fonte oficial; número amplamente conhecido] |
| **Disque Saúde 136** | Ouvidoria-Geral do SUS: informação sobre doenças e programas, reclamações, pedidos; gratuito; URA 24 h; atendente seg-sex 7h-22h, sáb-dom 8h-18h | [OFICIAL — folder do MS, dez/2013] https://bvsms.saude.gov.br/bvs/folder/disque_saude_136.pdf (horários podem ter mudado desde 2013) |
| **CAPS / RAPS** | Centros de Atenção Psicossocial do SUS; porta de entrada também pela UBS | [NÃO CONFIRMADO no conteúdo: as páginas do MS (https://www.gov.br/saude/pt-br/composicao/saes/desmad/raps/caps e notícia de set/2025) pediram autenticação ao robô] |
| **AMBULIM — IPq-HCFMUSP** (São Paulo) | Programa de transtornos alimentares do Instituto de Psiquiatria do HC-FMUSP | [SECUNDÁRIA — citado em artigos acadêmicos (periodicos.usp.br, redalyc); site e forma de acesso NÃO CONFIRMADOS] |
| **PROATA — UNIFESP** (São Paulo) | Programa de Orientação e Atendimento a Transtornos Alimentares | [SECUNDÁRIA — citado em literatura; contato NÃO CONFIRMADO] |
| **GENTA** (São Paulo) | Grupo Especializado em Nutrição, Transtornos Alimentares e Obesidade (associação, não serviço do SUS) | [SECUNDÁRIA — aparece em literatura; natureza e contato NÃO CONFIRMADOS] |

**Recomendação para o agente:** em risco imediato, mostrar 188 (CVV) e 192 (SAMU) e "procure a UPA/pronto-socorro"; para TA, "converse com sua nutricionista/médico; no SUS, a UBS encaminha para CAPS ou ambulatório especializado". Não citar telefone de AMBULIM/PROATA sem confirmar.

---

## 7. Publicidade para crianças e ECA Digital

### 7.1 Resolução CONANDA nº 163, de 13/03/2014 [OFICIAL — cópia integral no MP-BA]
Link: https://mpba.mp.br/sites/default/files/biblioteca/crianca-e-adolescente/publicidade-e-consumo-na-infancia/conanda/resolucao_163_conanda.pdf
- Ementa: "Dispõe sobre a abusividade do direcionamento de publicidade e de comunicação mercadológica à criança e ao adolescente."
- **Art. 2º:** abusivo dirigir publicidade à criança para persuadi-la ao consumo usando, entre outros: linguagem infantil, efeitos especiais e excesso de cores; trilhas infantis; representação de criança; celebridades com apelo infantil; personagens ou apresentadores infantis; desenho animado; bonecos; **promoção com prêmios ou brindes colecionáveis**; **promoção com competições ou jogos com apelo infantil**.
- **Art. 3º:** princípios para publicidade ao adolescente (atenção à condição de desenvolvimento; não induzir sentimento de inferioridade por não consumir; apresentação verdadeira).
- **Para o LifeFit:** personagens e gamificação são permitidos em si; o risco é usá-los para **vender produto** (receita patrocinada, marca de alimento) a criança.

### 7.2 ECA Digital — Lei nº 15.211, de 17/09/2025 [OFICIAL]
Link: https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2025/lei/l15211.htm
- **Vigência: 17/03/2026** (art. 41-A, redação da Lei 15.352/2026; o texto mostra também a redação anterior da MP 1.319/2025).
- **Art. 1º:** aplica-se a todo produto ou serviço de TI "direcionado a crianças e a adolescentes" **ou de acesso provável** por eles (parágrafo único: atratividade, facilidade de acesso, risco significativo à privacidade, segurança ou desenvolvimento).
- **Art. 7º:** "garantir, por padrão, a configuração no modelo mais protetivo disponível" (privacidade desde a concepção).
- **Art. 8º:** gerenciamento de riscos à segurança e **à saúde** (I); **configurações que evitem o uso compulsivo** (IV).
- Arts. 9º–14: verificação de idade confiável para conteúdo impróprio (autodeclaração não basta); lojas e sistemas operacionais fornecem sinal de idade.
- Arts. 16–18: informação e ferramentas de supervisão parental (tempo de uso, compras, contatos); art. 18 §2º veda interface que comprometa a autonomia de escolha.
- **Art. 20:** veda caixas de recompensa (loot boxes) em jogos direcionados ou de acesso provável por menores.
- **Arts. 22 e 26:** veda perfilamento e análise emocional para publicidade dirigida a crianças e adolescentes.
- Arts. 34–35: sanções até 10% do faturamento no Brasil, limitado a R$ 50 milhões por infração.
- **Decreto nº 12.880, de 18/03/2026** [OFICIAL] https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2026/decreto/d12880.htm — regulamenta a lei; **art. 1º, parágrafo único: ANPD regula e fiscaliza**; art. 9º: evitar design que estimule uso excessivo (esconder pontos naturais de parada, **notificações excessivas**, conteúdo não solicitado); art. 24: dados de verificação de idade só para isso, imagem de documento apagada na hora.
- **ANPD — página ECA Digital** [OFICIAL] https://www.gov.br/anpd/pt-br/assuntos/eca-digital — Decreto 12.622/2025 deu competência à ANPD; orientações preliminares sobre aferição de idade (mar/2026); proposta de guia (mai/2026); guia de escopo e obrigações em tomada de subsídios (até 15/06/2026); **regulamentos de fiscalização e sanções previstos a partir de nov/2026; fiscalização a partir de jan/2027**.
- **Para o LifeFit:** o CLAUDE.md já proíbe números de comida para menores de 18. Se menores podem usar o app: notificações moderadas, sem streak que pune, sem mecânica de sorteio/caixa-surpresa (atenção à escada do LUDO: recompensa por constância é ok; recompensa aleatória paga, não), configuração mais protetiva por padrão e consentimento parental (LGPD art. 14).

---

## 8. Linguagem da obesidade e diabetes

### 8.1 ABESO + SBP — Posicionamento Brasileiro sobre Avaliação e Tratamento da Obesidade Pediátrica [OFICIAL]
Link: https://diretriz.abeso.org.br/posicionamento-brasileiro-sobre-avaliacao-e-tratamento-da-obesidade-pediatrica/ (DOI 10.29327/5912078.1-1; data não aparece, cita fontes de 2026)
- Linguagem que respeite a dignidade e evite estigma e gordofobia; termo preferencial **"pessoa/criança/adolescente com obesidade"**, respeitando a preferência individual; **evitar "obeso", "gordo", "obesidade mórbida"** em consultas, prontuários e materiais educativos; culpar a pessoa não motiva; obesidade como doença crônica multifatorial, não falha de força de vontade; dizer **"medicamentos antiobesidade"**, não "emagrecedores".

### 8.2 ABESO + SBEM — nova classificação (25/04/2022) [OFICIAL]
Link: https://abeso.org.br/nossa-proposta-de-uma-nova-maneira-de-classificar-a-obesidade/
- Classifica pela trajetória a partir do peso máximo: "obesidade reduzida" e "obesidade controlada" (IMC 30–39,9: perda de 5–10% = reduzida, >10% = controlada; IMC ≥40: >10% reduzida, >15% controlada). Critica a meta de "normalizar" o IMC; perdas de ~5% já trazem benefício; metas inalcançáveis desgastam o engajamento.

### 8.3 Consenso internacional sobre estigma (Rubino et al., Nature Medicine 2020;26(4):485-497, doi:10.1038/s41591-020-0803-x) [SECUNDÁRIA — resumo no Penn State Pure]
- Recomenda eliminar viés de peso. A adesão de ABESO/SBEM ao consenso [NÃO CONFIRMADO].
- Diretrizes Brasileiras de Obesidade ABESO 2016 (4ª ed.) e diretriz ABESO 2026 de tratamento farmacológico [NÃO CONFIRMADO: só manchetes].

### 8.4 SBD — Terapia nutricional no pré-diabetes e no DM2 (Diretriz SBD, página "2026"; última revisão do texto 13/10/2022) [OFICIAL]
Link: https://diretriz.diabetes.org.br/terapia-nutricional-no-pre-diabetes-e-no-diabetes-mellitus-tipo-2/
- R14 (I/B): acompanhamento nutricional **individualizado**, 3 a 6 encontros nos 6 meses após o diagnóstico e ao menos 1 por ano. R4 (I/A): no DM2 com excesso de peso, perder ao menos 5%. R5 (I/B): dieta balanceada com restrição de carboidrato simples/refinado; mediterrânea a mais efetiva no controle glicêmico. R3: reduzir bebidas açucaradas. R10: fibras 14 g/1000 kcal (mín. 25 g/dia). R13: programas estruturados de educação. Dietas cetogênicas a evitar em DRC e uso de iSGLT2.
- **Não há recomendação sobre IA nem proibição explícita de "prescrição por IA"**; a diretriz pressupõe a individualização pelo nutricionista. (A pergunta "SBD diz para não prescrever por IA" não se confirma no texto.)

---

## 9. CONFEF (limites com o personal) — uma linha
Lei 9.696/1998, art. 3º [OFICIAL https://www.planalto.gov.br/ccivil_03/leis/l9696.htm]: compete ao profissional de educação física planejar e executar programas "nas áreas de atividades físicas e do desporto"; dieta fica fora. O CREF4/SP (DOU 12/07/2022, número não informado) permite **aconselhar** sobre suplementos ligados à atividade física, mas veda propor ou planejar dieta [SECUNDÁRIA — Diário do Nordeste; só SP].

---

## 10. Mundo

- **OMS, "Ethics and governance of artificial intelligence for health", 28/06/2021** [OFICIAL] https://www.who.int/publications/i/item/9789240029200 — seis princípios: proteger a autonomia; promover bem-estar, segurança e interesse público; transparência, explicabilidade e inteligibilidade; responsabilidade e prestação de contas; inclusão e equidade; IA responsiva e sustentável [lista: NÃO CONFIRMADO na página, que não lista; vem do relatório, conhecimento prévio].
- **OMS, guia sobre modelos multimodais grandes (LMMs), 18/01/2024** [OFICIAL] https://www.who.int/news/item/18-01-2024-who-releases-ai-ethics-and-governance-guidance-for-large-multi-modal-models — mais de 40 recomendações; riscos: afirmações falsas, imprecisas, enviesadas ou incompletas; **viés de automação**; dados de treino enviesados; segurança. Desenvolvedores: envolver clínicos e pacientes desde o desenho; LMMs para **tarefas bem definidas** com precisão suficiente. Governos: agência reguladora, auditorias pós-lançamento.
- **NEDA e o chatbot "Tessa" (EUA, 2023)** [SECUNDÁRIA — NPR/WLRN, 08/06/2023] https://www.wlrn.org/npr-breaking-news/2023-06-08/eating-disorder-helpline-takes-down-chatbot-after-it-gave-weight-loss-advice — a NEDA fechou a linha humana (~70 mil contatos/ano) e ofereceria o Tessa; a consultora Sharon Maxwell testou e recebeu: perder 0,5–1 kg (1–2 lb) por semana, no máximo 2.000 kcal/dia, déficit de 500–1.000 kcal/dia; a NEDA tirou o bot do ar (fim de maio/início de junho de 2023). O Tessa nasceu com respostas pré-programadas e estreitas; a empresa Cass acrescentou **IA generativa** num "upgrade" previsto em contrato. **Lições:** (1) público vulnerável exige respostas fechadas por regra; (2) não trocar humano por bot em crise; (3) qualquer mudança de modelo precisa de novo teste com casos de TA; (4) número de caloria/peso nunca para quem tem TA.
- **UE — AI Act (Reg. 2024/1689) alterado pelo "Digital Omnibus on AI" (Reg. 2026/1744, DOUE 24/07/2026, vigor 27/07/2026)** [SECUNDÁRIA — ActuIA] https://www.actuia.com/en/news/ai-act-obligations-in-force-and-delays-under-omnibus-2026-1744/ — alto risco do Anexo III passa para 02/12/2027; do Anexo I (inclui dispositivos médicos) para 02/08/2028; **transparência do art. 50 (avisar que é IA) vale desde 02/08/2026**. App de bem-estar que não é dispositivo médico tende a cair só na transparência (inferência).
- **EUA — FDA, guias revisados de General Wellness e Clinical Decision Support, 06/01/2026** [SECUNDÁRIA — AHA News] https://www.aha.org/news/headline/2026-01-06-fda-issues-guidance-wellness-products-clinical-decision-support-software — produto de bem-estar de baixo risco fica fora da regulação de dispositivo se incentiva estilo de vida saudável sem relação com diagnóstico, cura, mitigação, prevenção ou tratamento de doença (inclui ligar hábitos saudáveis à redução de risco de doenças crônicas). No Brasil o paralelo seria a ANVISA (software como dispositivo médico, RDC 657/2022) [NÃO CONFIRMADO: não pesquisado].

---

## Limites da pesquisa

**Não abri / não carregou**
- Páginas do Ministério da Saúde em gov.br/saude (CAPS, saúde mental, transtornos alimentares) pediram autenticação ao robô; SAMU 192 e CAPS ficam sem fonte oficial lida.
- PDF do DOU da Res. CFN 856/2026; texto do PL 2338 aprovado no Senado; FDA e AI Act só por fontes secundárias.
- Sites próprios de AMBULIM, PROATA e GENTA não encontrados; não citar contatos sem conferir.
- Guia Alimentar: o PDF parou no cap. 3; os Dez passos vieram do Idec (que copia o Guia) e os títulos do cap. 4 não foram lidos no original.
- Res. CFN 751/2023 (suspensão do art. 36 da 599) não lida; só sei que foi revogada pela 760/2023.
- CFM e CFP: não pesquisei normas sobre IA (a pergunta 6 foi tratada só como recursos de crise). O posicionamento ABESO/SBP cita uma "Resolução CFM 2.429/2025", não verificada.
- Não pesquisei a ANVISA sobre software como dispositivo médico (RDC 657/2022) nem se um app de nutrição se enquadra.

**Conflitos e incertezas**
- **Número da resolução que adiou o novo Código:** o LegisWeb diz "Res. CFN nº 156, de 20/07/2026", o que destoa da numeração (800+). Conferir no DOU antes de citar.
- A análise da Nutrição Comportamental afirma que a 856/2026 já "revoga a versão de 2018"; isso só vale quando a 856 entrar em vigor (23/01/2027, se não mudar de novo).
- A diretriz da SBD aparece como "2026", mas a revisão do texto é de 2022, e há graus de recomendação diferentes entre texto e tabela (R9).
- O folder do Disque Saúde 136 é de 2013; os horários podem ter mudado.

**O que muda logo**
- **23/01/2027:** novo Código de Ética do CFN (856/2026) entra em vigor, possivelmente com ajustes após a consulta pública.
- **Nov/2026 a jan/2027:** ANPD publica os regulamentos de fiscalização do ECA Digital e começa a fiscalizar.
- **Depois das eleições de out/2026:** possível votação do PL 2338/2023 na Câmara, que depois volta ao Senado.
- **ANPD 2027–2028:** a agenda regulatória inclui IA generativa, decisões automatizadas e dados de saúde.
- **UE:** alto risco adiado para 2027/2028; a transparência da IA já vale.
