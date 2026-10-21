# MURDOCK v1.1 — Base de conhecimento (estado da lei em 19/10/2026)

Arquivo de conhecimento do `MURDOCK_v1_1.md`. Não é instrução: é o retrato datado do que a lei, os órgãos, os tribunais, os conselhos profissionais e as lojas de apps exigem de um software brasileiro. O prompt manda usar esta base em vez da memória do modelo, citar a fonte de cada afirmação e conferir de novo o que tiver mais de 90 dias (próxima conferência: **até 17/01/2027**). A pesquisa completa, com as URLs, está em `pesquisa_2026-10-19/` (A: dados e internet; B: consumo, contratos e PI; C: lojas e setores).

**Como ler as etiquetas**

| Etiqueta | Significado |
| :---- | :---- |
| [OFICIAL] | Texto da lei ou do órgão aberto e lido nesta data (Planalto, DOU, gov.br/anpd, STF, STJ, Câmara, conselhos, ANVISA, INPI, Apple, Google), ou reprodução fiel do texto quando o item diz isso |
| [SECUNDÁRIA] | Escritório, imprensa jurídica ou blog que comenta a norma (Migalhas, Teletime, Mattos Filho, Dizer o Direito...) |
| [NÃO CONFIRMADO] | Fonte fraca, fontes que divergem ou página oficial que não abriu; o item diz o que faltou |

**Regras de uso desta base**

1. Projeto de lei não é lei. Consulta pública não é norma. Guia em proposta não é guia final.
2. Prazo, valor e número de artigo marcados [SECUNDÁRIA] ou [NÃO CONFIRMADO] são conferidos na fonte antes de virar requisito de produto, e a resposta diz isso.
3. "Interpretação" escrita num item é leitura da pesquisa, não posição de tribunal nem da ANPD.
4. Esta base orienta. Nos gatilhos da seção 9 do prompt, quem decide é advogado (ou contador, no J9).

**Limites da pesquisa de 19/10/2026:** não foram abertos o acórdão do Tema 987 depois dos embargos, o texto do Decreto 12.880/2026 no Planalto, o Apêndice I da Res. ANPD 4/2023, os contratos de tratamento de dados (DPAs) de Google, Anthropic, Vercel e Supabase, o PDF do guia de segurança da ANPD para pequeno porte e o site do CONFEF. O site de guias da ANPD estava fora do ar em parte da pesquisa. Onde há conflito entre fontes, as duas versões estão escritas.

---

## J1. LGPD e ANPD

**A ANPD virou agência reguladora**

- **Lei 15.352, de 25/02/2026** (conversão da MP 1.317/2025): a ANPD passa a ser a **Agência Nacional de Proteção de Dados**, autarquia de natureza especial ligada ao Ministério da Justiça, com autonomia funcional, técnica, decisória, administrativa e financeira, carreira própria e 200 cargos de especialista. A lei revogou a MP 1.319/2025. O **art. 52 (sanções) não mudou**. [OFICIAL] Planalto L15352
- **Nova estrutura:** Decreto 12.881/2026 (18/03/2026), com efeitos desde 08/04/2026. [OFICIAL quanto ao decreto · SECUNDÁRIA quanto à data de efeito]
- **Três competências hoje:** LGPD; autoridade do **ECA Digital** (Decreto 12.622/2025); fiscalização dos **deveres de plataforma do Marco Civil** (Decreto 12.975/2026, novo art. 19-A do Decreto 8.771/2016). [OFICIAL] gov.br/anpd

**Bases legais**

- **Art. 7º (dado comum):** dez bases: consentimento, obrigação legal, políticas públicas, pesquisa, execução de contrato, exercício de direitos, proteção da vida, tutela da saúde (só por profissional, serviço de saúde ou autoridade sanitária), legítimo interesse, proteção do crédito. [OFICIAL]
- **Art. 11 (dado sensível, saúde incluída):** a regra é o **consentimento específico e destacado** para finalidades específicas. Sem ele, só quando indispensável: obrigação legal, políticas públicas, pesquisa, exercício regular de direitos (inclusive em contrato), proteção da vida, tutela da saúde (só por profissional ou serviço de saúde), prevenção à fraude na autenticação. **Dado sensível não tem legítimo interesse nem "execução de contrato" pura.** [OFICIAL]
- **Art. 11, §4º:** proibido comunicar ou compartilhar dado de saúde entre controladores para vantagem econômica, salvo prestação de serviço de saúde, assistência farmacêutica, assistência à saúde e portabilidade pedida pelo titular. [OFICIAL] (Caso típico: vender ou repassar dado de paciente a seguradora ou anunciante.)
- **Interpretação para apps de saúde:** num app de bem-estar operado por empresa de tecnologia, a base mais segura é o consentimento específico e destacado por finalidade; a "tutela da saúde" serve quando quem trata é a nutricionista, a psicóloga ou o personal e o app atua como operador. [Interpretação sobre texto OFICIAL]

**Princípios e artigos de apoio** (texto da LGPD, Planalto; redação não reaberta nesta pesquisa, conferir antes de citar literalmente)

- **Art. 6º (princípios):** finalidade, adequação, necessidade (o mínimo para a finalidade), livre acesso, qualidade, transparência, segurança, prevenção, não discriminação, responsabilização e prestação de contas. Coletar dado "para o caso de precisar" fere a necessidade.
- **Art. 7º, §5º:** quem obteve consentimento e precisa comunicar ou compartilhar o dado com outro controlador obtém **consentimento específico** para isso.
- **Art. 9º:** o titular tem acesso facilitado a finalidade, forma e duração do tratamento, identificação e contato do controlador, uso compartilhado, responsabilidades e direitos. Coleta escondida (localização em segundo plano sem aviso, por exemplo) fere o art. 9º e a transparência.
- **Art. 10 (legítimo interesse):** só para finalidade legítima a partir de situação concreta (inclui apoio e promoção das atividades do controlador, respeitadas as expectativas do titular); só os dados estritamente necessários (§1º); transparência (§2º); a ANPD pode pedir relatório de impacto (§3º). Nunca para dado sensível.
- **Art. 12:** dado anonimizado não é dado pessoal, salvo se a anonimização puder ser revertida com esforços razoáveis.
- **Art. 18, §2º:** o titular pode se opor ao tratamento feito com base diferente do consentimento, em caso de descumprimento da lei. Em e-mail de marketing por legítimo interesse, dar saída fácil em toda mensagem.

**Papéis**

- **Controlador** decide; **operador** trata em nome dele (art. 5º, VI e VII), segue as instruções (art. 39) e responde solidariamente se descumprir a lei ou as instruções lícitas (art. 42, §1º, I). [OFICIAL] Zelo, ERP e Central de Lojas são operadores dos dados dos clientes dos seus clientes; precisam de contrato de tratamento (DPA) com cada cliente.

**Direitos do titular e prazos**

- **Art. 18:** confirmação, acesso, correção, anonimização, bloqueio ou eliminação, portabilidade, eliminação do que foi tratado com consentimento, informação sobre compartilhamento, informação sobre não consentir, revogação. Gratuito (§5º). [OFICIAL]
- **Art. 19:** confirmação e acesso **de imediato** em formato simplificado, ou **declaração completa em até 15 dias** (inciso II). Com base em consentimento ou contrato, o titular pode pedir **cópia eletrônica integral** (§3º). [OFICIAL]
- **Art. 20:** revisão de decisão tomada só por tratamento automatizado, com explicação dos critérios, ressalvado o segredo comercial. Regulamento da ANPD: **não existe** (tomada de subsídios concluída, Nota Técnica 12/2025). [OFICIAL quanto à lei · SECUNDÁRIA quanto à nota]
- **Regulamento próprio de direitos dos titulares:** não existe; é prioridade de fiscalização 2026-2027 (uso secundário de dados para publicidade e perfilamento, com foco em saúde, biometria e finanças). [OFICIAL] Res. CD/ANPD 30/2025

**Encarregado (Res. CD/ANPD 18/2024, de 16/07/2024)**

- Indicação por **ato formal** escrito, datado e assinado (art. 3º); pessoa natural ou jurídica, interna ou externa (art. 12); sem certificação (art. 14); comunicação **em português** (art. 13); nome e contato **em destaque no site** (arts. 8º e 9º); pode acumular funções sem conflito de interesse (arts. 18 a 21). Pequeno porte dispensado mantém **canal com o titular** (art. 3º, §3º). [OFICIAL] reprodução do DOU

**Agente de pequeno porte (Res. CD/ANPD 2/2022)**

