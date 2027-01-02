# ECO v1.13 · Ficha, manifesto, mudanças e pontos em aberto

> **Ficha consolidada da v1.13 (2027-01-02).** É a ficha da v1.12 copiada inteira, mais esta seção 0 do topo. O que valia antes continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.12 para a v1.13 (2027-01-02), manifesto e pontos

**Pedido.** Recado da conversa que grava as vozes, com o que o Matheus disse a ela em 02/01/2027. À 3h07, ouvindo a voz sem filtro: *"Trecho 2 e 1 ficaram bons, sendo 2 o melhor, uso 2, de agora em diante para todos os vídeos de terror."* Às 3h13, ouvindo a mesma voz com 20% da sombra: *"Ficou bom, gostei. Pode usar esse trecho 3 de terror, gostei dele. Aumente mais 10%, na verdade. E taca pau."*.

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 1.13 e a nota de 02/01/2027. |
| 8 | Linha do narrador do terror. |
| 9.2.5 a 9.2.7 | Aviso de revisão (eco robotizado); grito de ação aprovado. |
| 9.2.8 | Nova: a voz inteira, sem filtro. |
| 9.2.9 | Nova: o narrador do terror. |
| 20 e `kit/` | `sombra.py` novo; `pausa.py` com volume fixo e sem corte de grave; `limpa.py` corta em 25 Hz, não em 65. |
| 25 | Um item. |

**Conferência.** `DEDALO/scripts/conferir_perda.py` da v1.12 para a v1.13: só a linha da versão e a linha trocada de propósito, listada abaixo, saíram.

**Manifesto.** `ECO/ECO_v1_13.md` (107800 bytes, 867 linhas, SHA-256 `5f4ad74dcbb74a67`), feita a partir de `ECO/ECO_v1_12.md` (103356 bytes, SHA-256 `9cbcccbc1d0514ef`); nada apagado.

**O que saiu, de propósito.** A linha que dizia que o grito de ação ainda não tinha sido ouvido.

**Em aberto.** O "eco robotizado" que ele ouviu no choro, no medo e no suspense: a causa é suspeita, não confirmada. A amostra do narrador fica fora do repositório.

**Estado.** Estável, não validada (a bateria não rodou de novo).

---

# ECO v1.12 · Ficha, manifesto, mudanças e pontos em aberto

> **Ficha consolidada da v1.12 (2027-01-02).** É a ficha da v1.11 copiada inteira, mais esta seção 0 do topo. O que valia antes continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.11 para a v1.12 (2027-01-02), manifesto e pontos

**Pedido.** O Matheus, em 02/01/2027, à 1h52, ouvindo o choro refeito e o medo: *"para de tremer a voz, zero nada tremendo, a mais forte ficou perfeita, o baixar a voz do eu vi tá bugado, ele trava"*.

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 1.12 e a nota de 02/01/2027. |
| 9.2.5 | O "assustada" sem tremor e sem corte no "eu vi", em teste. |
| 9.2.1 | O choro padrão passa a ser o da 9.2.7. |
| 9.2.7 | Reescrita: a receita aprovada. |
| 20 e `kit/emocao/` | `firme.py` e `choro_forte.json`; `pausa.py` recusa tremor. |
| `receitas/etiquetas.json` | `[medo]` deixa de pedir voz tremendo; o texto novo ainda não foi ouvido. |
| 25 | Um item. |

**Conferência.** `DEDALO/scripts/conferir_perda.py` da v1.11 para a v1.12: saíram a linha da versão e as linhas trocadas de propósito, listadas abaixo.

**Manifesto.** `ECO/ECO_v1_12.md` (103356 bytes, 830 linhas, SHA-256 `9cbcccbc1d0514ef`), feita a partir de `ECO/ECO_v1_11.md` (101220 bytes, SHA-256 `e9315420909e78ae`).

**O que saiu, de propósito.** As linhas da v1.11 que mandavam pôr tremor leve (9.2.5 e 9.2.7), porque a regra nova as desmente. Continuam na v1.11.

**Em aberto.** O medo "assustada" novo, a etiqueta `[medo]` nova e o grito de ação esperam o ouvido dele.

**Estado.** Estável, não validada (a bateria não rodou de novo).

---

# ECO v1.11 · Ficha, manifesto, mudanças e pontos em aberto

