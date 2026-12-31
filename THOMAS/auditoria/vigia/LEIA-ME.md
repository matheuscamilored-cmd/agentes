# Vigia · avisar na hora em que alguém atacar ou entrar (v1.0, 31/12/2026)

Kit da casa para o Thomas ligar num projeto com Supabase e Vercel. O porquê de cada gatilho, com as fontes, está em `../DETECCAO-E-GATILHOS.md`. **Nada disto está ligado em projeto nenhum**: ligar é um PR por projeto, com o OK do Matheus.

| Arquivo | O que faz | Onde roda |
| :---- | :---- | :---- |
| `1-vigia.sql` | Regras, registro, avisos, gatilhos do banco e o relógio | SQL Editor do Supabase |
| `vigia.mjs` | Sinais no servidor: robô, injeção, campo proibido, isca saindo, porta de mentira, aviso da Vercel | Função do projeto |
| `abrir-com-trava.mjs` | Abre zip, xlsx e gzip sem cair em bomba de descompressão | Função do projeto |
| `olho-de-fora.mjs` | Vê o site como um estranho e compara com a última vez | Fora da Vercel: rotina agendada |
| `testar.sh` | Prova tudo num Postgres vazio, sem internet | Computador |

**Prova:** `bash testar.sh` (27 testes do servidor e 42 do banco em 31/12/2026). Falta a prova num Supabase de verdade: pg_net, Vault e pg_cron foram simulados. Ela acontece no passo 8.

## Ligar, nesta ordem

**1. O canal.** No Telegram, falar com o @BotFather, criar um robô e guardar o token. Mandar um "oi" para o robô e abrir `https://api.telegram.org/bot<token>/getUpdates` para achar o número em `chat.id`. Quem preferir usa o ntfy: um nome de tópico comprido e aleatório, porque ele vale como senha.

**2. O SQL.** No painel do Supabase, em Database e Extensions, ligar `pg_net` e `pg_cron`. Rodar o `1-vigia.sql` no SQL Editor. Pode rodar de novo: não apaga nada.

**3. Os segredos, no Vault** (nunca no código, nunca no Git):

```sql
select vault.create_secret('<token do robô>', 'vigia_telegram_token');
select vault.create_secret('<número do chat>', 'vigia_telegram_chat');
update vigia.config set valor = '<nome do sistema>' where chave = 'projeto';
-- com ntfy: vault.create_secret('<tópico>', 'vigia_ntfy_topico') e update vigia.config set valor = 'ntfy' where chave = 'canal';
```

**4. Os gatilhos.** Trocar pelos nomes de verdade. Limite de "em massa" = o maior lote que a rotina do sistema faz, com folga.

```sql
select vigia.vigiar_contas();                              -- cadastro, senha e papel no Supabase Auth
select vigia.vigiar_papel('public.perfis', 'papel');       -- alguém virou administrador
select vigia.vigiar_massa('public.pedidos', 50);           -- mais de 50 linhas mudadas ou apagadas num comando
select vigia.vigiar_isca('public.clientes', 'email', '<e-mail da isca>');
select vigia.vigiar_estrutura();                           -- tabela, política, função ou permissão mudou
```

**5. A isca.** Uma linha de cliente que não existe, com nome e e-mail críveis, que nenhuma tela mostra (filtrada na consulta de cada lista e relatório). Num campo de observação, um link do canarytokens.org: quem levar a tabela e abrir o link dispara um e-mail, mesmo se a leitura não passou por nós. Nunca usar e-mail de gente real. Não anotar o valor da isca no repositório: fica em variável de ambiente (`VIGIA_ISCAS`).

**6. As portas.** Ler primeiro, fechar o que estiver errado, e só então aceitar o que sobrou:

```sql
select * from vigia.portas_abertas();
select vigia.aceitar_portas();
```

Aceitar sem ler grava o buraco como normal. O Thomas mostra a lista e explica cada linha antes.

**7. O relógio e a batida.** No healthchecks.io (grátis), criar uma checagem com período de 5 minutos e tolerância de 15, com aviso por e-mail. Se a vigia parar, for desligada ou não conseguir avisar, ela fica muda e é ele que manda o e-mail.

```sql
select vault.create_secret('<endereço da checagem>', 'vigia_batida_url');
select cron.schedule('vigia', '*/5 * * * *', 'select vigia.bater()');
```

**8. O ensaio.** Sem ele, não está ligado.

```sql
select vigia.registrar('isca_tocada', 'ensaio', 'ensaio');               -- o celular tem que tocar em segundos
select titulo, entregue, tentativas from vigia.avisos order by id desc;  -- depois de 5 min: entregue = true
select cron.unschedule('vigia');                                         -- em 20 min chega o e-mail da batida; depois, agendar de novo
```

**9. O servidor.** Copiar `vigia.mjs` para o projeto, em módulo que só o servidor carrega:

