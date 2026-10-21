# MURDOCK · Revisão geral de 20/10/2026 · E: o que não consegui abrir (lista para a próxima rodada)

Tudo abaixo ficou **sem conferência** em 20/10/2026 e continua na base com a etiqueta e a data de 19/10/2026 (ou [NÃO CONFIRMADO], quando já estava assim). Nada aqui foi marcado como conferido. Motivo: o proxy de saída do ambiente de revisão respondeu "403 (policy denial)" ao CONNECT para os hosts abaixo (teste feito host a host com `curl`, uma passada, às 22h30 de 20/10/2026, fuso de São Paulo); a ferramenta WebFetch devolveu "ENOTFOUND" para os mesmos hosts; e a cota compartilhada de WebSearch da rodada acabou depois da quinta busca (a sexta foi negada). Hosts que abriram: developer.apple.com, www.anthropic.com, cloud.google.com (github.com e raw.githubusercontent.com respondem, mas não servem de fonte oficial de lei).

## Hosts bloqueados (403 no proxy)

www.planalto.gov.br · www.gov.br (ANPD, INPI, Anvisa, Inmetro, SPA/Fazenda) · www.in.gov.br · portal.stf.jus.br · noticias.stf.jus.br · www.stj.jus.br · www.camara.leg.br · www2.camara.leg.br · www.senado.leg.br · www.lexml.gov.br · legislacao.presidencia.gov.br · site.cfp.org.br · www.cfn.org.br · conar.org.br · support.google.com · play.google.com · policies.google.com · ai.google.dev · business.safety.google · docs.cloud.google.com · trust.anthropic.com · vercel.com · supabase.com · www.conjur.com.br · www.migalhas.com.br · www.mattosfilho.com.br · www.trenchrossi.com · www.normasbrasil.com.br · www.jusbrasil.com.br · www.apple.com · webkit.org.

## Lista do DÉDALO (ponto 3 do pedido) e ponto 4 da ficha da v1.1: URL pronta para a próxima rodada

