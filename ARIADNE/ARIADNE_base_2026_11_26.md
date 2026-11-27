# ARIADNE · Base viva de 26/11/2026

Base do `ARIADNE_v1_0.md`. Fatos que mudam: as regras do perfil da empresa e das avaliações, os robôs das IAs, os tipos de schema por ramo, os guias do ramo no Brasil e de onde veio a ideia. Selos: **[OFICIAL]** página da própria fonte, lida nesta data; **[SECUNDÁRIA]** blog, estudo ou ferramenta de terceiro; **[CASA]** decisão da família; **[CONFERIR]** não lido na fonte nesta data. **Reconferir até 26/02/2027.** Nesta primeira base, as páginas do Google, da OpenAI, da Anthropic e dos conselhos não foram abertas pelo agente: o que está aqui veio das skills lidas em quarentena (parte E) e fica `[CONFERIR]` até a primeira rodada de verdade abrir cada fonte e gravar a data.

---

## A. Perfil da empresa no Google e avaliações

| # | Ponto | Regra | Selo |
| :-- | :---- | :---- | :---- |
| A1 | Nome | O nome real, o da fachada e dos documentos; cidade ou serviço acrescentados ferem as diretrizes e podem suspender o perfil | [CONFERIR] (diretrizes de representação do Google) |
| A2 | Endereço | Só onde o negócio atende de verdade; quem vai até o cliente esconde o endereço e põe área de atendimento (limite de cerca de 2 horas de carro da base); endereço virtual e caixa postal não valem | [CONFERIR] |
| A3 | Fatores de posição local | O Google cita três: relevância, distância e destaque; e diz que ninguém paga por posição melhor no resultado local | [CONFERIR] (ajuda do Perfil da Empresa) |
| A4 | Avaliações | Proibido avaliação falsa, comprada, em troca de desconto ou brinde, e pedir só a quem gostou (*review gating*); pedir a todo cliente pode | [CONFERIR] (política de conteúdo de avaliações) |
| A5 | Sugestões de alteração | Terceiros sugerem mudanças; o dono tem poucos dias (4, na última conferência da fonte) para aceitar ou recusar antes de o Google publicar | [SECUNDÁRIA] (Boring Marketing, *google-business-profile*) |
| A6 | Botão de mensagem | O Maps mostra "Mensagem" ao lado de "Ligar"; mensagem sem resposta é cliente perdido | [SECUNDÁRIA] |
| A7 | Posts | O Google não confirma post como fator de posição; medir pelas visualizações e ligações | [SECUNDÁRIA] |
| A8 | Leitura das avaliações | Contar à mão pela ordem "Mais recentes"; raspador de avaliações fere os termos do Google; a API Places devolve no máximo 5 avaliações por lugar | [SECUNDÁRIA] |
| A9 | Pesos do SEO local (estudo de mercado) | Sinais do perfil cerca de 32% do peso do mapa; avaliações cerca de 20%; proximidade explica cerca de 55% da variação | [SECUNDÁRIA] (Whitespark 2026 e Search Atlas, citados pela *Claude SEO*; não conferidos) |
| A10 | Pesos da ARIADNE | Perfil 25, avaliações 20, página 20, NAP 15, schema 10, busca por IA 10 (a *Claude SEO* usa "links locais" onde a casa usa "busca por IA") | [CASA] |

## B. Robôs das IAs (qual decide o quê)

| Robô | Dono | Para que | Selo |
| :---- | :---- | :---- | :---- |
| `Googlebot` | Google | Busca do Google e Visão Geral criada por IA | [CONFERIR] |
| `Google-Extended` | Google | Treino e base do Gemini; **não** muda a busca do Google | [CONFERIR] |
| `OAI-SearchBot` | OpenAI | Decide a citação no ChatGPT Search | [CONFERIR] |
| `GPTBot` | OpenAI | Só treino | [CONFERIR] |
| `Claude-SearchBot` | Anthropic | Decide a citação na busca do Claude | [CONFERIR] |
| `ClaudeBot` | Anthropic | Só treino | [CONFERIR] |
| `PerplexityBot` | Perplexity | Busca do Perplexity | [CONFERIR] |
| `Applebot` / `Applebot-Extended` | Apple | Busca (Siri, Spotlight) / só a opção de não treinar | [CONFERIR] |
| `CCBot`, `Bytespider` | Common Crawl, ByteDance | Treino | [CONFERIR] |

Regra da casa: bloquear o robô de busca tira o negócio das respostas (o script marca FALTA); bloquear só o de treino é decisão do Matheus (AVISO). Fonte da tabela: *Claude SEO*, `seo-geo` (maio de 2026), que cita as páginas de cada empresa. [SECUNDÁRIA] até abrir cada uma.

## C. Schema por ramo (JSON-LD)

| Ramo | Tipo | Selo |
| :---- | :---- | :---- |
| Psicólogo | `Psychologist` (subtipo de `MedicalBusiness`) | [CONFERIR] (schema.org) |
| Dentista, médico, clínica | `Dentist`, `Physician`, `MedicalClinic` | [CONFERIR] |
| Confeitaria, cookies | `Bakery` | [CONFERIR] |
| Loja | `Store` e subtipos | [CONFERIR] |
| Agência, serviço profissional | `ProfessionalService` | [CONFERIR] |
| Assistência técnica | `ElectronicsStore` ou `LocalBusiness` com `ProfessionalService` | [CONFERIR] |

Campos mínimos: `name`, `address`, `telephone`, `openingHoursSpecification`, `areaServed` (quem vai até o cliente), `sameAs` (os perfis), `url`. Tem que bater com o que a página mostra.

## D. Guias e citações no Brasil

| Ramo | Onde o cliente procura | Selo |
| :---- | :---- | :---- |
| Saúde (psicólogo, nutricionista, dentista) | Doctoralia, BoaConsulta, site do conselho | [CONFERIR] |
| Comida | iFood, TripAdvisor, Google | [CONFERIR] |
| Serviço em casa | GetNinjas, Google | [CONFERIR] |
| Todos | Google, Apple (Apple Business Connect), Bing Places, Instagram, Facebook | [CONFERIR] |
| Regra de publicidade | Psicólogo: CFP (depoimento, promessa de resultado e preço em anúncio têm regra); médico: CFM; advogado: OAB | [CONFERIR] com o MURDOCK |

## E. De onde veio a ideia

| # | Origem | O que aproveitamos | Selo |
| :-- | :---- | :---- | :---- |
| E1 | `AgriciDaniel/claude-seo` (MIT, 26 sub-skills, 19 subagentes), lida em quarentena em 26/11/2026; DIÓGENES: BLOQUEAR (ganchos, mais de 600 arquivos, caractere de direção de texto num script) | As 6 dimensões do SEO local com pesos, a tabela dos robôs, "dá para citar" na busca por IA. Nada copiado; nada instalado | [OFICIAL] (licença lida) |
| E2 | `boringmarketer/boring-marketing-skills` (MIT), skills *google-business-profile*, *reviews*, *local-seo-plan*, *service-area-pages*, *keyword-research*, *first-screen-check*, *ai-search*, *site-audit*; DIÓGENES: THOMAS, 0 crítico | Comparação com os 3 primeiros do mapa e os riscos do perfil (8.1), onde as avaliações empacam (8.2), página por cidade só com prova local (8.3), primeira tela no celular (8.4), fontes grátis de busca e os três estados (seção 7). Adaptado ao Brasil, com crédito | [OFICIAL] (licença lida) |
| E3 | Post do Instagram com 7 skills (26/11/2026) | O pedido do Matheus | [SECUNDÁRIA] |