> **Ficha consolidada da v1.11 (2027-01-02).** É a ficha da v1.10 copiada inteira, mais esta seção 0 do topo. O que valia antes continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.10 para a v1.11 (2027-01-02), manifesto e pontos

**Pedido.** O Matheus, em 02/01/2027, à 0h56, ouvindo o sussurro novo: *"o sussurro ficou otimo"*. À 0h57, ouvindo choro, medo e suspense: *"ficou bom todas menos o segurando choro e deixa a voz de chorar mais forte um pouco menos trêmula, tem que ser algo sutil, o resto sobe pros agentes"*.

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 1.11 e a nota de 01/01/2027. |
| 8 | O Higgs TTS 3 entra, só para sussurro de terror em canal próprio. |
| 9.2, 9.2.1, 9.2.3 | Correções ao lado: o sussurro padrão passa a ser a 9.2.4. |
| 9.2.4 a 9.2.7 | Novas: sussurro, medo, suspense e a regra do choro. |
| 20 e `kit/emocao/` | `pausa.py`, `brilho.py` e quatro receitas. |
| 25 | Um item. |

**Conferência.** `DEDALO/scripts/conferir_perda.py` da v1.10 para a v1.11: só a linha da versão saiu.

**Manifesto.** `ECO/ECO_v1_11.md` (101220 bytes, 816 linhas, SHA-256 `1427dea6d3dc2a9c`), feita a partir de `ECO/ECO_v1_10.md` (93733 bytes, SHA-256 `2704e7fbcb91dc2d`); nada apagado.

**Em aberto.** O choro mais forte está em ajuste e só entra depois do ouvido dele.

**Estado.** Estável, não validada (a bateria não rodou de novo).

---

# ECO v1.10 · Ficha, manifesto, mudanças e pontos em aberto

> **Ficha consolidada da v1.10 (2027-01-01).** É a ficha da v1.9 copiada inteira, mais esta seção 0 do topo. O que valia antes continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.9 para a v1.10 (2027-01-01), manifesto e pontos

**Pedido.** O Matheus, em 01/01/2027, 21h20: *"Dá outro nome para as capas, não estou conseguindo baixar elas, todas as capas estão com o mesmo nome. (...) Daqui pra frente sempre vem com um nome diferente."* E pediu: *"salva isso nos agentes"*.

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 1.10 e a nota de 01/01/2027. |
| 24 | A regra do nome, depois do formato. |
| 25 | Um item. |

**Conferência.** `DEDALO/scripts/conferir_perda.py` da v1.9 para a v1.10: só a linha da versão saiu.

**Manifesto.** `ECO/ECO_v1_10.md` (93733 bytes, 747 linhas, SHA-256 `2704e7fbcb91dc2d`), feita a partir de `ECO/ECO_v1_9.md` (92748 bytes, SHA-256 `6ed82772afeec43e`); nada apagado.

**Em aberto.** O formato do nome é leitura da casa; o pedido dele é que nunca se repita.

**Estado.** Estável, não validada (a bateria não rodou de novo).

---

# ECO v1.9 · Ficha, manifesto, mudanças e pontos em aberto

> **Ficha consolidada da v1.9 (2027-01-01).** É a ficha da v1.8 copiada inteira, mais esta seção 0 do topo. O que valia antes continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.8 para a v1.9 (2027-01-01), manifesto e pontos

**Pedido.** O Matheus, em 01/01/2027, às 18h28, depois de ouvir o mesmo trecho do narrador do terror antes e depois de o roteiro ganhar marcas de voz: *"Aquela voz depois (...) ficou muito boa, viu? Acrescenta o conhecimento dela dentro dos agentes pra gente não ter mais esse problema."*

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 1.9 e a nota de 01/01/2027. |
| 2.1, 9 e 9.2 | O pedido pode vir marcado; a etiqueta ganha intenção; a velocidade aprovada no suspense. |
| 9.3 | Nova: as marcas, o ciclo, o que ajudou e o limite. |
| 17, 20, 25, 28, 31 | Medida, kit, auto-revisão, atalho e referências. |
| `kit/partitura/` | Novo: `partitura.py`, `grava.py`, `escolhe.py`, `monta.py`, `lingua.py`, o molde das vozes e o exemplo. |

