# LUDO: notas da pesquisa da revisão geral de 2026-10-20

Revisor do LUDO na revisão geral da família de agentes de 20/10/2026, pedida pelo Matheus. Estas notas registram cada fato conferido (URL aberta, o que a página diz, data, rótulo de força) e o que não abriu. O que entrou no prompt e na base cita estas notas pela ficha (seção 6).

## Condições da sessão

- A busca na web (WebSearch) funcionou: cerca de 28 buscas, dentro do limite de 25 a 40 do brief.
- O WebFetch não resolvia nomes (erro ENOTFOUND em todos os domínios). O proxy de saída só deixou abrir, por `curl`, `developer.apple.com`, `developer.android.com`, `raw.githubusercontent.com` e `api.github.com`; Planalto, Senado, Câmara, Diário Oficial, gov.br, w3.org, o site do MDN, OUP, Taylor & Francis, ScienceDirect, PubMed, arXiv, WebKit e ISO responderam 000 ou 403 (recusa de política; não insisti).
- Por isso: as páginas do W3C e do MDN foram lidas nos repositórios oficiais no GitHub (`w3c/wcag`, `mdn/content`, `mdn/browser-compat-data`), o que conta como [OFICIAL]; as leis vieram de páginas que reproduzem o texto e da base do MURDOCK v1.1 (que leu o Planalto em 2026-10-19), o que conta como [SECUNDÁRIA] ou [OFICIAL via MURDOCK]; os estudos vieram pelos resumos nos resultados da busca, [SECUNDÁRIA].
- Os arquivos baixados ficaram no scratchpad da sessão (`fontes/`: `mdn_vibrate.md`, `bcd_navigator.json`, `mdn_prm.md`, `wcag_*.html`, `sc_*.html`, `apple_haptics.md`, `apple_guidelines.html`, `android_haptics.html`, `android_notif2.html`); não foram copiados para o repositório.

## 1. Plataformas e acessibilidade (lidas na fonte, 2026-10-20)

| Fato | O que a página diz | URL | Força |
| :---- | :---- | :---- | :---- |
| Vibration API, suporte | `navigator.vibrate`: Safari e Safari do iOS `version_added: false`; Chrome 32 (desde a 60 exige gesto da pessoa; desde a 55 não funciona em iframe de outra origem); Firefox 16 a 128, removida na 129; Firefox para Android desde a 79 devolve `true` sem vibrar (anotação de abuso); WebView Android 4.4.3. A página do MDN acrescenta: ativação de usuário "pegajosa"; `vibrate(0)` ou `[]` cancela; modo silencioso pode suprimir | https://github.com/mdn/browser-compat-data (`api/Navigator.json`); https://developer.mozilla.org/en-US/docs/Web/API/Navigator/vibrate (lido em `mdn/content`) | [OFICIAL] |
| `prefers-reduced-motion` | Baseline, amplamente disponível desde janeiro de 2020; iOS: Ajustes > Acessibilidade > Movimento > Reduzir movimento; Android 9+: Configurações > Acessibilidade > Remover animações | https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion (lido em `mdn/content`) | [OFICIAL] |
| WCAG 2.2, critérios 1.4.2 (A), 1.4.6 (AAA, 7:1 e 4,5:1 para texto grande), 2.2.2 (A), 2.3.1 (A), 2.3.3 (AAA), 2.5.8 (AA, novo na 2.2, 24 por 24 px CSS com exceções), 4.1.3 (AA) | Textos e níveis dos critérios e páginas "Understanding" | https://github.com/w3c/wcag (textos dos critérios e `understanding/22/`); canônico https://www.w3.org/TR/WCAG22/ (site não abriu) | [OFICIAL] |
| WCAG 2.2 republicada em 12/12/2024 (editorial) | Notícia do WAI | https://www.w3.org/WAI/news/2024-12-12/wcag2updates/ (resumo pela busca) | [SECUNDÁRIA] |
| Apple, App Review 4.5.4 | Push não pode ser exigida para o app funcionar; sem dado sensível, pessoal ou confidencial; sem promoção ou marketing direto salvo aceite explícito com opção de desligar | https://developer.apple.com/app-store/review/guidelines/ | [OFICIAL] |
| Apple HIG, háptica | Padrões do sistema no significado deles; consistência; complementar som e imagem, sincronizados; evitar excesso; curto; opcional | https://developer.apple.com/design/human-interface-guidelines/playing-haptics (versão `.md` da página; a versão HTML exige JavaScript) | [OFICIAL] |
| Android, princípios de háptica | Háptica clara, rica ou zumbida; "entre háptica zumbida e nenhuma, escolha nenhuma" | https://developer.android.com/develop/ui/views/haptics/haptics-principles | [OFICIAL] |
| Android 13 (API 33), `POST_NOTIFICATIONS` | Permissão de execução; pedir em contexto | https://developer.android.com/develop/ui/views/notifications/notification-permission (redireciona para a versão Compose) | [OFICIAL] |
| Web Push no iOS/iPadOS 16.4+ | Só app web na tela de início (manifesto standalone ou fullscreen), pedido dentro de um gesto | Documentação de fornecedores de push (resumo pela busca); https://webkit.org/ não abriu | [SECUNDÁRIA] |

