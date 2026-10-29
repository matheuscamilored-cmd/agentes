# LEÔNIDAS · Caderno de macetes · 29/10/2026

Arquivo de acompanhamento do `LEONIDAS_v1_0.md` (seção 11). Cada pesquisa gera um caderno **novo** com a data no nome, partindo deste inteiro; este nunca é sobrescrito. Macete só vira regra do padrão com o OK do Matheus e versão nova do prompt.

**Filtro (as quatro perguntas):** (F1) deixa mais curto ou do mesmo tamanho? (F2) cabe em bloco de uma palavra? (F3) não antecipa defeito? (F4) não repete fato?

**Estados:** aprovado pelo Matheus · no padrão (já estava no Aurora; a pesquisa confirma) · a testar · recusado (com o motivo).

## 1. Macetes que passaram no filtro

| # | Macete | Fonte (data) | Força | Filtro | Estado | Reconferir |
| :---- | :---- | :---- | :---- | :---- | :---- | :---- |
| M1 | Destaques com ícone e título curto, de 2 a 6 por produto; o resto em lista à parte. Só 22% das lojas fazem | Baymard, Edward Scott, 24/04/2018 (lida em 29/10/2026) | [REFERÊNCIA] | F1 a F4 sim | no padrão (aprovado no Aurora) | 29/10/2027 |
| M2 | Ícone fixo por assunto, reutilizado em todos os produtos; rende menos que foto própria, muito mais que só texto | Baymard, 24/04/2018 | [REFERÊNCIA] | sim | no padrão | 29/10/2027 |
| M3 | Medida com comparação do dia a dia ("cabe na palma da mão"), além do número com unidade | Baymard, Alex Krzyminski, 09/03/2021 | [REFERÊNCIA] | sim | no padrão (tampinha) | 29/10/2027 |
| M4 | Compatibilidade exata com o número que decide (em puxador: espessura da porta, pelo comprimento do parafuso) | Baymard, 09/03/2021 | [REFERÊNCIA] | sim (troca o bloco de menor peso) | a testar | 29/10/2027 |
| M5 | Número exato em vez de redondo ou adjetivo ("120 minutos" > "2 horas") | Zhang e Schwarz, Journal of Consumer Research, 2012 (resumo da Science Update, 30/08/2012) | [REFERÊNCIA, resumo] | sim | a testar (já é regra da casa: número em algarismo) | 29/10/2027 |
| M6 | Material sempre; quando falta, a pessoa procura nas avaliações ou desiste | Baymard, 09/03/2021 | [REFERÊNCIA] | sim | no padrão (🏷️ Fabricação) | 29/10/2027 |
| M7 | Dizer o que não precisa comprar: 40% de quem desiste no carrinho desiste por custo extra | Baymard, lista de abandono (sem ano nem amostra na página) | [REFERÊNCIA] | sim | no padrão (fecho ✅) | 29/10/2027 |
| M8 | As 2 primeiras linhas em frase completa, até 150 caracteres, com a palavra de busca | Google pela Shopee (ARGOS base A7.11, 22/10/2026); curso Cadastro Campeão (A6.2) | [OFICIAL, pela base do ARGOS] | sim | a testar (medir com o script) | 20/01/2027 |
| M9 | Explicar o que a foto não deixa claro (o que vem junto, medida, material); não repetir o que ela mostra | Baymard, 09/03/2021 | [REFERÊNCIA] | sim | no padrão | 29/10/2027 |
| M10 | A dúvida mais frequente do chat e a causa mais comum de devolução viram bloco | Baymard, 09/03/2021; ARGOS D2 | [REFERÊNCIA] | sim | a testar (pedir as perguntas reais ao ARGOS) | 29/10/2027 |
| M11 | Texto puro (Shopee só texto; Mercado Livre texto puro, sem HTML nem negrito) e emoji que todo celular mostra; 🩷 e 🩶 são do Emoji 15.0 (2022) | UpSeller (Shopee); documentação do Mercado Livre; Emojipedia | [SECUNDÁRIA], [OFICIAL], [SECUNDÁRIA] | sim | a testar (ver os corações num celular antigo) | 29/01/2027 |
| M12 | A mesma estrutura em toda a loja (mesma ordem, símbolos e títulos) | Baymard, Edward Scott, 27/03/2018 (fichas técnicas) | [REFERÊNCIA] | sim | a testar (modo lote) | 29/10/2027 |
| M13 | Os mesmos nomes das variações na descrição | regra da casa, derivada do M12 | [REGRA DA CASA] | sim | a testar | — |
| M14 | Admitir ponto fraco pequeno ajuda com comprador desconfiado (mensagem de dois lados); para o Matheus, só a dúvida que trava a compra | Int. J. Consumer Studies, 2022 (só pela busca, não aberto) | [SECUNDÁRIA] | F3 só no alcance do Matheus | explica a regra; não muda nada | 29/10/2027 |

## 2. Achados que não passaram no filtro

| Achado | Por que ficou fora |
| :---- | :---- |
| Parágrafo de história do produto ou "cena com os sentidos" longa (o DÉDALO 9.1 usa) | F1: alonga; numa descrição de 60 palavras não cabe. Pode virar meia linha de benefício |
| Lista de "perguntas frequentes" dentro da descrição | F1 e F4: repete fatos e alonga; a dúvida que mais chega vira bloco (M10), o resto vai para a resposta pronta do chat |
| Prova social ("mais de 1.000 vendidos") | Só com dado real do ARGOS; a Shopee já mostra vendidos e avaliações na página. Quase nunca cabe |
| Urgência ("últimas unidades") | Linha vermelha se não for real; a plataforma já mostra o estoque |
| Aviso de cuidado com o material (calor, sol) com ⚠️ | F3: decisão do Matheus (29/10/2026); cuidado que evita dano real entra como instrução neutra (bloco Uso), sem símbolo de perigo |
| Negrito e caixa alta nos títulos | Shopee e Mercado Livre não têm negrito; caixa alta foi reprovada pelo Matheus. Só no Mercado Livre, se o emoji travar o envio, uma palavra em maiúscula no título |

## 3. Para a próxima pesquisa

- Abrir a Central de Educação do Vendedor da Shopee (a busca não trouxe a página oficial) e a página de boas práticas da Base (deu erro em 29/10/2026).
- Conferir em que versão do Android o Emoji 15.0 chegou e se o app da Shopee traz a própria fonte de emoji (se trouxer, o quadradinho não aparece).
- Mercado Livre: testar se a API aceita emoji na descrição.
- Resultado real: depois de 30 dias com o Aurora no padrão, pedir ao ARGOS a conversão e as perguntas do chat, antes e depois.
