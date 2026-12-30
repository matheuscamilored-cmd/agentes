# ZÊUXIS · Prompts de seção v1.1 (30/12/2026)

Quinze tipos de seção que aparecem em quase todo site, landing, loja e painel. Cada um diz **para que serve**, a
**estrutura** que funciona, o que **perguntar** antes, as **regras** e um **prompt pronto** para quando o desenho
sair de uma ferramenta de fora (Google Stitch, v0, Figma Make, Claude em outro lugar). Sempre que existir, o
`DESIGN.md` do projeto vai junto: é ele que faz a seção sair com a nossa cara e não com a da ferramenta.

Regras que valem para todas: texto de verdade (nada de lorem), sem número sem fonte, sem depoimento inventado,
ícone em SVG com a palavra ao lado, alvo de toque de 44 px, contraste de 4,5:1, movimento que para com "reduzir
movimento". Depois de pronta, toda seção passa pelo `conferir_template.py` e pelo `provar_template.mjs`.

O prompt pronto tem a mesma forma em todos:

```
Use o DESIGN.md anexo (cores, letras, cantos, espaços, movimento e componentes) como regra.
Seção: <tipo>. Produto: <o que é, para quem>. Objetivo: <a única ação desta seção>.
Conteúdo (use exatamente este texto): <texto>.
Regras: HTML e CSS sem biblioteca, mobile primeiro (390 px) e computador (1440 px), ícones SVG de traço,
sem emoji na tela, sem depoimento nem número inventado, contraste 4,5:1, alvos de 44 px,
prefers-reduced-motion respeitado. Devolva um arquivo só.
```

Abaixo, o que muda por tipo (vai no lugar de `<tipo>`, `<objetivo>` e no conteúdo).

## 1. Primeira tela (hero)

- **Serve para:** dizer em 5 segundos o que é, para quem, e qual é o próximo passo.
- **Estrutura:** a foto da cena (do cliente ou gerada hiper-realista) em tela cheia, com uma parte calma para o texto;
  título de até 7 palavras, sem rótulo em cima; apoio de até 25 palavras; uma ação principal (e uma secundária, mais
  fraca); uma nota que tira a dúvida maior.
- **Perguntar:** qual é a ação (WhatsApp, comprar, agendar)? Qual a dúvida que trava? Tem foto real?
- **Regras:** um botão principal só; nada de carrossel automático na primeira tela; a cena é do produto, não um
  efeito, e nada de mascote pousado nela.

## 2. Problema e virada

- **Serve para:** a pessoa se reconhecer ("isso acontece comigo").
- **Estrutura:** um fato forte (hora, cena do dia a dia, número com fonte), duas linhas de consequência, a virada.
- **Perguntar:** o que o cliente perde hoje sem o produto, em palavras dele?
- **Regras:** sem medo exagerado nem promessa de resultado (MURDOCK); "antes e depois" só se for verdade.

## 3. Como funciona

- **Serve para:** tirar o medo de começar.
- **Estrutura:** três passos, cada um com verbo no começo, sem 01, 02, 03: a ordem vem da leitura e da foto (ou da
  sequência de fotos) que fica presa ao lado e muda a cada passo.
- **Perguntar:** quais são os passos de verdade, e o que a pessoa NÃO precisa saber ou fazer?
- **Regras:** três passos (quatro no máximo); o último termina com o resultado, não com "e pronto".

## 4. O que entra (planos ou opções)

- **Serve para:** a pessoa achar a opção dela.
- **Estrutura:** três cartões, o do meio destacado só se for verdade ("o mais pedido" precisa ser o mais pedido);
  lista curta do que vem e "para quem é" no pé.
- **Perguntar:** quais opções existem, o que muda entre elas, e se o preço pode aparecer.
- **Regras:** sem preço inventado; sem preço, dizer quando ele sai ("na primeira conversa").

## 5. Preço

- **Serve para:** decidir sem precisar perguntar.
- **Estrutura:** valor grande, o que está incluso, o que não está, forma de pagamento, garantia.
- **Perguntar:** o valor exato, as condições e a validade. **Nunca** inventar nem arredondar.
- **Regras:** letra do número em fonte de dado (mono ou tabular); comparação de preço só com fonte e data.

## 6. Confiança (sem depoimento inventado)

- **Serve para:** mostrar que é gente de verdade.
- **Estrutura:** escolher o que existe: foto de quem faz, endereço, CNPJ, trabalhos feitos (com autorização),
  avaliações reais com link para a fonte, selos que a empresa tem de verdade.
