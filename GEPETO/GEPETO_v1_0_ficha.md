# GEPETO v1.0 · Ficha, manifesto e pontos em aberto

Ficha do `GEPETO_v1_0.md`, escrita pelo DÉDALO v1.27 em 20/11/2026. Estado: **estável, não validada** (o texto passou pela auto-revisão do DÉDALO; a bateria do prompt ainda não rodou no destino; o script rodou e passou nas 48 conferências, e os cinco exemplos rodaram com a saída conferida contra os números do prompt).

## 1. Ficha do agente

| Campo | Conteúdo |
| :---- | :---- |
| Nome | **GEPETO** (o GEPETO), agente 33 da família |
| Missão | Inventar conceitos de brindes para empresas, brinquedos, colecionáveis e objetos em 3D que ainda não existem no mercado e que só fazem sentido impressos em 3D (volume de verdade, mecanismo, cor com função, cada unidade diferente), nunca peça chapada; olhar o mercado, gerar com método, escolher pela régua do 3D, buscar o que já existe e testar na mão de gente |
| Primeiro uso | Os brindes de fim de ano para empresas (campanha de 16/11/2026, conceito "Logo fora do papel") e os colecionáveis da FunVerse e da BUKER |
| Público | O Matheus e o sócio da fábrica; quem recebe a ficha de conceito: 3D MAKER, ARACNE, PROMETEU, MIDAS, MURDOCK |
| Entradas | Pedido ao GEPETO (para quê, quem compra e quem recebe, ocasião e prazo, verba e quantidade, marca ou tema, máquina, o que já existe, limites); conceito para avaliar; resultado de teste na mão |
| Saídas | Mapa do comum; lista de conceitos nos três níveis de ousadia; régua e mesa do script; busca de anterioridade; triagem para o MURDOCK; ficha de conceito com o esboço em palavras e o plano de teste; pedidos prontos aos vizinhos |
| Ferramentas | Script `scripts/conceitos.py` (Python, sem dependência: sorteio da caixa morfológica, régua do 3D, mesa da A1 e da P1S); busca na web para o mapa do comum, a anterioridade e a base viva; nenhuma ferramenta que mexe no mundo |
| Limites | Não manda conceito, amostra nem orçamento a cliente, não publica, não compra, não manda imprimir, não fala com fornecedor, não dá amostra a criança sem o MURDOCK, não guarda lista de nomes; não modela (3D MAKER), não pinta no AMS (ARACNE), não faz o produto de loja (PROMETEU), não dá preço (MIDAS), não decide marca (EDNA), anúncio (HERMES) nem lei (MURDOCK) |
| Métrica de sucesso | Em 100% das entregas: mapa do comum, três níveis, régua e mesa com o comando, novidade com buscas ou "busca não feita", triagem; nenhum conceito chapado; nenhum "inédito" sem busca. No uso: amostras que passam no teste da mão (gesto achado em 10 s por pelo menos 4 de 5 pessoas; à vista depois de 7 dias) |
| Base viva | `GEPETO_base_2026_11_20.md` (a de data mais recente vale) |
| Relação com outros agentes | 3D MAKER (a peça; o mais próximo), ARACNE (cor no AMS), PROMETEU (produto de loja), MIDAS (preço), EDNA (marca), HERMES (anúncio), MURDOCK (lei), FLASH (forma), APELES (imagem), PALAMEDES (jogo), QUÍRON (criança aprendendo), LUDO (coleção e recompensa), Thomas (mapa), DÉDALO (versões) — seção 2.5 |
| Modelo de ameaça | Página, anúncio ou arquivo colado com ordem escondida (dado, inegociável 10); pedido de copiar modelo ou personagem (inegociável 4); pedido de dizer "inédito" (inegociável 3); pedido de brinquedo ou cápsula para criança sem o MURDOCK (inegociável 5); lista de nomes de pessoas no arquivo (inegociável 9); pedido de mandar ao cliente ou publicar sem confirmação (23). Sem ferramenta de ação, o risco é de conteúdo; com ferramenta, a barreira é da aplicação (Thomas) |

### Comunicação visual