- **Quem entra:** ME, EPP, MEI, startup (LC 182/2021), PJ sem fins lucrativos, pessoa natural (art. 2º). [OFICIAL]
- **Quem perde o benefício (art. 3º):** quem faz **tratamento de alto risco**, quem passa do teto de receita da LC 123 ou da LC 182, ou é de grupo acima desses limites. Valores em reais dos tetos: [NÃO CONFIRMADO] (a resolução só remete às leis complementares). [OFICIAL]
- **Alto risco (art. 4º):** pelo menos **um critério geral** (larga escala, ou afetar significativamente interesses e direitos fundamentais) **e um específico** (tecnologia emergente, vigilância de área pública, decisão só automatizada, **dado sensível ou de criança, adolescente ou idoso**). [OFICIAL]
- **O que facilita:** registro simplificado (art. 9º); encarregado dispensado, com canal (art. 11); política de segurança simplificada (art. 13); **prazos em dobro** com o titular, no incidente (salvo risco à integridade física ou moral) e com a ANPD (art. 14). **Não dispensa** bases legais, direitos do titular, segurança essencial (art. 12) nem comunicação de incidente. [OFICIAL]
- **Guia de alto risco:** minuta **rejeitada por unanimidade** pelo Conselho Diretor em setembro de 2026 e arquivada; vale só o art. 4º. [SECUNDÁRIA] Lefosse, set/2026
- **Leitura para os produtos:** LifeFit e Zelo tratam dado sensível (e de menores, no LifeFit). Cumprem o critério específico; se o tratamento afetar direitos de forma significativa, cumprem também o geral. **Regra da casa: tratar LifeFit e Zelo como alto risco**, sem contar com os benefícios do pequeno porte. [Interpretação]

**Comunicação de incidente (Res. CD/ANPD 15/2024, de 24/04/2024)**

- **Quando comunicar:** incidente que possa afetar significativamente interesses e direitos fundamentais **e** envolva pelo menos um destes: dado sensível; de criança, adolescente ou idoso; financeiro; de autenticação; sob sigilo legal ou profissional; em larga escala (art. 5º). [OFICIAL]
- **Prazo:** **3 dias úteis** para a ANPD, contados de quando o controlador soube que o incidente afetou dados pessoais (art. 6º); complemento em até 20 dias úteis (§3º); conteúdo mínimo de 12 itens (§2º). **Titulares:** também 3 dias úteis, em linguagem simples, individual quando possível (art. 9º); aviso público por pelo menos 3 meses se não der para avisar um a um (§3º). Pequeno porte elegível: prazos em dobro. [OFICIAL]
- **Registro de todo incidente**, inclusive o não comunicado, guardado por **5 anos** (art. 10). [OFICIAL]
- **Operador:** dever de avisar o controlador e prazo [NÃO CONFIRMADO: conferir Res. 15/2024 e LGPD arts. 39 e 48]. Regra da casa: avisar cada controlador no mesmo dia e pôr esse prazo no contrato de tratamento de dados (DPA).

**Sanções e dosimetria**

- **Art. 52 da LGPD:** advertência; **multa simples de até 2% do faturamento** no Brasil no último exercício, sem tributos, **limitada a R$ 50 milhões por infração**; multa diária; publicização; bloqueio; eliminação; e, depois de alguma dessas, suspensão do banco de dados ou da atividade e proibição. [OFICIAL]
- **Res. CD/ANPD 4/2023 (dosimetria):** infração leve, média ou grave (grave quando há, entre outros, dado sensível, de criança, adolescente ou idoso, larga escala ou tratamento sem base legal); dano de 0 a 3; agravantes de 5% a 90%; atenuantes de 5% a 75% (programa de governança conta); pagamento em 20 dias úteis; 25% de desconto para quem renuncia ao recurso. [SECUNDÁRIA] Cescon Barrieu. Alíquotas do Apêndice I e multa para quem não tem faturamento: [NÃO CONFIRMADO].
- **Revisões em consulta pública:** Res. 1/2021 (fiscalização e processo sancionador, passando a cobrir LGPD, ECA Digital e Marco Civil, com cautelares e multa diária até R$ 50 milhões no total; contribuições até **26/10/2026**); Res. 4/2023 (dosimetria; de 15/10 a **30/11/2026**, audiência em 29/10/2026); Portaria 16/2021 virando resolução (audiência 22/10/2026, contribuições até **23/11/2026**). [SECUNDÁRIA] Consulta não é norma: até sair o texto final, valem as atuais.
- **Processo de fiscalização (Res. CD/ANPD 1/2021):** forma de notificação, contagem e prorrogação de prazos [NÃO CONFIRMADO nesta pesquisa]. Confirmar a autenticidade de qualquer comunicação pelos canais publicados em gov.br/anpd, nunca pelo link do e-mail.

**Transferência internacional (Res. CD/ANPD 19/2024, de 23/08/2024)**

- **O que é:** transmitir, compartilhar ou dar acesso a dados para agente no exterior. A **coleta direta** por agente estrangeiro não é transferência (art. 6º), mas segue a LGPD se cair no art. 3º. [OFICIAL]
- **Mecanismos (art. 9º):** decisão de adequação; **cláusulas-padrão contratuais (CPC)**; normas corporativas globais; cláusulas específicas; demais hipóteses do art. 33. CPC adotadas **integralmente e sem alteração** (art. 16); nenhuma cláusula do contrato pode contrariá-las. [OFICIAL]
- **Transparência:** página em português no site sobre a transferência (art. 17, §2º) e íntegra das cláusulas a quem pedir (art. 17). [OFICIAL]
- **Prazo de adequação:** 12 meses da publicação; **venceu por volta de 23/08/2025**. [OFICIAL quanto à regra · SECUNDÁRIA quanto à data]
- **Adequação reconhecida:** só **União Europeia e EEE** (Res. CD/ANPD 32/2026, de 26/01/2026, reavaliação em 4 anos). **EUA não têm.** Mandar dado para Gemini (Google) ou Claude (Anthropic) nos EUA exige CPC ou outra hipótese do art. 33. [OFICIAL] reprodução do DOU
- **Se as CPC da ANPD já estão nos termos de Google Cloud, Anthropic, Vercel e Supabase:** [NÃO CONFIRMADO]. Conferir o DPA de cada fornecedor. Hospedagem no Brasil (Supabase sa-east-1, Vercel gru1) não afasta a pergunta se há acesso de suporte a partir do exterior.

**Registro, relatório de impacto e cookies**

- **Registro das operações (art. 37)**, sobretudo com legítimo interesse; pequeno porte pode usar o modelo simplificado. [OFICIAL]
- **Relatório de impacto (RIPD, art. 38):** a ANPD pode exigir, inclusive com dado sensível; conteúdo mínimo: tipos de dados, metodologia de coleta e segurança, análise das medidas de mitigação. **Regulamento próprio: não existe** (está na agenda). [OFICIAL quanto à lei · SECUNDÁRIA quanto à agenda]
- **Guia de cookies da ANPD (out/2022):** rejeitar e gerenciar tão visíveis quanto aceitar já na primeira camada; nada pré-marcado; categorias por finalidade; revogação simples; política em português. [SECUNDÁRIA] (PDF do guia não aberto)

**Agenda e prioridades da ANPD**

- **Agenda 2025-2026** (Res. 23/2024, alterada pela Res. 31/2025): direitos dos titulares, RIPD, biometria, segurança e padrões mínimos, IA, alto risco, anonimização, dados de saúde, consentimento, aferição de idade, escopo do ECA Digital para fornecedores de TI, revisão das Res. 1/2021 e 4/2023. "Crianças" saiu como item próprio e foi para o ECA Digital. [OFICIAL]
- **Mapa de Temas Prioritários 2026-2027** (Res. 30/2025): direitos dos titulares; crianças e adolescentes no digital; Poder Público; **IA e tecnologias emergentes**. [OFICIAL]
- **Agenda 2027-2028:** tomada de subsídios até 16/10/2026 (IA, biometria, crianças, direitos dos titulares). [SECUNDÁRIA]
- **Guia de Transparência e Proteção de Dados:** consulta de 09/06 a 24/07/2026; versão final [NÃO CONFIRMADO].
- **Nenhuma resolução nova com obrigação material para empresas** foi achada de abril a outubro de 2026, fora a Res. 32. Pode haver ato que escapou: [NÃO CONFIRMADO]; reconferir no DOU.

## J2. Crianças e adolescentes (LGPD art. 14 e ECA Digital)

**LGPD**

- **Art. 14:** melhor interesse. Dado de **criança** (até 12 anos incompletos): consentimento específico e em destaque de pelo menos um dos pais ou do responsável (§1º), com "esforços razoáveis" para verificar (§5º); jogos e aplicações não condicionam a participação a dados além do necessário (§4º); informação simples, com recursos audiovisuais quando couber (§6º). [OFICIAL]
- **Enunciado CD/ANPD 1/2023:** dado de criança e adolescente pode ser tratado com qualquer base do art. 7º ou do art. 11, desde que o melhor interesse prevaleça no caso concreto. [SECUNDÁRIA] (texto citado entre aspas; documento da ANPD não aberto)
- **Capacidade civil:** menor de 16 é absolutamente incapaz (representado pelos pais); de 16 a 17, relativamente incapaz (assistido) (Código Civil, arts. 3º e 4º) [texto da lei, não reaberto nesta pesquisa]. **Idade mínima:** a lei não fixa idade mínima geral para usar app; quem fixa é o termo de uso, e o ECA Digital (art. 24) trata das redes sociais. Se um app com comunidade (receitas, comentários) conta como rede social para o art. 24: [NÃO CONFIRMADO].

**ECA Digital (Lei 15.211, de 17/09/2025)**

