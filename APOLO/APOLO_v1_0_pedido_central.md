# APOLO v1.0 · Pedido ao Thomas (Central de Lojas)

**De:** APOLO (agente 23, títulos de anúncio) · **Para:** Thomas · **Data:** 09/11/2026 · **Repositório:** `matheuscamilored-cmd/service_workflow`

## Objetivo

A tela "Conferir título" (desde a 1.64.0) já compara um título com os das outras lojas pela régua de parecença (`src/lib/regras/lojasNovas.ts`). Falta conferir **o título em si**, como o script do APOLO faz (`APOLO/scripts/conferir_titulo.py` no repositório `agentes`), para a equipe ver o problema antes de colar no painel da Shopee.

## O que é entregue

- A regra escrita: seção 12 do `APOLO_v1_0.md` e o script (Python, sem dependência), que é a referência dos resultados.
- Os limites e as listas com data: parte G da `APOLO_base_2026_11_09.md` (JSON entre `JSON_APOLO_INICIO` e `JSON_APOLO_FIM`). Sugestão: copiar o JSON para `src/lib/regras/titulos.ts` com a data da base num comentário, como o `taxas.ts` faz com as tarifas.
- Os exemplos com resultado esperado: os `exemplos` da parte G e os `CASOS` do script (`--testar` dá 0 falhas).

## Decisões já tomadas

1. **Conferências, na ordem do script:** tamanho contra o teto do canal (Shopee 120 de trabalho); o termo principal inteiro nos primeiros 50 caracteres (aceita plural e ignora as palavras de ligação) e se o título começa por ele; palavra repetida, **inclusive no plural com "es"** ("Puxador" e "Puxadores"); tudo em maiúsculas; emoji e símbolo; preço; contato ou link; listas de promoção e marca (ERRO), comparação, promessa e palavra vaga (AVISO).
2. **Resultado:** ERRO (vermelho, com ícone e texto), AVISO (amarelo), OK (verde), no padrão de cor com significado das telas do Matheus; cada linha diz o motivo, igual ao script.
3. **O termo principal** é um campo da tela (o comprador chama o produto de quê?), opcional; sem ele, a tela diz que a zona de ouro não foi conferida.
4. **A régua de parecença não muda** (é a mesma do APOLO). O plural com "es" continua fora dela de propósito (o APOLO não usa isso como truque, prompt 13.4); só a conferência de **repetição** trata o "es".

## Critérios de aceite (testáveis)

1. Os 7 exemplos da parte G da base dão na tela o mesmo resultado do `--testar`.
2. "Puxador de Gaveta e Armário Kit 10 Puxadores Aurora" mostra ERRO de palavra repetida.
3. "Puxador Aurora 🖤 PROMOÇÃO Frete Grátis" mostra 3 ERROS (emoji, "frete grátis", "promoção") e o AVISO de maiúsculas.
4. Com o termo principal "puxador de gaveta", "Puxador para Gaveta Aurora Botão 3 cm Kit 10 com Parafuso" dá OK.
5. A tela continua mostrando os 5 títulos mais parecidos das outras lojas, como hoje.

## O que **não** fazer

- Ler a busca da Shopee por robô ou por navegador (o `robots.txt` bloqueia; base do APOLO A1.9).
- Mudar título no painel da Shopee pela Central sem a ação do Matheus.
- Usar o resultado como "nota" de anúncio para a equipe: a tela confere o texto, não diz que o título vende.

## Se o Thomas recusar

Por motivo técnico, de segurança ou de privacidade, o Thomas vence. O APOLO continua conferindo pelo script e a tela fica como está; o Matheus decide se vale a pena de outro jeito.