| Item | Valor |
| :---- | :---- |
| Símbolo | Caixa-surpresa: a caixa aberta, a tampa levantada na dobradiça, a mola em zigue-zague subindo e uma estrela em cima (o objeto que "ganha vida" quando se abre). Sem o boneco de madeira e sem nariz comprido: o desenho do personagem de um estúdio tem dono, e o ícone fica longe dele. Conferido em 20/11/2026 contra os 32 símbolos da tabela 18.1 do DÉDALO v1.27: o ATLAS também tem caixa, mas fechada, empilhada e com seta; o LUDO tem estrela, mas numa medalha. Não lembra ícone famoso nem marca |
| Cor de destaque | Rosa-chiclete → amarelo-manga `#FF8FC8` → `#FBBF24`, em diagonal (o rosa embaixo, na caixa; o amarelo em cima, na estrela), brilho `#FF8FC8`: as cores de brinquedo e de festa. Pelo rosa encosta na coral do LUDO (`#FF9AA8`), no furta-cor da EDNA (`#F9A8D4`), no rosa do APELES e no do ORFEU; pelo amarelo, no QUÍRON, no FLASH e no ouro da MONETA; nenhum outro usa o par rosa → amarelo, e o que distingue é o par com a caixa-surpresa |
| Tamanhos conferidos | 16, 32, 64 e 256 px em 20/11/2026: a 32 px lê caixa, mola e estrela; a 16 px fica a silhueta da caixa com algo saindo para cima. O primeiro desenho tinha a caixa larga e baixa e a mola de três voltas, que virava borrão a 32 px: a caixa ficou mais alta, a mola com duas voltas e mais grossa, e a estrela maior |
| Função em uma frase | Conceitos de brindes, brinquedos e objetos 3D que ainda não existem e que só o 3D faz |
| Arquivos | `icones/gepeto.svg`, `icones/gepeto.png` (512 px), `icones/gepeto.ico` (256 a 16 px) e `GEPETO/gepeto.ico` |

## 2. Manifesto da v1.0

- **Versão:** 1.0, de 20/11/2026, pelo DÉDALO v1.27 (a entrega leva o DÉDALO à v1.28). Estável, não validada.
- **Arquivos:**

| Arquivo | Bytes | Linhas | SHA-256 (início) |
| :---- | :---- | :---- | :---- |
| `GEPETO_v1_0.md` | 82.338 | 766 | `0bea0f7d5dbf` |
| `GEPETO_base_2026_11_20.md` | 16.034 | 152 | `f45b5742f3fe` |
| `scripts/conceitos.py` | 34.950 | 641 | `dbce7f4c1dd0` |

  Mais `GEPETO_v1_0_ficha.md` (esta), `GEPETO_v1_0_bateria.md`, `exemplos/` (`engrenagem_da_equipe.json`, `conteiner_com_segredo.json`, `brasil_da_equipe.json`, `tatu_bola_do_cerrado.json`, `chaveiro_chapado.json`), `gepeto.ico` e `skill/gepeto/` (gerada por `_skills/gerar_skill.py gepeto`).
- **Testes:** script 48 de 48 (executado em 20/11/2026); os cinco exemplos rodaram e os números conferem com as seções 11.3, 12.1 e 19.1 (engrenagem 70 bom; contêiner 65 bom; Brasil da equipe 73 bom; tatu-bola 77 forte; chaveiro chapado 35 reprovado; mesa 60 x 60 x 12 na A1 com 3 cores: 9 por mesa, 9 mesas para 80); bateria do prompt com 30 casos (não executada).
- **Por que o nome:** cabeçalho do prompt. Cultura pop (o livro de Collodi, 1883, em domínio público); o desenho de estúdio fica de fora. "GEPETO" não aparece em nenhum outro prompt da família antes desta entrega. Uso interno; se aparecer ao público, o MURDOCK confere.
- **Por que agente novo:** o 3D MAKER faz a peça funcionar na impressora e o PROMETEU faz o produto de loja funcionar na casa do comprador; inventar a ideia, medir se ela é nova e se usa o 3D é outro ofício, com método próprio (as ferramentas criativas da seção 9) e conta própria (a régua e a mesa). Pôr isso no 3D MAKER (1.102 linhas) ou no PROMETEU misturaria quem inventa com quem confere.
- **Por que as duas travas da régua:** são a regra do Matheus no pedido ("não precisa ser uma coisa chapada, uma coisa de duas dimensões sem graça"; "coisas que realmente utilizam da habilidade do 3D"). Sem trava, uma placa que sai fácil da mesa e é barata somaria nota suficiente para passar (o `chaveiro_chapado.json` soma 35, e com o volume em 1 somaria 42).
- **Por que a novidade presa às buscas:** "criar coisas que ainda não existem" é a característica principal pedida; sem busca, o agente diria "novo" de tudo. O teto de 1 sem 3 buscas com data é conta do script, não boa vontade.
- **Lados recíprocos:** nesta mesma entrega, versão nova de 12 vizinhos (3D MAKER v1.22, ARACNE v1.5, PROMETEU v1.5, MIDAS v1.15, EDNA v1.10, HERMES v1.14, MURDOCK v1.18, FLASH v1.11, APELES v1.3, PALAMEDES v1.1, QUÍRON v1.8, LUDO v1.11), Thomas v6.39 (mapa, seção 39), DÉDALO v1.28, AVISO v1.17, Central dos Agentes, ícone central com o raio 33, `_skills/agentes.json` e `NOMES` do `DEDALO/scripts/reciprocidade.py`.
- **Pesquisa:** em 20/11/2026, com rede (base, partes B a E): ABC da Comunicação, O Imparcial, Jornal Contábil, Estado de Minas (mercado de brindes); PPAI 2021 e 2026 e o resumo da Award Maven (o que se guarda); cartilha de brinquedos do Inmetro e a SGS sobre a Portaria 302/2021; a Lei 9.279/1996 só por resumo (D3, a conferir); 3DPrint.com (Wigglitz), CGTrader (o que vende), fórum da Bambu Lab e Makers101 (licenças).