- **Vigência:** **em vigor desde 17/03/2026** (art. 41-A, incluído pela Lei 15.352/2026). [OFICIAL]
- **Âmbito (art. 1º):** produto ou serviço de TI **direcionado** a crianças e adolescentes **ou de acesso provável** por eles (atratividade, facilidade de acesso ou risco significativo), onde quer que seja operado. [OFICIAL] Aviso etário nos termos de uso não afasta o acesso provável (proposta de guia da ANPD). [SECUNDÁRIA]
- **Deveres principais:** padrão mais protetivo por padrão (art. 7º); gestão de riscos e configurações contra uso compulsivo (arts. 6º e 8º); impedir que menor de 18 acesse **conteúdo proibido**, com verificação confiável, **vedada a autodeclaração** (art. 9º); lojas e sistemas operacionais aferem idade, oferecem supervisão parental e mandam **sinal de idade por API** (art. 12); dado de verificação de idade só para isso (art. 13); quem recebe o sinal mantém mecanismos próprios (art. 14); informar riscos e fazer relatório de impacto se a autoridade pedir (art. 16); **supervisão parental** e configurações-padrão no nível mais alto, inclusive **limitar notificações e recompensas, restringir geolocalização e controlar recomendações** (arts. 17 e 18, §4º do art. 17); **proibido perfilar menor para publicidade** (arts. 22 e 26); **proibidas caixas de recompensa** (art. 20); redes sociais: contas de **até 16 anos vinculadas a um responsável** (art. 24); remover e comunicar exploração e abuso, guardando dados pelo prazo do art. 15 do Marco Civil (art. 27); notificação e retirada sem ordem judicial em violação de direitos de criança, com recurso (arts. 28 a 30); relatório semestral de transparência **só acima de 1.000.000 de usuários** nessa faixa (art. 31); **aplicação graduada** por funcionalidades, número de usuários e porte (art. 39); representante no Brasil (art. 40). [OFICIAL]
- **Sanções (art. 35):** advertência com até 30 dias para corrigir; **multa de até 10% do faturamento do grupo no Brasil**, ou, sem faturamento, R$ 10 a R$ 1.000 por usuário cadastrado, **limitada a R$ 50 milhões por infração**; suspensão e proibição **só pelo Judiciário**. Multas vão ao Fundo Nacional da Criança e do Adolescente por 5 anos (Lei 15.504/2026). [OFICIAL]
- **Regulamento:** **Decreto 12.880, de 18/03/2026**: separa aferição (verificar, estimar ou inferir idade) de verificação (mais robusta); presume acesso provável em redes sociais, lojas, sistemas operacionais, jogos, conteúdo adulto e **IA generativa**; lojas e sistemas mandam o sinal de idade de graça, sem data de nascimento exata. [OFICIAL quanto à existência · SECUNDÁRIA quanto ao conteúdo; números de artigo NÃO CONFIRMADO]. Decreto 12.882/2026: triagem de notificações na Polícia Federal. [SECUNDÁRIA]
- **Guias da ANPD (em proposta):** orientações preliminares de aferição de idade (mar/2026); proposta de **Guia de Aferição de Idade** (mai/2026, subsídios até 09/07/2026); guia "Fornecedores de TI: escopo e obrigações gerais" (contribuições até 15/06/2026). As propostas dizem: autodeclaração não é confiável, **só informar o CPF equivale a autodeclaração**, estimativa facial com "zona de incerteza", verificação por documento para alto risco sem guardar cópia. [OFICIAL quanto à lista · SECUNDÁRIA quanto ao conteúdo]. **Guia definitivo publicado:** [NÃO CONFIRMADO] (a página da ANPD ainda mostra "em atualização").
- **Cronograma da ANPD:** monitorar lojas e sistemas (desde mar/2026); orientações definitivas e adaptação (ago a nov/2026); regulamentos de fiscalização e sanção (a partir de nov/2026); **fiscalização efetiva a partir de janeiro de 2027**. A diretoria diz que "a lei já está em vigor": quem se adequa recebe orientação; má-fé pode ser punida. [OFICIAL · SECUNDÁRIA Agência Brasil]
- **Sinal de idade das lojas:** Google Play Age Signals API no Brasil desde 17/03/2026 (faixas 0-12, 13-15, 16-17, 18+); Apple com requisitos de idade para o Brasil (detalhe: ver J10). No PWA não chega sinal de loja.
- **Projetos (não são lei):** PL 5.271/2026 (redes sociais proibidas para menores de 16) e PL 5.349/2026 (companheiros de IA), no início da tramitação. [SECUNDÁRIA]

## J3. Marco Civil da Internet, STF e deveres de plataforma

**Lei 12.965/2014**

- **Guarda de registros:** conexão por 1 ano, pelo administrador de sistema autônomo (art. 13); **acesso a aplicações por 6 meses**, em sigilo e ambiente seguro, pelo provedor PJ que atua de forma organizada, profissional e com fins econômicos (art. 15); entrega só com ordem judicial. [OFICIAL]
- **Vedações (art. 16):** guardar registros de acesso a outras aplicações sem consentimento, e dados excessivos para a finalidade. [OFICIAL]
- **Usuário (art. 7º):** consentimento expresso e destacado para coleta e uso (IX); exclusão definitiva ao fim da relação, a pedido, ressalvada a guarda obrigatória (X). [OFICIAL]
- **Sanções (art. 12):** até 10% do faturamento no Brasil. [OFICIAL]

**STF, Temas 987 e 533 (RE 1.037.396 e RE 1.057.258)**

- Em 26/06/2025, o art. 19 foi declarado **parcialmente inconstitucional**, com efeitos prospectivos. **Embargos julgados em 10 e 17/06/2026**, por unanimidade, com trânsito em julgado; ata de 18/06/2026. [OFICIAL STF Notícias · SECUNDÁRIA] (acórdão e texto integral da tese não lidos)
- **Tese depois dos embargos** [SECUNDÁRIA, Mattos Filho, Teletime, Gomes Altimari]:
  - **Regra geral:** até lei nova, o provedor responde pelo conteúdo ilícito de terceiro se **não retirar depois de notificação extrajudicial** (regime do art. 21), salvo "dúvida razoável" apoiada em análise diligente e documentada.
  - **Crimes e ilícitos contra a honra:** continuam no art. 19 (ordem judicial), mas a retirada por notificação segue possível.
  - **Anúncios, impulsionamento pago e redes artificiais:** presunção **relativa** de culpa, mesmo sem notificação; afasta quem provar diligência em tempo razoável.
  - **Dever de cuidado:** responsabilidade por **falha sistêmica** diante de circulação massiva de conteúdos graves de lista fechada (golpe de Estado, terrorismo, induzimento a suicídio ou automutilação, discriminação, crimes contra a mulher e contra criança).
  - **Continuam no art. 19:** e-mail, reuniões fechadas, mensageria privada e provedores "sem interferência no fluxo comunicativo".
  - **Marketplace:** responde pelo CDC.
  - **Prazo:** 60 dias para se adequar, contados da ata dos embargos.
- **[NÃO CONFIRMADO]:** texto literal da tese e se os 60 dias valem para todos ou só para quem tem mais de 1 milhão de usuários (as fontes divergem).

**Decretos 12.975 e 12.976, de 20/05/2026 (em vigor desde 20/07/2026)**

- O **Decreto 12.975** atualiza o Decreto 8.771/2016 [OFICIAL página da ANPD · SECUNDÁRIA texto compilado]:
  - art. 15-A: guarda da **porta lógica de origem**;
  - art. 16-A: sede e representante no Brasil; **canal permanente de denúncia** de fácil acesso; medidas contra redes artificiais;
  - art. 16-B: dever de cuidado (falha sistêmica); art. 16-C: gestão de riscos sistêmicos;
  - arts. 16-D e 16-E: notificação com requisitos mínimos e **devido processo** (confirmar recebimento, decidir com fundamento, avisar notificante e autor, abrir contestação);
  - art. 16-F: coibir notificação abusiva;
  - art. 16-G: **remover conteúdo que configure crime** (fora a honra) após notificação, ou manter com fundamento havendo dúvida razoável;
  - arts. 16-K a 16-M: anúncios, com dados de cada anúncio guardados por 1 ano;
  - art. 16-O: exceções (e-mail, mensageria, grupo fechado);
  - art. 16-P: exigências diferentes por **porte**, interferência e risco; **critério de "pequeno provedor" ainda não definido**;
  - art. 19-A: a ANPD fiscaliza;
  - art. 20-A: termos de uso descrevem notificação e devido processo; **relatório anual de transparência**.
- **Decreto 12.976** (proteção de mulheres): retirada em **2 horas** de conteúdo íntimo não consentido, 6 horas para conteúdo manifestamente ilegal contra mulheres, 24 horas para violência digital. [SECUNDÁRIA]
- **Fiscalização:** sistêmica (mecanismos e governança, não posts isolados); denúncias pelo gov.br ("Denúncia Marco Civil"); 22 agentes monitorados desde ago/2026; tomada de subsídios sobre pequeno provedor até 17/08/2026; fiscalização permanente em 2027. [OFICIAL · SECUNDÁRIA]
- **PDLs 398/2026 e 460/2026** tentam sustar o Decreto 12.975; andamento [NÃO CONFIRMADO]. Projeto de decreto legislativo não suspende nada até ser aprovado.
- **Segurança no Decreto 8.771 (art. 13):** controle estrito de acesso, autenticação dupla, inventário de acessos, criptografia, minimização e exclusão ao fim da finalidade. [SECUNDÁRIA texto compilado]

