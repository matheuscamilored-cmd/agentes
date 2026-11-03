# TALES v1.0 — Pedido ao Thomas: o Mercado Livre na Central de Lojas (tarifa por regra, relatórios, boletim e avisos)

Data: 2026-11-03 (criação do TALES, pedida pelo Matheus). Contrato de passagem padrão da casa (DÉDALO, seção 2), de TALES para Thomas. **Estado: pedido pronto, não implementado.** Nada aqui muda a Central sem o pedido do Matheus ao Thomas.

Pedidos do Matheus que valem aqui: *"toda a interface da central de lojas ele pode usar para poder me expor informações que acha relevante"* (20/10/2026, feito ao ARGOS e estendido ao TALES) e *"tudo que eu dropar lá dentro tem que ser salvo para poder ser reutilizado"* (03/11/2026, Central 1.61.0).

## De quem e para quem

De TALES (agente do Mercado Livre) para Thomas (engenharia da Central de Lojas, repositório `service_workflow`, lida a **v1.63.0** de 03/11/2026 pelo `package.json` e pelo código).

## O que a Central faz hoje com o Mercado Livre (v1.63.0)

- Loja do Mercado Livre cadastrada como "outra plataforma" (`/plataformas`), com **a comissão e a tarifa digitadas** (`faixasDaPlataforma` em `src/lib/regras/insumos.ts`: uma faixa só, de 0 ao infinito, "porque as regras dela ainda não foram conferidas [CONFERIR]").
- **Preço e lucro** (`/precos`, `src/lib/regras/precos.ts`) usa essa faixa única para o Mercado Livre: não sabe do custo de envio por peso e faixa de preço que o Mercado Livre cobra desde 02/03/2026 (base viva A1.8, A2.3).
- **Anúncios novos** aceita loja do Mercado Livre e lê o código MLB do link (1.47.0); tarefas "só as do Mercado Livre" (1.37.0).
- **Enviar relatórios** guarda o relatório do Mercado Livre com o rótulo e o tipo escolhidos (1.61.0, `src/lib/relatorios/guardarOutro.ts`, tipos de `mapa.ts`), mas **nenhum é lido**: lucro, devoluções, evolução e produtos leem só a Shopee.

## A conta do erro (por que é urgente)

Suposição da tabela: a loja digitou 11,5% de comissão e R$ 0 de tarifa (Clássico em Casa, Móveis e Decoração, base A1.2). Item de até 0,3 kg, reputação verde, Coleta. "Sobra do Mercado Livre" = preço − tudo que o Mercado Livre fica, antes do custo e do imposto. A coluna "real" sai de `TALES/scripts/conta_ml.py` com a base de 03/11/2026 (tarifa e envio `[SECUNDÁRIA]`, a conferir no extrato):

| Preço | Central v1.63.0 | Pela base de 03/11/2026 | A tela mostra a mais |
| :- | :- | :- | :- |
| R$ 19,90 | R$ 17,61 | R$ 10,76 | R$ 6,85 (63,7%) |
| R$ 39,90 | R$ 35,31 | R$ 28,46 | R$ 6,85 (24,1%) |
| R$ 49,90 | R$ 44,16 | R$ 36,01 | R$ 8,15 (22,6%) |
| R$ 78,99 | R$ 69,91 | R$ 61,76 | R$ 8,15 (13,2%) |
| R$ 79,90 | R$ 70,71 | R$ 57,76 | R$ 12,95 (22,4%) |
| R$ 129,90 | R$ 114,96 | R$ 98,01 | R$ 16,95 (17,3%) |
| R$ 199,90 | R$ 176,91 | R$ 157,86 | R$ 19,05 (12,1%) |

Efeito na decisão: o preço sugerido e o lucro da tela saem otimistas em todo item do Mercado Livre; e a tela não mostra a **faixa morta** (a R$ 79,90 a loja recebe R$ 4 a menos que a R$ 78,99; de R$ 79,00 a R$ 84,41 recebe menos que a R$ 78,99, base A1.11 e seção 9.4 do prompt). As linhas de ROAS da Central, se usadas num anúncio do Mercado Livre, herdam o mesmo erro.

## O que é pedido (em ordem de valor)

### 1. A tarifa do Mercado Livre por regra (o mais urgente)

- **Fonte dos dados:** o bloco JSON da parte G da base viva de data mais recente da pasta `TALES/` do repositório `matheuscamilored-cmd/agentes` (`TALES_base_AAAA_MM_DD.md`, ou `_b` no mesmo dia), entre `<!-- tabela-ml:inicio -->` e `<!-- tabela-ml:fim -->`. Campos: `data_base`, `frete_gratis_minimo`, `tarifa_venda.categorias` (Clássico e Premium por categoria, com a nota de força), `faixas_preco` (8 faixas), `custo_envio_verde` (8 pesos × 8 faixas), `fator_reputacao` (estimativa), `custo_fixo_flex_proprio`, `cubagem.divisor`, `full` (armazenagem e estoque antigo), `ficha` (textos de repasse, devolução e imposto) e `exemplos` (os casos de teste).
- **A conta** (a mesma do script, que é a referência): tarifa = % da categoria e do tipo × preço; peso cobrado = maior entre o real e o cubado (C × L × A ÷ divisor); custo de envio = tabela verde pela linha do peso e a coluna do preço (abaixo do frete grátis, no máximo metade do preço), × o fator da cor do termômetro quando não for verde; Flex e envio próprio: custo fixo abaixo de R$ 79 + entrega − bônus; Full: + armazenagem. Arredondamento ao centavo, meio para cima.
- **Campos novos no produto ou no anúncio do Mercado Livre:** categoria (lista da base), tipo de anúncio, peso embalado (o do 3D MAKER), medidas da caixa, modalidade de envio. Sem peso, a tela avisa "sem o peso a conta do Mercado Livre não fecha" em vez de calcular.
- **A faixa morta na tela:** quando o preço estiver dentro de uma, o aviso "a R$ X,99 a loja recebe mais", com as duas saídas (descer para logo abaixo do corte, subir até a recuperação).
- **A força na tela:** enquanto a base disser `[SECUNDÁRIA]`, o número aparece com "a conferir no extrato"; quando o Matheus colar um extrato e a base virar `[OFICIAL]`, o aviso some.

