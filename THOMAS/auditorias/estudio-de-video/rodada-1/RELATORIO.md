# Auditoria completa do Estúdio de Vídeo · rodada 1

*Thomas v6.46, 26/11/2026. É a primeira auditoria completa da casa, feita pela seção 13 (item 9) com os arquivos da Cloudflare (MIT, em `THOMAS/auditoria/`).*
*Código auditado: `videomaker`, `main` em `047b123` (Estúdio 1.6.0). Os PRs abertos #4 (Buscador) e #7 (voz da casa) ficaram de fora.*

**Esta rodada não cobre tudo.** Foi no perfil rápido: olhei 16 de 20 áreas (11 sem problema, 5 com achado). Três ficaram fora e uma ficou para a rodada 2, como mostra o fim.
Nada foi feito em produção. As provas rodaram num banco de teste e num servidor local, os dois em 127.0.0.1.

## Em uma linha

Achei um problema alto: um membro do estúdio consegue passar do limite do dia e gastar o saldo da MiniMax e da Venice sem trava. O conserto é no banco e é pequeno.
O resto da base é sólida: RLS em tudo, permissão por coluna, cookie bem fechado no navegador, CSP sem script de fora e funções de administrador conferidas no banco.

**A causa de quase tudo é uma só.** O servidor grava no banco com o token da pessoa. Por isso a pessoa tem os mesmos direitos que ele e consegue mudar status, tarefa e link da própria linha direto no Supabase. Fechar isso resolve três achados de uma vez.

## 1. Confirmado

### Alta · Membro passa do limite do dia mudando a própria linha para "não enviado"

**O que acontece.** O limite do dia é contado quando a linha nasce, e a linha "não enviado" não conta.
Enquanto o servidor espera a IA, a linha fica "enviando". Na imagem, isso leva 40 a 49 segundos.
Nesse meio tempo, a pessoa muda a própria linha para "não enviado" direto no Supabase. A vaga volta, ela pede de novo, e o servidor depois grava "pronta" por cima.

**Por que é grave.** O limite do dia é a única trava de gasto por pessoa. Sem ele, um membro gasta o saldo das duas IAs até acabar.

**Quem consegue.** Só quem tem conta liberada e pode criar. Hoje são poucas pessoas, todas criadas por você.

**Prova (local).** Com limite de 1 por dia, duas linhas terminaram como pedidas e cobradas: `agents/thomas/artifacts/poc_limite.log`.

**Conserto proposto.**
- "Não enviado" vira final: o banco recusa sair dele.
- A pessoa deixa de poder mudar status, tarefa e link. Quem grava esses campos passa a ser uma função do banco que só aceita o segredo do servidor, conferido pelo Vault. É o mesmo jeito do LifeFit.

### Média · Membro usa o servidor como proxy para ler qualquer endereço

**O que acontece.** O link do vídeo da Venice fica na linha da própria pessoa, e ela consegue trocá-lo em qualquer vídeo Venice dela.
Ao baixar, o servidor busca esse link, aceita qualquer `https`, segue redirecionamento e devolve o que leu.

**Por que é média, não alta.** Na primeira leitura, achei que dava para ler serviços internos da Vercel. O segundo olhar corrigiu: as funções da Vercel rodam num lugar sem endereço de metadados, e não achamos serviço interno ao alcance.
O que sobra é um proxy aberto com o endereço do estúdio. O tipo de arquivo escolhido só chega a quem pediu, então não atinge outra pessoa.

**Provas (locais).**
- A troca do link passou como membro comum no banco de teste: `poc_banco.log`.
- Um link `https` que redireciona para `http` em 127.0.0.1 devolveu o conteúdo do serviço local: `poc_fetch.log`.

**Conserto.** O conserto da alta já tira da pessoa o poder de trocar o link. De quebra, buscar sem seguir redirecionamento para endereço interno.

### Baixa · O limite de 40 textos por hora pode ser furado

**O que acontece.** O limite conta pelo `u` escrito no cookie, que não é conferido com o token. Trocando o `u`, a pessoa vira outra para o limite.
O segundo olhar achou um jeito mais fácil: vários pedidos ao mesmo tempo passam juntos, porque a conta só é gravada depois de duas esperas.
Cada texto custa menos de 1 centavo de dólar, então o risco é de gasto, não de dado.

**Prova.** Dois cookies com o mesmo token e `u` diferentes viraram duas pessoas: `poc_cookie.log`.

**Conserto.** Contar pelo id que está dentro do token e reservar a vaga antes da primeira espera.

### Baixa · Cotação e lista de modelos respondem a cookie inventado

**O que acontece.** As duas usam a chave da Venice do estúdio sem conferir se a pessoa é membro. Qualquer pessoa na internet, com um cookie inventado, consegue chamar.
A cotação é de graça e tem cache. O risco é gastar o limite de pedidos da chave e travar o estúdio por um tempo.