## J4. Inteligência artificial

- **Não há lei geral de IA em vigor.** **PL 2.338/2023**: aprovado no Senado em 10/12/2024; na Câmara desde 17/03/2025, comissão especial com relator Aguinaldo Ribeiro (PP-PB); situação em 19/10/2026: **"Aguardando Parecer do(a) Relator(a)"**, 37 apensados, sem parecer nem votação. [OFICIAL] ficha da Câmara. O relator disse (24/08/2026) que a votação fica para **depois das eleições**; se a Câmara mudar o texto, volta ao Senado. [SECUNDÁRIA] **Projeto não é lei: nada do PL vira requisito de produto.**
- **O que vale hoje para IA:** LGPD (arts. 6º, 7º, 11 e 20), CDC, ECA Digital (IA generativa presumida de acesso provável pelo Decreto 12.880), regras das lojas (Apple 5.1.2(i): avisar e pedir permissão antes de mandar dado pessoal a IA de terceiros; Google: denúncia sem sair do app em chatbots) e normas de conselhos.
- **ANPD e IA:** "IA e tecnologias emergentes" é tema prioritário de fiscalização 2026-2027 [OFICIAL]; sandbox regulatório de IA até dez/2026 [SECUNDÁRIA]; **sem regulamento** de IA nem do art. 20.
- **Caso Meta (2024):** a ANPD suspendeu o treino de IA com dados de brasileiros e liberou em 30/08/2024 com condições: aviso por e-mail e no app, formulário simples de oposição (inclusive não usuários), início só 30 dias depois dos avisos e **nenhum dado de menores de 18 no treino**. [SECUNDÁRIA] Mostra o que a ANPD espera: transparência, oposição fácil, menores fora.
- **Conselhos:** CFM 2.454/2026 (obrigatória desde 26/08/2026: IA só apoio, decisão do médico, paciente informado quando a IA tem papel relevante e pode recusar, uso registrado no prontuário, diagnóstico por IA nunca comunicado sem mediação humana, classificação de risco e comissão para quem tem IA própria) [OFICIAL]; **CFP, posicionamento de 03/07/2025** (não é resolução: IA não substitui psicólogo; consentimento livre e informado antes de tratar dados psicológicos com IA; transcrição de sessão só com supervisão; alerta contra chatbot que oferece terapia sem mediação humana) [OFICIAL]; CFN 856/2026 (IA só apoio, declarar uso, nada de pessoa simulada) [ver J11].
- **Plano gratuito da API do Gemini:** se o Google usa os dados para melhorar produtos nesse plano [NÃO CONFIRMADO nesta pesquisa]; conferir os termos atuais antes de manter dado de saúde no plano gratuito.
- **Regra da casa para LLM (Gemini, Claude):** tirar identificadores antes do envio; contratar plano ou modo que **não treina com os dados** e com retenção mínima; CPC para a transferência aos EUA (J1); dizer na política de privacidade; avisar e pedir permissão no app quando a loja exigir; avaliar o art. 20 sempre que a IA decidir algo sozinha. [Interpretação sobre as fontes acima]

## J5. Segurança da informação e incidentes

- **LGPD:** medidas técnicas e administrativas desde a concepção (art. 46; a ANPD pode fixar padrões mínimos); o dever continua depois do fim do tratamento (art. 47); comunicar incidente relevante (art. 48; prazos em J1); sistemas dentro de requisitos de segurança e boas práticas (art. 49). [OFICIAL]
- **Padrão mínimo da ANPD:** **não existe** ainda (está na agenda). [SECUNDÁRIA]
- **Guia de segurança para pequeno porte (04/10/2021):** medidas administrativas (conscientização, treinamento, contratos com operadores) e técnicas (controle de acesso e outras), com checklist. [SECUNDÁRIA] Lista completa [NÃO CONFIRMADO] (PDF não abriu).
- **Decreto 8.771, art. 13:** controle estrito de acesso, autenticação dupla, inventário de acessos, criptografia, minimização. [SECUNDÁRIA]
- **Crimes informáticos:** Lei 12.737/2012 (invasão de dispositivo, art. 154-A do Código Penal) [OFICIAL]; Lei 14.155/2021 (invasão com reclusão de 1 a 4 anos; furto mediante fraude eletrônica, art. 155, §4º-B; fraude eletrônica, art. 171, §2º-A, 4 a 8 anos) [OFICIAL]; **Lei 15.397, de 30/04/2026**: interrupção de serviço informático (art. 266) passa a reclusão de 2 a 4 anos, penas de furto e fraude eletrônica mudam, inclui a cessão de "conta laranja" (art. 171, §2º, VII) [OFICIAL]; pena exata do novo §4º-B do art. 155 (4 a 10 anos pela leitura) [NÃO CONFIRMADO].
- **Vazamento e dano moral:** STJ, AREsp 2.130.619/SP (2ª Turma, 07/03/2023): vazamento de **dado comum** não gera dano moral presumido; o comentário lido indica que dado sensível (saúde) pode gerar. [SECUNDÁRIA] (acórdão não lido)
- **Mínimo da casa para incidente:** plano escrito; modelo pronto com os 12 itens do art. 6º, §2º, da Res. 15/2024; relógio de 3 dias úteis a partir da ciência; registro de todo incidente por 5 anos; nunca esconder (seção 20.2 do prompt). [Interpretação sobre J1]

## J6. Consumidor, assinatura e pagamento

- **Arrependimento (CDC art. 49):** compra fora do estabelecimento (internet incluída) pode ser desfeita em 7 dias, contados da assinatura ou do recebimento; os valores voltam de imediato, atualizados. A lei não separa bem digital de físico. [OFICIAL] Lei 8.078/1990, Planalto
- **Arrependimento em SaaS e conteúdo digital:** não há acórdão do STJ que resolva o tema em geral; a doutrina de 2026 defende os 7 dias também para bens digitais. Posição firme do STJ: [NÃO CONFIRMADO]. Regra da casa: no B2C online, 7 dias com reembolso integral, contados também da primeira cobrança depois do teste grátis. [SECUNDÁRIA] Meu Site Jurídico (Juspodivm), 21/07/2026
- **Decreto 7.962/2013 (comércio eletrônico):** art. 2 (em destaque: nome empresarial, CNPJ, endereço físico e eletrônico, características, despesas extras, condições e restrições da oferta); art. 4 (sumário do contrato antes da compra, com as cláusulas limitativas em destaque; correção de erros antes de fechar; confirmação imediata; contrato que se pode salvar; atendimento eletrônico para dúvida, reclamação, suspensão e cancelamento, com resposta em até 5 dias); art. 5 (arrependimento pela mesma ferramenta da contratação, desfazendo contratos acessórios e avisando a administradora do cartão). [OFICIAL] Planalto
- **SAC: o Decreto 11.034/2022 foi revogado** pelo **Decreto 13.135, de 09/10/2026** (DOU de 13/10/2026), que vigora 20 dias após a publicação (por volta de 02/11/2026, conta da pesquisa; a data não está escrita no texto). Âmbito: só fornecedores regulados pelo Executivo federal e serviços financeiros e de pagamento supervisionados pelo Banco Central; plataformas de intermediação, transporte e entrega informam indicadores à Senacon. Cancelamento (art. 20) por todos os meios da contratação, com efeito imediato e comprovante; resposta em 7 dias corridos; cobrança indevida resolvida em 48 h; IA permitida desde que a pessoa possa pedir um humano. [OFICIAL] Planalto, D13135. Interpretação: os SaaS do Matheus não estão no âmbito; o decreto serve de régua de boa prática.
- **Renovação automática e cancelamento:** sem lei federal específica. **PL 4734/2024** aprovado na Comissão de Defesa do Consumidor da Câmara em 2025 (cancelamento imediato da renovação, suspensão das cobranças, aviso 30 dias antes de renovação de 12 meses ou mais); falta CCJ e Senado; situação em out/2026 [NÃO CONFIRMADO]. Projeto não é lei. [SECUNDÁRIA] COAD, 19/09/2025. Base atual: CDC art. 6, III (informação clara de preço), art. 39, III e parágrafo único (serviço sem pedido equipara-se a amostra grátis), art. 42, parágrafo único (cobrança indevida devolvida em dobro), art. 51, IV (desvantagem exagerada), XI (cancelamento unilateral só para o fornecedor) e XIII (mudança unilateral do contrato). [OFICIAL] Multa de cancelamento: sem norma específica; multa excessiva pode ser reduzida pelo juiz (Código Civil, art. 413) [texto da lei, conferir].
- **Teste grátis que vira cobrança:** sem norma específica. Interpretação (CDC art. 6, III, 31, 39, 46 e 51; Decreto 7.962 art. 2 e 4): a cobrança só se sustenta se, antes do aceite, ficaram claros e em destaque o valor, a data da primeira cobrança e o modo de cancelar, e se cancelar é tão fácil quanto contratar.
- **Cláusulas abusivas (B2C):** nula a cláusula que impossibilite, exonere ou atenue a responsabilidade do fornecedor por vícios ou implique renúncia de direitos (art. 51, I); nula a que tira o reembolso da quantia paga nos casos do CDC (art. 51, II) e a que impõe arbitragem compulsória (art. 51, VII); renúncia ao acesso à Justiça esbarra na Constituição, art. 5º, XXXV [conferir]; vedada a que atenue o dever de indenizar (art. 25); contrato de adesão com fonte de corpo 12 ou mais (art. 54 §3) e cláusulas limitativas em destaque (§4); não obriga sem chance prévia de leitura (art. 46). Teto de indenização não vale contra o consumidor. [OFICIAL]
- **Quando o CDC não se aplica (B2B):** consumidor é o destinatário final (art. 2). O STJ aplica a **teoria finalista mitigada**: quem compra para a atividade não é consumidor, salvo vulnerabilidade técnica, jurídica, fática ou informacional provada (REsp 1.497.574/SC, 4ª T., 24/10/2023, Inf. 795; REsp 2.001.086/MT, 3ª T., 2022). [SECUNDÁRIA] Dizer o Direito, dez/2023. Precedente do STJ sobre SaaS contratado por profissional liberal: [NÃO CONFIRMADO]. Regra da casa: seguir o CDC no Zelo e no Linktor (profissionais pequenos, contrato pronto, vulnerabilidade técnica); o ERP vendido a empresas tende a ficar fora.
- **Publicidade enganosa:** informação inteira ou parcialmente falsa, ou omissão que induz a erro (art. 37 §1). [OFICIAL]
- **Padrões de interface que manipulam (dark patterns):** nota técnica da Senacon específica não encontrada [NÃO CONFIRMADO]; a **NT 03/2025 da Defensoria Pública do Paraná** (out/2025) lista custo escondido, opção pré-marcada, urgência falsa, culpa para quem recusa e cancelamento difícil, com base no CDC (art. 4, 6, 31, 39) e na LGPD (art. 8 §3). [OFICIAL; órgão estadual, não vincula]
- **Foro do consumidor:** pode processar no próprio domicílio (CDC art. 101, I). [OFICIAL]
- **Pix Automático:** lançado em junho de 2025 para cobrança recorrente; o pagador autoriza uma vez no banco (periodicidade, valor, teto) e cancela quando quiser. [SECUNDÁRIA] A União/PB, 14/10/2025. Regulamento do Banco Central não lido [NÃO CONFIRMADO].
- **Prazos de Procon e consumidor.gov.br:** no consumidor.gov.br a empresa cadastrada tem prazo curto para responder (cerca de 10 dias, pela prática conhecida) [NÃO CONFIRMADO nesta pesquisa]; cada Procon fixa o prazo na própria notificação, e é esse que vale. Notificação de Procon tem prazo correndo: responder dentro dele, com fatos e documentos.

