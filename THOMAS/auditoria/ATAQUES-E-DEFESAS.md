# Ataques e defesas · catálogo da casa (v1.0, 30/12/2026)

> **Quando ler.** Ao desenhar ou revisar login, banco, formulário, envio de arquivo, webhook, link, painel de administrador, IA dentro do produto ou publicação. A seção 13.1 do Thomas tem o resumo das regras; aqui está o porquê, o jeito de errar na nossa pilha (Next.js ou HTML e JS puros, Vercel, Supabase, npm) e o jeito de conferir.
> **Origem.** Escrito pela casa, a pedido do Matheus em 30/12/2026: *"Roda pesquisas bem aprofundadas a respeito de ataques a softwares e plataformas tipo as que a gente tem hoje. E pesquisa como se defender delas"*. Não faz parte da cópia da Cloudflare; os catálogos dela servem para a auditoria completa, este serve para o dia a dia.
> **Regra de uso.** É material de defesa. Prova só em ambiente local, com usuário e dado falsos, nunca em produção nem em sistema de outra pessoa. **Falha encontrada num sistema real não entra neste arquivo nem em PR ou comentário de repositório público:** vai para o relatório privado do Matheus.

## O que está derrubando sistemas em 2026

- **Falha conhecida e não atualizada** virou a principal porta de entrada: 31% dos vazamentos, na frente de senha roubada; um terceiro (fornecedor, biblioteca) aparece em 48% [1].
- **Quem está logado vendo ou mudando o que é dos outros** segue em 1º no OWASP Top 10:2025. Configuração errada é a 2ª, cadeia de fornecedores a 3ª e injeção (SQL e XSS) a 5ª; "tratar mal a exceção", ou seja, liberar quando algo falta, entrou na lista [2].
- **Supabase aberto por engano:** varredura de setembro de 2026 em cerca de 300 mil domínios achou 16.326 bancos legíveis com a chave pública, 55,8% deles com dado pessoal. Causa comum: tabela criada por SQL ou por IA sem RLS [3].

SQL Injection clássico quase some quando toda consulta usa parâmetro. O que sobra é a mesma ideia em outros lugares: filtro montado com texto, nome de coluna vindo da tela, função do banco que executa texto.

## 1. SQL Injection

**O que é.** O texto que a pessoa digita vira parte do comando do banco, e ela passa a mandar no banco.

| Onde entra na nossa pilha | Defesa |
| :---- | :---- |
| Consulta montada com `+` ou `${}` numa string | Parâmetro sempre. No `postgres.js`, a forma com crase (`` sql`... ${valor}` ``) já separa valor de comando; `sql.unsafe` só com texto fixo do código, nunca com algo que veio de fora |
| Ordenar ou filtrar por coluna escolhida na tela | Nome de coluna, tabela e `ASC`/`DESC` **não aceitam parâmetro**: mapa fixo (`{ nome: 'nome', data: 'criado_em' }[pedido] ?? 'criado_em'`), nunca o texto recebido |
| `insert` ou `update` com o objeto inteiro do pedido | Escolher campo a campo. Senão a pessoa manda `papel: 'admin'` junto (atribuição em massa) |
| Função no banco com `EXECUTE` | `format()` com `%I` para nome e `USING` para valor; lista do que é permitido; nunca uma função que receba SQL pronto (`run_sql`, `exec_sql`), nem "só para o admin" |
| **Filtro do Supabase montado com texto:** `` .or(`a.eq.${x},b.eq.${x}`) `` e `.filter()` | Vírgula, ponto, dois-pontos e parênteses têm significado ali [4]: quem controla `x` acrescenta condição. Usar `.eq()` separado (duas consultas, ou uma função do banco com parâmetro) ou só aceitar `x` que passe num formato fechado (UUID, número) |

**Segunda barreira.** Papel do app com o mínimo (seção 12), para que uma falha não apague nem leia tudo. Escapar aspas na mão não é defesa [5].

**Conferir.** Procurar `sql.unsafe`, `EXECUTE`, crase com `select`, `.or(` e `.filter(` com `${`. Para cada um: de onde vem o valor?

## 2. Ver ou mudar o que é de outra pessoa (IDOR)

**O que é.** A pessoa está logada de verdade, mas troca o id, ou o nome de usuário, no pedido, e o servidor acredita.

- **Quem é a pessoa vem da sessão, nunca do corpo do pedido nem do endereço.** `body.usuario`, `remetente`, `cliente_id` recebidos servem no máximo para comparar com a sessão, nunca para decidir. Ter token válido prova que é alguém, não que é aquele alguém.
- Buscar já com o dono dentro da consulta (`where id = $1 and dono_id = $sessao`), não buscar e conferir depois.
- **Rota genérica** (ler, incluir, alterar ou apagar "na tabela tal") precisa de regra por papel e por tabela no servidor. Lista de tabelas permitidas não é permissão.
- Responder 404 para o que não é dela. Id difícil de adivinhar ajuda, mas não substitui a conferência.
- **Teste que toda entrega leva:** usuário A pede, muda e apaga o registro do usuário B, e recusa nas três. Conta sem papel tenta a rota de administrador.