**Prova.** O servidor aceitou o cookie inventado sem perguntar ao Supabase: `poc_cookie.log`. A chamada de verdade à Venice não foi feita.

**Conserto.** Conferir se é membro, como o saldo já faz.

## 2. A conferir

### Código de tarefa de outra pessoa plantado na própria linha

**O que acontece.** Enquanto a tarefa da linha está vazia, a pessoa pode gravar ali o código que quiser. O servidor então busca o vídeo daquele código com a chave do estúdio, de quem for.

**O que o segundo olhar mudou.**
- Os códigos da Venice são longos e aleatórios, então não dá para adivinhar.
- Os da MiniMax são números, e o código inteiro aparece no nome do arquivo baixado de um vídeo compartilhado. Mas quem recebe o compartilhado já pode baixar aquele vídeo, então o ganho é baixo.
- Plantar o código numa linha "não enviado" não gasta o limite.

**Como validar.** Olhar uns 10 códigos reais da MiniMax e ver se seguem uma sequência.
O conserto da alta fecha este caso de qualquer jeito.

### Observações sem achado

- **O freio de senha errada vale por instância da função.** O Supabase Auth também limita, então isso é uma barreira a mais.
- **Cadastro aberto.** Vale conferir no painel do Supabase se está mesmo desligado (README, passo 2.3). O comentário do `video.js` diz que o login é dividido com outro sistema.
- **Funções de administrador (SQL 7).** O segundo olhar não achou caminho para quem não é administrador.

## 3. O que ficou de fora (e por quê)

| Área | Situação | Motivo |
| :---- | :---- | :---- |
| Configuração do Supabase (cadastro aberto, e-mail, regras de senha) | Fora | Fica no painel, não no repositório. Conferir no painel. |
| Projeto na Vercel (variáveis, domínios, proteção) | Fora | Fica no painel. |
| Teste local e scripts (`scripts/`, `testes/`) | Fora | Não vão para a Vercel. |
| Tela: links, `src` e download montados com dado | Adiado | Perfil rápido: o `app.js` (119 KB) foi lido por busca nos 37 `innerHTML`, não linha a linha. Fica para a rodada 2. |
| PRs abertos #4 e #7 | Fora | Ainda não estão no ar. Auditar quando forem juntados. |

## Como foi feito

1. **Mapa.** 13 entradas do servidor, o banco (SQL 1, 4, 6 e 7), a tela, o service worker, os cabeçalhos e as dependências.
2. **Lista de cobertura.** 20 unidades em `coverage-ledger.json`: 11 cobertas sem problema, 5 com achado, 3 fora e 1 adiada.
3. **Caça.** Usei os catálogos da pilha do Estúdio: web e login, tela, isolamento de dados, nuvem, dependências, abuso de recurso e IA.
4. **Prova local.** As provas de cada achado confirmado estão em `agents/thomas/artifacts/`.
5. **Segundo olhar.** Um leitor novo, sem o meu raciocínio, tentou derrubar os achados lendo só o código (veja abaixo).
6. **Esquema.** O `findings.json` passou no esquema da Cloudflare (`report-schema.json`), conferido em Python, e a lista de cobertura bate com os achados. Os validadores em Node não rodaram aqui; rode no PC, na pasta Agentes, depois do merge:

```
node THOMAS/auditoria/validate-coverage-ledger.cjs THOMAS/auditorias/estudio-de-video/rodada-1/coverage-ledger.json
node THOMAS/auditoria/validate-findings.cjs THOMAS/auditorias/estudio-de-video/rodada-1/findings.json
```

## Segundo olhar

O leitor novo não viu o meu raciocínio, só o código e a lista do que eu achei. O pedido era derrubar cada achado.

| O que eu disse | O que o segundo olhar achou | Como ficou |
| :---- | :---- | :---- |
| Proxy pelo link da Venice, alto | O caminho existe, e serve qualquer vídeo Venice. A leitura de serviço interno é especulativa. | Baixou para média. |
| Tarefa plantada, a conferir | Venice não dá para adivinhar. O código da MiniMax aparece no nome do arquivo, mas para quem já tinha acesso. | Continua a conferir, com risco menor. |
| Limite de textos pelo cookie, baixo | Vale, e há um jeito mais fácil: pedidos ao mesmo tempo. | Continua baixo, com a corrida no conserto. |
| (não tinha visto) | Limite do dia furado pelo "não enviado". | Confirmei no banco de teste. Virou o achado alto. |
| Cotação sem login, só observação | Um cookie inventado basta para usar a chave da Venice. | Virou achado baixo. |

**Lição para o Thomas.** O meu olhar ficou preso no link e não seguiu a mesma causa até o limite do dia. Quando um achado nasce de "a pessoa grava o que o servidor deveria gravar", testar todos os campos que ela grava, um por um.