| # | O que conferir | URL de partida | O que a base diz hoje |
| :---- | :---- | :---- | :---- |
| 1 | Tese literal do Tema 987 depois dos embargos (26/06/2025 e 2026) e alcance dos 60 dias | https://portal.stf.jus.br/jurisprudenciaRepercussao/verAndamentoProcesso.asp?incidente=5160549&numeroProcesso=1037396&classeProcesso=RE&numeroTema=987 e https://noticias.stf.jus.br/postsnoticias/plataformas-terao-60-dias-para-implementar-medidas-estruturais-decide-stf/ | J3: só por busca (embargos concluídos em 17/06/2026; 60 dias da ata dos embargos); tese literal e alcance [NÃO CONFIRMADO] |
| 2 | Decreto 12.880/2026: o que é (regulamento do ECA Digital?) e artigos | https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2026/decreto/D12880.htm | J2: existe (OFICIAL), conteúdo SECUNDÁRIA, artigos [NÃO CONFIRMADO] |
| 3 | Critério de "pequeno provedor" (Decreto 12.975/2026, art. 16-P do Decreto 8.771) | https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2026/decreto/D12975.htm e https://www.gov.br/anpd (página Marco Civil) | J3: não definido |
| 4 | Lei 15.211/2025 (ECA Digital): vigência 17/03/2026 (art. 41-A), deveres, verificação de idade (art. 9º), caixas de recompensa (art. 20), publicidade (arts. 22 e 26), fiscalização pela ANPD (Decreto 12.622/2025) | https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2025/lei/L15211.htm | J2: OFICIAL de 19/10 |
| 5 | Lei 15.352/2026 (ANPD vira agência; art. 41-A da 15.211) | https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2026/lei/L15352.htm | J1: OFICIAL de 19/10 |
| 6 | Res. CD/ANPD 2/2022 (pequeno porte) e tetos em reais (LC 123/2006, art. 3º; LC 182/2021, art. 4º) | https://www.gov.br/anpd/pt-br/documentos-e-publicacoes/ (legislação) · https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp123.htm · https://www.planalto.gov.br/ccivil_03/_ato2019-2022/2021/lcp/lcp182.htm | J1: tetos [NÃO CONFIRMADO] |
| 7 | Res. CD/ANPD 4/2023 (dosimetria), Apêndice I, multa sem faturamento | https://www.gov.br/anpd (legislação) · https://www.in.gov.br | J1: SECUNDÁRIA; Apêndice I [NÃO CONFIRMADO] |
| 8 | Res. CD/ANPD 1/2021 (fiscalização) e a revisão em consulta (até 26/10/2026) | https://www.gov.br/anpd · https://www.gov.br/participamaisbrasil | J1: forma de notificação e prazos [NÃO CONFIRMADO] |
| 9 | Guia de aferição de idade da ANPD: publicado? Guia de escopo para fornecedores de TI | https://www.gov.br/anpd/pt-br/assuntos/eca-digital | J2: propostas; guia final [NÃO CONFIRMADO] |
| 10 | Res. CD/ANPD 15/2024 (incidentes; dever do operador), 18/2024 (encarregado), 19/2024 (transferência) | https://www.gov.br/anpd (legislação) | J1: OFICIAL de 19/10; dever do operador [NÃO CONFIRMADO] |
| 11 | PL 2.338/2023 (IA): situação na Câmara | https://www.camara.leg.br/proposicoesWeb/fichadetramitacao?idProposicao=2487262 | J4: "Aguardando parecer" em 19/10 |
| 12 | DPA da Vercel e da Supabase (cláusulas-padrão da ANPD?) | https://vercel.com/legal/dpa · https://supabase.com/legal/dpa · https://supabase.com/legal/privacy | J1: [NÃO CONFIRMADO] (Google Cloud e Anthropic foram lidos: ver D) |
| 13 | Cobertura da Gemini API (AI Studio) pelo DPA do Google Cloud; termos da Vertex AI (treino, residência, menores) | https://ai.google.dev/gemini-api/terms · https://docs.cloud.google.com/vertex-ai/generative-ai/docs/data-governance · https://cloud.google.com/terms/service-terms | J4: [NÃO CONFIRMADO] |
| 14 | Taxa do registro de programa de computador no INPI (e-Software, GRU 730) em 2026: R$ 210 x R$ 1.350; desconto de 50% | https://www.gov.br/inpi/pt-br/servicos/programas-de-computador · https://www.gov.br/inpi/pt-br/servicos/tabelas-de-retribuicao | J8: conflito de leitura [NÃO CONFIRMADO] |
| 15 | Prontuário do psicólogo: Res. CFP 1/2009 (art. 4º, §1º), Res. CFP 5/2010, Res. CFP 6/2019 (art. 15), Res. CFP 9/2024; Lei 13.787/2018 (arts. 1º, 2º, 6º) | https://site.cfp.org.br/legislacao/ · https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/L13787.htm | J11: escrito com os textos de 19/10 e a recomendação de 20 anos; literal a reconferir |
| 16 | RDC Anvisa 751/2022 (classificação de risco; revogou a RDC 185/2001?) e RDC 657/2022 (software como dispositivo médico); voto CD 440/2026 | https://www.gov.br/anvisa/pt-br/assuntos/regulamentacao/legislacao | J11: [NÃO CONFIRMADO] |
| 17 | Lei 14.063/2020 (assinaturas eletrônicas), art. 2º, parágrafo único, e art. 4º | https://www.planalto.gov.br/ccivil_03/_ato2019-2022/2020/lei/L14063.htm | J7: OFICIAL de 19/10 |
| 18 | Decreto 11.491/2023: objeto (o pedido diz "cancelamento de serviços"; não identificado) | https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2023/decreto/D11491.htm | J6: [NÃO CONFIRMADO]; não citar como norma de cancelamento |
| 19 | Google Play: política de exclusão de conta e dados, Data safety, Age Signals API, cobrança alternativa no Brasil, verificação de desenvolvedor | https://support.google.com/googleplay/android-developer/answer/13327111 · https://support.google.com/googleplay/android-developer/answer/10787469 · https://support.google.com/googleplay/android-developer/answer/16155802 | J10: de 19/10 |
| 20 | Lei 14.790/2023 (apostas de quota fixa) e MP 1.394/2026 (publicidade de apostas) | https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2023/lei/L14790.htm · https://www.congressonacional.leg.br/materias/medidas-provisorias | Não estava na base; J14 cita via PARKER [SECUNDÁRIA] e a Apple [OFICIAL] |
| 21 | Marco Legal dos Games (Lei 14.852/2024): o que diz sobre menores, caixas de recompensa e classificação | https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2024/lei/L14852.htm | Não estava na base; [NÃO CONFIRMADO] |
| 22 | Lei 5.768/1971 e normas da SPA/MF (Portaria SEAE 7.638/2022; Portaria SPA/MF 1.818/2026); taxas | https://www.planalto.gov.br/ccivil_03/leis/l5768.htm · https://www.gov.br/fazenda/pt-br/assuntos/promocao-comercial | J6: via PARKER [SECUNDÁRIA] |
| 23 | CFN: Res. CFN 856/2026 (vigência 23/01/2027; resolução de 20/07/2026 que adiou), Res. CFN 702/2021, Res. CFN 599/2018 | https://www.cfn.org.br/index.php/legislacao/ | J11: via DEMÉTER [SECUNDÁRIA] |
| 24 | Lei 10.826/2003 (arma impressa: fabricar, montar, modificar; réplica e simulacro) e Inmetro (brinquedo; LED, Portaria 231/2026?) | https://www.planalto.gov.br/ccivil_03/leis/2003/l10.826.htm · https://www.gov.br/inmetro | J8 e J12: [NÃO CONFIRMADO] |
| 25 | Subprocessadores da Anthropic (locais de tratamento) | https://trust.anthropic.com/subprocessors | J1: não aberto |
| 26 | Google Cloud "Alternative Transfer Solution" (há solução alternativa para o Brasil?) | https://cloud.google.com/terms/alternative-transfer-solution | J1: página carregou só o título |
| 27 | Parecer `lifefit/demeter/temis-parecer-demeter-v0.md` (19/10/2026) | branch `claude/project-thread-i1ozyr`, commit 8678dfa (ficha da DEMÉTER v1.1); projeto Dédalo, pasta `lifefit/demeter/` | Não está em `agentes/` nem no clone do LifeFit |