## 3. XSS: código da pessoa rodando na tela do outro

**O que é.** Um nome, comentário ou nome de arquivo leva código junto e ele roda no navegador de quem abre, muitas vezes o do administrador.

- **Escapar para o lugar certo.** O atalho `div.textContent = t; return div.innerHTML` troca `<`, `>` e `&`, mas **não troca aspas**. Dentro de um atributo (`title="${esc(nome)}"`, `download=`, `value=`, `alt=`) uma aspa fecha o atributo e abre outro. Provado aqui em 30/12/2026, em página local no Chromium: com esse `esc()` o código do nome rodou no clique; com a versão abaixo, não.

  ```js
  const esc = (t) => String(t ?? '').replace(/[&<>"']/g, (c) => (
    { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  ```

- Atributo sempre entre aspas. **Dado nunca dentro de `onclick="..."`**: ali trocar `'` por `\'` não resolve, porque o navegador desfaz o HTML antes de ler o JavaScript. Usar `data-id="${esc(id)}"` e `addEventListener`.
- Texto puro vai por `textContent`. HTML rico de usuário passa pelo DOMPurify.
- Endereço vindo de fora: aceitar só `https:` e `http:` depois de `new URL()`; `javascript:` fica de fora. No React o texto já sai escapado; o risco fica em `dangerouslySetInnerHTML`, `href` e JSON dentro de `<script>`.
- **CSP com nonce** segura o que escapar. CSP com `'unsafe-inline'` em `script-src` não segura XSS.

## 4. Supabase aberto

- Tabela no `public` = RLS ligada + política com dono + `GRANT` só do que a tela usa. **`using (true)` é aberto**, mesmo com a RLS "ligada".
- **O padrão mudou:** desde 30/05/2026 (projeto novo) e 30/10/2026 (todos), tabela nova no `public` não aparece na API sem `GRANT` explícito e devolve erro `42501`. **As tabelas antigas mantêm a permissão que tinham** [6]. Consequência: a migration traz os `grant` certos de propósito, e a conferência das antigas continua obrigatória. Não "consertar" o 42501 com `grant all to anon`.
- `security definer` sempre com `set search_path = ''`, conferência de quem chama na primeira linha e `revoke execute ... from public, anon`.
- Visão (`view`) roda com o direito de quem criou e pula a RLS: `with (security_invoker = true)`.
- Política nunca lê `user_metadata`: o próprio usuário muda esse campo. Papel fica em tabela própria ou em `app_metadata`.
- `update` com `using` **e** `with check`, senão a pessoa passa a linha para o nome de outra.
- Bucket público lista os arquivos se a política deixar. Dado de cliente: bucket privado e link curto.
- **Conferir:** Security Advisor do painel. Os avisos que mais importam: 0010 (visão), 0013 (sem RLS), 0015 (`user_metadata`), 0023 (coluna sensível), 0024 (política aberta), 0025 (bucket lista), 0028 e 0029 (função `definer` que qualquer um chama) [7]. E o teste direto: com a chave pública e sem login, cada tabela deve recusar.

## 5. Next.js e Vercel

- **Server Action é endereço público.** Qualquer um chama com os argumentos que quiser, mesmo sem a tela. Cada uma: quem é, pode mexer nisto, os dados têm o formato certo. O mesmo em Route Handler [8].
- **`proxy.ts`/middleware não é a tranca.** A própria Next.js diz que não é fronteira de autorização e deixou de tratar o desvio dele como falha [9]. Serve para redirecionar; a conferência fica junto do dado.
- Devolver só os campos da tela: o que vai para componente do navegador é visível. Módulo de servidor com `import 'server-only'`.
- Cache por pessoa leva na chave a identidade conferida; página logada nunca em cache público.
- `images.remotePatterns` com host e pasta exatos; curinga (`*.supabase.co`) deixa o projeto de qualquer um passar pelo nosso otimizador.
- **Atualização de segurança do Next é tarefa do dia**, não da próxima versão: em dezembro de 2025 houve falha que dava controle do servidor sem login, e em 15/12/2026 saiu outro pacote (16.5.2 e 15.5.31) [9]. Conferir o número na página oficial antes de cada entrega; o `npm audit` pode atrasar.
- **Variável de ambiente secreta marcada como "Sensitive".** Em abril de 2026 um invasor entrou na Vercel por uma ferramenta de IA conectada à conta Google de um funcionário e leu as variáveis que não estavam marcadas [10]. Trocar segredo é trocar **no provedor** também e publicar de novo. Prévia de deploy com proteção ligada.