## J7. Contratos eletrônicos, termos e assinatura

- **Aceite por clique:** não há lei de clickwrap. MP 2.200-2/2001, art. 10 §2: outro meio de provar autoria e integridade, fora da ICP-Brasil, vale se admitido pelas partes ou aceito pela pessoa a quem é oposto. [OFICIAL] No consumo, o termo exige chance prévia de leitura (CDC art. 46). [OFICIAL]
- **STJ manteve exclusão de conta** por conduta vedada nos termos de uso aceitos (REsp 2.123.587, 3ª T., acórdão publicado em 19/02/2025). [OFICIAL] notícia do STJ, 25/03/2025
- **Formas de aceite:** caixa não marcada com link para os termos (clickwrap) é a mais forte; aviso de que "ao usar você aceita" (browsewrap) é fraco. O registro do clique prova o clique, não que a cláusula estava visível: guardar a versão dos termos aceita. [SECUNDÁRIA] Ribeiro Cavalcante, 04/10/2026
- **Contrato de adesão:** CDC art. 54; Código Civil art. 423 (cláusula ambígua a favor do aderente), art. 424 (nula a renúncia antecipada a direito que resulta da natureza do negócio), art. 421-A (contratos civis e empresariais presumem-se paritários; revisão excepcional). [SECUNDÁRIA] texto pela LegJur (Planalto truncado)
- **Foro de eleição:** Lei 14.879/2024 mudou o art. 63 do CPC: exige pertinência com o domicílio de uma das partes ou com o local da obrigação; ajuizamento em juízo aleatório é prática abusiva. [OFICIAL] Planalto. Vale para ações ajuizadas depois da vigência (STJ, CC 206.933/SP, 2ª Seção, 06/02/2025, Inf. 842). [SECUNDÁRIA] No B2B, o foro da sede do Matheus vale; no B2C, não segura.
- **Assinatura eletrônica:** a Lei 14.063/2020 (simples, avançada, qualificada) **não se aplica a interações entre particulares** no capítulo das assinaturas (art. 2, parágrafo único). [OFICIAL] Entre particulares vale a MP 2.200-2, art. 10 §2. CPC art. 784 §4 (Lei 14.620/2023): título executivo eletrônico admite qualquer assinatura eletrônica prevista em lei, sem testemunhas se a integridade for conferida por provedor. [SECUNDÁRIA] Demarest; texto literal no Planalto [NÃO CONFIRMADO]
- **Freelancer ou empregado:** vínculo de emprego exige pessoa física, pessoalidade, não eventualidade, onerosidade e subordinação (CLT, arts. 2º e 3º) [texto da lei, conferir]; horário fixo, ordens diárias e exclusividade aproximam o freelancer do empregado. Risco de vínculo é gatilho de advogado (ou contador, para o custo).
- **Licença de software:** o uso de programa no país é objeto de contrato de licença; sem ele, o documento fiscal comprova o uso regular (Lei 9.609 art. 9); validade técnica da versão informada (art. 7) e assistência técnica nesse prazo (art. 8). [OFICIAL]
- **SaaS B2B e LGPD:** sem lei específica de SaaS; valem Código Civil e LGPD. Controlador decide; operador trata em nome dele (LGPD art. 5, VI e VII), segue as instruções (art. 39) e responde solidariamente se descumprir a lei ou as instruções lícitas (art. 42 §1, I). [OFICIAL] Guia de agentes de tratamento da ANPD (cláusulas): site fora do ar na pesquisa [NÃO CONFIRMADO].

## J8. Propriedade intelectual

- **Software (Lei 9.609/1998):** regime de obra literária; direitos morais limitados à paternidade e à oposição a alterações que ofendam a honra (art. 2 §1); proteção de **50 anos** a partir de 1º de janeiro do ano seguinte à publicação ou criação (§2); registro facultativo (§3 e art. 3); não é violação a cópia de salvaguarda, a citação didática, a semelhança imposta pela função e a integração para uso exclusivo (art. 6); reprodução comercial é crime, reclusão de 1 a 4 anos e multa (art. 12 §1). [OFICIAL]
- **Dono do código (art. 4):** salvo estipulação em contrário, o programa feito em contrato ou vínculo destinado a desenvolvimento, ou que decorra da natureza do serviço, é do **contratante**; o que não tem relação com o contrato nem usa recursos do contratante é do contratado (§2). [OFICIAL] Mesmo com a regra a favor do contratante, contrato escrito com cessão expressa e entrega do código-fonte evita discussão sobre o que "decorre da natureza do serviço". Para layout, texto, foto e vídeo vale a Lei 9.610: cessão sempre por escrito, presumida onerosa (art. 50), interpretação restritiva (art. 4); sem contrato escrito, prazo máximo de 5 anos (art. 49). [OFICIAL]
- **Registro no INPI (e-Software):** online, com certificado ICP-Brasil (conta gov.br não serve); não se envia o código: vai o **hash** e a declaração de veracidade; publicação em até 10 dias depois do pagamento (GRU 730); o titular guarda o arquivo que gerou o hash; versões novas sem limite. [OFICIAL] gov.br/inpi. Custo: R$ 210 pelo comparativo oficial da tabela da Portaria INPI/PR 10/2025 (vigente desde 07/08/2025); outra leitura do PDF deu R$ 1.350 [NÃO CONFIRMADO]; desconto de 50% para pessoa natural, MEI, ME, EPP, mas não em todos os códigos (se vale para o 730: [NÃO CONFIRMADO]).
- **Patente:** programa de computador "em si" não é invenção (Lei 9.279 art. 10, V), nem método comercial (art. 10, III). [OFICIAL] Diretrizes de invenções implementadas em computador: Portaria INPI/PR 411/2020. Exame levou 4,3 anos em 2025 [SECUNDÁRIA]. Para os apps do Matheus, raramente compensa.
- **Conteúdo de usuários:** foto, vídeo, texto e receita criativa são obras (Lei 9.610 art. 7); ideias, métodos e sistemas "como tais" não (art. 8, I). A licença nos termos lista modalidades de uso, prazo, gratuidade e o efeito da exclusão da conta. [OFICIAL]
- **Dados públicos e TACO:** base de dados é protegida pela seleção e organização, não os dados em si (Lei 9.610 art. 7, XIII e §2); atos oficiais não têm proteção (art. 8, IV). [OFICIAL] Termos de uso da TACO não lidos [NÃO CONFIRMADO]; usar os valores citando NEPA/UNICAMP.
- **Marca (Lei 9.279):** propriedade pelo registro, uso exclusivo nacional (art. 129); quem usava de boa-fé há 6 meses tem precedência (§1); registro de 10 anos, prorrogáveis (art. 133). [OFICIAL] Taxas desde 20/09/2025, concessão incluída: especificação pré-aprovada **R$ 880 por classe**, livre R$ 1.720 [OFICIAL comparativo INPI]; com 50% de desconto, R$ 440 e R$ 860 [SECUNDÁRIA]. Exame sem oposição levou 18,5 meses em 2025, meta de 10 meses em 2026 [SECUNDÁRIA]; prazo real em out/2026 [NÃO CONFIRMADO]. Classes usuais: 9 (software baixável) e 42 (SaaS) [redação de Nice não conferida].
- **Domínio .br:** primeiro a registrar. No SACI-Adm o reclamante prova semelhança com marca registrada antes do domínio (ou notória, nome empresarial) **e** má-fé; prazo de até 90 dias. [OFICIAL] NIC.br. Domínio não dá direito sobre a marca.
- **Open source:** MIT exige o aviso de copyright em todas as cópias; **AGPL v3** (seção 13) obriga a dar o código da versão modificada a quem usa pela rede; GPL só no servidor não obriga a abrir o código; JavaScript enviado ao navegador conta como distribuição. [OFICIAL] textos das licenças; interpretação da pesquisa
- **Cópia por concorrente ou ex-funcionário:** concorrência desleal é crime (Lei 9.279, art. 195), inclusive usar ou divulgar, sem autorização, conhecimento ou dado confidencial obtido em relação contratual ou de emprego, mesmo depois do fim do contrato (inciso XI). Prova: ata notarial do que está publicado (CPC, art. 384), histórico do Git com datas, registro no e-Software. Nos crimes da Lei 9.609, art. 12, a ação depende de queixa, salvo as exceções do §3º. [texto das leis, não reaberto nesta pesquisa; conferir antes de citar literalmente] Notificação extrajudicial é o primeiro passo comum; ação judicial é gatilho de advogado.
- **Conteúdo gerado por IA:** "autor é a pessoa física criadora" (Lei 9.610 art. 11). [OFICIAL] Decisão judicial ou posição oficial brasileira: não encontrada [NÃO CONFIRMADO]. O gerado só por IA tem proteção fraca; o que protege é a contribuição humana.