**Conferência.** `DEDALO/scripts/conferir_perda.py` da v1.8 para a v1.9: só a linha da versão saiu.

**Manifesto.** `ECO/ECO_v1_9.md` (92748 bytes, 742 linhas, SHA-256 `6ed82772afeec43e`), feita a partir de `ECO/ECO_v1_8.md` (87319 bytes, SHA-256 `1d79d159f49d3520`); nada apagado.

**Prova.** `--testar` sem falha nos três programas. No áudio do trecho que ele ouviu, o `escolhe.py` deu à versão aprovada nota maior que à antiga nas 6 tomadas do narrador (91 a 100 contra 65 a 86); de 8 a 13 pontos da diferença são do chiado da antiga. O `grava.py` **não foi rodado aqui** (este servidor não tem o VoxCPM2): a chamada é a mesma da conversa que gravou as vozes.

**Em aberto.** Um trecho, uma voz. "homem" continua mais fraco que na gravação antiga.

**De fora.** As vozes de pessoas reais da biblioteca não entram no repositório, nem no molde.

**Estado.** Estável, não validada (a bateria não rodou de novo).

---

# ECO v1.8 · Ficha, manifesto, mudanças e pontos em aberto

> **Ficha consolidada da v1.8 (2027-01-01).** É a ficha da v1.7 copiada inteira, mais esta seção 0 do topo. O que valia antes continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.7 para a v1.8 (2027-01-01), manifesto e pontos

**Pedido.** O Matheus, em 31/12/2026: 19h37, *"É rede, não red"*; 19h42, *"O sussurrar tá péssimo ainda (...) deixa o sussurrar perfeito"*; 19h43, *"tá pronunciando a forma errada. Pesquisa sobre pronúncia e implementa isso"*. Depois de ouvir as regravações: 20h11 e 20h12, *"ficou boa"* e *"ficou muito bom, segue aquele mesmo ritmo ali"*; 20h39, *"O melhor sussurro é o A, tá?"*. Sobre o narrador do terror, 19h45: *"Tem que usar a entonação animada em alguns momentos só (...) De modo geral, eu quero trazer a sensação de medo. Ou suspense."*

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 1.8 e a nota de 01/01/2027. |
| 3 | O ouvido dele sobre pronúncia, ritmo e o narrador do terror. |
| 9.2, 9.2.1 | A direção em inglês fica só para criar a guia; a ordem das receitas de sussurro. |
| 9.2.2 (nova) | A causa do sotaque, a receita sem direção, o ritmo aprovado e o que não prova pronúncia. |
| 9.2.3 (nova) | O sussurro A, padrão da casa. |
| 17, 17.1, 27 | Medida, falhas e limites. |
| 20, 25, 28, 31 | Kit, auto-revisão, atalho e referências. |
| `kit/pronuncia/` | Nove arquivos novos e o LEIA-ME. |
| `caderno/LICOES.md` | Quatro lições. |

**Conferência.** `DEDALO/scripts/conferir_perda.py` da v1.7 para a v1.8: só a linha da versão saiu.

**Manifesto.** `ECO/ECO_v1_8.md` (87319 bytes, 700 linhas, SHA-256 `1d79d159f49d3520`), feita a partir de `ECO/ECO_v1_7.md` (78076 bytes, SHA-256 `1989ba474a438755`); nada apagado.

**Prova.** O kit foi rodado aqui, na versão que está no repositório. Nas duas falas reclamadas, o `pron.py` apontou "rede" sem o chiado numa e "rede" sem a vogal final na outra; nas regravações aprovadas, nenhuma palavra ruim nas mesmas duas falas. O sussurro aprovado mediu corda 0,05 e está mais perto do de gente que a fala normal (0,55 contra 1,04). `sopro2.py`, `acaba.py`, `corta.py`, `palavras.py` e `s_limpo.py` rodaram; `pron.py --testar`, `atuacao.py --testar` e `eco.py --testar` sem falha.

**Pontos em aberto.** (1) "Roblox" no narrador jovem continua em teste. (2) A receita foi ouvida por ele em uma voz inteira (a narradora) e em trechos do narrador jovem e do narrador do terror. (3) O sussurro A foi ouvido em uma voz. (4) Os pisos do `pron.py` saíram de duas vozes de controle. (5) Nenhum áudio está aqui: são do projeto dele, e este repositório é público. (6) Esta versão parte da v1.7 (som limpo): a pronúncia e o sussurro foram escritos antes dela, e nada das duas se perdeu.