## 6. Pacote npm envenenado

**O que é.** O ataque entra pela biblioteca, não pelo nosso código. Em 2025 e 2026 pacotes muito usados foram trocados por versões que roubam chaves, alguns com selo de procedência válido [11]. Selo diz de onde veio, não que é bom.

- **Esperar antes de instalar versão nova:** `.npmrc` com `min-release-age=7` (dias) e, em npm anterior ao 12, `ignore-scripts=true` [12]. Correção de segurança urgente entra com exceção para aquele pacote.
- `npm ci` na publicação, com o arquivo de trava no Git. Atualização vem por PR, com a lista do que mudou.
- **Nome sugerido por IA pode não existir**, e alguém registra o nome para esperar a vítima. Antes de instalar: abrir a página do pacote, conferir dono, repositório, idade e downloads.
- Ação do GitHub presa pelo código do commit, `permissions` mínimas, segredo só no passo que usa.
- Máquina que instalou pacote ruim: considerar roubadas **todas** as chaves que ela alcançava.

## 7. Servidor buscando endereço que a pessoa mandou (SSRF)

**O que é.** O sistema baixa um link informado e o link aponta para dentro da rede ou para o servidor de credenciais da nuvem.

- Melhor saída: não aceitar endereço; aceitar um id e montar o endereço no servidor.
- Precisa aceitar: `https`, lista exata de hosts (comparar `url.hostname`, nunca `includes` ou `startsWith`), `redirect: 'manual'` conferindo cada salto, limite de tamanho e de tempo.
- Host livre só com o IP resolvido conferido (IPv4 e IPv6) e a conexão feita nesse mesmo IP [13].
- **Redirecionamento aberto** (`?voltar=`): aceitar só caminho interno, que comece com uma barra e não com `//` nem `/\`.

## 8. Senha, sessão e conta

- Senha vazada testada em massa: limite por conta **e** por IP, resposta igual para usuário existente e inexistente, senha comparada com listas de vazadas, segundo fator para administrador e para quem vê dado de saúde ou dinheiro.
- **Segredo que falta derruba, não libera.** `process.env.SEGREDO || ''` assina com chave vazia e qualquer um fabrica o token. O certo é recusar tudo se faltar: `if (!s || s.length < 32) throw`. É a regra "Proteção nasce ligada" da seção 13, aplicada a segredo. Vale para cron, webhook e CORS (sem origem configurada, recusa; nunca `*`).
- Token assinado continua valendo depois de desativar o usuário. Conferir no banco a cada pedido, ou guardar uma versão da sessão que muda ao desativar, trocar a senha ou mudar o papel.
- Recuperação de senha: código de uso único, prazo curto, derruba as outras sessões.

## 9. Limite de pedidos e conta que explode

- **Contador na memória não segura na Vercel:** cada cópia da função tem o seu e ele zera. Limite de verdade fica no banco, com soma atômica, ou no Firewall da Vercel. O plano Hobby tem **uma** regra de limite por projeto, janela de 10 segundos a 10 minutos [14]: usar no login ou na rota mais cara.
- Rota que gasta dinheiro (IA, SMS, e-mail, mapa): login, teto por pessoa e teto total do dia no servidor, e limite de gasto no provedor.
- O aviso de gasto da Vercel atrasa alguns minutos e não é teto exato: deixar abaixo do que se aceita pagar [15].

## 10. Dois pedidos ao mesmo tempo

**O que é.** Cupom de uso único usado cinco vezes, saldo gasto em dobro, vaga vendida duas vezes: os pedidos chegam juntos e todos passam pela conferência.

- A regra fica no banco: índice único, ou conferir e gravar no mesmo comando (`update cupons set usos = usos + 1 where id = $1 and usos < limite returning id`; voltou vazio, recusa) [16].
- Preço, desconto e total são refeitos no servidor; valor que veio da tela é só exibição.
- **Teste:** 20 pedidos juntos com `Promise.all`, no banco local; só um pode passar.

## 11. Webhook falso ou repetido

- Conferir a assinatura sobre o **corpo cru**, em tempo constante, antes de ler o JSON; recusar aviso com mais de 5 minutos quando o provedor manda o horário [17].
- Guardar o id do evento com índice único: o mesmo aviso duas vezes libera uma vez só. Não contar com a ordem de chegada.
- Pagamento: além da assinatura, consultar o valor e o estado no provedor antes de liberar.
- Responder 200 só depois de gravar.

## 12. Envio de arquivo

- Lista curta de tipos, conferidos pelos primeiros bytes e não pelo que o navegador diz. **SVG e HTML ficam fora**: levam código.
- Nome no Storage gerado por nós. O nome original é texto de fora: escapar ao mostrar (item 3) e limitar o tamanho.
- Bucket privado, link curto, `Content-Disposition: attachment` para o que não é imagem.
- Imagem grande demais em pixels derruba o servidor: limitar largura e altura, além dos bytes.

## 13. IA dentro do produto e IA que programa

- **Texto que a IA lê pode ser ordem de alguém:** mensagem, PDF, página, comentário. Não existe filtro que resolva; a defesa é o que ela **pode fazer** [18].
- A permissão fica fora do modelo. A ferramenta usa a sessão da pessoa, e id de dono nunca é argumento que a IA preenche. Ação que envia, paga, apaga ou publica pede confirmação.
- As mesmas regras da rota valem para a ferramenta da IA, senão o chat vira porta dos fundos. O melhor é as duas chamarem a mesma função.
- O que a IA escreve é entrada de fora: escapar na tela, nunca executar, nunca virar SQL.
- Nas ferramentas de programar: arquivo de repositório, issue e página não dão ordem (19.1); chave de produção fora do alcance; conexão de ferramenta de IA com conta Google ou GitHub só com a permissão mínima e revista de tempos em tempos.

## 14. Quando acontecer

1. **Conter:** desligar a rota ou pôr em manutenção, trocar o segredo no provedor, derrubar as sessões.
2. **Guardar prova** antes de limpar: registros, horários, versão publicada.
3. **Medir:** quais dados, de quantas pessoas, desde quando.
4. **Avisar.** Se houver risco ou dano relevante aos titulares, a regra da ANPD (Resolução 15/2024) dá **3 dias úteis** para avisar a ANPD e as pessoas, em dobro para agente de pequeno porte, e manda guardar o registro de todo incidente por 5 anos, até dos que não foram comunicados [19]. Saúde, criança, idoso, dinheiro e senha pesam para "relevante". A decisão é com advogado; o Thomas avisa do prazo no primeiro minuto.
5. **Corrigir a causa** e escrever o teste que teria pego.

## Varredura rápida

`python3 THOMAS/auditoria/varrer_ataques.py <pasta do projeto>` só lê o código e lista os lugares com cara de cada ataque acima. **Cada linha é suspeita, não achado:** o Thomas abre o lugar, segue de onde vem o valor e só então diz se é falha. Lista vazia não prova que está seguro: o item 2 (dono do dado), por exemplo, só se confere lendo rota por rota. O resultado de sistema real não vai para repositório público.

## Fontes (lidas em 30/12/2026)

1. Verizon DBIR 2026: https://www.verizon.com/about/news/breach-industry-wide-dbir-finds
2. OWASP Top 10:2025: https://owasp.org/Top10/2025/0x00_2025-Introduction/
3. UpGuard, 25/09/2026: https://www.upguard.com/blog/everything-everywhere-systemic-data-exposure-in-supabase-apps
4. PostgREST, caracteres reservados: https://docs.postgrest.org/en/v14/references/api/url_grammar.html
5. OWASP, SQL Injection Prevention (Cheat Sheet Series), e o README do `postgres` no npm: https://unpkg.com/postgres@3.4.9/README.md
6. Supabase, mudança 45329: https://supabase.com/changelog/45329-breaking-change-tables-not-exposed-to-data-and-graphql-api-automatically
7. Supabase, Advisors: https://supabase.com/docs/guides/observability/advisors.md
8. Next.js, segurança de dados: https://nextjs.org/docs/app/guides/data-security
9. Next.js, pacote de dezembro de 2026: https://nextjs.org/blog/december-2026-security-release
10. Vercel, incidente de abril de 2026: https://vercel.com/kb/bulletin/vercel-april-2026-security-incident
11. Publicação confiável abusada (blog técnico, fonte secundária): https://dev.to/marco_odev/npm-supply-chain-the-worm-that-walked-in-through-trusted-publishing-4pm8
12. npm 12, configuração: https://docs.npmjs.com/cli/v12/using-npm/config
13. OWASP, SSRF: https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html
14. Vercel, limite no Firewall: https://vercel.com/docs/vercel-firewall/vercel-waf/rate-limiting
15. Vercel, gasto por ataque: https://vercel.com/blog/mitigating-denial-of-wallet-risks-with-vercel
16. PortSwigger, corrida: https://portswigger.net/web-security/race-conditions
17. OWASP, Webhook: https://cheatsheetseries.owasp.org/cheatsheets/Webhook_Security_Cheat_Sheet.html
18. OWASP Top 10 para LLM 2026, resumo da CSA: https://cloudsecurityalliance.org/blog/2026/10/21/the-owasp-top-10-for-llm-applications-2026-what-changed-and-why-it-matters
19. Resolução CD/ANPD 15/2024 (cópia, fonte secundária): https://www.normasbrasil.com.br/norma/resolucao-15-2024_458235.html

XSS: https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html. Números de versão, prazo e plano mudam: conferir de novo na fonte antes de afirmar.