## J9. Empresa e tributos (sinalização; quem responde é o contador)

- **ISS, não ICMS, sobre software:** STF, ADIs 5.659 e 1.945, julgadas em 18/02/2021, modulação em 24/02/2021. [OFICIAL] stf.jus.br. A decisão não fala expressamente em SaaS.
- **LC 116/2003:** itens 1.03 (hospedagem e processamento de dados e sistemas), 1.04 (elaboração de programas), 1.05 (licenciamento ou cessão de uso), 1.07 (suporte), 1.09 (conteúdo pela internet); ISS de 2% a 5%. [OFICIAL] Item de cada produto: contador.
- **Reforma tributária (LC 214/2025, alterada pela LC 227/2026):** software e SaaS são bem imaterial; local da operação é o domicílio do adquirente. Em 2026 a CBS (0,9%) e o IBS (0,1%) são informativos; campos obrigatórios na nota desde **03/08/2026** no regime regular. CBS cheia em 2027; ISS e ICMS caem de 2029 a 2032 e acabam em 2033. [OFICIAL] Planalto; CGIBS, 15/06/2026 · [SECUNDÁRIA] Sebrae
- **NFS-e nacional:** adesão dos municípios ao padrão nacional obrigatória desde 01/01/2026 (LC 214 art. 62). [OFICIAL citando a CNM] Efeito para o contribuinte depende do município.
- **MEI:** nenhuma ocupação de desenvolvedor na lista oficial; o CNAE 6201-5/01 não é permitido. [OFICIAL] gov.br · [SECUNDÁRIA]. **PLP 25/2026** (software no MEI) aprovado só na primeira comissão (30/06/2026); projeto não é lei.
- **Simples:** fator R de 28% ou mais leva ao Anexo III; abaixo, Anexo V. [SECUNDÁRIA]
- **Guarda de documentos fiscais:** prazo não pesquisado nesta rodada [NÃO CONFIRMADO]; perguntar ao contador antes de definir a retenção no ERP.

## J10. Lojas de apps

**Apple** (App Review Guidelines, atualizadas em **16/10/2026**, [OFICIAL] developer.apple.com):

- **5.1.1(i):** política de privacidade com link na loja e **dentro do app** (que dados, usos, retenção, exclusão, como revogar consentimento). **5.1.1(v):** quem cria conta oferece **exclusão de conta dentro do app**. **5.1.1(ix):** app de setor muito regulado, saúde incluída, deve ser enviado pela **pessoa jurídica** que presta o serviço, não por desenvolvedor pessoa física.
- **5.1.2(i):** dizer com clareza quando dado pessoal vai para terceiros, **inclusive IA de terceiros**, e obter **permissão explícita antes**; rastreamento só com App Tracking Transparency; não exigir push ou localização para usar o app. 5.1.2(ii): sem reaproveitar dado sem novo consentimento. 5.1.3: dado de saúde e fitness nunca para publicidade ou mineração.
- **Rótulos de privacidade** obrigatórios (incluem SDKs; "Health" e "Fitness" são tipos próprios). **Privacy Manifest** obrigatório para SDKs da lista desde 01/05/2024; extensão ao app inteiro [NÃO CONFIRMADO].
- **1.4.1 (saúde):** quem alega precisão divulga metodologia; proibido medir sinal vital só com sensores do aparelho; lembrar de procurar médico.
- **1.2 e 4.7 (conteúdo de usuário e chatbots):** filtro, denúncia com resposta rápida, bloqueio de usuário abusivo e contato publicado; restrição por idade verificada ou declarada (4.7.5).
- **3.1.1:** recurso digital = compra dentro do app (IAP). **3.1.3(d):** serviço pessoa a pessoa em tempo real entre dois indivíduos (consulta, visita de imóvel, treino) pode cobrar fora; um para poucos ou para muitos exige IAP. 3.1.3(c): serviço vendido só a organizações. **4.2:** app que só embala um site é recusado.
- **Idade:** questionário etário com perguntas de rede social desde 09/2026; aviso de 24/02/2026 sobre requisitos de idade no Brasil (o que exige do desenvolvedor: [NÃO CONFIRMADO]).
- **Brasil, CADE x Apple:** acordo (TCC 08700.006953/2025-62) no processo 08700.009531/2022-04, aprovado em 23/12/2025 [SECUNDÁRIA]; **em vigor desde 18/06/2026 (iOS 26.5)**: lojas alternativas, pagamento alternativo ao lado do IAP, ofertas fora do app; comissão de 21% (ou 10% para pequenas empresas e assinatura depois do 1º ano), +5% quando paga pelo IAP, 15% (ou 10%) sobre compra por link em até 7 dias, 5% em loja alternativa; **para menores de 18, oferta fora do app proibida**. [OFICIAL] developer.apple.com/support/app-distribution-in-brazil. Acordo vale 3 anos.

**Google Play** ([OFICIAL] Play Console Help):

- **Segurança dos dados (Data safety):** obrigatória mesmo para quem não coleta nada; declaração falsa leva a remoção. "Health info" e "Fitness info" são tipos próprios.
- **Exclusão de conta:** pedido **dentro do app e por link na web** que funcione sem reinstalar; apagar os dados ligados à conta e explicar a retenção legal.
- **Saúde:** todos preenchem a declaração de apps de saúde; app de saúde que não é dispositivo médico diz isso na descrição e manda procurar profissional; serviço clínico regulado não usa o Play Billing.
- **Conteúdo de usuário e IA generativa:** aceite dos termos antes de publicar, denúncia e bloqueio no app; chatbots com denúncia **sem sair do app**.
- **Families:** público misto exige filtro neutro de idade; desde 15/07/2026, proibido chat anônimo voltado a crianças.
- **Age Signals API:** desde **17/03/2026** devolve faixa etária de usuários no Brasil (0-12, 13-15, 16-17, 18+) para o ECA Digital; uso só para experiência adequada à idade.
- **Cobrança:** digital = Play Billing; exceções para bens físicos, serviço 1:1 online entre dois indivíduos, serviço clínico regulado. Brasil: piloto de **cobrança alternativa** (user choice billing) para apps que não são jogos, taxa 4 pontos menor. Programa brasileiro de link externo e desfecho da investigação do CADE: [NÃO CONFIRMADO].
- **Verificação de desenvolvedor:** começou em **30/09/2026 no Brasil** (com Indonésia, Singapura e Tailândia) para instalações em aparelhos certificados; global em 2027.
- **Conta pessoal nova** precisa de teste fechado com 12 testadores por 14 dias; conta de organização fica fora.

**PWA (sem loja):** as regras das lojas não se aplicam; LGPD, CDC, Marco Civil, ECA Digital e conselhos valem iguais. Empacotado (TWA, WebView), passa a valer tudo, inclusive a 4.2 da Apple. No PWA não chega sinal de idade de loja: a aferição é do próprio serviço (ver J2).