**Estado.** Estável, não validada (a bateria não rodou de novo).

---

# ECO v1.7 · Ficha, manifesto, mudanças e pontos em aberto

> **Ficha consolidada da v1.7 (2027-01-01).** É a ficha da v1.6 copiada inteira, mais esta seção 0 do topo. O que valia antes continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.6 para a v1.7 (2027-01-01), manifesto e pontos

**Pedido.** O Matheus, em 01/01/2027, às 13h54, depois de ouvir a mesma fala do narrador do terror em três versões (1, com o chiado; 2, limpa por filtro; 3, gravada a partir da amostra limpa, sem filtro na fala): *"Acho que a 3 tá melhor mesmo (...) pra gente usar assim todos os que a gente fizer. Sem esse chiado, só se a gente for amador."*

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 1.7 e a nota de 01/01/2027. |
| 15 | O padrão aprovado, duas correções e quando o filtro entra. |
| 17, 25, 31 | Medida, auto-revisão e referências. |
| `kit/limpeza/` | O padrão no LEIA-ME; `--sussurro` no `limpa.py`. |
| `vozes/narrador-terror.json` | Onde está a amostra limpa. |

**Conferência.** `DEDALO/scripts/conferir_perda.py` da v1.6 para a v1.7: só a linha da versão saiu.

**Manifesto.** `ECO/ECO_v1_7.md` (78076 bytes, 636 linhas, SHA-256 `1989ba474a438755`), feita a partir de `ECO/ECO_v1_6.md` (75940 bytes, SHA-256 `c7983a4edf4b1318`); nada apagado.

**Prova.** Três medidas da mesma fala com `limpa.py medir`: atrás da vogal, −12,8 dB na que tinha chiado, −33,0 na filtrada e −37,3 na gravada limpa.

**Em aberto.** Ele ouviu uma fala, de uma voz. Não disse o que achou da filtrada.

**Estado.** Estável, não validada (a bateria não rodou de novo).

---

# ECO v1.6 · Ficha, manifesto, mudanças e pontos em aberto

> **Ficha consolidada da v1.6 (2027-01-01).** É a ficha da v1.5 copiada inteira, mais esta seção 0 do topo. O que valia antes continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.5 para a v1.6 (2027-01-01), manifesto e pontos

**Pedido.** O Matheus, em 01/01/2027, ouvindo um vídeo de terror pronto: *"Tem um chiado por trás do áudio. Um craquelar, uma coisa assim. É mal visto, deixa só um pouco mais limpo."* E: *"Entenda, o som desses vídeos precisa parecer real, não amador."* E: *"Tem que ser um som limpo, muito bem gravado, mas com uma voz real, não precisa ser amadora. Chiado de fundo é só para vídeo amador, só para vídeo gravado de forma amadora, não esses, tá? Adicionar isso no conhecimento dos nossos agentes."*

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 1.6 e a nota de 01/01/2027. |
| 4 | Inegociável 10. |
| 15 | Som limpo em toda fala: cinco regras. |
| 17.1, 25, 28 | Falha, auto-revisão e atalho. |

**Conferência.** `DEDALO/scripts/conferir_perda.py` da v1.5 para a v1.6: só a linha da versão saiu.

**Manifesto.** `ECO/ECO_v1_6.md` (75940 bytes, 626 linhas, SHA-256 `c7983a4edf4b1318`), feita a partir de `ECO/ECO_v1_5.md` (73625 bytes, SHA-256 `f9d6d6b3b5009483`); nada apagado.

**Em aberto.** A causa do chiado no vídeo que ele reprovou ainda está sendo procurada no projeto; o que limpar de verdade entra no caderno de lições, com o que ele disser ao ouvir. Nenhum piso novo de medida foi criado: os números de antes seguem.

**Estado.** Estável, não validada (a bateria não rodou de novo).

---

# ECO v1.5 · Ficha, manifesto, mudanças e pontos em aberto

> **Ficha consolidada da v1.5 (2026-12-31).** É a ficha da v1.4 copiada inteira, mais esta seção 0 do topo. O que valia antes continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.4 para a v1.5 (2026-12-31), manifesto e pontos