### 2. Ler os relatórios do Mercado Livre que a Central já guarda

Começar por dois: o de **vendas** (vendas por anúncio e por dia, cancelamentos, devoluções; só o agregado, nada de dado de comprador) e o de **faturamento** (tarifas e envios cobrados de verdade, que conferem a tabela da base). Depois, Mercado Ads (ACOS, vendas diretas e indiretas), reputação (as três métricas e a janela) e Full (estoque, idade e custos). Os nomes e as colunas exatas não foram conferidos (a ajuda do Mercado Livre não abriu): o Thomas reconhece pelo arquivo que o Matheus soltar, como já faz com a Shopee (pelas colunas, nunca pelo título), e o TALES confere a leitura no primeiro arquivo de cada tipo.

### 3. O boletim do TALES no Relatório central

O mesmo quadro pedido pelo ARGOS ("Novidades da Shopee e do mercado"), com uma aba ou um título para o Mercado Livre, lendo o bloco `<!-- boletim-central:inicio -->` da base do TALES:

```json
{
  "agente": "TALES",
  "base": "2026-11-03",
  "vencidos": 1,
  "muda_dinheiro_agora": [
    {"titulo": "texto curto", "acao": "o que fazer", "desde": "AAAA-MM-DD ou null", "forca": "OFICIAL|SECUNDÁRIA|cálculo|calendário", "base_id": "A1.8"}
  ],
  "tarifa_resumo": {"classico": "texto", "premium": "texto", "frete_gratis_a_partir_de": 19.0, "forca": "SECUNDÁRIA"},
  "conferir_no_painel": ["A1.2", "A1.8"]
}
```

Quem vê: administrador, diretoria, gerente e coordenação (os que veem dinheiro); a equipe não vê. Base com mais de 30 dias: "boletim de DD/MM/AAAA: peça uma atualização ao TALES".

### 4. Avisos da reputação (depois do relatório de reputação)

**Atenção** quando uma métrica (reclamações, cancelamentos pelo vendedor, atraso no despacho) passar de 80% do limite do verde (2%, 1,5% e 10%, base A4.3); **crítico** quando passar do limite. Com o número da folga ("cabem mais 1 reclamação e 8 atrasos nas próximas vendas") para administrador e gerente; para a equipe, só a tarefa ("despachar os pedidos de hoje até o corte").

## Decisões já tomadas

- A Central **não pesquisa nada** e **não chama IA** para isso: lê o arquivo que o TALES gravou. A busca e a conferência ficam com o TALES, onde a fonte e a data são ditas.
- Leitura do repositório pelo servidor, como no pedido do ARGOS (token só de leitura, criado pelo Matheus quando ele decidir; até lá, o administrador cola o JSON numa tela). O token nunca vai para o navegador.
- **A troca da conta do Mercado Livre é mudança de regra:** versão nova da Central, testes com os exemplos da base e o OK do Matheus depois de ele conferir um extrato. A tela não troca a conta sozinha quando a base muda; ela avisa que a base mudou.
- A tarifa digitada continua existindo como **substituta**: se o Matheus digitar a tarifa da loja (vista no painel), ela vence a da tabela, como o `--tarifa` do script.

## Critérios de aceite (testáveis)

1. Os 8 exemplos de `exemplos` da base saem com a mesma "sobra do Mercado Livre" do script (diferença de até R$ 0,01): R$ 49,90 com 0,3 kg → R$ 36,01; R$ 129,90 com 0,3 kg no Premium → R$ 91,52; R$ 78,99 → R$ 61,76; R$ 79,00 → R$ 56,96.
2. Caixa de 30 × 20 × 15 cm com 0,5 kg a R$ 89,90: peso cobrado 1,5 kg, envio R$ 14,75.
3. Preço de R$ 79,90 com 0,3 kg mostra o aviso da faixa morta de R$ 79,00 a R$ 84,41.
4. Produto sem peso não mostra sobra do Mercado Livre: mostra o aviso.
5. A equipe não vê tarifa, sobra, ACOS nem o boletim.
6. Nenhum dado de comprador é guardado da leitura dos relatórios (só agregado por anúncio e por dia).
7. Base nova com tabela diferente gera o aviso "a tabela do Mercado Livre mudou em DD/MM" até a Central ser atualizada.

## O que **não** fazer

- Mexer no Mercado Livre (preço, estoque, anúncio, Ads) a partir da Central sem a confirmação do Matheus na hora.
- Chamar a API do Mercado Livre, ou ler páginas do Mercado Livre, contra os termos da plataforma; nada de raspar a central de ajuda.
- Guardar nome, endereço, telefone, CPF ou mensagem de comprador.
- Misturar a conta da Shopee com a do Mercado Livre na mesma tela sem dizer qual é qual.

## Se o Thomas recusar

O Thomas vence em código, segurança, privacidade técnica e termos de uso. Se recusar um item por esses motivos, o TALES continua dando o aviso de tarifa na primeira linha de cada análise (seção 18.2 do prompt) e propõe o mínimo que resolve: só o aviso da faixa morta e o campo de peso, com a tarifa digitada.