## 2. Lei (2026-10-20)

| Fato | O que a fonte diz | URL | Força |
| :---- | :---- | :---- | :---- |
| ECA Digital, Lei 15.211/2025, vigência | Em vigor desde 17/03/2026 (art. 41-A, incluído pela Lei 15.352/2026); fiscalização efetiva prevista para janeiro de 2027 | MURDOCK v1.1, base J2 (Planalto, 2026-10-19); https://www.legjur.com/legislacao/htm/lei_00152112025 ; https://www.mayerbrown.com/pt/insights/publications/2026/04/enforcement-of-brazils-eca-digital-introduces-new-obligations-for-companies | [OFICIAL via MURDOCK]; [SECUNDÁRIA] |
| Art. 20 | "São vedadas as caixas de recompensa (loot boxes) oferecidas em jogos eletrônicos direcionados a crianças e a adolescentes ou de acesso provável por eles, nos termos da respectiva classificação indicativa." | https://www.vademecumprevidenciario.com.br/legislacao/art/lei_00152112025-20 ; https://www.legjur.com/legislacao/art/lei_00152112025-20 | [SECUNDÁRIA] |
| Art. 2º, IV | Caixa de recompensa: funcionalidade que permite comprar, mediante pagamento, itens virtuais consumíveis ou vantagens aleatórias, sem conhecimento prévio do conteúdo nem garantia de utilidade | https://jus.com.br/artigos/114033/loot-boxes-e-a-regulacao-juridica-das-microtransacoes-em-jogos-eletronicos-necessidade-de-protecao-ao-consumidor ; Nota Técnica MJ 55/2026 (resumo) | [SECUNDÁRIA] |
| Art. 17 | Ferramentas de supervisão parental, inclusive limitar e monitorar o tempo de uso (IV); regulamento (§ 1º); melhor interesse (§ 2º) | https://www.legjur.com/legislacao/art/lei_00152112025-17 | [SECUNDÁRIA] |
| Arts. 1º, 6º, 7º, 8º, 18, 22, 26, 35, 39 | Âmbito "direcionado ou de acesso provável"; vedação de design que induza uso compulsivo; padrão mais protetivo; configurações-padrão no nível mais protetivo com limitação de notificações e recompensas; sem perfilamento para publicidade; sanções (multa até 10% do faturamento, limitada a R$ 50 milhões por infração); aplicação graduada | MURDOCK v1.1, base J2 | [OFICIAL via MURDOCK]; art. 18 literal [NÃO CONFIRMADO] (não obtive o texto) |
| Decreto 12.880, de 18/03/2026, art. 23 | Medidas efetivas (verificação de idade) para impedir acesso de menores a caixas de recompensa, ou versão sem a funcionalidade | Mayer Brown (acima); Nota Técnica MJ 55/2026 | [SECUNDÁRIA] |
| Nota Técnica MJ 55/2026 (out/2026) | MJ pede à ANPD que monitore jogos com caixas de recompensa sem verificação de idade | https://www.gov.br/mj/pt-br/assuntos/noticias-1/mjsp-pede-a-anpd-que-monitore-jogos-eletronicos-com-caixas-de-recompensa-que-nao-implementaram-verificacao-de-idade/NotaTcnican55.pdf (não abriu; resumo pela busca) | [SECUNDÁRIA] |
| TJDFT, 16/06/2026 | 1ª Vara da Infância e da Juventude do DF condena a Riot Games a R$ 15 milhões por dano moral coletivo (caixas de recompensa a menores) | Resumo pela busca (URL do TJDFT não guardada) | [SECUNDÁRIA] |
| Marco Legal dos Games, Lei 14.852/2024 | Em vigor desde 06/05/2024; arts. 2º, 3º § 2º (classificação indicativa e microtransações), 5º (exclui apostas), 15 (interesse superior, canais de escuta), 16 (salvaguardas em jogos com mensagens); sem artigo sobre caixas de recompensa | https://www.legjur.com/legislacao/nivel/lei_00148522024/capitulo-iii-da-protecao-das-criancas-e-dos-adolescentes ; https://www.camara.leg.br/noticias/1058707-entra-em-vigor-marco-legal-da-industria-de-jogos-eletronicos ; https://www12.senado.leg.br/noticias/materias/2024/05/06/marco-legal-dos-jogos-eletronicos-entra-em-vigor | [SECUNDÁRIA] |
| Padrões enganosos no Brasil | Sem norma específica; Senado, Texto para Discussão 359 (abr/2026, opinião dos autores); ConJur (mar e mai/2026): fiscalização incipiente; IBRAC (jun/2026): ICPEN, 642 sites e apps, 75% com padrão manipulativo; Idec: termo "padrões enganosos" | https://www2.senado.leg.br/jspui/handle/id/864841 ; https://www.conjur.com.br/2026-mar-06/dark-patterns-no-e-commerce-brasil-esta-atrasado-em-relacao-a-europa/ ; https://www.conjur.com.br/2026-mai-21/dark-patterns-e-o-paradoxo-do-consentimento-na-lgpd/ ; https://ibrac.org.br/wp-content/uploads/2026/07/Apresentacao-_-Dark-patterns.pdf ; https://idec.org.br/dicas-e-direitos/deceptive-patterns-voce-ja-ouviu-falar-de-padroes-enganosos | [SECUNDÁRIA] |
| CONAR, Anexo X (apostas) | Atualização aprovada em 27/08/2026, em vigor em 27/09/2026; sem guia sobre caixas de recompensa | https://www.demarest.com.br/conar-reforca-exigencias-para-publicidade-no-mercado-de-apostas/ | [SECUNDÁRIA] |
| ANPD, guia de cookies | Caixa pré-marcada não é consentimento | MURDOCK v1.1, base J1 | [OFICIAL via MURDOCK] |
| CDC, arts. 6º IV, 37 § 2º, 39 | Texto não reaberto (Planalto fechado) | https://www.planalto.gov.br/ccivil_03/leis/l8078compilado.htm | [NÃO CONFIRMADO no literal] |

