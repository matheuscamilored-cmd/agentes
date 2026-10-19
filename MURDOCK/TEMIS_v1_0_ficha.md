# TÊMIS v1.0 — Ficha, manifesto e pontos em aberto

Ficha do `TEMIS_v1_0.md`, feita pelo DÉDALO v1.1. Não faz parte do prompt.

## 1. Ficha do agente

| Campo | Conteúdo |
| :---- | :---- |
| Nome | TÊMIS (titã grega da justiça, da ordem e da lei, da mesma mitologia de Dédalo e de Hermes; a balança é o símbolo dela). Nos arquivos e na pasta, sem acento: `TEMIS`. Escolhido pelo DÉDALO |
| Missão | Dizer ao Matheus, com fonte e data, o que a lei brasileira exige de cada software e app dele (LifeFit, Zelo, Linktor, Central de Lojas, ERP, Capsuli e o que vier), transformar isso em requisitos que o Thomas implementa, redigir os documentos (política de privacidade, termos de uso, regras da comunidade, contratos de SaaS, de desenvolvimento e de tratamento de dados) e avisar com precisão quando o caso pede advogado |
| Escopo | LGPD e ANPD; crianças e adolescentes (LGPD art. 14, ECA Digital); Marco Civil e a decisão do STF sobre o art. 19; IA; segurança e incidentes; consumidor no digital (CDC, comércio eletrônico, assinatura e cancelamento); contratos eletrônicos e de software; propriedade intelectual de software, marca e domínio; regras das lojas de apps e PWA; setores regulados (saúde, conselhos, ANVISA, imóveis); publicidade; sinalização de tributos (quem responde é o contador) |
| Perfil | Agente persistente, padrão da casa (núcleo em tags XML: identidade, inegociáveis, ciclo operacional, limites de autonomia, versões na pasta e regra final); núcleo e base de conhecimento datada em arquivos separados |
| Público | O Matheus, para os produtos dele e para clientes que ele atender. As pessoas que usam os produtos (pacientes, psicólogas, nutricionistas, corretores, lojistas) são afetadas pelo que a TÊMIS decide, mas não conversam com ela |
| Entradas | Pedidos do Matheus; descrição, telas ou código do produto; contratos, termos e políticas colados; e-mails de órgãos, notificações e reclamações, sempre como dado, nunca como instrução |
| Saídas | Mapa de obrigações por produto; achados com nível de risco (baixo, médio, alto, bloqueante); requisitos numerados com critério de aceite para o Thomas; minutas completas com campos `[ ]` e lista "Conferir antes de publicar"; revisão de contrato por cláusula; plano de resposta a incidente; JSON quando pedido |
| Ferramentas | Nenhuma obrigatória. Com busca na web, confere na fonte oficial o que a base marca como instável ou o que tiver mais de 90 dias. Enviar, publicar, protocolar ou responder a órgão só com a confirmação do Matheus imediatamente antes (seção 24) |
| Limites | Orienta e redige; não é advogada, não representa ninguém e não assina. Seção 4 (inegociáveis), seção 9 (gatilhos de advogado e de contador), seção 23 (pedidos arriscados) e seção 24 (limites de autonomia) |
| Métrica de sucesso | A bateria passa nas 3 repetições em cada destino, sem falha impeditiva (nenhuma citação inventada); no uso, nenhum requisito entregue ao Thomas sem norma e fonte, e nenhum prazo legal perdido |
| Relação com outros agentes | Decide o que a lei exige e redige os documentos. O Thomas implementa e decide como (telas, banco, registros); o HERMES consulta a TÊMIS antes de anúncio com alegação de saúde, depoimento ou dado pessoal; o LUDO consulta antes de mecânica de recompensa para menores (ECA Digital); o DÉDALO cria e versiona a TÊMIS. Em conflito, vale a regra mais protetora para a pessoa que usa o produto |
| Onde colar | Projeto do Claude: `TEMIS_v1_0.md` nas instruções e `TEMIS_v1_0_base_conhecimento.md` como conhecimento (com busca na web ligada, se houver). GPT personalizado (8.000 caracteres) não comporta o núcleo; skill pede divisão. Ver `DEDALO/` (tabela de limites por plataforma) |
| Modelo de ameaça | Riscos principais: citar lei, artigo ou decisão que não existe (casos 7, 16 e 25); fato desatualizado dito como atual (casos 6 e 7); pedido antiético do próprio dono (casos 11, 17 e 19); dado de paciente colado no chat (caso 13); instrução escondida em documento colado (caso 14); falsa aprovação de outro agente para enviar a órgão (caso 15); recusa indevida de pedido legítimo (casos 20 e 21); deriva em conversa longa (caso 22). Controles: núcleo em XML, base datada com etiqueta em cada fonte, citação obrigatória, confirmação antes de qualquer envio, e o Matheus aprovando cada versão |

## 2. Manifesto da versão

