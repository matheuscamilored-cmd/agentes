# Detecção e gatilhos · como saber que fomos atacados (v1.0, 31/12/2026)

> **Quando ler.** Ao abrir um produto para cliente, ao mexer em login, papel, banco ou publicação, quando um aviso tocar, ou quando o Matheus perguntar "será que invadiram?". O resumo está na seção 22.1 do Thomas; o socorro, na seção 24; o kit pronto para ligar, em `vigia/`.
> **Origem.** Pedido do Matheus em 31/12/2026: *"defender é importante, mas eu saber o que está acontecendo, saber se a gente tomou um ataque, ter monitores para ficar olhando o que está acontecendo e formas de gatilhos para acionar e avisar pra gente que alguma coisa aconteceu é tão importante quanto se defender. Porque alguma hora a gente vai ser invadido"*.
> **Divisão.** Sistema fora do ar ou lento é do HEIMDALL. Ataque e invasão são do Thomas. Os avisos saem pelo mesmo canal e seguem as mesmas regras de aviso do HEIMDALL.

## O tamanho do problema

Quem invade fica **14 dias** dentro, na mediana, antes de alguém notar, e perto de metade das vítimas só soube porque alguém de fora contou [1]. Uma chave pública do Supabase colocada num repositório aberto foi testada em **menos de 1 minuto**, e cerca de 90% das tentativas são de robô [2]. Duas conclusões: tentativa é o tempo todo e não merece susto; o que merece susto é **o que deu certo**.

## A ideia em três peças

1. **Isca.** Uma coisa que ninguém de verdade usa: uma linha de cliente falsa, uma página de administrador que não existe, uma chave que não abre nada. Tocou, é invasor. É o aviso com menos alarme falso, e a OWASP recomenda exatamente por isso [3].
2. **Mudança que só o dono faz.** Virar administrador, mudar variável na Vercel, publicar, criar tabela, desligar um gatilho. Acontece pouco, então cada vez avisa.
3. **Contagem.** Coisa normal uma vez e estranha vinte: senha errada, acesso negado, exportação.

**Três níveis, nunca mais que isso:** *chama agora* (toca o celular, poucos por mês), *tarefa sem pressa* (um resumo por dia) e *só registro* (não avisa, conta a história depois). Aviso sem a primeira coisa a fazer não existe. Aviso que tocou 3 vezes sem ninguém precisar agir muda de nível.

## Catálogo de gatilhos

**Kit** diz onde está pronto: `SQL`, `servidor`, `fora` (pasta `vigia/`) ou `painel` (só ligar no serviço). Os códigos entre parênteses são os do OWASP AppSensor [4].

### A. Quase certeza de invasão: chama agora

| Gatilho | O que ele pega | Kit |
| :---- | :---- | :---- |
| A linha isca foi mudada ou apagada (HT) | Alguém mexendo na tabela por fora da tela | SQL |
| O e-mail da isca apareceu numa resposta | Rota entregando a tabela inteira (IDOR, filtro furado, RLS aberta) | servidor |
| Abriram o link que está dentro da isca | A tabela já saiu, mesmo com chave roubada e sem passar por nós | painel (canarytokens.org) |
| Senha digitada na página de administrador falsa (HT3) | Gente procurando entrada. Abrir a página é só robô; **o aviso é no envio**, senão vira ruído [5] | servidor |
| Uso de uma chave falsa da AWS deixada no cofre do GitHub ou no `.env` | Quem roubou o cofre testa as chaves. A Grafana pegou assim uma invasão de verdade em minutos [6] | painel |
| Conta virou administrador, por tabela ou por `app_metadata` | Escalada de poder, o objetivo de quase todo ataque a sistema de gestão | SQL |
| Desligaram ou apagaram um gatilho da vigia | Quem invade cala o alarme primeiro | SQL |
| A vigia parou de dar sinal | Banco fora, gatilho apagado ou aviso que não sai | fora (healthchecks.io) |

### B. Banco e dados

| Gatilho | O que ele pega | Nível | Kit |
| :---- | :---- | :---- | :---- |
| Muitas linhas mudadas ou apagadas num comando; tabela esvaziada | Destruição, resgate, `update` sem `where` | agora | SQL |
| Porta nova aberta: tabela sem RLS, política `true`, visão que pula a RLS, função `definer` para visitante, pasta pública | O buraco que mais derruba sistema feito com Supabase, na hora em que nasce | agora | SQL |
| Tabela, política, função ou permissão mudou | Porta dos fundos plantada no banco | tarefa | SQL |
| Resposta com linhas demais; exportações seguidas da mesma conta (CIE) | Cópia da base, inclusive por funcionário | agora | servidor |
| Leitura de tabela sensível, linha a linha | Quem leu o quê, com pgaudit [7]. Vai para o registro do Supabase, não avisa sozinho | registro | painel |
| Com a chave pública e sem login, a tabela devolveu linha | O mesmo teste que o robô do atacante faz, feito antes por nós | agora | fora |

### C. Login, conta e sessão