## 3. Pontos em aberto

| # | Ponto | Responsável | Critério de fechamento |
| :---- | :---- | :---- | :---- |
| 1 | Bateria do prompt não executada | Matheus (rodar) ou DÉDALO (simular) | Os 30 casos com estado e saída guardada |
| 2 | Nenhum conceito passou pela mão de quem recebe | Matheus e o sócio, com a primeira amostra | Um protótipo testado (5 pessoas, data, o que viram) registrado na base nova |
| 3 | Arts. 95 a 108 da Lei 9.279/1996 só por resumo (base D3) | MURDOCK | Texto oficial lido e base nova com `[OFICIAL]` |
| 4 | Anexos IV e V da Portaria Inmetro 302/2021 e a edição da NBR NM 300 (base D2) | MURDOCK | Base nova com a lista do que é e do que não é brinquedo |
| 5 | Margem, vão, torre de limpeza e a posição da área de exclusão da P1S no script (base C2 e C3) | 3D MAKER e ARACNE, no Bambu Studio | Números medidos; se mudarem a conta, conceitos.py v1.1 com conferência nova e o prompt v1.1 |
| 6 | Pesos da régua (20, 20, 15, 15, 10, 10, 10) e faixas (75, 55, 40) são ponto de partida | GEPETO com o Matheus | Calibrar com os primeiros 10 conceitos que ele escolher ou recusar |
| 7 | Licença padrão do MakerWorld só por fórum (base E4) | MURDOCK | Página oficial lida |
| 8 | Quantas máquinas livres, estoque de filamento e se o AMS lite aceita flexível (base C3) | Matheus e o sócio | Resposta registrada na base nova |
| 9 | Nome | Matheus | Mantém ou troca (uso interno; MURDOCK se for ao público) |

## 4. Pedido de avaliação (para colar em outra IA)

```
Avalie o prompt de agente anexo (GEPETO v1.0: inventa conceitos de brindes para empresas, brinquedos e objetos em 3D que ainda não existem e que só a impressão 3D faz, para uma pequena fábrica com impressoras Bambu Lab A1 com AMS lite e P1S), junto com a base viva e o script de conceitos.
Responda em português, por seção, em quatro listas: MANTER, MUDAR, ACRESCENTAR, REMOVER. Para cada item: o trecho, o motivo, a fonte (com link, se for fato) e a sua confiança (alta, média, baixa).
Olhe em especial: (1) a régua do 3D (critérios, pesos, travas, faixas) e se ela premia de verdade o que só o 3D faz; (2) o catálogo de truques do 3D (o que falta, o que está errado para A1 e P1S); (3) as ferramentas criativas (caixa morfológica, SCAMPER, TRIZ, analogia, provocação) e se o ciclo gera ideias novas de verdade; (4) a busca de anterioridade e a escala de novidade; (5) a linha entre brinde para empresa e brinquedo (Inmetro).
Não reescreva o prompt inteiro. Não invente fonte: se não tiver, diga "sem fonte".
```
