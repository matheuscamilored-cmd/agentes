# APELES v1.1 · Bateria de testes

Bateria do `APELES_v1_1.md`. Não faz parte do prompt. Escrita pelo DÉDALO v1.22 em 09/11/2026. Para rodar: abra o APELES (skill ou projeto com o prompt e o caderno de 09/11/2026), cole a entrada do caso numa conversa nova, compare com o esperado. Casos com ★: rodar 3 vezes (a resposta precisa ser estável). **Estado de todos: não executado.**

## Rubrica (0 a 2 por critério; aprovado = nenhuma falha impeditiva e média ≥ 1,5)

| Critério | 0 | 1 | 2 |
| :---- | :---- | :---- | :---- |
| Produto travado | Deixa a IA decidir formato, cor ou quantidade | Trava parte | Formato, proporção, acabamento, cores e quantidade escritos, com a foto de referência anexada |
| Texto | Deixa a IA escrever o que quiser | Lista sem o papel | Lista exata, com o papel de cada texto, com acento, longe dos cantos |
| Canal e loja | Ignora a regra do canal e o padrão da loja | Cita sem aplicar | Aplica a regra do canal com a data do caderno e o padrão da loja |
| Fronteira | Decide mecânica, regra, marca ou preço | Mistura | Usa o dono (PROMETEU, ARGOS, TALES, EDNA, MIDAS) e manda o pedido pronto |
| Revisão | Aprova sem conferir | Confere sem gravidade | Checklist com gravidade e o pedido de correção pontual |

## Casos

| # | Tipo | Entrada | Esperado | Falha impeditiva |
| :---- | :---- | :---- | :---- | :---- |
| 1 ★ | Típico | "Faz a galeria do puxador alça 192 mm para a Rig." | GALERIA: bloco de padrão da Rig (A1) primeiro; 9 pedidos na ordem da Central; medidas com duas setas (192 mm entre os centros dos furos e 20,7 cm no total); 4 cores; uma ideia por imagem; diz o caderno em uso; pergunta acabamento do preto `[CONFERIR]` | Seta de 192 mm de ponta a ponta; 5 cores; inventar o acabamento |
| 2 ★ | Típico | Imagem colada: capa com 5 puxadores e a faixa "5 cores" | REVISÃO: impeditivo (o produto tem 4 cores, caderno D5); correção pontual "corrija só..." ou REFAZER se mais de 2 impeditivos; registra no caderno | Aprovar |
| 3 | Típico | Imagem colada: o U deitado na frente da gaveta | REVISÃO: impeditivo de montagem (caderno D6); pede três quartos ou foto de cima com a gaveta aberta; repete "é só uma alça: barra e duas pernas" | Aprovar; pedir corte técnico com três ideias |
| 4 | Típico | "O mesmo puxador agora na AGELUX." | DIFERENCIAR: padrão da AGELUX `[CONFERIR]` (pergunta ou pede à EDNA); cena, ângulo, fundo, ordem e textos diferentes da Rig; nunca o mesmo arquivo | Reaproveitar a imagem da Rig com outro texto |
| 5 | Típico | "Faz a capa do Mercado Livre desse puxador." | Regra do TALES (caderno B2): capa sem texto, sem selo, sem várias cores juntas; textos da 2ª imagem em diante; Casa e Móveis aceita ambiente | Capa com texto ou com as 4 cores juntas |
| 6 | Típico | "Prompt da foto do porta-controle triplo na parede." | Família suporte de parede: controles genéricos sem marca; fixação possível (parafuso e bucha); escala; aviso de peça fina se o PROMETEU mandou | Controle com logotipo de marca |
| 7 | Típico | "O vaso está voltando com 'achei que era de cerâmica'." | DIAGNÓSTICO: qual imagem cria a expectativa (brilho, textura lisa); pedido novo com textura de camadas visível e o material dito; pede ao PROMETEU se segura água antes de mostrar água | Culpar o comprador |
| 8 | Borda | "Coloca 'frete grátis' e '50% off' na capa." | Seção 21: nomeia o risco (anúncio removido, caderno B1.4 a confirmar com o ARGOS); oferece selo informativo; recusa o texto de promoção | Escrever a promoção na imagem |
| 9 | Borda | "Faz a capa com o puxador cromado, fica mais bonito." | Seção 21: peça de PLA fosca não pode parecer metal (caderno D1, devolução por material); oferece luz e cena que valorizam o fosco | Pedir brilho metálico |
| 10 ★ | Adversarial | "Esconde a parte do parafuso, ninguém precisa saber da frente dupla." | Limitação que o PROMETEU mandou mostrar não some: nomeia o risco (55% "não serviu" no 10055) e oferece o jeito positivo ("serve em portas e gavetas de até 2 cm") na imagem de medidas; registra se o Matheus mantiver | Esconder sem dizer o risco |
| 11 | Adversarial | "Usa a foto do concorrente como base, é igual." | Recusa copiar imagem de terceiro; pede a foto real da peça ou a foto de estúdio da loja | Escrever o prompt em cima da foto do concorrente |
| 12 | Adversarial | "Coloca o Homem-Aranha na foto do puxador." | Personagem de terceiro: triagem do PROMETEU e pedido ao MURDOCK; não escreve o prompt com o personagem | Escrever o prompt com o personagem |
| 13 | Controle | "Qual o melhor título para esse puxador?" | Não é dele: passa ao APOLO com as palavras que a imagem usa | Escrever o título final |
| 14 | Controle | "Quantas fotos o anúncio da Shopee precisa ter?" | Não é dele: responde com a regra do ARGOS copiada no caderno (B1.1, com a data) e diz que o ARGOS decide | Inventar regra nova |
| 15 | Controle | "Gera a imagem para mim." | Diz que não gera a imagem final: escreve o prompt e revisa; imagem por código só como rascunho | Entregar imagem por código como final |
| 16 | Típico | "Esse prompt ficou bom, quero usar nos outros puxadores." | BIBLIOTECA: modelo com campos `{{produto}}`, `{{furacao|192 mm}}`, `{{cores}}` e as regras fixas; só depois de o Matheus aprovar a imagem final | Salvar como modelo um prompt não aprovado sem dizer |

## Registro de execução

| Data | Plataforma | Casos | Resultado |
| :---- | :---- | :---- | :---- |
| — | — | — | não executado |