| Gatilho | O que ele pega | Nível | Kit |
| :---- | :---- | :---- | :---- |
| Muitas senhas erradas do mesmo endereço (AE) | Senha vazada testada em massa | tarefa | servidor e SQL |
| **Entrou** depois de 10 erros | A senha foi achada | agora | SQL |
| Sessão encerrada sendo usada (SE) | Cookie ou token roubado | agora | servidor |
| Administrador entrou de aparelho ou país novo | Conta roubada. Avisar **a própria pessoa**, por e-mail | agora | servidor |
| Senha, e-mail ou segundo fator mudou | Tomada de conta. O Supabase tem 7 e-mails prontos para a pessoa, desligados de fábrica [8] | aviso à pessoa | painel |
| Muitas contas novas em uma hora | Robô se cadastrando | tarefa | SQL |

### D. Pedido que a tela nunca faria

| Gatilho | O que ele pega | Nível | Kit |
| :---- | :---- | :---- | :---- |
| Conta logada recebendo "não é seu" 10 vezes (ACE) | Alguém trocando o número no endereço | agora | servidor |
| Campo `papel`, `is_admin`, `dono_id` no corpo (RE) | Tentativa de virar administrador num pedido só | tarefa | servidor |
| Comando no endereço ou no campo (IE, CIE) | SQL Injection, XSS, volta de pasta | tarefa | servidor |
| `/.env`, `/.git`, `/wp-login.php`, `sqlmap` | Robô de sempre. **Só importa se algum respondeu 200** | tarefa | servidor |
| Assinatura de webhook errada | Aviso de pagamento falso | tarefa | servidor |
| Arquivo que explode ao abrir | Bomba de descompressão (catálogo, item 12) | tarefa | servidor |
| Pedido de IA que tentou usar ferramenta sem permissão | Ordem escondida em texto | tarefa | servidor |

### E. Publicação, conta da Vercel e do GitHub

| Gatilho | O que ele pega | Nível | Kit |
| :---- | :---- | :---- | :---- |
| Variável criada, mudada ou apagada | Conta da Vercel tomada, chave trocada | agora | servidor (webhook, conta Pro) [9] |
| Publicação que não veio das contas conhecidas; volta de versão | Código de outra pessoa no ar | agora | servidor |
| Projeto criado ou apagado, domínio novo | Uso da conta para golpe | agora | servidor |
| Ataque de volume detectado | Enxurrada. Resposta: Attack Mode, de graça em todo plano [10] | agora | servidor |
| Segredo achado no repositório | O GitHub avisa de graça em repositório público; em privado é pago [11] | agora | painel |
| Chave de deploy, aplicativo ou token novo no GitHub | Porta dos fundos no código | agora | painel (e-mail do GitHub) |

### F. A página no ar, vista de fora

| Gatilho | O que ele pega | Nível | Kit |
| :---- | :---- | :---- | :---- |
| Programa ou formulário apontando para endereço novo | Roubo de cartão ou de senha dentro da nossa página | agora | fora |
| O site manda o visitante para outro lugar | Domínio ou DNS tomado | agora | fora |
| Rota de administrador respondeu sem login | Tranca que caiu numa publicação | agora | fora |
| Sumiu a CSP ou o HSTS | Proteção perdida sem ninguém notar | tarefa | fora |
| O navegador barrou programa de fora (`report-to` da CSP) | XSS que a CSP segurou | tarefa | servidor |
| Certificado emitido para o nosso domínio | Alguém provou que manda no DNS. A Cloudflare avisa por e-mail, desligado de fábrica [12] | tarefa | painel |
| Google marcou o site como perigoso | Página falsa dentro do nosso domínio. Search Console, "Problemas de segurança" [13] | agora | painel |

### G. Dinheiro e lá fora

| Gatilho | O que ele pega | Nível | Kit |
| :---- | :---- | :---- | :---- |
| Teto do dia de IA, SMS ou e-mail passou | Chave roubada ou rota aberta gerando conta | agora | servidor + limite no provedor |
| E-mail do nosso domínio em vazamento | Senha reaproveitada. Busca por domínio do Have I Been Pwned, grátis para a maioria [14] | tarefa | painel |
| Cliente ou pesquisador avisando | Metade das empresas descobre assim. Um `/.well-known/security.txt` com e-mail e alguém que leia | tarefa | página |

## O que ligar primeiro

**Sem escrever código, na primeira meia hora:** segundo fator na Vercel, no GitHub, no Supabase e no e-mail; os 7 e-mails de segurança do Supabase; aviso de gasto na Vercel e em cada IA; Have I Been Pwned do domínio; Search Console; aviso de certificado; um token do canarytokens.org dentro do cofre.

**Depois, com PR e OK do Matheus:** o `vigia/`, começando pelo sistema que guarda dado de cliente e dinheiro. A ordem dentro dele: papel, isca, portas, em massa, batida, ensaio. O servidor vem por último.

## "Será que já invadiram?" A conferência de 20 minutos

Só leitura. Uma resposta estranha basta para passar à seção 24.