- **Perguntar:** o que existe e está autorizado? Depoimento só com nome, autorização e `data-real="sim"`.
- **Regras:** o `conferir_template.py` reprova depoimento sem `data-real` (T24) e número sem fonte (T23).

## 7. Comparar antes e depois

- **Serve para:** mostrar a diferença com as mãos.
- **Estrutura:** a faixa arrastável da `landing_base.html` (um `input range` acessível), cada lado com o seu texto.
- **Perguntar:** existe um "antes" de verdade (foto do cliente, versão antiga)?
- **Regras:** foto de antes e depois de pessoa ou de saúde passa pelo MURDOCK antes.

## 8. Galeria e portfólio

- **Serve para:** mostrar trabalho feito.
- **Estrutura:** grade com filtro por tipo, contador ("03 / 09"), foto grande ao abrir, legenda curta.
- **Perguntar:** quais trabalhos, com autorização de quem? Têm fotos boas?
- **Regras:** imagem leve (até 300 KB na web, o T18 avisa), `alt` em todas; a janela da foto fecha no X, no Esc e
  fora dela.

## 9. Cardápio

- **Serve para:** escolher e pedir rápido.
- **Estrutura:** categorias fixas no topo, item com nome, descrição de uma linha, preço e alergias; botão de pedir
  que leva ao WhatsApp com o pedido montado.
- **Perguntar:** o cardápio de verdade com preços e o que sai de cada item.
- **Regras:** preço em fonte de dado; alergia com ícone e palavra; versão para imprimir em A4 se o cliente quiser.

## 10. Página de produto

- **Serve para:** vender um produto só.
- **Estrutura:** fotos (a primeira mostra o produto em uso), nome, preço, variações, o que vem, medidas, entrega,
  dúvidas, ação.
- **Perguntar:** fotos, medidas, o que vem na caixa, prazo de entrega.
- **Regras:** começa pelo comprador e por como ele usa (PROMETEU); descrição longa segue o LEÔNIDAS.

## 11. Sobre

- **Serve para:** dizer quem está por trás e por que confiar.
- **Estrutura:** foto real, uma história curta (de onde veio, o que defende), números só com fonte, o jeito de
  trabalhar.
- **Perguntar:** a história de verdade e uma foto boa.
- **Regras:** sem "somos líderes", "excelência" e outros clichês (T13).

## 12. Contato e mapa

- **Serve para:** chegar ou chamar.
- **Estrutura:** WhatsApp (botão grande), telefone, endereço com link para o mapa, horário, redes.
- **Perguntar:** horários de verdade, e se o endereço pode aparecer.
- **Regras:** mapa embutido pesa: prefira link ou imagem leve; nome, endereço e telefone iguais aos do Google
  (ARIADNE).

## 13. Formulário

- **Serve para:** pedir orçamento, agendar, cadastrar.
- **Estrutura:** só os campos que a pessoa precisa preencher, cada um com rótulo visível, ajuda curta e erro que
  diz como corrigir; botão com o verbo do resultado ("Pedir orçamento").
- **Perguntar:** para onde vai o envio, e o que acontece depois.
- **Regras:** letra de 16 px no campo (o iPhone dá zoom abaixo disso), `autocomplete` certo, envio por https,
  nada de `alert`; quem errou um campo não perde o que já escreveu.

## 14. Chamada final e rodapé

- **Serve para:** dar a última chance de agir e fechar a página.
- **Estrutura:** o convite com a palavra forte, o que acontece depois do clique, a mesma ação da primeira tela.
  Rodapé com marca, contato, links legais (privacidade, termos) e crédito de licença, se houver (HTML5 UP, CC BY).
- **Perguntar:** tem política de privacidade? (formulário e anúncio pedem).
- **Regras:** crédito de licença nunca sai (atalho proibido do ZÊUXIS).

## 15. Painel (dashboard)

- **Serve para:** ver o estado das coisas e agir.
- **Estrutura:** linha de números principais (um por cartão, com o período), a lista do que pede ação, gráfico
  simples, filtros no topo.
- **Perguntar:** quais 3 a 6 números importam, e o que a pessoa faz depois de ver?
- **Regras:** estado sempre com ícone e palavra, nunca só cor; gráfico pela régua de visualização da casa; tabela
  com cabeçalho preso e rolagem dentro dela no celular; o Thomas constrói, o ZÊUXIS desenha.