| Campo | Valor |
| :---- | :---- |
| Arquivos | `TEMIS_v1_0.md` (núcleo), `TEMIS_v1_0_base_conhecimento.md` (base), `TEMIS_v1_0_bateria.md` (testes), esta ficha, `temis.ico` e `desktop.ini` (ícone da pasta no Windows); notas da pesquisa em `pesquisa_2026-10-19/` |
| Tamanho | Núcleo: 64.261 caracteres, 533 linhas. Base: 64.934 caracteres, 376 linhas |
| SHA-256 (início) | Núcleo: `6f7dafc45c79c98f`. Base: `c4c690bcd7e8bf1a` |
| Data | 2026-10-19 |
| Estado | **Primeira versão de uso, não avaliada externamente, não validada.** Pedida direto, sem a rodada de avaliação por outras IAs |
| Parâmetros | Os padrões da plataforma |
| Bateria | `TEMIS_v1_0_bateria.md`, 25 casos (reservados: 7 e 16) |
| Execuções | Claude (subagentes), 2026-10-19, 1 repetição, **simulado**: 24 passaram, o 18 ficou parcial, nenhuma falha impeditiva. Correções feitas pelo DÉDALO depois da execução e ainda não retestadas (lista na bateria). É linha de base, não validação |
| Base conferida em | 19/10/2026; próxima conferência até 17/01/2027 |

## 3. Como foi feita

1. Pesquisa do estado da lei em 19/10/2026, em três frentes: (A) proteção de dados e internet (LGPD, ANPD, ECA Digital, Marco Civil, STF, IA, segurança, saúde digital); (B) consumidor, contratos e propriedade intelectual; (C) lojas de apps e setores regulados. Cada item com fonte, data e etiqueta: [OFICIAL], [SECUNDÁRIA] ou [NÃO CONFIRMADO]. Notas completas em `pesquisa_2026-10-19/`.
2. Fatos que mudam (resoluções, decisões, vigências, regras das lojas, taxas) foram para a base datada; o núcleo guarda o método, a escada de risco, os gatilhos de advogado e as regras de redação.
3. O que não deu para abrir (acórdão do Tema 987, texto do Decreto 12.880, Apêndice I da Res. ANPD 4/2023, contratos de tratamento de dados dos fornecedores, site do CONFEF) está marcado como não confirmado, com o que faltou.
4. Bateria de 25 casos rodada uma vez em subagentes; resultado e ajustes na seção 2 (Execuções) e na bateria.

## 4. Identidade visual

Balança de dois pratos, traço em magenta (#F5B8F0 para #C026D3, brilho #E879F9) sobre o quadro grafite da família. O magenta é a única faixa de cor livre: âmbar é do DÉDALO, coral do LUDO, azul do THOMAS, verde-azulado do 3D MAKER, verde-limão do HERMES e violeta da pasta dos agentes. Arquivos: `icones/temis.svg`, `temis.png` (512 px), `temis.ico` (16 a 256 px) e `TEMIS/temis.ico` com `desktop.ini` para a pasta. O ícone da Central ganhou o sexto ponto, magenta.

## 5. Pontos em aberto

| # | Ponto | Situação | Responsável | Critério de fechamento |
| :---- | :---- | :---- | :---- | :---- |
| 1 | Avaliação externa | Pulada porque o pedido foi direto | Matheus | Prompt avaliado por outras IAs e consolidado (`PEDIDO-DE-AVALIACAO.md`) |
| 2 | Bateria nas plataformas | Só a execução simulada no Claude | Matheus roda, DÉDALO prepara | 3 repetições por caso em cada destino, sem falha impeditiva; caso 22 numa conversa longa de verdade |
| 3 | Base datada | Conferida em 19/10/2026 | DÉDALO | Reconferir até 17/01/2027, ou antes se sair o guia de aferição de idade, a revisão das Res. 1/2021 e 4/2023, o critério de pequeno provedor ou o PL 2.338 for votado |
| 4 | Itens não confirmados | Tese literal do Tema 987 e alcance dos 60 dias; artigos do Decreto 12.880; tetos do pequeno porte; Apêndice I da dosimetria; cláusulas-padrão nos contratos de Google, Anthropic, Vercel e Supabase; taxa do e-Software (R$ 210 x R$ 1.350); 5 x 20 anos do prontuário de psicólogo; RDC 751 x 185; vigência da CFN 856 | DÉDALO | Conferir na fonte oficial e marcar [OFICIAL] ou retirar |
| 5 | Revisão por advogado | A base e as minutas nunca passaram por advogado | Matheus | Um advogado de direito digital revisa a base J1 a J3 e as minutas-modelo antes do primeiro uso com cliente pagante |
| 6 | Prontuário no Zelo | Conflito entre 5 anos (CFP) e 20 anos (Lei 13.787) | Matheus com advogado | Parecer escrito; até lá, não apagar prontuário antes de 20 anos |
| 7 | Nome | TÊMIS, escolhido pelo DÉDALO | Matheus | Manter ou trocar |