```js
import { criarVigia, olharPedido, enderecoDe, camposProibidos, saiuIsca } from './vigia.mjs';
const anotar = criarVigia((nome, args) => supabaseServidor.rpc(nome, args));       // cliente com a chave do servidor
```

| Onde | O que chamar |
| :---- | :---- |
| Login errado e login certo | `anotar('login_falhou', { quem: enderecoDe(headers), onde })` e `anotar('entrou', { quem: enderecoDe(headers), onde })`. O banco percebe sozinho quem entrou depois de 10 erros |
| Recusa por papel ou por dono (403 e o 404 de "não é seu") | `anotar('sem_permissao', { quem: 'u:' + idDaSessao, onde })` |
| Antes de gravar o corpo | `if (camposProibidos(corpo).length) anotar('campo_proibido', ...)`. Tirar da lista os campos que aquela rota aceita de verdade |
| Antes de responder lista, exportação e busca | `if (saiuIsca(texto, iscas)) { await anotar('isca_saiu', { onde }); return new Response(null, { status: 500 }); }` |
| Página 404 e `proxy.ts` | `const s = olharPedido(url, headers); if (s) anotar(s.tipo, ...)`. Só o sinal, nunca o texto que veio |
| Webhook de pagamento com assinatura errada | `anotar('webhook_falso', { onde })` |
| Arquivo recusado por `ArquivoRecusado` | `anotar('arquivo_bomba', { quem, onde, detalhe: { motivo: e.motivo } })` |
| Teto do dia da IA, SMS ou e-mail | `anotar('gasto_alto', { onde })` |

Na Vercel, dentro de `waitUntil` ou `after`, para o registro não atrasar a resposta nem morrer com a função. Se o banco cair, `anotar` devolve `false` e a rota segue.

**10. A Vercel avisando.** Em conta Pro ou Enterprise: Settings, Webhooks, com os eventos de variável criada, mudada ou apagada, publicação em produção, promoção, volta de versão, projeto criado ou removido, domínio criado e ataque detectado. A rota lê o corpo cru, confere `assinaturaDaVercel`, passa por `lerAvisoDaVercel` e chama `anotar`. Em conta Hobby não há webhook: fica o `olho-de-fora` e o e-mail da própria Vercel.

**11. O olho de fora.** `sites.json` com os endereços, as rotas que devem recusar visitante e as tabelas que devem voltar vazias. Uma vez por dia, fora da Vercel (rotina do Claude Code, Agendador do Windows ou GitHub Actions de repositório **privado**). Sai com 1 quando algo mudou. Depois de publicar de propósito, rodar com `--aceitar`.

## Quando tocar

O aviso traz o que houve, onde, a hora e a primeira coisa a fazer. Depois:

```sql
select * from vigia.avisos order by id desc limit 20;
select quando, tipo, quem, onde, detalhe from vigia.eventos where quando > now() - interval '2 hours' order by quando;   -- a linha do tempo
update vigia.avisos set resolvido = 'fui eu' where id = 0;   -- ou 'falso', ou 'ataque'
```

O passo a passo do socorro é a seção 24 do Thomas. **Não limpar nada antes de guardar a linha do tempo.** Regra da casa (HEIMDALL): aviso que tocou 3 vezes sem ninguém precisar agir muda de nível ou sai:

```sql
update vigia.regras set nivel = 'tarefa' where tipo = 'mudanca_em_massa';     -- ou limite, janela, silencio, ligada = false
```

## Projeto que não usa a chave do servidor

Alguns projetos da casa falam com o banco só com a chave pública e o token da pessoa. Ali, passos 1 a 8, 10 e 11 funcionam sem mudar código. No passo 9, **não** liberar `vigia_registrar` para `anon`: qualquer um encheria a vigia de alarme falso. Criar uma função que confere primeiro o segredo do servidor do próprio projeto e só então chama `vigia.registrar`.

## O que ela não vê

- **Leitura direta no banco com chave roubada.** Gatilho do Postgres não dispara em consulta. Quem pega é o link dentro da isca, o pgaudit e a tela de registros do Supabase.
- **Quem entrar como dono do banco** pode desligar tudo. Por isso a batida fica do lado de fora.
- **Mudança feita pelo próprio Supabase** (usuários reservados) não passa pelo gatilho de estrutura.
- **O endereço (IP) guardado é dado pessoal**: fica 180 dias, só no banco, sem ir no aviso, e entra na política de privacidade. O prazo cobre os 6 meses do artigo 15 do Marco Civil para o que ela registra; ela não substitui o registro de acesso que a lei pede de empresa.
- Ela diminui o tempo até saber. Não impede a entrada: isso é a seção 13.

## Desligar

```sql
select cron.unschedule('vigia');
drop event trigger if exists vigia_estrutura; drop event trigger if exists vigia_apagou;
drop function if exists public.vigia_registrar(text, text, text, jsonb);
drop schema vigia cascade;       -- leva junto os gatilhos das tabelas e TODO o registro: exportar antes
```