**Pedido.** O Matheus, em 31/12/2026, às 15h49: *"Quando for usar amostra, só usa amostra de pessoas falando em português. Ou se usa amostra de pessoas falando em inglês e faz um bom tratamento para não ter sotaque."* E, em seguida: *"Anota nos agentes, tá?"*

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 1.5 e a nota de 31/12/2026. |
| 10.1 (nova) | Amostra de banco livre: língua conferida antes, outra língua só com tratamento provado, licença, triagem e as seis aprovadas. |
| 17 | Piso novo: língua da amostra. |
| 17.1 | Falha nova: parece estrangeiro com sotaque medido em 100. |
| Conferência final | Pergunta da língua da amostra. |
| 31 | Ficha nova e a pasta da rodada. |
| `caderno/LICOES.md` | Três lições. |

**Conferência.** `DEDALO/scripts/conferir_perda.py` da v1.4 para a v1.5: só a linha da versão e a do fim saiu.

**Manifesto.** `ECO/ECO_v1_5.md` (73625 bytes, 613 linhas, SHA-256 `f9d6d6b3b5009483`), feita a partir de `ECO/ECO_v1_4.md` (69935 bytes, SHA-256 `1bc4b5041d9bdb67`); nada apagado.

**Prova.** Língua lida pelo Whisper (tamanho `small`) nas amostras originais: 31 de 31 do banco que ficou deram português; 11 de 11 do banco cortado deram inglês (10) ou espanhol (1). Doze vozes ouvidas pelo Matheus em 31/12/2026: 6 aprovadas, 6 reprovadas.

**Pontos em aberto.** (1) Não há tratamento provado para amostra em outra língua. (2) A medida de consoante errou uma das doze (deu boa, ele reprovou). (3) Os roteiros da triagem estão na pasta do projeto, ainda não no `kit/`.

**Estado.** Estável, não validada (a bateria não rodou de novo).

---

# ECO v1.4 · Ficha, manifesto, mudanças e pontos em aberto

> **Ficha consolidada da v1.4 (2026-12-31).** É a ficha da v1.3 copiada inteira, mais esta seção 0 do topo. O que valia antes continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.3 para a v1.4 (2026-12-31), manifesto e pontos

**Pedido.** O Matheus, em 31/12/2026: 14h25, sobre uma cena de teste com cochicho e choro, *"as vozes das duas também ficou muito bom"*; 14h18, entre três atuações da moça que sussurra, ficou com a primeira, "com medo". A regra de pôr a atuação das vozes nos agentes é dele, do mesmo dia (v1.3). Às 15h24, sobre o final da Festa do Pijama: *"ficou bom da Duda, eu vou usar esse mesmo, mas coloca pra subir atualizações, tá? O sentada ficou esquisito e tem mais alguns sotaques que estão esquisitos. No começo o áudio, a primeira frase que ele fala também ficou esquisito. Tá meio esquisito, não tá português, mas não tá ruim."*

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 1.4 e a nota de 31/12/2026. |
| 9.2 | Aponta as receitas aprovadas. |
| 9.2.1 (nova) | Cochicho, choro e sussurro com medo: o que pedir, em que ordem, o que mediu. |
| 17.1 e a lista de limites | A reclamação do sotaque em palavras soltas. |
| 31 | Ficha nova. |
| `caderno/LICOES.md` | Três lições. |

**Conferência.** `DEDALO/scripts/conferir_perda.py` da v1.3 para a v1.4: só a linha da versão saiu.

**Manifesto.** `ECO/ECO_v1_4.md` (69935 bytes, 594 linhas, SHA-256 `1bc4b5041d9bdb67`), feita a partir de `ECO/ECO_v1_3.md` (66472 bytes, SHA-256 `bf3a582487753f32`); nada apagado.

**Prova.** Os áudios aprovados foram medidos de novo aqui com `atuacao.py`: guia e cochicho com corda 0,04. As receitas foram copiadas do registro de quem gravou; não foram geradas de novo nesta versão.

**Pontos em aberto.** (1) Cada receita foi provada em uma voz só. (2) O elogio dele no cochicho e no choro foi às duas vozes; o narrador da mesma cena não foi comentado nesse teste. (3) O sotaque esquisito em palavras soltas do VoxCPM2 está sem causa: outra conversa vai investigar.