## Buscas feitas (cota: 5 de 5 antes do bloqueio)

1. "STF Tema 987 tese embargos de declaração 2026 artigo 19 Marco Civil da Internet texto da tese" (padrão).
2. "Gemini API Additional Terms of Service 'under the age of 18' 'likely to be accessed' minors age requirements" (domínio ai.google.dev).
3. "Gemini API terms 'Unpaid Services' 'improve' 'human reviewers' 'Do not submit sensitive, confidential, or personal information'" (domínio ai.google.dev).
4. "mattosfilho STF atualiza teses fixadas Tema 987 embargos junho 2026 texto da tese '60 dias' adequação provedores" (estendida).
5. "'Plataformas terão 60 dias para implementar medidas estruturais' STF embargos Marco Civil quais plataformas alcance": **negada** (cota da rodada esgotada).

Buscas que ficaram para a próxima rodada, nesta ordem (o que muda dinheiro, lei ou decisão primeiro): Lei 15.211 (texto) e Decreto 12.880; critério de pequeno provedor; Res. CD/ANPD 2/2022 e tetos; Res. 4/2023 Apêndice I; guia de aferição de idade; PL 2.338; INPI e-Software; CFP x Lei 13.787; RDC 751 e 657; Google Play; Lei 14.790 e MP 1.394/2026; Lei 14.852; Lei 5.768 e SPA; CFN 856 e 702; Lei 10.826 e Inmetro; Vercel e Supabase; Vertex AI.