## 3. Evidência (resumos pela busca, 2026-10-20)

| Estudo | O que o resumo diz | URL | Força |
| :---- | :---- | :---- | :---- |
| Nunes & Drèze 2006, JCR 32(4) | Progresso dotado: 300 cartões de lava-rápido (abr/2004); 10 casas com 2 carimbos contra 8 vazias; 34% contra 19% em 9 meses; persistência pelo progresso relativo; um motivo para o presente aumenta o efeito | https://academic.oup.com/jcr/article-abstract/32/4/504/1787425 (não abriu; resumo e fontes que reproduzem) | [SECUNDÁRIA] |
| Gagnon & Peretz 2003, Cognition & Emotion 17(1) | Modo (maior e menor) e andamento em julgamentos alegre e triste; andamento pesa mais; não trata de intervalos consonantes | https://www.tandfonline.com/doi/abs/10.1080/02699930302279 (resumo) | [SECUNDÁRIA] |
| Kao 2020, Entertainment Computing 34 | Quatro versões (nenhum, médio, alto, extremo juice); médio e alto superam nenhum e extremo em experiência, motivação intrínseca, tempo e desempenho | https://doi.org/10.1016/j.entcom.2020.100359 (resumo pelo Semantic Scholar) | [SECUNDÁRIA] |
| EClinicalMedicine 2024;76:102798 | 36 ensaios, apps com e sem gamificação: +489 passos/dia (IC 95% 64 a 914) | https://www.sciencedirect.com/science/article/pii/S2589537024003778 | [SECUNDÁRIA] |
| JMIR Serious Games 2025;13:e64410 | Cardiovascular, 6 ensaios: g 0,32 (IC 0,19 a 0,45; IP 0,02 a 0,62); cerca de 697 passos/dia; acompanhamento g 0,20 com IP cruzando zero | https://www.sciencedirect.com/org/science/article/pii/S2291927925000145 | [SECUNDÁRIA] |
| JMIR Aging 2025;8:e78686 (Chen, Jang, Li, Zong, Yu) | 8 ensaios, 1.454 idosos: mais passos e atividade moderada a vigorosa | https://aging.jmir.org/2025/1/e78686 | [SECUNDÁRIA] |
| Hong & Choi, Gerontechnology | 75 estudos: engajamento e adesão sobem; saúde e bem-estar mistos | https://journal.gerontechnology.org/currentIssueContent.aspx?aid=4979 | [SECUNDÁRIA; ano não confirmado] |
| JMIR Mental Health 2021;8(11):e32199 | 38 estudos, 8.110 pessoas; g −0,27; gamificação não prevê resultado (P 0,38) nem adesão (P 0,40) | https://mental.jmir.org/2021/11/e32199 | [SECUNDÁRIA] |
| Silverman & Barasch 2023, JCR | Sequência quebrada derruba o esforço | https://www.colorado.edu/business/faculty-research/2023/04/19/or-track-how-broken-streaks-affect-consumer-decisions | [SECUNDÁRIA] |
| Preprints e revisões sem URL guardada | Atividade física em crianças e adolescentes (8 estudos, 569, DMP 0,64; ResearchGate); saúde mental em jovens 2026 (27 estudos, N 28.777, g −0,28); Bravo-Aparicio 2025; "Engagement-Efficacy Gap" (Information, 2026); experimento de campo com o app "one sec" | https://www.researchgate.net/publication/394112554_Effectiveness_of_Gamification_Interventions_to_Improve_Physical_Activity_and_Sedentary_Behavior_in_Children_and_Adolescents_Systematic_Review_and_Meta-Analysis_Preprint (os outros sem URL) | [NÃO CONFIRMADO] |