**Estado.** Estável, não validada (a bateria não rodou de novo).

---

# ECO v1.3 · Ficha, manifesto, mudanças e pontos em aberto

> **Ficha consolidada da v1.3 (2026-12-31).** É a ficha da v1.2 copiada inteira, mais esta seção 0 do topo. O que valia antes continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.2 para a v1.3 (2026-12-31), manifesto e pontos

**Pedido.** O Matheus, em 31/12/2026, ouvindo as vozes novas de um episódio de terror: *"não parece alguém sussurrando (...) parece alguém falando normal. Não tem nenhuma tensão na voz dela. E coloca isso nos nossos agentes, tá? As vozes precisam demonstrar a [tensão] do momento. A principal ferramenta que o telespectador tem para poder entender o que está acontecendo é a narração. (...) elas têm que transpassar as emoções, elas têm que atuar por tudo, entendeu? Elas têm que ser a coisa mais poderosa do vídeo."* E, um minuto depois: *"de agora em diante eu quero que você coloque entonação, coloque ritmo e coloque o sentimento da pessoa na voz. A intenção também."* (o ditado escreveu "atenção"; li "tensão".)

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 1.3 e a nota de 31/12/2026. |
| 1, 4, 6 | A atuação é de toda fala; inegociável 9; a folha e a fala-guia no ciclo. |
| 9.2 (nova) | A voz atua: folha de seis campos, fala-guia, leituras diferentes, medida, arco do vídeo, ouvir na cena. |
| 17, 17.1 | Medida de atuação e três falhas. |
| 20, 24, 25, 28, 31 | Kit, entrega, auto-revisão, atalho e referências. |
| `kit/atuacao.py` (novo) | Sussurro de verdade, tom, melodia, volume e ritmo. |
| `kit/eco.py` | Anotação `#` nunca vai para a voz; `atuacoes` no plano; aviso no `[sussurro]`. 157 conferências. |
| `modelos/pedido_de_voz.md`, `receitas/etiquetas.json`, `kit/LEIA-ME.md`, `caderno/LICOES.md`, `ECO_v1_3_bateria.md` | Acompanham. |

**Conferência.** `DEDALO/scripts/conferir_perda.py` da v1.2 para a v1.3: só a linha da versão saiu.

**Manifesto.** `ECO/ECO_v1_3.md` (66472 bytes, 575 linhas, SHA-256 `bf3a582487753f32`), feita a partir de `ECO/ECO_v1_2.md` (57409 bytes, SHA-256 `09b58a07751520c7`); nada apagado.

**Prova.** `atuacao.py --testar` e `eco.py --testar` com 0 falhas. Medido em 31/12/2026: 16 sussurros de gente (banco CC0): 13 até 0,25, máximo 0,41; 33 áudios gerados: 32 com 0,45 ou mais, um grito com 0,38; a fala reprovada, 0,75. A fala-guia foi provada em outra conversa do projeto "Imagens e videos" (a voz da mulher, escolhida pelo Matheus). `conferir_perda.py`: só a linha da versão e a linha de fim saíram.

**Pontos em aberto.** (1) Nenhuma receita de sussurro foi aprovada de ouvido ainda. (2) O medidor não diz se a emoção convence. (3) Os pisos saíram de poucos áudios; sussurro com um pouco de voz fica na faixa de dúvida.

**Estado.** Estável, não validada (a bateria não rodou de novo).

---

# ECO v1.2 · Ficha, manifesto, mudanças e pontos em aberto

> **Ficha consolidada da v1.2 (2026-12-30).** É a ficha da v1.1 inteira, com a tabela de ferramentas atualizada, mais esta seção do topo.

## 0. O que mudou da v1.1 para a v1.2 (2026-12-30), manifesto e pontos