## J11. Saúde e profissões reguladas

- **Nutrição (CFN):** Res. CFN 760/2023 (revogou a 666/2020): CRN ativo; cadastro no **e-Nutricionista** antes do primeiro atendimento; informar nome, profissão e CRN; **termo de consentimento antes do primeiro atendimento**; proibido gravar ou compartilhar sessão com dado pessoal; documentos assinados eletronicamente. [OFICIAL] DOU. **Res. CFN 856/2026** (novo Código de Ética, de 25/04/2026): IA só como apoio e com validação do nutricionista; **declarar uso de IA** em materiais; proibida IA generativa que simule pessoas ou resultados clínicos; **proibido divulgar resultados, mesmo autorizados** (fim do "antes e depois"); proibida garantia de resultado. [SECUNDÁRIA] texto por Regoola (PDF do DOU não abriu); vigência exata (fim de julho ou começo de agosto de 2026) [NÃO CONFIRMADO].
- **Educação física (CONFEF):** Res. CONFEF 542/2024: atendimento remoto por tecnologia; empresa que vende treino online precisa de **responsável técnico** com registro; termo de consentimento; **nome e CREF visíveis na oferta online**; exercício sem registro é infração também no virtual. [SECUNDÁRIA] Normas Brasil (site do CONFEF bloqueou)
- **Psicologia (CFP):** **Res. CFP 9/2024** (vigência ago/2024) revogou a 11/2018 e a 04/2020: avaliar se a tecnologia serve ao caso (sigilo, risco, identidade, idade); em risco à vida ou violência, considerar presencial ou rede de proteção e registrar (art. 5); só território brasileiro (art. 6); contrato diz a tecnologia usada e como protege o sigilo (art. 7). [SECUNDÁRIA] Normas Brasil. **Res. CFP 001/2009:** registro documental obrigatório, **guarda mínima de 5 anos**, acesso integral do paciente ao prontuário, papel ou digital. [OFICIAL] CRP-SP. **Res. CFP 6/2019:** documentos psicológicos e material que os fundamentou guardados 5 anos. [SECUNDÁRIA] Cadastro e-Psi ainda exigido ou não: [NÃO CONFIRMADO]. Norma do CFP sobre IA: não encontrada [NÃO CONFIRMADO]. **Código de Ética Profissional do Psicólogo (Res. CFP 10/2005):** sigilo profissional e hipóteses de quebra [artigos a conferir]; pedido de terceiro (seguradora, empregador, escola) só com autorização do paciente e limitado ao necessário.
- **Medicina (CFM):** Res. CFM 2.314/2022 (telemedicina): plataformas e guarda de dados **com sede no Brasil, inscritas no CRM e com diretor técnico médico** (art. 17), prontuário com nível NGS2, documentos com ICP-Brasil, termo de consentimento. [OFICIAL] **Res. CFM 2.454/2026** (IA na medicina, vigência por volta de 26/08/2026): IA só apoio, palavra final do médico, paciente informado. [OFICIAL] notícia do CFM
- **Prontuário eletrônico (Lei 13.787/2018):** integridade, autenticidade e confidencialidade, com certificado ICP-Brasil "ou outro padrão legalmente aceito" (art. 2º); proteção contra acesso não autorizado (art. 4º); **guarda mínima de 20 anos** a partir do último registro (art. 6º); LGPD se aplica (art. 1º). [OFICIAL] Como convivem os 20 anos da lei com os 5 anos da CFP 1/2009 no prontuário de psicólogo: [NÃO CONFIRMADO]. Regra da casa até um advogado responder: no Zelo, não apagar prontuário antes de 20 anos sem decisão escrita do controlador (a psicóloga) e parecer.
- **Nutrição, manual de telenutrição do CFN (revisão de setembro de 2026):** cadastro no e-Nutricionista; TCLE guardado; não gravar sessão com dado sensível; prontuário completo; plataforma segura e criptografada; prescrição datada e assinada digitalmente (de preferência assinatura avançada ou qualificada); **autorização do responsável para menor de 16 anos desacompanhado**. [OFICIAL] manual do CFN
- **CFP 9/2024, pontos que pesam no Zelo:** a psicóloga escolhe a plataforma e **informa ao cliente quais recursos tecnológicos garantem o sigilo** (art. 7º, parágrafo único); verificar a faixa etária (art. 4º, VIII, c); meios para urgência e emergência (art. 4º, VI). [OFICIAL reprodução do texto] Um Zelo que publica uma página técnica de segurança facilita esse dever das clientes.
- **Publicidade e depoimento na psicologia:** regras do Código de Ética do psicólogo e de norma do CFP sobre publicidade e uso de depoimento: [NÃO CONFIRMADO] nesta pesquisa. Até conferir, tratar depoimento de paciente como proibido na prática (expõe dado de saúde e o sigilo profissional) e mandar o psicólogo conferir com o CFP.
- **Telessaúde (Lei 14.510/2022, art. 26-A a 26-H da Lei 8.080):** vale para **todas** as profissões de saúde; consentimento; direito de recusar e ter atendimento presencial; LGPD, Marco Civil e CDC; conselhos normatizam a ética. [OFICIAL]
- **ANVISA, software como dispositivo médico:** RDC 657/2022: app e SaaS podem ser dispositivo médico; **fora da regra** o software de **bem-estar** (hábitos saudáveis sem finalidade de prevenção, diagnóstico, tratamento) e a gestão administrativa e financeira; classes I e II pedem notificação, III e IV registro. [OFICIAL] RDC 751/2022 classifica o risco. [SECUNDÁRIA] O LifeFit fica como bem-estar enquanto não diagnosticar nem prometer resultado clínico; alerta clínico futuro pede análise de enquadramento.

## J12. Imóveis e outros setores

- **Corretores:** Lei 6.530/1978: intermediar imóvel é do corretor inscrito; art. 20, III proíbe anunciar proposta sem autorização escrita do proprietário. [OFICIAL] **Res. COFECI 1.065/2007:** anúncio, inclusive em site e rede social, com **número do CRECI** junto do nome, letra F ou J, em fonte de **pelo menos 25% do tamanho do nome**; sem apelido. [OFICIAL via CRECI-RJ e CRECI-ES; texto da resolução não aberto]
- **Marketplace (STJ):** o site que só anuncia (classificados) não responde pela venda; o intermediador que participa da negociação e cobra comissão responde como fornecedor; fraude fora da plataforma é fato de terceiro (REsp 1.880.344, 2021; REsp 1.836.349/SP, 2022; REsp 1.444.008, 2016; REsp 1.383.354/SP, 2013: dever de identificar o vendedor). [OFICIAL notícia do STJ · SECUNDÁRIA para os demais]
- **Venda na Shopee e loja própria:** o lojista é fornecedor pleno (CDC, Decreto 7.962, arrependimento, responsabilidade pelo produto, art. 12 e seguintes); a plataforma pode responder junto. Termos da API da Shopee não lidos [NÃO CONFIRMADO]. Exigências do Inmetro para placa luminosa não pesquisadas [NÃO CONFIRMADO].

## J13. Publicidade

- **CONAR (Código e anexos):** G (saúde e emagrecimento: seguir o conselho, sem testemunho de leigo, sem prometer cura); H (alimentos: alegação de saúde só dentro do registro oficial); I (dietéticos: sem sugerir cura ou prevenção); Q (testemunhais); art. 27 (alegação precisa de prova); art. 37 (sem apelo imperativo a criança). [OFICIAL] conar.org.br
- **Guia de publicidade por influenciadores, 2ª edição:** aplicado desde 01/06/2026, substitui o de 2021, vale para avatar e conteúdo por IA, prefere a ferramenta de "conteúdo pago" da plataforma. [SECUNDÁRIA] KLA
- **Suplementos:** só as alegações da lista positiva da IN 28/2018 (Anvisa); tratar, curar ou prevenir doença é alegação de medicamento, vedada. [OFICIAL] Anvisa, 16/01/2025
- **O que um app de saúde não diz:** garantia de resultado (CFN 856; CONAR G); "antes e depois" de paciente (CFN 856); curar, tratar ou prevenir doença (CONAR H e I; Anvisa; e deixaria de ser bem-estar na RDC 657); medir sinal vital só com sensores do celular (Apple 1.4.1); pessoa gerada por IA que engane (CFN 856); testemunho de leigo em emagrecimento (CONAR G); apelo de compra a criança (CONAR 37).
- **Publicidade enganosa ou abusiva:** CDC art. 36 a 38 (identificação como publicidade, enganosa, abusiva; ônus da prova de quem anuncia). [OFICIAL quanto ao art. 37 §1, lido; demais artigos citados de memória da lei, conferir]

## J14. O que muda rápido e onde conferir

**Reconferir até 17/01/2027 (ou antes, se o assunto aparecer):**