## 4. Cálculos próprios (2026-10-20)

- Harmônicos da onda triângulo (amplitude 1/k², k ímpar): dó5 (523,25 Hz): 3º 1.570 Hz (19,1 dB abaixo), 5º 2.616 Hz (28,0 dB), 7º 3.663 Hz (33,8 dB, acima do teto), 9º 4.709 Hz (38,2 dB). Sol5 (783,99 Hz): 3º 2.352 Hz (19,1 dB), 5º 3.920 Hz (28,0 dB, acima), 7º 5.488 Hz (33,8 dB). Filtro passa-baixa em 3 kHz: 1ª ordem atenua 4,0 dB em 3.663 Hz e 4,3 dB em 3.920 Hz; 2ª ordem (Butterworth) 5,1 e 5,9 dB.
- Harmônicos que cabem abaixo de 3.300 Hz com a margem de 0,5% do LifeFit (`floor((3300 / (f × 1,005) + 1) / 2)` harmônicos ímpares): dó4 até o 11º; mi4 até o 9º; sol4 até o 7º; dó5 e ré5 até o 5º; mi5, sol5, lá5 e dó6 até o 3º (mi5 perde o 5º por causa da margem: 3.296 Hz nominal, 3.313 Hz com +0,5%); mi6 e sol6 só a fundamental.

## 5. Código e arquivos de outros agentes (só leitura, 2026-10-20)

- LifeFit v0.22.0, commit `398ee2d` (2026-10-19): lista de arquivos e achados em `../LIFEFIT_v0_22_0_conferencia.md`. Comando de histórico usado: `git log` nos arquivos de som e confete (último commit que os tocou: `b80ce41`, v0.19.1, 2026-10-18).
- Thomas v6.9, seção 1.1 (contrato com o LUDO) e seção 39 (mapa): conferidos item por item contra a seção 2 do LUDO; resultado na ficha (ponto 13) e na seção 2.2 do prompt.
- MURDOCK v1.1 (seção 2, ficha e base J1, J2 e item 12), DEMÉTER v1.2 (seção 2 e 19.3; ficha, ponto 10), MIDAS v1.1 (seção 2 e indicação), HERMES v1.3 (seção 2), PARKER v1.0 (seção 2), TESEU v1.0 (13.1 a 13.6) e `TESEU/kit/familia.mjs` (formato JSON do parecer).

## 6. Não consegui abrir (lista para a próxima rodada)

Planalto: https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2025/lei/L15211.htm ; https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2024/lei/l14852.htm ; https://www.planalto.gov.br/ccivil_03/leis/l8078compilado.htm ; https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm ; Decreto 12.880/2026 (Planalto e https://www.in.gov.br/web/dou). gov.br: Nota Técnica MJ 55/2026 (PDF) e https://www.gov.br/anpd/pt-br. W3C: https://www.w3.org/TR/WCAG22/ e as páginas "Understanding" no site (lidas no repositório). MDN no site (lido no repositório). Editoras: OUP (Nunes & Drèze), Taylor & Francis (Gagnon & Peretz), ScienceDirect (Kao 2020, EClinicalMedicine), JMIR (textos integrais), PubMed. ISO 24500: https://www.iso.org/standard/46170.html. WebKit: https://webkit.org/.