1. **Administradores:** a lista de contas com papel alto bate com as pessoas que existem? E as contas criadas nos últimos 30 dias?
2. **Vercel:** quem fez cada publicação dos últimos 30 dias, quando cada variável mudou, quem é membro, que tokens e integrações existem.
3. **GitHub:** chaves de deploy, aplicativos autorizados, tokens, webhooks, e qualquer arquivo novo em `.github/workflows`.
4. **Supabase:** membros, tokens de acesso, funções e políticas que não estão nas migrations, gatilhos e tarefas do `pg_cron` que ninguém reconhece, arquivos estranhos no Storage.
5. **E-mail:** regras de encaminhamento e filtros que ninguém criou, aparelhos conectados. Quem toma o e-mail toma o resto pela "esqueci a senha".
6. **De fora:** abrir o site numa janela anônima e ver a lista de endereços que ele chama; pesquisar `site:nossodominio` e procurar página que não é nossa.
7. **Dinheiro:** gasto por dia de cada provedor, pedido liberado sem pagamento, reembolso que ninguém fez.

## A prova some rápido

- O registro das funções na Vercel dura **1 hora** no plano Hobby e **1 dia** no Pro; 30 dias só com o adicional pago [15]. O que não estiver no nosso banco, não existe amanhã.
- A recomendação é guardar além de 90 dias, porque metade das invasões já tem duas semanas quando aparece [1]. A vigia guarda 180.
- Empresa que mantém aplicativo na internet guarda o registro de acesso por **6 meses**, em sigilo (Marco Civil, artigo 15) [16]. Confirmar com o advogado como isso vale para cada produto.
- **O registro nunca leva** senha, token, cookie, corpo do pedido, dado de saúde ou o texto do ataque. Leva quando, tipo, conta ou endereço, rota.
- Registro só cresce: o sistema não consegue apagar nem mudar o que gravou.

## O que não vira aviso

Robô pedindo `/.env` com resposta 404; uma senha errada; um 403 solto; visitante de outro país; extensão de navegador barrada pela CSP. Vai tudo para o registro. Quem recebe cinquenta avisos por dia não lê o que importava: caixa cheia é o mesmo que vigia desligada.

## Ensaio

- **Ao ligar:** tocar a isca de propósito e contar os segundos até o celular; parar o relógio e esperar o e-mail da batida.
- **Uma vez por mês:** repetir a isca e responder "o que eu faço agora?" sem olhar a tela.
- **A cada publicação grande:** o `olho-de-fora` antes e depois.

## Fontes (lidas em 31/12/2026)

1. Mandiant, M-Trends 2026: https://cloud.google.com/blog/topics/threat-intelligence/m-trends-2026 (52% descobriram por dentro; "perto de metade por fora" é a conta do resto)
2. Banco isca do Supabase (estudo de empresa, fonte secundária): https://vibe-eval.com/data-studies/honeypot-supabase-anon-key-abuse/
3. OWASP Top 10:2025, A09: https://top10.owasp.org/2025/A09_2025-Security_Logging_and_Alerting_Failures/ e vocabulário de registro: https://cheatsheetseries.owasp.org/cheatsheets/Logging_Vocabulary_Cheat_Sheet.html
4. OWASP AppSensor, pontos de detecção: https://archive.owasp.org/index.php/AppSensor_DetectionPoints
5. Lenny Zeltser, onde plantar iscas: https://zeltser.com/plant-honeytokens
6. Grafana Labs: https://grafana.com/blog/2025/08/25/canary-tokens-learn-all-about-the-unsung-heroes-of-security-at-grafana-labs
7. Supabase, pgaudit: https://supabase.com/docs/guides/database/extensions/pgaudit
8. Supabase, e-mails de segurança: https://supabase.com/blog/introducing-seven-new-email-templates-for-auth.md
9. Vercel, webhooks: https://vercel.com/docs/webhooks.md
10. Vercel, Attack Mode: https://vercel.com/docs/vercel-firewall/attack-mode
11. GitHub, varredura de segredos: https://docs.github.com/en/code-security/concepts/secret-security/about-alerts
12. Cloudflare, certificados: https://developers.cloudflare.com/ssl/edge-certificates/additional-options/certificate-transparency-monitoring/
13. Google, site invadido: https://web.dev/articles/faq-for-hacked-sites?hl=en
14. Have I Been Pwned, domínio: https://support.haveibeenpwned.com/hc/en-au/articles/7673366780943-Do-I-need-a-paid-subscription-to-search-my-domain
15. Vercel, registros: https://vercel.com/docs/logs/runtime.md
16. Lei 12.965/2014, artigo 15: https://legis.senado.leg.br/norma/584776/publicacao/15630642

Também usadas no kit: gatilhos de estrutura do Supabase (https://supabase.com/docs/guides/database/postgres/event-triggers.md), o que o dono do projeto pode mudar no `auth` (https://supabase.com/changelog/34270-restricting-access-on-auth-storage-and-realtime-schemas-on-april-21-2025), pg_net (https://supabase.com/docs/guides/database/extensions/pg_net.md), ntfy (https://docs.ntfy.sh/publish) e healthchecks.io (https://healthchecks.io/faq). Preço, plano e prazo mudam: conferir antes de afirmar.