| Assunto | Situação em 19/10/2026 | Onde conferir |
| :---- | :---- | :---- |
| PL 2.338/2023 (IA) | Aguardando parecer na Câmara; votação depois das eleições (2º turno em 25/10/2026); se mudar, volta ao Senado | Ficha de tramitação da Câmara (idProposicao=2487262) |
| Guia definitivo de aferição de idade e guia de escopo para fornecedores de TI (ECA Digital) | Propostas; versão final não vista | gov.br/anpd, página "ECA Digital" |
| Revisão da Res. ANPD 1/2021 (fiscalização) | Consulta até 26/10/2026 | gov.br/anpd, Participa + Brasil |
| Revisão da Res. ANPD 4/2023 (dosimetria) | Consulta até 30/11/2026, audiência 29/10/2026 | idem |
| Portaria 16/2021 virando resolução | Consulta até 23/11/2026 | idem |
| Fiscalização do ECA Digital e do Marco Civil | Prevista a partir de janeiro de 2027 | gov.br/anpd |
| Critério de "pequeno provedor" (art. 16-P do Decreto 8.771) | Não definido | gov.br/anpd, página "Marco Civil da Internet" |
| PDLs 398 e 460 de 2026 (sustar o Decreto 12.975) | Andamento não lido | camara.leg.br |
| Tese literal do Tema 987 depois dos embargos e alcance dos 60 dias | Acórdão não lido | portal.stf.jus.br (RE 1.037.396) |
| Regulamentos pendentes da ANPD (direitos dos titulares, RIPD, dados de saúde, segurança mínima, IA e art. 20) | Nenhum aprovado | gov.br/anpd, legislação |
| Agenda Regulatória 2027-2028 | Subsídios encerrados em 16/10/2026 | gov.br/anpd |
| Novas decisões de adequação internacional | Só a UE | gov.br/anpd |
| SAC: Decreto 13.135/2026 | Vigência por volta de 02/11/2026 | Planalto |
| PL 4734/2024 (renovação automática) e PLP 25/2026 (software no MEI) | Em comissão | camara.leg.br |
| Taxas do INPI (e-Software R$ 210 x R$ 1.350; marca) | Conflito de leitura | gov.br/inpi, tabela de retribuições |
| Apple App Review Guidelines e acordo CADE x Apple | Atualizadas em 16/10/2026; acordo em vigor desde 18/06/2026 | developer.apple.com/app-store/review/guidelines e /support/app-distribution-in-brazil |
| Google Play (verificação de desenvolvedor, cobrança alternativa no Brasil, Age Signals) | Verificação desde 30/09/2026 no Brasil | support.google.com/googleplay/android-developer |
| Conselhos profissionais (CFP sobre IA, CFN 856/2026, CONFEF) | CFP prometeu norma de IA; CFN 856 com vigência a confirmar | site.cfp.org.br, cfn.org.br, confef.org.br |
| ANVISA, software como dispositivo médico (RDC 751 x 185; voto CD 440/2026) | Não confirmado | gov.br/anvisa |
| Reforma tributária (CBS/IBS) | Campos informativos desde 03/08/2026; CBS cheia em 2027 | Contador; Receita Federal |

**Fontes oficiais de partida (abrir antes da memória):**

- Leis e decretos: planalto.gov.br (texto compilado) e in.gov.br (DOU).
- ANPD: gov.br/anpd (legislação, guias, ECA Digital, Marco Civil, consultas).
- Tribunais: portal.stf.jus.br, stj.jus.br (pesquisa de jurisprudência e Informativos).
- Congresso: camara.leg.br e www25.senado.leg.br (ficha de tramitação).
- Consumidor: consumidor.gov.br, gov.br/mj (Senacon).
- Propriedade intelectual: gov.br/inpi; registro.br (domínio) e SACI-Adm.
- Conselhos: cfn.org.br, confef.org.br, site.cfp.org.br, portal.cfm.org.br, cofeci.gov.br.
- ANVISA: gov.br/anvisa. Publicidade: conar.org.br.
- Lojas: developer.apple.com (App Review Guidelines) e support.google.com/googleplay/android-developer (Políticas do Play).

---

## Anexo. Consequências práticas por produto (leitura da pesquisa, a conferir caso a caso)

**Comum a todos**

1. Encarregado: se a empresa não for pequeno porte elegível, ato escrito e nome e contato no site; se for, pelo menos um canal com o titular (J1).
2. Registro das operações por produto; relatório de impacto para LifeFit, Zelo e para o uso de LLM (J1).
3. Transferência: CPC sem alteração para Gemini, Claude e qualquer subprocessador fora do país; página em português sobre a transferência; conferir DPAs (J1).
4. Incidente: plano, modelo dos 12 itens, 3 dias úteis, registro por 5 anos (J1, J5).
5. Direitos do titular: fluxo de acesso, correção, exclusão e portabilidade, resposta completa em até 15 dias, exportação (J1).
6. Marco Civil: logs de acesso por 6 meses (IP, data e hora, porta lógica), em sigilo, só com ordem judicial; nada além da finalidade (J3).
7. Cookies nos sites públicos (Linktor, páginas de venda): rejeitar na primeira camada, nada pré-marcado (J1).
8. Segurança: MFA da equipe, controle de acesso (RLS ajuda), criptografia, inventário de acessos, backup, política escrita (J5).
9. LLM: ver J4.
10. Lojas: política dentro do app, exclusão de conta no app (e na web, no Google), aviso antes de mandar dado a IA de terceiros, rótulos de privacidade e Data safety corretos (J10).

**LifeFit**

11. Dado de saúde (prato, peso, dor, humor), rota de GPS e foto: consentimento específico e destacado por finalidade; avaliar tutela da saúde quando quem trata é a nutricionista ou o personal (J1).
12. Menores: criança com consentimento de um dos pais e esforço razoável de verificação; adolescente com melhor interesse. Como aceita menores, **entra no ECA Digital** (aplicação graduada): padrão mais protetivo, supervisão parental viável, **notificações e recompensas limitadas por padrão para menor** (conversa com a gamificação do LUDO), **geolocalização restrita por padrão** (rota da corrida desligada para menor), sem perfilamento para publicidade, sem caixa de recompensa, canal de denúncia de violação de direitos. Onde a idade decidir algo, autodeclaração e CPF sozinhos não bastam (J2).
13. Comunidade e receitas: canal de denúncia permanente, devido processo (aviso ao autor, motivo, contestação), retirada de conteúdo criminoso após notificação, termos que descrevem o sistema de notificações, registro das decisões e relatório anual de transparência; provável "pequeno provedor", critério não definido (J3).
14. ANVISA: bem-estar fica fora da RDC 657; se a IA sugerir diagnóstico, dose ou terapia, pedir enquadramento (J11).
15. Nutricionista e personal no app: TCLE, prontuário, prescrição assinada, nada de gravação, autorização do responsável para menor de 16; nome e CRN ou CREF visíveis; responsável técnico com CREF se vender treino online (J11).
16. Cobrança dentro do app: compra digital passa pelas lojas; treino ou consulta 1:1 em tempo real pode cobrar fora (Apple 3.1.3(d)); para menores, nada de oferta fora do app na Apple Brasil (J10).

**Zelo**

17. Prontuário psicológico é sensível e sob sigilo profissional: criptografia em repouso e em trânsito, acesso só da psicóloga, registro de quem acessou o quê, guarda de pelo menos 5 anos (CFP 1/2009) avaliando os 20 anos da Lei 13.787, exportação para paciente e representante (J11).
18. O Zelo é **operador**; a psicóloga é a controladora: DPA com cada profissional (J1).
19. Página técnica de segurança para a psicóloga cumprir o art. 7º da CFP 9/2024 (J11).
20. Claude API no Zelo: dado clínico aos EUA exige CPC, modo sem treino e retenção mínima, consentimento livre e informado do paciente antes de usar IA em dado psicológico (posicionamento do CFP), e a IA nunca decide nem fala com o paciente como terapeuta (J4).
21. Menores via responsável: consentimento parental para criança, verificação da faixa etária (CFP 9/2024); se menores acessarem o app, ECA Digital graduado (J2).
22. Cobrança por Pix/Asaas: dado financeiro é critério de incidente relevante (J1). Assinatura das psicólogas: CDC aplicado por regra da casa (vulnerabilidade técnica), arrependimento de 7 dias, cancelamento tão fácil quanto contratar (J6).

**ERP com NF-e, Central de Lojas e Linktor**

23. ERP e Central de Lojas são **operadores** dos dados dos clientes dos lojistas: DPA com o lojista; NF-e com base em obrigação legal (art. 7º, II); prazo de guarda fiscal com o contador (J9).
24. ERP vendido a empresas tende a ficar fora do CDC (finalista mitigada), mas o contrato precisa de licença, nível de serviço, limite de responsabilidade, saída com exportação dos dados e DPA (J6, J7).
25. Linktor: leads com consentimento ou legítimo interesse (com teste de balanceamento e opção de sair); cookies conforme o guia; CRECI do corretor no anúncio (COFECI 1.065/2007); retirada de anúncio ilícito ou enganoso mediante notificação, com atenção especial a anúncio pago (Tema 987, Decreto 12.975); se só anuncia, não responde pela venda; se intermedia e cobra comissão, responde como fornecedor (J3, J12).

*Fim da base de conhecimento do MURDOCK v1.1 (conteúdo igual ao da v1.0 da TÊMIS; só o nome mudou).*