**Pedido.** Matheus, 30/12/2026: *"Bom, você pode usar os dois. Pode usar meu computador e o Kaggle, tá?"* e *"Monitorar meu PC quando ele tá, se você perceber que tá deixando o PC muito lento, aí você usa o [Kaggle]... tem uns projetos de vozes que eu tô fazendo. Tá ficando muito bom, você pode integrar isso aqui dentro."*

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 1.2 e a nota das duas rodadas no Kaggle. |
| 8 | Qwen fora da fala; nascer num motor e falar em outro; o narrador do terror. |
| 10 | Descrição só da voz; cinco amostras; pisos de sotaque e de fundo; conserto de sotaque. |
| 17 | Pisos medidos; entram sotaque, pausa solta e fundo; três falhas novas. |
| 19 | O Estúdio de Voz do PC, PC ou Kaggle, o vigia. |
| 20 | `--bloco`, `pausas`, `fundo`, `sotaque.py` e `estudio_pc.py`. |
| 2, 14 | Fronteira com o TRITÃO (agente 51): efeito, ambiente, trilha de biblioteca e mixagem final são dele; pedido da thread dele em 30/12/2026. |
| 27, 31 | O que foi medido e onde estão as medidas. |
| `ECO_medidas_2026_12_30.md` (novo) | Os números das rodadas. |
| `vozes/` | Fichas do Narrador do terror, Silas, Bento, Lívia e Dona Cida. |

**De onde veio.** Duas rodadas próprias no Kaggle e uma no PC. O medidor de sotaque, o Estúdio de Voz, o Silas e o narrador do terror vieram do projeto "Imagens e videos" do Matheus.

**Manifesto.** `ECO/ECO_v1_2.md` (57409 bytes, 517 linhas, SHA-256 `09b58a07751520c7`), a partir de `ECO/ECO_v1_1.md` (SHA-256 `e93326d2d7e1f1e3`).

**Pontos em aberto.** O ouvido do Matheus sobre Bento, Lívia e Dona Cida; o sotaque do Silas em texto longo; o conserto do Qwen; comparar com o ElevenLabs nos mesmos textos.

- *Hipótese desta versão:* nenhuma voz nova volta por sotaque ou chiado.
- *Como vamos saber:* nas próximas cinco vozes pedidas.
- *Resultado:* sem dado ainda.

---

## 0. O que mudou da v1.0 para a v1.1 (2026-12-30), manifesto e pontos

**Pedido.** Pedido do Matheus em 30/12/2026, no projeto Curso (curso pronto para leigo pôr uma página no ar, vendido pela Hotmart): *"Revisa tudo que a gente já fez aqui, vê o que é interessante subir para os agentes e sobe para os agentes."*

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 1.1 e a nota de 30/12/2026. |
| 3 | O que o ouvido do Matheus recusou e aprovou. |
| 8 | Supertonic 3 no roteador, com a licença. |
| 9.1 (nova) | Gerar por bloco de ideia, em ritmo natural, com a tabela de pausas e a conferência. |
| 16 | Narração longa por bloco. |
| 17.1 | Três falhas novas com a causa. |
| 25 | Um item novo. |
| `caderno/LICOES.md` | Cinco lições provadas na casa. |
| `exemplos/fala-de-personagem/` | Os dois scripts da rodada e o guia. |

**De onde veio.** Conversas, código e memória do projeto Curso, relidos em 30/12/2026. Entrou como regra o que o Matheus decidiu ou aprovou; o que ainda está em prova está marcado no texto.

**Conferência.** `DEDALO/scripts/conferir_perda.py ECO/ECO_v1_0.md ECO/ECO_v1_1.md`: nada apagado além da linha da versão e do rodapé.

**Manifesto.** `ECO/ECO_v1_1.md` (49453 bytes, 487 linhas, SHA-256 `e93326d2d7e1f1e3`), a partir de `ECO/ECO_v1_0.md` (44641 bytes, SHA-256 `c4e853ad321b236f`).

**Pontos em aberto.** A comparação com a voz da ElevenLabs (Graziella) espera os créditos de 11/01/2027. VoxCPM2 e Qwen3-TTS não foram testados: o servidor de download do Hugging Face estava fechado no ambiente. O `kit/eco.py` ainda não conhece o Supertonic 3 nem mede pausa.

- *Hipótese desta versão:* a próxima narração sai aprovada na primeira amostra, sem a queixa de pausa e entonação.
- *Como vamos saber:* na próxima voz pedida (vídeo de divulgação do Curso ou canal).
- *Resultado:* na rodada de origem, a fala nova foi aprovada pelo Matheus em 30/12/2026; fora dela, sem dado ainda.

**Estado.** Estável, não validada (a bateria não rodou de novo).

---

# ECO v1.0 · ficha de ferramentas e ameaças (30/12/2026)

Decisão: **usar** (entra no roteador), **programa** (roda separado, sem copiar código), **conferir** (ler a licença ou testar antes), **fora**.

| Ferramenta | Decisão | Licença | Uso na casa | Risco e cuidado |
|---|---|---|---|---|
| VoxCPM2 | usar | Apache-2.0 | fala, voz por descrição, clone | instalar em venv no Kaggle; pesos da OpenBMB |
| Chatterbox pt-BR | usar | MIT | narração pt-BR, troca de voz | sem conserto desde ago/2026; marca PerTh fica |
| Qwen3-TTS (+ GGUF) | usar só para criar amostra | Apache-2.0 / MIT | VoiceDesign | **sotaque de Portugal** (medido 0 no narrador e ouvido pelo Matheus em 30/12/2026); fora da fala até ele aprovar o conserto |
| Libra-TTS | usar | Apache-2.0 | voz rápida no PC | vozes fixas |
| Pocket TTS | conferir | MIT + CC BY 4.0 com termos | voz no processador | pesos com acesso pedido; ler os termos de uso; crédito CC BY |
| Kokoro | usar | Apache-2.0 | Voz da casa | vozes fixas |
| Piper | conferir | GPL-3.0 (motor) + por voz | voz leve em app | licença de cada voz |
| Seed-VC | programa | GPL-3.0 | troca de voz, canto | nada de código na casa; saída de áudio livre |
| Applio | usar | MIT | troca com treino | treino só com voz inventada ou com a MÍSTICA |
| pyVideoTrans | programa | GPL-3.0 | dublagem pronta | idem Seed-VC |
| faster-whisper, whisperX | usar | MIT, BSD-2 | conferência, legenda, dublagem | — |
| Demucs | usar | MIT | separar e limpar | — |
| UVR | conferir | própria | separar | ler o texto da licença |
| LatentSync 1.5, MuseTalk | usar (pelo MORFEU ou pela MÍSTICA) | Apache-2.0, MIT | boca | pessoa real: MÍSTICA |
| Wav2Lip | fora | proíbe comercial | — | — |
| ACE-Step 1.5 | usar | MIT | música | estilo de artista vivo pelo nome: não |
| Stable Audio Open | conferir | comunitária da Stability | efeito | teto de receita; anúncio |
| Woosh (Sony) | conferir | não dita na página | efeito | não usar até ler |
| AudioSeal | usar | MIT | marca d'água | nunca tirar marca de motor |
| Classificador de sotaque (lgris/portuguese-accent-classifier) | usar | Apache-2.0 | sotaque Brasil x Portugal | só separa os dois; erra mais em trecho curto, sussurro e criança |
| Estúdio de Voz (da casa, PC) | usar | da casa | falar e guardar vozes no PC | feito no projeto "Imagens e videos": só acrescentar |
| SpeechMOS (UTMOS) | usar | MIT | nota de naturalidade | nota de modelo, não de ouvido |
| Voicebox | conferir | MIT | estúdio no PC | ocupa disco; DIÓGENES antes de instalar |
| ElevenLabs (conector) | usar com OK | termos do plano (Starter comercial) | quando o aberto não chega | crédito: regra de 15/12 |
| Leitor do Edge (edge-tts) | fora para canal | sem licença comercial oficial | só teste | — |

## Ameaças do ofício

1. **Golpe e deepfake por voz** (clonar sem autorização, ligação falsa): inegociáveis 1 e 6; MÍSTICA; marca d'água.
2. **Licença que muda ou é dupla** (código livre, pesos NC): ler as duas; base viva datada.
3. **Código de fora com risco** (script de instalação, rede, credencial): DIÓGENES varre, Thomas aprova; venv isolado; nada de `curl | sh`.
4. **Texto sensível em servidor de fora** (Spaces, ElevenLabs): nada de dado pessoal sem necessidade.
5. **Regra de plataforma** (rótulo de conteúdo sintético no YouTube, Meta, TikTok): o dono do canal confere; o ECO lembra.
6. **Regra do Kaggle**: nada de pessoa real sem autorização escrita nem conteúdo adulto (a conta cai sem aviso).
