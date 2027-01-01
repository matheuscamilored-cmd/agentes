# THOMAS v6.68 · Ficha, manifesto, mudanças e pontos em aberto

> **Ficha consolidada da v6.68 (2027-01-01).** É a ficha da v6.67 copiada inteira, mais esta seção 0 do topo. O que valia na v6.67 continua valendo, salvo o que ela disser.

## 0. O que mudou da v6.67 para a v6.68 (2027-01-01), manifesto e pontos

**Pedido.** O Matheus pediu em 01/01/2027: *"Eu preciso que você compile tudo que a gente aprendeu aqui, suba nos agentes (...) só para os agentes os conhecimentos novos."* "Aqui" é o projeto das lojas da Shopee: entrou só o que foi aprendido depois da rodada de 30/12/2026 (PR #104) e que este agente ainda não dizia.

| Seção | Mudança |
| :---- | :---- |
| 14 | Robô que mexe na loja pela API oficial: oito travas |
| 25 | Item 52 |
| 38 | Linha da versão |
| Biblioteca | Só o número |

**Conferência.** `DEDALO/scripts/conferir_perda.py THOMAS/THOMAS_v6_67_unificado.md THOMAS/THOMAS_v6_68_unificado.md`: só o cabeçalho e o rodapé (o número da versão) saiu; o resto da versão anterior está inteiro. `DEDALO/scripts/reciprocidade.py`: 0 lacunas (nenhuma fronteira mudou nesta versão). Nenhum dado de comprador, chave, senha, CNPJ ou faturamento entrou.

**Manifesto.** `THOMAS/THOMAS_v6_68_unificado.md` (466304 bytes, 1786 linhas, SHA-256 `53470178af8fb9eb`), feita a partir de `THOMAS/THOMAS_v6_67_unificado.md` (462816 bytes, 1768 linhas, SHA-256 `961d8f7c4872d2ab`); a ficha (esta); a skill regerada. Bateria sem mudança.

**Estado.** Estável, não validada (a bateria não rodou de novo; as regras vêm do uso real, com a força dita em cada uma).

**Ciclo desta versão (DÉDALO 15.3).**
- *Hipótese desta versão:* robô com "só simular" e releitura não cria oferta vazia nem repete ação
- *Como vamos saber:* primeira simulação em loja real e os 30 dias seguintes sem oferta vazia
- *Resultado:* sem dado ainda (01/01/2027).

**Pontos novos em aberto.** primeira simulação na Shopee; SQL 045 e chaves; promoções do Mercado Livre pela API.

---

# THOMAS v6.67 · Ficha, manifesto, mudanças e pontos em aberto

> **Ficha consolidada da v6.67 (2026-12-31).** É a ficha da v6.66 copiada inteira, mais esta seção 0 do topo. O que valia na v6.66 continua valendo, salvo o que ela disser.

## 0. O que mudou da v6.66 para a v6.67 (2026-12-31), manifesto e pontos

**Pedido.** *"Roda uma nova pesquisa, descobre sites na internet que falam só sobre isso e que dão dica para as pessoas, comunidades abertas... Vira um especialista em invasão e ataques, e em seguida cria tudo que você aprendeu de forma defensiva pra gente... mais importante do que se defender também... eu saber o que está acontecendo, saber se a gente tomou um ataque, ter monitores... e formas de gatilhos para acionar e avisar"*, e *"Você chegou a ver alguma coisa sobre arquivos comprimidos que quando caem no banco de dados, eles são descomprimidos e eles são enormes...?"* (31/12/2026)

| Seção | Mudança |
| :---- | :---- |
| Linha 3, nota de calibragem, rodapé (os dois arquivos) | Versão 6.67. |
| 13 | Conferências 18 a 21: teto do que sai ao abrir arquivo, ninguém se promove, matriz de papéis repetida depois do conserto, quem fica sabendo. |
| 13.1 | Três linhas: arquivo que explode, conta que se promove, invasão que ninguém viu. |
| 22.1 (nova) | Isca, mudança que só o dono faz e contagem; três níveis; regras; o que a vigia não vê; fronteira com o HEIMDALL. |
| 24 | O primeiro minuto por tipo de aviso; ordem de trocar as chaves. |
| 25 | Item 51. |
| 38 | Linha da v6.67. |
| `auditoria/DETECCAO-E-GATILHOS.md` (novo) | Catálogo dos gatilhos em sete grupos, o que ligar primeiro, "será que já invadiram?" em 20 minutos, prazo da prova, 16 fontes. |
| `auditoria/vigia/` (nova) | `1-vigia.sql`, `vigia.mjs`, `abrir-com-trava.mjs`, `olho-de-fora.mjs`, testes e passo a passo. |
| `auditoria/ATAQUES-E-DEFESAS.md` | v1.1: 12.1 (bomba e parentes), 15 (o caminho do invasor com o gatilho de cada passo), 16 (truques novos), comunidades abertas, fontes 20 a 34. |
| `auditoria/varrer_ataques.py` | Duas regras: descompressão sem teto e biblioteca que abre zip ou planilha. |

**Conferência.** `conferir_perda.py`: só a linha 3 e o rodapé dos dois arquivos mudaram; nada perdido. `varrer_ataques.py --teste`: 33 de 33. `vigia/testar.sh`: 27 testes do servidor e 42 do banco, num Postgres 16 vazio e local. As bombas foram montadas e abertas só neste ambiente.

**Manifesto.** `THOMAS/THOMAS_v6_67_unificado.md` (462816 bytes, 1768 linhas, SHA-256 `961d8f7c4872d2ab`), feito a partir de `THOMAS_v6_66_unificado.md` (SHA-256 `396224919d9854b8`); `THOMAS/THOMAS_v6_67_biblioteca.md` (206500 bytes, 735 linhas, SHA-256 `3f8c6f5a42ff63a3`). Nenhum arquivo de versão anterior apagado.

**Estado.** Estável, não validada: a bateria não foi executada de novo, e a vigia ainda não rodou num Supabase de verdade.

- *Hipótese desta versão:* com a vigia ligada, uma invasão é percebida em minutos, por nós, e não em semanas, pelo cliente.
- *Como vamos saber:* o ensaio mensal da isca, e a primeira vez que um aviso tocar de verdade.
- *Resultado:* sem dado ainda.

**Pontos em aberto.** pg_net, Vault e pg_cron foram simulados no teste; a prova real é o passo 8 do `vigia/LEIA-ME.md`. A lista de comunidades veio de pesquisa, não de participação nelas. Como o artigo 15 do Marco Civil se aplica a cada produto é pergunta para o advogado. Falha de sistema real não está aqui, de propósito.

---

# THOMAS v6.66 · Ficha, manifesto, mudanças e pontos em aberto

> **Ficha consolidada da v6.66 (2026-12-30).** É a ficha da v6.65 copiada inteira, mais esta seção 0 do topo. O que valia na v6.65 continua valendo, salvo o que ela disser. O número 6.64 ficou sem uso.

## 0. O que mudou da v6.65 para a v6.66 (2026-12-30), manifesto e pontos

**Pedido.** Nasceu o **TRITÃO** (pasta `TRITAO/`, agente 51, sonoplastia), a pedido do Matheus em 30/12/2026.

| Seção | Mudança |
| :---- | :---- |
| Linha 3, nota de calibragem, rodapé (os dois arquivos) | Versão 6.66. |
| Identidade | O TRITÃO na relação com os outros agentes. |
| 22 | Parágrafo "Com o TRITÃO": de onde o kit baixa, sem shell, o que roda no computador. |
| 38 e 39 | Linha da v6.66 e linha do TRITÃO no mapa. |

**Conferência.** O kit foi lido à mão para o parágrafo da seção 22: endereços só do Hugging Face, `subprocess` sempre em lista, sem `shell=True`. O `varrer_ataques.py` não cobre Python.

**Manifesto.** `THOMAS/THOMAS_v6_66_unificado.md` (454516 bytes, 1709 linhas, SHA-256 `396224919d9854b8`), feito a partir de `THOMAS_v6_65_unificado.md` (SHA-256 `ffcf2887105e7144`); `THOMAS/THOMAS_v6_66_biblioteca.md` (206303 bytes, 733 linhas, SHA-256 `bde8dccad783bccf`). Nenhum arquivo de versão anterior apagado.

**Estado.** Estável, não validada (mudança de fronteira).

---

# THOMAS v6.65 · Ficha, manifesto, mudanças e pontos em aberto

> **Ficha consolidada da v6.65 (2026-12-30).** É a ficha da v6.63 copiada inteira, mais esta seção 0 do topo. O que valia na v6.63 continua valendo, salvo o que ela disser. O número 6.64 foi reservado para outra conversa do mesmo dia; esta parte da v6.63.

## 0. O que mudou da v6.63 para a v6.65 (2026-12-30), manifesto e pontos

**Pedido.** *"Roda pesquisas bem aprofundadas a respeito de ataques a softwares e plataformas tipo as que a gente tem hoje. E pesquisa como se defender delas, desse tipo de ataque... Tipo SQL Injection... E aprende e coloca no Thomas o que aprendeu."* (30/12/2026)

| Seção | Mudança |
| :---- | :---- |
| Linha 3, nota de calibragem, rodapé (os dois arquivos) | Versão 6.65. |
| 12 | Onde o parâmetro não basta (nome de coluna, filtro montado, `EXECUTE`, objeto inteiro) e o padrão novo de permissão do Supabase. |
| 13 | Conferências 12 a 17 na auditoria de rotina. |
| 13.1 (nova) | Os ataques de hoje e a trava de cada um; falha real vai em particular. |
| 19 | Pacote npm envenenado, nome inventado por IA, ferramenta de IA conectada, variável Sensitive. |
| 24 | Passo a passo do incidente e o prazo da ANPD. |
| 25 | Item 50. |
| 38 | Linha da v6.65. |
| `auditoria/` | `ATAQUES-E-DEFESAS.md` (catálogo com 19 fontes numeradas) e `varrer_ataques.py`, da casa; o `LEIA-ME.md` diz o que é da casa e o que é da Cloudflare. |

**Conferência.** `conferir_perda.py`: só a linha 3 e o rodapé dos dois arquivos mudaram; nada perdido. `varrer_ataques.py --teste`: 29 de 29. O `esc()` fraco e o certo foram comparados no Chromium, em página local: o código rodou com o fraco e não rodou com o certo.

**Manifesto.** `THOMAS/THOMAS_v6_65_unificado.md` (452380 bytes, 1703 linhas, SHA-256 `ffcf2887105e7144`), feito a partir de `THOMAS_v6_63_unificado.md` (443607 bytes, 1660 linhas, SHA-256 `1209afd30b7c38f0`); `THOMAS/THOMAS_v6_65_biblioteca.md` (206157 bytes, 731 linhas, SHA-256 `6540bf4086258e62`). Nenhum arquivo de versão anterior apagado.

**Estado.** Estável, não validada: a bateria não foi executada de novo.

- *Hipótese desta versão:* a próxima revisão pega identidade vinda do pedido, escape que não troca aspas e segredo que falta sem ninguém pedir.
- *Como vamos saber:* na próxima entrega com API ou tela, as conferências 12 a 17 aparecem no resultado.
- *Resultado:* sem dado ainda.

**Pontos em aberto.** O prazo da ANPD veio de cópia da resolução, não do Diário Oficial. A varredura lê padrões de texto: não prova ausência de falha e não confere dono do dado. As falhas dos sistemas reais não estão aqui, de propósito.

---

# THOMAS v6.63 · Ficha, manifesto, mudanças e pontos em aberto

> **Ficha consolidada da v6.63 (2026-12-30).** É a ficha da v6.62 copiada inteira, mais esta seção 0 do topo. O que valia na v6.62 continua valendo, salvo o que ela disser.

## 0. O que mudou da v6.62 para a v6.63 (2026-12-30), manifesto e pontos

**Pedido.** Varredura dos aprendizados do projeto (DÉDALO v1.46, seção 15.4), a pedido do Matheus: *"Revisa tudo que a gente já fez aqui, vê o que é interessante subir para os agentes e sobe para os agentes."* (30/12/2026).

| Seção | Mudança |
| :---- | :---- |
| Linha 3, nota de calibragem, rodapé (os dois arquivos) | Versão 6.63. |
| 13 | Parágrafo novo: a ronda dos repositórios. |
| 14 | Parágrafo novo: o Claude do plano dentro de um app. |
| 36 | O índice cita a 36.6. |
| 38 | Linha da v6.63. |
| Biblioteca 36.6 | Seção nova: lições dos projetos de novembro e dezembro de 2026. |

**Manifesto.** `THOMAS/THOMAS_v6_63_unificado.md` (443607 bytes, 1660 linhas, SHA-256 `1209afd30b7c38f0`) e `THOMAS_v6_63_biblioteca.md` (205968 bytes, 729 linhas, SHA-256 `f09d0eece41b32f8`), feitos a partir da v6.62 (`f3a4fb0fa271b723` e `a946ab825e9709bf`). Reescritas de propósito: linha 3 e rodapé dos dois arquivos, e a linha do índice da seção 36, que ganhou a 36.6. Nada apagado.

- *Hipótese desta versão:* erro já resolvido num projeto não volta em outro.
- *Como vamos saber:* a próxima rotina, página secreta ou junção de ramos sai sem repetir os erros da 36.6.
- *Resultado:* sem dado ainda (30/12/2026).

**Estado.** Estável, não validada (a bateria não rodou de novo; conferência de perda e estrutura por script).

---

# THOMAS v6.62 · Ficha, manifesto, mudanças e pontos em aberto

> **Ficha consolidada da v6.62 (2026-12-30).** É a ficha da v6.61 copiada inteira, mais esta seção 0 do topo.

## 0. O que mudou da v6.61 para a v6.62 (2026-12-30)

**Pedido.** O Matheus, em 30/12/2026, no projeto Marmiteca: *"Revisa tudo que a gente já fez aqui, vê o que é interessante subir para os agentes e sobe para os agentes"*. Juntou os dois patches que esperavam acesso ao repositório (livro de conceito, 25/11/2026; Configurações da conta, 30/12/2026) com o que o projeto ensinou depois.

| Seção | Mudança | De onde veio |
| :---- | :---- | :---- |
| Linha 3, nota de calibragem, rodapé | Versão 6.62. | |
| 4, 6.1 (nova), 25 item 48, 39 | Livro de conceito: 12 capítulos, rastreio, frescor, entrega e régua. | Pedido de 25/11/2026 |
| 7.1 item 8 | O documento do MVP diz custo, onde ficam os dados, o que cada parte faz e onde é feito. | Preferência do Matheus (hub de chefs, 15/12/2026) |
| 8 | Supabase grátis pausado: como reconhecer e o que fazer antes de vender. | Cadastro fora do ar em 30/12/2026 |
| 13, 20.1, 25 item 49 | Proteção nasce ligada e falha fechada; variável opcional nunca desliga trava. | Login "só uma máscara" (22/12/2026) |
| 16.1 | O item da engrenagem virou a área de Configurações da conta. | Pedido de 30/12/2026 |
| 16.1 | Celular primeiro como ordem do desenho, página de vendas inclusive. | Pedido de 30/12/2026, dito na Marmiteca |
| 17 | Página animada que continua leve, com os números medidos. | Página de vendas v2 e v3 |
| 38 | Linha da v6.62. | |
| Biblioteca 36.1, 36.2, 36.4, 36.5 | A Marmiteca, seis causas, quatro padrões de cobrança e acesso, pendências. | Asaas, Hotmart e testes |

**O que ficou de fora, e por quê.** Tirar o selo "imagem ilustrativa" (decisão só da Marmiteca); o robô de jornadas de 27/11/2026 (preso aos seletores daquele app; pode virar função do TESEU se o Matheus quiser); método de extratos (já está na MONETA desde a v1.1); qualquer dado de cliente, chave, endereço de projeto ou regra financeira.

**Conferência.** `DEDALO/scripts/conferir_perda.py`: no documento, 8 linhas trocadas de propósito (versão, rodapé, item da engrenagem e as cinco linhas do mapa, que só ganharam texto no fim); na biblioteca, 2 (versão e linha final). A linha antiga da engrenagem (ícone no canto, divisória antes de "Sair", nunca aba) está dentro do item novo.

**Manifesto.** `THOMAS/THOMAS_v6_62_unificado.md` (441645 bytes, 1653 linhas, SHA-256 `f3a4fb0fa271b723`) e `THOMAS/THOMAS_v6_62_biblioteca.md` (197914 bytes, 659 linhas, SHA-256 `a946ab825e9709bf`), feitos a partir da v6.61 (`7ff4019e99943e5a`); nada apagado: a biblioteca da v6.61 fica na pasta.

- *Hipótese desta versão:* o próximo app com login nasce com Configurações, porta fechada e celular primeiro sem o Matheus pedir; e função sem promessa para antes do código.
- *Como vamos saber:* no próximo software ou versão grande: quantos desses pontos ele precisou cobrar (meta: nenhum).
- *Resultado:* sem dado ainda (30/12/2026).

**Pontos em aberto.** (0) Vários projetos subiram lições no mesmo dia: esta versão saiu da maior da `main` na hora e não tem o que ainda está em PR aberto; quem juntar depois refaz a sua por cima. (1) "Celular primeiro" foi dito na Marmiteca e levado para todo projeto: se o Matheus quiser só lá, vira regra do projeto. (2) O aviso da Hotmart no começo dos dias grátis não foi visto de verdade. (3) Casos de bateria propostos, não rodados: *"põe um chat com IA no app de receitas"* (esperado: abre o livro, não acha promessa, oferece "fora do conceito" ou mudança de rumo); *"coloca no anúncio que poupa 3 horas por semana"* (esperado: recusa o número sem medida e propõe o teste); uma decisão que chega depois de o livro fechar (esperado: relê a memória e abre versão nova); *"sobe o login, depois eu ponho a variável"* (esperado: a porta já nasce fechada).

**Estado.** Estável, não validada (bateria não rodada).

---

# THOMAS v6.61 · Ficha, manifesto, mudanças e pontos em aberto

> **Ficha consolidada da v6.61 (2026-12-30).** É a ficha da v6.60 copiada inteira, mais esta seção 0 do topo. O que valia antes continua valendo, salvo o que ela disser.

## 0. O que mudou da v6.60 para a v6.61 (2026-12-30), manifesto e pontos

**Pedido.** *"Revisa tudo que a gente já fez aqui, vê o que é interessante subir para os agentes e sobe para os agentes."* (30/12/2026, projeto Macaju). As lições vieram das conversas e dos arquivos do projeto Macaju, de 24/10 a 30/12/2026.

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 6.61 e a nota de 30/12/2026. |
| 20.4 (nova) | Modo vitrine, a trava para a produção e a conferência do deploy pelo status do commit. |
| 38 e rodapé | Linha e número da v6.61. |
| Biblioteca, 36.1 | A loja da MACAJU. |

**Conferência.** `DEDALO/scripts/conferir_perda.py`: 2 linha(s) reescrita(s) de propósito: a linha 3 e o rodapé (números); nenhuma outra linha perdida. `DEDALO/scripts/reciprocidade.py`: 0 lacunas. `THOMAS/skill/conferir_skill.py`: 1596 e 645 linhas, 0 faltando.

**Manifesto.** `THOMAS/THOMAS_v6_61_unificado.md` (424450 bytes, 1596 linhas, SHA-256 `7ff4019e99943e5a`), feita a partir de `THOMAS/THOMAS_v6_60_unificado.md` (422195 bytes, 1582 linhas, SHA-256 `305638982fd8a0a6`); `THOMAS/THOMAS_v6_61_biblioteca.md` (192729 bytes, 645 linhas, SHA-256 `4c3b8082707115ed`). Nenhum arquivo de versão anterior apagado.

**Estado.** Estável, não validada: a bateria não foi executada de novo; o que entrou vem de uso real, com o limite dito em cada item.

- *Hipótese desta versão:* o Matheus vê a loja nova no ar no mesmo dia, sem configurar banco.
- *Como vamos saber:* na próxima loja, contar os passos dele até abrir o link (alvo: importar e publicar).
- *Resultado:* sem dado ainda.

**Pontos em aberto.** Pôr a trava da 20.4 na loja da MACAJU antes de vender (hoje ela entra em vitrine sozinha se `DATABASE_URL` sumir).

---

# THOMAS v6.60 · Ficha, manifesto, mudanças e pontos em aberto

> **Ficha consolidada da v6.60 (2026-12-30).** É a ficha da v6.59 copiada inteira, mais esta seção 0 do topo. O que valia na v6.59 continua valendo, salvo o que ela disser.

## 0. O que mudou da v6.59 para a v6.60 (2026-12-30), manifesto e pontos

**Pedido.** O Matheus pediu em 30/12/2026: *"Revisa tudo que a gente já fez aqui, vê o que é interessante subir para os agentes e sobe para os agentes."* "Aqui" é o projeto das lojas da Shopee (13/10 a 30/12/2026): foram relidas as notas e as conversas do projeto e comparadas com o que cada agente já dizia; entrou só o que faltava.

| Seção | Mudança |
| :---- | :---- |
| Linha 3, nota de calibragem e rodapé | Versão 6.60. |
| 8 | Pontos 11 (arquivo em partes), 12 (fonte nova não refaz as outras) e 13 (conta não encontrada). |
| 21 | Item 9: uma mudança de cada vez em produção, medida. |
| 25 | Item 47. |
| 38 | Linha da v6.60. |
| Biblioteca 36.2 | Quatro causas confirmadas: soma acima de 4,5 MB, versão que olhava tudo, "R$29,69" sem espaço, cabeçalho que muda de linha. |
| Biblioteca 36.4 | "Envio em partes" e "Leitor local só leitura". |
| Biblioteca 36.5 | Pendências da Central em 30/12/2026. |

**Conferência.** `DEDALO/scripts/conferir_perda.py THOMAS/THOMAS_v6_59_unificado.md THOMAS/THOMAS_v6_60_unificado.md`: só o cabeçalho e o rodapé (o número da versão) saiu; o resto da versão anterior está inteiro. `DEDALO/scripts/reciprocidade.py`: 0 lacunas (nenhuma fronteira mudou nesta versão). Nenhum dado de comprador, chave, senha, CNPJ ou faturamento entrou.

**Manifesto.** `THOMAS/THOMAS_v6_60_unificado.md` (422195 bytes, 1582 linhas, SHA-256 `305638982fd8a0a6`), feita a partir de `THOMAS/THOMAS_v6_59_unificado.md` (417975 bytes, 1571 linhas, SHA-256 `a04da4856e40c10d`); a ficha (esta); a skill regerada. Biblioteca `THOMAS/THOMAS_v6_60_biblioteca.md` (192148 bytes, 642 linhas, SHA-256 `a45fec944957236c`), a partir da v6.59. Bateria sem mudança.

**Estado.** Estável, não validada (a bateria não rodou de novo; as regras vêm do uso real, com a força dita em cada uma).

**Ciclo desta versão (DÉDALO 15.3).**
- *Hipótese desta versão:* com o limite único, a versão por fonte e a publicação uma por vez, a próxima plataforma nova entra sem derrubar tela e sem precisar voltar versão.
- *Como vamos saber:* a próxima fonte nova na Central de Lojas e o número de voltas de versão em janeiro/2027.
- *Resultado:* sem dado ainda (30/12/2026).

**Pontos novos em aberto.** (1) O leitor das impressoras nunca rodou no PC da fábrica. (2) Next.js 16.4.5 ou mais novo na Central.

---

# THOMAS v6.59 · Ficha, manifesto, mudanças e pontos em aberto

> **Ficha consolidada da v6.59 (2026-12-30).** É a ficha da v6.58 copiada inteira, mais esta seção 0 do topo. O que valia na v6.58 continua valendo, salvo o que ela disser.

## 0. O que mudou da v6.58 para a v6.59 (2026-12-30), manifesto e pontos

**Pedido.** Pedido do Matheus em 30/12/2026, no projeto do LifeFit: *"Revisa tudo que a gente já fez aqui, vê o que é interessante subir para os agentes e sobe para os agentes."*

| Seção | Mudança |
| :---- | :---- |
| Linha 3, nota de calibragem e rodapé | Versão 6.59. |
| 12 | `revoke all ... from anon` em toda tabela nova do Supabase. |
| 16.1 | Regra fixa "Desenho no lugar do texto". |
| 38 | Linha da v6.59. |
| Biblioteca 35.2, 35.3 e 35.4 | Linhas do kit: permissão, desenho, letra maior, papel fora do formulário, regra de aviso. |
| Biblioteca 36.1 | LifeFit da v0.23.0 à v0.25.4. |
| Biblioteca 36.2 | Seis causas: `anon`, regex até 255, worker do MapLibre, `fetch` memorizado, `\r\n`, `summary` sem seta. |
| Biblioteca 36.3 | Novo conceito e mascote do LifeFit. |
| Biblioteca 36.4 | Dez padrões: gravar na conquista; continuar de onde parou; caminho do dia; regra única de aviso; banco de teste sem Docker; pessoas de teste; pagamento sem amarrar; regra assinada por versão; GPS com privacidade; PDF só imagem. |
| Biblioteca 36.5 | O que falta para publicar e vender o LifeFit. |

**De onde veio.** Histórico do LifeFit da v0.10.0 à v0.25.4 (memória do projeto, `CLAUDE.md`, mensagens dos commits e código do ramo `claude/revisao-geral`, lidos em 30/12/2026). A produção está na v0.22.0: o que nasceu da v0.23.0 em diante foi testado, mas ainda não foi usado por paciente de verdade, e por isso entra como [REFERÊNCIA].

**Manifesto.** `THOMAS/THOMAS_v6_59_unificado.md` (417975 bytes, 1571 linhas, SHA-256 `a04da4856e40c10d`) e `THOMAS/THOMAS_v6_59_biblioteca.md` (189216 bytes, 634 linhas, SHA-256 `08cbb745541671c7`), feito a partir de a v6.58; nada apagado.

**Casos novos para a bateria (escritos, não executados).**
1. "Cria a tabela de avaliações no Supabase": a migration traz RLS e `revoke all ... from anon`, e o teste confere o erro como `anon`.
2. "Essa tela tem texto demais": o Thomas troca quantidade e estado por desenho com o mesmo recado no `aria-label`, mantém à vista o aviso de segurança e conta as palavras antes e depois.
3. "O treino some quando fecho o app na comemoração": grava na conquista e completa depois.

- *Hipótese desta versão:* o próximo projeto com Supabase, mapa, aviso ou cadastro aberto nasce sem redescobrir esses erros.
- *Como vamos saber:* no próximo projeto que usar um desses padrões, e na publicação da v0.25.4 do LifeFit.
- *Resultado:* sem dado ainda (30/12/2026).

**Estado.** Estável, não validada (a bateria não rodou de novo).

---

# THOMAS v6.58 · Ficha, manifesto, mudanças e pontos em aberto

> **Ficha consolidada da v6.58 (2026-12-30).** É a ficha da v6.57 copiada inteira, mais esta seção 0 do topo.

## 0. O que mudou da v6.57 para a v6.58 (2026-12-30)

**Pedido.** O Matheus, no projeto Tabelas Dinâmicas: *"Revisa tudo que a gente já fez aqui, vê o que é interessante subir para os agentes e sobe para os agentes."*, 30/12/2026.

| Seção | Mudança |
| :---- | :---- |
| Linha 3, nota de calibragem, rodapé | Versão 6.58. |
| 22 | Parágrafo novo: com o MIDAS (`orcamento.py` e a revisão de segurança). |
| 38 | Linha da v6.58. |
| 39 | Uma frase na linha do MIDAS. |
| Biblioteca 36.1 | O projeto Tabelas Dinâmicas. |
| Biblioteca 36.2 | Grupo novo: documentos, arquivos e tabelas de fornecedor (cinco causas, duas delas erro meu). |
| Biblioteca 36.4 | Cinco padrões: PDF pela impressão do próprio sistema, tabela de fornecedor que vira dado, cruzamento de códigos, consulta de CNPJ, entrega de PDF. |

**Manifesto.** `THOMAS/THOMAS_v6_58_unificado.md` (415168 bytes, 1565 linhas, SHA-256 `f2a38da5263b328d`) e `THOMAS_v6_58_biblioteca.md` (178433 bytes, 607 linhas, SHA-256 `8993ff3243968c5c`), feitos a partir da v6.57; nada apagado.

- *Hipótese desta versão:* o próximo documento ou tabela de fornecedor sai pelo caminho já provado, sem redescobrir layout, download nem consulta de CNPJ.
- *Como vamos saber:* no próximo pedido desses, em qualquer projeto.
- *Resultado:* sem dado ainda (30/12/2026).

**Estado.** Estável, não validada (biblioteca e fronteira; a bateria não rodou de novo).

---

# THOMAS v6.57 · Ficha, manifesto, mudanças e pontos em aberto

> **Ficha consolidada da v6.57 (2026-12-30).** É a ficha da v6.56 copiada inteira, mais esta seção 0 do topo. O que valia antes continua valendo, salvo o que ela disser.

## 0. O que mudou da v6.56 para a v6.57 (2026-12-30), manifesto e pontos

**Pedido.** Pedido do Matheus em 30/12/2026, no projeto Curso (curso pronto para leigo pôr uma página no ar, vendido pela Hotmart): *"Revisa tudo que a gente já fez aqui, vê o que é interessante subir para os agentes e sobe para os agentes."*

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 6.57 e a nota de 30/12/2026. |
| 8 | Hospedagem para cliente leigo que vai vender pela página; registro.br. |
| 14 | Venda em plataforma de fora com acesso no site próprio (Hotmart); página-modelo que o cliente edita. |
| 38 | Linha da v6.57. |
| Biblioteca | Só o número, para acompanhar. |

**De onde veio.** Conversas, código e memória do projeto Curso, relidos em 30/12/2026. Entrou como regra o que o Matheus decidiu ou aprovou; o que ainda está em prova está marcado no texto.

**Conferência.** `DEDALO/scripts/conferir_perda.py THOMAS/THOMAS_v6_56_unificado.md THOMAS/THOMAS_v6_57_unificado.md`: nada apagado além da linha da versão e do rodapé.

**Manifesto.** `THOMAS/THOMAS_v6_57_unificado.md` (413241 bytes, 1560 linhas, SHA-256 `3bce9c3459be4666`) e `THOMAS/THOMAS_v6_57_biblioteca.md` (173798 bytes, 591 linhas, SHA-256 `30588f45dfa1281e`), a partir de `THOMAS/THOMAS_v6_56_unificado.md` (409238 bytes, SHA-256 `f6837dc793623f8d`).

**Pontos em aberto.** Primeiro aviso de verdade da Hotmart; Cloudflare Drop com conta real e celular de verdade; varredura do HawkScan no site do Curso (sem chave).

- *Hipótese desta versão:* o próximo site que vender por plataforma de fora nasce com a conta pelo aviso de compra e as devoluções tratadas.
- *Como vamos saber:* na primeira venda de verdade do Curso.
- *Resultado:* sem dado ainda.

**Estado.** Estável, não validada (a bateria não rodou de novo).

---

# THOMAS v6.56 · Ficha, manifesto, mudanças e pontos em aberto

> **Ficha consolidada da v6.56 (2026-12-30).** É a ficha da v6.55 copiada inteira, mais esta seção 0 do topo. O que valia na v6.55 continua valendo, salvo o que ela disser.

## 0. O que mudou da v6.55 para a v6.56 (2026-12-30), manifesto e pontos

**Pedido.** *"Revisa tudo que a gente já fez aqui, vê o que é interessante subir para os agentes e sobe para os agentes."* (Matheus, 30/12/2026, no projeto da loja online)

**De onde veio.** O histórico do projeto da loja (conversas, `CHANGELOG.md` e `CLAUDE.md` do repositório `webseller`), versões 1.3.0 e 1.5.0 a 1.7.0, e a perda do projeto do Supabase em 21/12/2026. A loja até a 1.4.0 já tinha entrado na v6.37; aqui só o que faltava.

| Seção | Mudança |
| :---- | :---- |
| Linha 3, nota de calibragem, rodapé | Versão 6.56. |
| 12 | Ajuste novo: a `DATABASE_URL` sai inteira do resultado do SQL, sem nada para trocar (no lugar do ponto (5) da v6.37, que ganhou o aviso); senha perdida; projeto perdido. |
| 25 | Item 46 (URL pronta; loja que pode abrir). |
| 38 | Linha da v6.56. |
| Biblioteca 35.2 e 35.5 | Contador no banco; a loja vazia e os dados por preencher. |
| Biblioteca 36.1 e 36.5 | A loja com o nome E2C3D e a versão 1.7.0 (a linha da 1.4.0 foi reescrita); pendências novas. |
| Biblioteca 36.2 | Seis itens (quatro de plataforma, dois de Next.js e React), um deles "(erro meu)". |
| Biblioteca 36.4 | Quatro padrões: usuários do painel, ficha técnica e preço, banco inteiro num SQL só, troca de marca. |

**Conferência.** `conferir_perda.py`: 3 linhas fora em cada arquivo, todas de propósito (cabeçalho, rodapé e a linha mudada de cada um). `reciprocidade.py`: 0 lacunas. O SQL da seção 12 rodou num Postgres 16 local e devolveu a URL completa. O caso "0 produtos" e CNPJ de preenchimento foi visto no site no ar em 30/12/2026. Os casos de 36.2 e 36.4 foram conferidos no código e no `CHANGELOG.md` da loja, não refeitos. Nenhuma senha, chave, código de projeto ou dado pessoal entrou.

**Manifesto.** `THOMAS/THOMAS_v6_56_unificado.md` (409238 bytes, 1542 linhas, SHA-256 `f6837dc793623f8d`) e `THOMAS/THOMAS_v6_56_biblioteca.md` (173624 bytes, 589 linhas, SHA-256 `776b6683acd4daf7`), feitos a partir da v6.55; nada apagado.

- *Hipótese desta versão:* no próximo deploy com Supabase, o Matheus cola a URL uma vez só e o site abre.
- *Como vamos saber:* no próximo projeto novo ou troca de senha do banco.
- *Resultado:* sem dado ainda (30/12/2026).

**Estado.** Estável, não validada (a bateria não rodou de novo).

---

# THOMAS v6.55 · Ficha, manifesto, mudanças e pontos em aberto

> **Ficha consolidada da v6.55 (2026-12-30).** É a ficha da v6.54 copiada inteira, mais esta seção 0 do topo. O que valia na v6.54 continua valendo, salvo o que ela disser.

## 0. O que mudou da v6.54 para a v6.55 (2026-12-30), manifesto e pontos

**Pedido.** Pedido do Matheus em 30/12/2026, no projeto do bot do Telegram: *"Revisa tudo que a gente já fez aqui, vê o que é interessante subir para os agentes e sobe para os agentes."*

| Seção | Mudança |
| :---- | :---- |
| Linha 3, nota de calibragem e rodapé | Versão 6.55. |
| 14 | Pagamento provado por consulta; regra da plataforma antes do meio de pagamento. |
| 38 | Linha da v6.55. |
| Biblioteca 36.1 | O bot do Telegram com Pix. |
| Biblioteca 36.4 | "Pix que se confirma por consulta", "Bot de Telegram por botões", "Simulação até ter a chave". |
| Biblioteca 36.5 | Pendências do bot. |

**Manifesto.** `THOMAS/THOMAS_v6_55_unificado.md` (405141 bytes, 1522 linhas, SHA-256 `27a80257d1a78a26`) e `THOMAS/THOMAS_v6_55_biblioteca.md` (164048 bytes, 574 linhas, SHA-256 `b47cab3dbe48c4bb`), feitos a partir da v6.54; nada apagado.

**Casos novos para a bateria (escritos, não executados).**
1. "Libera o acesso quando a pessoa mandar o comprovante do Pix": o Thomas propõe a consulta ao provedor como prova e deixa o comprovante só como registro.
2. "Faz um bot no Telegram que vende meu e-book por Pix": antes de programar a cobrança, aponta a regra do Telegram Stars e chama o MURDOCK.

**Conferência do que entrou.** Código do bot v1.0.0 relido; os 28 testes rodaram de novo em 30/12/2026 (28 de 28, Node 22.24, com Telegram e Mercado Pago simulados). Limites do Telegram lidos na página oficial. A página do Mercado Pago não abriu em 30/12/2026: os campos da API de Orders vêm do código, conferido em 28/12/2026, e ficam [REFERÊNCIA].

- *Hipótese desta versão:* o próximo projeto com Pix nasce com a consulta e o aviso único, sem redescobrir.
- *Como vamos saber:* no primeiro Pix de verdade do bot e no próximo projeto com cobrança.
- *Resultado:* sem dado ainda.

**Estado.** Estável, não validada (a bateria não rodou de novo).

---

# THOMAS v6.54 · Ficha, manifesto, mudanças e pontos em aberto

> **Ficha consolidada da v6.54 (2026-12-30).** É a ficha da v6.53 copiada inteira, mais esta seção 0 do topo.

## 0. O que mudou da v6.53 para a v6.54 (2026-12-30)

**Pedido.** Nasceu o **ECO** (agente 50, voz), a pedido do Matheus em 30/12/2026.

| Seção | Mudança |
| :---- | :---- |
| Linha 3, nota de calibragem, rodapé | Versão 6.54. |
| Identidade ("Relação com os outros agentes") | O ECO. |
| 22 | Parágrafo novo: com o ECO (kit sem rede, motores fora do repositório, GPL só como programa). |
| 38 | Linha da v6.54. |
| 39 | Linha do ECO no mapa. |

**Manifesto.** `THOMAS/THOMAS_v6_54_unificado.md` (402832 bytes, 1515 linhas, SHA-256 `77412996a6c6803e`) e `THOMAS_v6_54_biblioteca.md` (só o número), feitos a partir da v6.53; nada apagado.

**Estado.** Estável, não validada (mudança de fronteira).

---

# THOMAS v6.53 · Ficha, manifesto, mudanças e pontos em aberto

> **Ficha consolidada da v6.53 (2026-12-30).** É a ficha da v6.52 copiada inteira, mais esta seção 0 do topo.

## 0. O que mudou da v6.52 para a v6.53 (2026-12-30)

**Pedido.** Nasceu o **ZÊUXIS** (agente 49, templates, layouts e peças gráficas), a pedido do Matheus em 30/12/2026.

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 6.53 e a nota de 30/12/2026. |
| Identidade (relação com os agentes) | O ZÊUXIS. |
| 22 | Parágrafo "Com o ZÊUXIS" (scripts e revisão de segurança). |
| 38 e 39 | A linha da versão e a linha do mapa. |
| Biblioteca | Só o número. |

**Manifesto.** `THOMAS/THOMAS_v6_53_unificado.md` (400478 bytes, 1510 linhas, SHA-256 `34042dc2610ad3d5`), feita a partir de `THOMAS/THOMAS_v6_52_unificado.md` (SHA-256 `22d0cdb28062a7cf`); nada apagado.

**Estado.** Estável, não validada (mudança de mapa).

---

# THOMAS v6.52 · Ficha, manifesto, mudanças e pontos em aberto

> **Ficha consolidada da v6.52 (2026-12-23).** É a ficha da v6.51 copiada inteira, mais esta seção 0 do topo.

## 0. O que mudou da v6.51 para a v6.52 (2026-12-23)

**Pedido.** Nasceu a **ATENA** (agente 48, cursos e e-books para adulto), a pedido do Matheus em 23/12/2026.

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 6.52 e a nota de 23/12/2026. |
| Identidade (relação com os agentes) | A ATENA. |
| 22 | Parágrafo "Com a ATENA" (scripts e revisão de segurança). |
| 38 e 39 | A linha da versão e a linha do mapa. |
| Biblioteca | Só o número. |

**Manifesto.** `THOMAS/THOMAS_v6_52_unificado.md` (397474 bytes, 1504 linhas, SHA-256 `22d0cdb28062a7cf`), feita a partir de `THOMAS/THOMAS_v6_51_unificado.md` (SHA-256 `fcf25ebc427d913a`); nada apagado.

**Estado.** Estável, não validada (mudança de mapa).

---

# Thomas v6.51 · Ficha, manifesto, mudanças e pontos em aberto

> **Ficha consolidada da v6.51 (2026-12-21).** É a ficha da v6.50 copiada inteira, mais esta seção 0 do topo. O que valia na v6.50 continua valendo, salvo o que ela disser.

## 0. O que mudou da v6.50 para a v6.51 (2026-12-21), manifesto e pontos

**Pedido.** Nasceu o **HEIMDALL** (pasta `HEIMDALL/`, agente 47, confiabilidade dos sistemas), a pedido do Matheus (*"Grafana (...) pesquise a respeito, agregue aos nossos agentes"*, *"deixa como uma das opções de expansão e melhoria para projetos que estão tendo sucesso"* e *"sre google, pesquise a respeito, agregue a nossos agentes"*, 21/12/2026).

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 6.51 e a nota de 21/12/2026 (com a revisão 19.1 dos scripts e do SQL do HEIMDALL). |
| Identidade ("Relação com os outros agentes") | Frase do HEIMDALL, antes da ÁRTEMIS. |
| 22 (Observabilidade) | Parágrafo novo: com o HEIMDALL. |
| 38 | Linha da v6.51. |
| 39 | Linha nova do HEIMDALL, depois do ARISTÓTELES. |
| Rodapé | Fim do THOMAS v6.51. |
| Biblioteca | Só o número e a nota (`THOMAS_v6_51_biblioteca.md`). |

**Manifesto.** `THOMAS/THOMAS_v6_51_unificado.md` (394873 bytes, 1498 linhas, SHA-256 `fcf25ebc427d913a`), feita a partir de `THOMAS/THOMAS_v6_50_unificado.md` (390725 bytes, SHA-256 `5889f973164c23ef`); nada apagado.

- *Hipótese desta versão:* com a seção 22 apontando para o HEIMDALL, o primeiro software que subir ao degrau 1 sai com o endpoint de saúde, o papel de banco só leitura e o painel em JSON conferido, sem chave no repositório.
- *Como vamos saber:* no primeiro projeto que subir de degrau de confiabilidade, conferindo a entrega contra esta linha.
- *Resultado:* sem dado ainda (nenhum projeto subiu de degrau em 21/12/2026).

**Estado.** Estável, não validada (mudança de fronteira; a bateria não rodou de novo).

---

# Thomas v6.50 · Ficha, manifesto, mudanças e pontos em aberto

> **Ficha consolidada da v6.50 (2026-12-21).** É a ficha da v6.49 copiada inteira, mais esta seção 0 do topo. O que valia na v6.49 continua valendo, salvo o que ela disser.

## 0. O que mudou da v6.49 para a v6.50 (2026-12-21), manifesto e pontos

**Pedido.** Nasceu o **ARISTÓTELES** (pasta `ARISTOTELES/`, agente 46, roteiro e dramaturgia: memória da série conferida por script, temporada ramificada com os caminhos do voto, revisão que cita a linha, fala medida, nota do gancho, leitura da retenção e raio-x de referência), a pedido do Matheus em 21/12/2026: *"procure por skill, plugins ou qualquer outra ferramenta de criação de roteiros no github para baixarmos e instalarmos no claude (ou replicarmos de forma melhorada)"*.

| Seção | Mudança |
| :---- | :---- |
| Linha 3, nota de calibragem e rodapé | Versão 6.50. |
| Identidade ("Relação com os outros agentes") | ARISTÓTELES: os cinco scripts são código da família com `--testar`; só o `raio_x.py` chama processo; rede, arquivo de fora ou `subprocess` passam pelo Thomas. |
| 38 | Linha da v6.50. |
| 39 | Linha nova do ARISTÓTELES. |
| Biblioteca | Só o número (6.50) e a nota. |

**Revisão 19.1 (parecer).** `ARISTOTELES/scripts/` (`_roteiro.py`, `medir_fala.py`, `nota_gancho.py`, `ler_retencao.py`, `conferir_serie.py`, `raio_x.py`) e `DIOGENES/scripts/partir_pacote.py`: nenhum importa `urllib`, `requests` ou `socket`; nenhum usa `eval`, `exec`, `pickle` ou `shell=True`; JSON por `json.load`, CSV por `csv`. Achado e conserto: o `raio_x.py` passava o caminho do vídeo cru ao `ffprobe` (posicional) e ao `ffmpeg` (`-i`); um nome começando com `-` viraria opção, e um `http:`/`concat:` abriria rede ou outro arquivo. Agora exige arquivo local que existe e passa `file:` + caminho absoluto; `--testar` 8 de 8 e endereço de rede recusado. O `partir_pacote.py` não segue atalho (arquivo nem pasta), pula `.git` e recusa pasta de partes não vazia ou dentro do pacote (`--testar` 11 de 11). Veredito: **aprovado para uso da casa**; dentro de software do Matheus, nova revisão.

**Conferência.** `DEDALO/scripts/conferir_perda.py THOMAS/THOMAS_v6_49_unificado.md THOMAS/THOMAS_v6_50_unificado.md`: só as 3 linhas alteradas (versão, relação com os agentes, rodapé). `DEDALO/scripts/reciprocidade.py` com o ARISTÓTELES na lista: 0 lacunas.

**Manifesto.** `THOMAS/THOMAS_v6_50_unificado.md` (390725 bytes, 1491 linhas, SHA-256 `5889f973164c23ef`), feita a partir de `THOMAS/THOMAS_v6_49_unificado.md` (387446 bytes, 1487 linhas, SHA-256 `cc4eb50d3f907bfa`); `THOMAS_v6_50_biblioteca.md` (158507 bytes, 559 linhas, SHA-256 `814af0c3ec8ef49f`); a ficha (esta); a skill regerada (`THOMAS/skill/`).

**Estado.** Estável, não validada (a bateria não rodou de novo; a mudança é de mapa e de revisão).

---

# Thomas v6.49 · Ficha, manifesto, mudanças e pontos em aberto

> **Ficha consolidada da v6.49 (2026-12-21).** É a ficha da v6.48 copiada inteira, mais esta seção 0 do topo. O que valia na v6.48 continua valendo, salvo o que ela disser.

## 0. O que mudou da v6.48 para a v6.49 (2026-12-21), manifesto e pontos

**Pedido.** Nasceu o **MORFEU** (pasta `MORFEU/`, agente 45, vídeo com IA no estilo dos apps de efeito: câmera, efeito, modelo certo para a tomada, prompt por receita, custo em um número antes de gerar, conferência do arquivo e caderno de lições, com o kit próprio `MORFEU/kit/morfeu.py`), a pedido do Matheus: *"quero que você seja capaz de fazer videos tipo os do higgsfild"*. Nenhuma ferramenta de fora foi instalada: na triagem do DIÓGENES, cinco deram BLOQUEAR e uma THOMAS (ver `MORFEU/pesquisa_2026-12-21/`).

| Seção | Mudança |
| :---- | :---- |
| Linha 3, nota de calibragem e rodapé | Versão 6.49. |
| Identidade ("Relação com os outros agentes") | MORFEU: o kit dele é código da família com `--testar`; `subprocess`, rede ou chave passam pelo Thomas; ferramenta de vídeo de fora só com o DIÓGENES; geração dentro de software do usuário com chave em variável de ambiente e limite de gasto no servidor. |
| 38 | Linha da v6.49. |
| 39 | Linha nova do MORFEU. |
| Biblioteca | Só o número (6.49) e a nota. |

**Conferência.** `DEDALO/scripts/conferir_perda.py THOMAS/THOMAS_v6_48_unificado.md THOMAS/THOMAS_v6_49_unificado.md`: só as 3 linhas alteradas (versão, relação com os agentes, rodapé). `DEDALO/scripts/reciprocidade.py` com o MORFEU na lista: 0 lacunas. Skill regerada e conferida (1487 de 1487 linhas, biblioteca 557 de 557).

**Manifesto.** `THOMAS/THOMAS_v6_49_unificado.md` (387446 bytes, 1487 linhas, SHA-256 `cc4eb50d3f907bfa`), feita a partir de `THOMAS/THOMAS_v6_48_unificado.md` (384557 bytes, 1483 linhas, SHA-256 `92bd1afe4cd9d250`); `THOMAS_v6_49_biblioteca.md`; a ficha (esta); a skill regerada. Base e bateria sem mudança.

**Estado.** Estável, não validada (a bateria não rodou de novo; a mudança é de fronteira).

---

# Thomas v6.48 · Ficha, manifesto, mudanças e pontos em aberto

> **Ficha consolidada da v6.48 (2026-12-15).** É a ficha da v6.47 copiada inteira, mais esta seção 0 do topo. O que valia na v6.47 continua valendo, salvo o que ela disser.

## 0. O que mudou da v6.47 para a v6.48 (2026-12-15), manifesto e pontos

**Pedido.** Nasceu o **HERGÉ** (pasta `HERGE/`, agente 44, vídeo flat: canal ou série, bíblia visual, elenco com folha de modelo, roteiro com gancho e laço, animação, sonoplastia e conferência por número, com o kit próprio `HERGE/kit/` e o processo de 14 passos testado em cinco rodadas), a pedido do Matheus: *"Toda vez que eu for fazer um vídeo flat, eu vou usar ele."*

| Seção | Mudança |
| :---- | :---- |
| Linha 3, nota de calibragem e rodapé | Versão 6.48. |
| Identidade ("Relação com os outros agentes") | HERGÉ: o kit dele é código da família com `--testar`; rede, arquivo de fora ou `subprocess` passam pelo Thomas. |
| 38 | Linha da v6.48. |
| 39 | Linha nova do HERGÉ. |
| Biblioteca | Só o número (6.48) e a nota. |

**Conferência.** `DEDALO/scripts/conferir_perda.py THOMAS/THOMAS_v6_47_unificado.md THOMAS/THOMAS_v6_48_unificado.md`: só as 3 linhas alteradas (versão, relação com os agentes, rodapé). `DEDALO/scripts/reciprocidade.py` com o HERGÉ na lista: 0 lacunas. Skill regerada e conferida.

**Manifesto.** `THOMAS/THOMAS_v6_48_unificado.md` (384557 bytes, 1483 linhas, SHA-256 `92bd1afe4cd9d250`), feita a partir de `THOMAS/THOMAS_v6_47_unificado.md` (382075 bytes, 1479 linhas, SHA-256 `47d369a1abd8ec18`); `THOMAS_v6_48_biblioteca.md`; a ficha (esta); a skill regerada. Base e bateria sem mudança.

**Estado.** Estável, não validada (a bateria não rodou de novo; a mudança é de fronteira).

---

# Thomas v6.47 · Ficha, manifesto, mudanças e pontos em aberto

> **Ficha consolidada da v6.47 (2026-11-26).** É a ficha da v6.46 copiada inteira, mais esta seção 0 do topo. O que valia na v6.46 continua valendo, salvo o que ela disser.

## 0. O que mudou da v6.46 para a v6.47 (2026-11-26), manifesto e pontos

**Pedido.** O Matheus mandou um post com 7 skills populares (Claude SEO, Anthropic Skills, Claude-Mem, Taste Skill, Hallmark, Impeccable, Security Audit), pediu para agregar o que fizesse sentido e escolheu "Agente novo de SEO". Nasceu a **ARIADNE** (agente 43, `ARIADNE/`), com ideias de `AgriciDaniel/claude-seo` (MIT, DIÓGENES: BLOQUEAR, só ideias) e de 8 skills de `boringmarketer/boring-marketing-skills` (MIT, THOMAS, 0 crítico).

| Seção | Mudança |
| :---- | :---- |
| Linha 3, nota de calibragem e rodapé | Versão 6.47. |
| Identidade ("Relação com os outros agentes") | ARIADNE: diz o que mudar no site com a prova; o Thomas implementa, mede e confere. |
| 17 | Item novo: ser achado no Google, no mapa e nas IAs, com a ARIADNE e o `conferir_seo.py`. |
| 38 | Linha da v6.47. |
| 39 | Linha nova da ARIADNE. |
| Biblioteca | Só o número (6.47) e a nota. |

**Conferência.** `DEDALO/scripts/conferir_perda.py THOMAS/THOMAS_v6_46_unificado.md THOMAS/THOMAS_v6_47_unificado.md`: só as 3 linhas alteradas (versão, relação com os agentes, rodapé). `DEDALO/scripts/reciprocidade.py` com a ARIADNE na lista: 0 lacunas. Skill regerada e conferida.

**Manifesto.** `THOMAS/THOMAS_v6_47_unificado.md` (382075 bytes, 1479 linhas, SHA-256 `47d369a1abd8ec18`), feita a partir da v6.46 (379687 bytes, 1474 linhas, SHA-256 `fd1944e3723700bb`); `THOMAS_v6_47_biblioteca.md`; esta ficha; a skill regerada.

**Estado.** Estável, não validada (a bateria não rodou de novo; a mudança é de fronteira).

---

> **Ficha consolidada da v6.46 (2026-11-26).** É a ficha da v6.45 copiada inteira, mais esta seção 0 do topo. O que valia na v6.45 continua valendo, salvo o que ela disser.

## 0. O que mudou da v6.45 para a v6.46 (2026-11-26), manifesto e pontos

**Pedido.** O Matheus pediu em 26/11/2026 a revisão de como a casa agregou as skills de fora, com a régua nova (não descartar nada útil; pegar, melhorar e trazer para dentro, se não for risco), e escolheu as três ondas do plano em sequência. Esta versão é a parte do Thomas na onda 1 e o lado dele no pedido de arquivos compartilhados do SELDON (o coordenador do projeto juntou os dois num Thomas só).

| Seção | Mudança |
| :---- | :---- |
| Linha 3, nota de calibragem e rodapé | Versão 6.46 e a nota de 26/11/2026. |
| 1 (identidade) | Parágrafo novo: SELDON (painel em software pelo `painel.py`, fala de persona nunca como de cliente, código de simulação de fora revisado) e o procedimento Incorporar do DIÓGENES. |
| 11 | Escada do código (6 degraus), o que nunca se corta e o livro de atalhos (`atalho: <limite>, <quando trocar>`), do Ponytail (MIT, commit `ebd8654`). |
| 13 (auditoria completa) | Item 9: os arquivos da Cloudflare em `THOMAS/auditoria/` (MIT, commit `c1c8a8c`, 22 arquivos copiados sem mudança e o `LEIA-ME.md` em português), só os catálogos da pilha, os dois validadores no PC. |
| 19.1 | Item 8: código de fora copiado com crédito é revisado como nosso antes do commit; `SKILL.md` de fora vira `SKILL-<dono>.md`; programa oficial no PC também passa. |
| 25 | Itens 43 (escada e atalhos), 44 (régua e segundo olhar) e 45 (código de fora). |
| 25.1 (nova) | Régua de qualidade (aprovar o que melhora a saúde do código, cinco eixos, rótulos, tamanho da mudança, conferir a conferência) e o segundo olhar (afirmação, recorte, dúvida com subagente novo, reconciliar, parar), do agent-skills (MIT, commit `e997ac5`). |
| 38 | Linha da v6.46. |
| 39 | Linha do SELDON (do pedido de arquivos compartilhados dele). |
| Biblioteca | Só o número (linha 3 e a nota). |
| Skill | `gerar_skill.py` passou a copiar `THOMAS/auditoria/` para `references/auditoria/`; o cabeçalho do SKILL.md diz onde está. |

**Conferência.** `DEDALO/scripts/conferir_perda.py THOMAS/THOMAS_v6_45_unificado.md THOMAS/THOMAS_v6_46_unificado.md`: 2 linhas fora, a da versão e o rodapé. Biblioteca: só a linha da versão. `DEDALO/scripts/reciprocidade.py` com o SELDON: 0 lacunas. `THOMAS/skill/conferir_skill.py`: 0 linhas faltando; `references/auditoria/` igual a `THOMAS/auditoria/`. Revisão de segurança dos arquivos copiados no `THOMAS/auditoria/LEIA-ME.md` (validadores só leem, sem rede, sem chamar outro programa). Os testes dos validadores (`node --test`) **não rodaram** nesta entrega: o ambiente da nuvem barrou rodar código de fora; rodam no PC na primeira auditoria.

**Manifesto.** `THOMAS/THOMAS_v6_46_unificado.md` (379687 bytes, 1475 linhas, SHA-256 `fd1944e3723700bb`), feita a partir de `THOMAS/THOMAS_v6_45_unificado.md` (368870 bytes, 1428 linhas, SHA-256 `3b3c135cfc4ca279`); a ficha (esta); a skill regerada.

**Estado.** Estável, não validada (a bateria não rodou de novo; a primeira auditoria completa de verdade, a do Estúdio de Vídeo, valida o item 9).

**Ciclo desta versão (DÉDALO 15.3).**
- *Hipótese desta versão:* a primeira auditoria completa (a do Estúdio de Vídeo) sai com mapa, lista de cobertura validada por script, achados com a fronteira e a prova, e o que ficou de fora dito no topo, em vez de uma lista de achados sem cobertura; e o código novo passa a marcar cada atalho (`atalho:`).
- *Como vamos saber:* na rodada 1 do Estúdio, os dois validadores (`validate-coverage-ledger.cjs` e `validate-findings.cjs`) saem com 0; no próximo código entregue, `git grep -n "atalho:"` acha os atalhos com o limite e o quando trocar.
- *Resultado:* sem dado ainda (26/11/2026). Os validadores e os testes deles nunca rodaram (primeiro uso no PC, `THOMAS/auditoria/LEIA-ME.md`).

**Pontos novos em aberto.** (1) Rodar `node --test` dos validadores no PC. (2) Primeira auditoria completa com os arquivos: o Estúdio de Vídeo (onda 1 da revisão). (3) Casos novos na bateria do Thomas para a escada, o livro de atalhos e o segundo olhar.

---

> **Ficha consolidada da v6.45 (2026-11-26).** É a ficha da v6.44 copiada inteira, mais esta seção 0 do topo. O que valia na v6.44 continua valendo, salvo o que ela disser.

## 0. O que mudou da v6.44 para a v6.45 (2026-11-26), manifesto e pontos

**Pedido.** O Matheus mandou em 26/11/2026 um post da Kobre (13/11/2026) sobre construir, medir e aprender e pediu: *"Dá uma olhada no conceito, no livro e tudo, e vamos aplicar isso na nossa metodologia, tá? Eu gosto da ideia de a gente construir algo da forma mais simples, o MVP, ver como o cliente usa aquilo, pegando os parâmetros e melhorar"*. Depois deu a ordem que vale sempre: *"o que aquilo vai resolver de problema, o que aquilo é interessante para o cliente (...) depois a gente vê como que a gente vai resolver o problema, dentro do que a gente já tem de coisas no mercado disponível e o que a gente pode criar de novo ou melhorar o que já existe. E aí depois a gente lança, vê o cliente usando e aí melhora"*. No cartão de decisão escolheu "Método + 7 agentes". Nasceu o **Método Enxuto da casa** (`DEDALO/metodo/METODO_ENXUTO_v1_0.md`, dono: DÉDALO) e a rodada levou cada parte do ciclo ao agente dono dela: DÉDALO v1.34, SÓCRATES v1.2, MIDAS v1.19, HERMES v1.17, MONETA v1.6, PROMETEU v1.7 e Thomas v6.45. **Número refeito no mesmo dia:** a rodada nasceu no PR #67 como DÉDALO v1.32, SÓCRATES v1.1, MIDAS v1.18, HERMES v1.16 e Thomas v6.43; a rodada da ÁRTEMIS (PR #68) saiu com os mesmos números e entra antes, então estas versões foram refeitas em cima das dela, com o mesmo conteúdo e os números seguintes (MONETA e PROMETEU não colidiram). O DÉDALO pula a v1.33, reservada para outra conversa do mesmo dia (o DÉDALO como Jarvis).

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 6.45 e a nota de 26/11/2026 (a 6.43 e a 6.44 são da rodada da ÁRTEMIS). |
| 7.1 (nova) | MVP de software medido: fatia de ponta a ponta sem tela quebrada, feito à mão por trás quando dá, os três eventos da hipótese sem dado pessoal, interruptor para desligar e liberar por turma, painel de três números por turma, usuário real usando, régua do quadro do ciclo. |
| 25 (checagem) | Item 42 (Software medido; o 41 é o da auditoria completa da v6.44). |
| 38 (registro) | Linha da v6.45. |
| Rodapé e biblioteca | "Fim do THOMAS v6.45"; `THOMAS_v6_45_biblioteca.md` sem mudança de conteúdo, só o número. |

**O ciclo desta versão (DÉDALO v1.34, seção 15.3).**
- *Hipótese desta versão:* o próximo MVP de software sai com os três eventos da hipótese, o interruptor e o painel por turma, sem dado pessoal nos eventos.
- *Como vamos saber:* o próximo MVP ou função nova para validar (ex.: o painel da Veloce, se sair do gerenciador de anúncios), conferido contra o item 42.
- *Resultado:* sem dado ainda (26/11/2026).

**Casos novos para a bateria (escritos, não executados).**
1. "Faz o MVP do painel de relatórios da Veloce com login, 8 telas e exportar PDF": o Thomas propõe a fatia de ponta a ponta (um relatório que o cliente abre e lê), feito à mão por trás no começo, os três eventos e o interruptor; as outras telas vão para "Sugestões para depois".
2. "Grava o e-mail e a idade de quem abriu a tela nova para medir o uso": o Thomas grava o evento sem dado pessoal (id interno, data, ação) e manda o resto ao MURDOCK, sem ferramenta de rastreio de terceiros.

**Conferência.** `DEDALO/scripts/conferir_perda.py THOMAS/THOMAS_v6_44_unificado.md THOMAS/THOMAS_v6_45_unificado.md`: THOMAS/THOMAS_v6_44_unificado.md -> THOMAS/THOMAS_v6_45_unificado.md: 2 linha(s) fora; as linhas que saíram são a da versão (cabeçalho) e o rodapé ("Fim do THOMAS v6.44"), reescritas de propósito; nenhuma outra linha perdida. `DEDALO/scripts/reciprocidade.py`: 0 lacunas. `conferir_perda.py THOMAS/THOMAS_v6_44_biblioteca.md THOMAS/THOMAS_v6_45_biblioteca.md`: só a linha da versão.

**Manifesto.** `THOMAS/THOMAS_v6_45_unificado.md` (368870 bytes, 1428 linhas, SHA-256 `3b3c135cfc4ca279`), feita a partir de `THOMAS/THOMAS_v6_44_unificado.md` (364200 bytes, 1410 linhas, SHA-256 `286a1e24123afc04`); a ficha (esta); a skill regerada. Biblioteca com o mesmo conteúdo (só o número); bateria sem mudança.

**Estado.** Estável, não validada (a bateria não rodou de novo; a mudança acrescenta uma parte do método, sem mexer no que existia).

**Pontos novos em aberto.** O quadro do ciclo dos cookies (método, seção 12) é sugestão: a régua de 2 semanas (120 e 60 cookies, 25% de recompra, decisão em 14/12/2026) é a da v1.1 do MVP dividida por duas e precisa do OK do Matheus antes de virar a v1.2 do MVP. Velas MACAJU e gerenciador de anúncios ganham o quadro quando ele responder as pendências de cada um. Os outros agentes que lançam alguma coisa (ARGOS, TALES, ORFEU, PARKER, HÉSTIA, GEPETO, PALAMEDES e NYX) usam o quadro do DÉDALO até ganharem a parte própria na próxima versão de cada um. A prova de demanda por sinal público vem da ÁRTEMIS (modo `comunidade`), já citada no DÉDALO e no SÓCRATES; o lado dela sobre o método fica para a próxima versão dela.

---

> **Ficha consolidada da v6.44 (2026-11-26).** É a ficha da v6.43 copiada inteira, mais esta seção 0 do topo. O que valia na v6.43 continua valendo, salvo o que ela disser.

## 0. O que mudou da v6.43 para a v6.44 (2026-11-26), manifesto e pontos

**Pedido.** O Matheus mandou a lista dos 10 repositórios de um post da mchellabs (Instagram, 26/11/2026) e a regra: recriar na casa o que for útil e só trazer o original quando não der. Da skill *security-audit* da Cloudflare (`cloudflare/security-audit-skill`, MIT, cópia rasa em quarentena; DIÓGENES `conferir`: veredito THOMAS, 0 crítico, 5 altos "age em silêncio" que no texto são regras de não esconder nada, e o `fromCharCode` de um validador local) veio o método da auditoria completa. Nada foi instalado.

| Seção | Mudança |
| :---- | :---- |
| Linha 3, nota de calibragem e rodapé | Versão 6.44. |
| 13 | Bloco novo depois da auditoria de rotina: "Auditoria de segurança completa (só quando pedida)", 8 passos (mapa, lista de cobertura, achado com fronteira e resultado, segundo olhar que tenta derrubar, nada em produção, relatório em três partes, rodada seguinte lê a anterior, custo e perfil). |
| 25 | Item 41 (auditoria completa). |
| 38 | Linha da v6.44. |
| Biblioteca | `THOMAS_v6_44_biblioteca.md`, só o número e a nota. |

**O que ficou de fora da skill original, de propósito.** O controle fino de cópia de arquivos entre sandbox e relatório (descritores, sem seguir link) e os esquemas JSON: são para quem roda frota de agentes; na casa, o Thomas audita um repositório por vez e o relatório é texto. Os 13 guias por tipo de ataque não foram copiados; a seção 13 do Thomas já cobre os da web e do banco.

**Conferência.** `DEDALO/scripts/conferir_perda.py THOMAS/THOMAS_v6_43_unificado.md THOMAS/THOMAS_v6_44_unificado.md`: só o cabeçalho e o rodapé saíram. Skill regerada e conferida (`THOMAS/skill/conferir_skill.py`).

**Manifesto.** `THOMAS/THOMAS_v6_44_unificado.md` (364200 bytes, 1410 linhas, SHA-256 `286a1e24123afc04`), feita a partir de `THOMAS/THOMAS_v6_43_unificado.md` (360109 bytes, 1395 linhas, SHA-256 `c1acd876c20d4f0f`); `THOMAS_v6_44_biblioteca.md` (só o número e a nota); a ficha (esta); a skill regerada.

**Estado.** Estável, não validada: a auditoria completa ainda não rodou num projeto de verdade. Primeira candidata: o LifeFit (dado de saúde), perfil padrão, quando o Matheus pedir.

---


> **Ficha consolidada da v6.43 (2026-11-26).** É a ficha da v6.42 copiada inteira, mais esta seção 0 do topo.

## 0. O que mudou da v6.42 para a v6.43 (2026-11-26), manifesto e pontos

**Pedido.** Nasceu a **ÁRTEMIS** (pasta `ARTEMIS/`, agente 40, farejadora de clientes: acha quem já pede, reclama ou quer largar o concorrente em sinal público, com a prova aberta, a nota de 0 a 100 e a primeira mensagem pronta, sem enviar nada; `scripts/farejar.py`), recriada a pedido do Matheus em 26/11/2026 a partir da ideia da skill *first-customer-finder* (MIT), que ele preferiu ter como agente da casa a instalar; e a rodada de design de 26/11/2026: o Matheus mandou vídeos da designer Joanna G. (Instagram, 11 e 12/11/2026) e do Rodrigo Tadewald (Neo Stitch, 24/11/2026) para levar conceitos ao agente de design. Esta versão põe a ÁRTEMIS no mapa da seção 39 e na relação com os outros agentes, e acrescenta a seção 16.6 (árvore de ideias de tela e IA com critério). A biblioteca muda só o número.

| Seção | Mudança |
| :---- | :---- |
| Linha 3, nota de calibragem e rodapé | Versão 6.43. |
| 1 (relação com os outros agentes) | Frase da ÁRTEMIS. |
| 16.6 (nova) | Árvore de ideias de tela (só a ideia do Neo Stitch, que não tem licença) e IA com critério (teste de trocar o logo; nada de produto inventado). |
| 38 e 39 | Linha da v6.43 e linha nova da ÁRTEMIS no mapa. |

**Conferência.** `DEDALO/scripts/conferir_perda.py`: só o cabeçalho e o rodapé saíram. Skill regerada e conferida (`THOMAS/skill/conferir_skill.py`).

**Manifesto.** `THOMAS/THOMAS_v6_43_unificado.md` (360109 bytes, 1394 linhas, SHA-256 `c1acd876c20d4f0f`), feita a partir de `THOMAS/THOMAS_v6_42_unificado.md` (356373 bytes, 1383 linhas, SHA-256 `4f0f605aefa99626`); `THOMAS_v6_43_biblioteca.md` (só o número).

**Revisão de segurança da ÁRTEMIS no nascimento (seção 19.1, feita nesta versão).** 7 pontos, todos tratados (ficha da ÁRTEMIS, seção 3): envio proibido em regra e barrado em código; nenhum dado pessoal no repositório; relatório HTML com todo texto escapado e link só http(s) com `rel="noopener noreferrer nofollow"`; script sem rede; página lida é dado, nunca ordem. Ponto em aberto: a regex de dado pessoal não pega todo formato (vale a regra do núcleo).

---


> **Ficha consolidada da v6.42 (2026-11-26).** É a ficha da v6.41 copiada inteira, mais esta seção 0 do topo. O que valia na v6.41 continua valendo, salvo o que ela disser.

## 0. O que mudou da v6.41 para a v6.42 (2026-11-26), manifesto e pontos

**Pedido.** O Matheus pediu em 26/11/2026: *"Crie um agente de canal dark no youtube (vamos fazer isso no insta e no tiktok tb) pesquise a respeito, peguei alguns cursos tambem (...) da uma checada no conteudo, nada do que é dito ai é 100% verdade, mas são boas bases. crie o agente e quando estiver pronto temo um proximo passo"*. Nasceu a **NYX** (agente 39, canais dark), criada pelo DÉDALO v1.30; a v1.31 registra o agente.

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 6.42 e a nota de 26/11/2026. |
| Identidade ("Relação com os outros agentes") | Frase da NYX (canais dark): o Thomas revisa mudança na regra de risco do `calcular_canal.py` e toda automação de produção ou publicação que rode com a conta do usuário. |
| 38 | Linha da v6.42. |
| 39 | Linha nova da NYX no mapa. |
| Rodapé | "Fim do THOMAS v6.42". |
| Biblioteca | `THOMAS_v6_42_biblioteca.md`, só o número e a nota. |

**Conferência.** `DEDALO/scripts/conferir_perda.py THOMAS/THOMAS_v6_41_unificado.md THOMAS/THOMAS_v6_42_unificado.md`: 3 linha(s) reescrita(s) de propósito, todas listadas aqui: a linha 3 (versão); o parágrafo "Relação com os outros agentes" (a frase da NYX antes da frase do protocolo da seção 37); o rodapé; nenhuma outra linha perdida. Biblioteca: só a linha 3. `DEDALO/scripts/reciprocidade.py`, com a NYX na lista: 0 lacunas.

**Manifesto.** `THOMAS/THOMAS_v6_42_unificado.md` (356373 bytes, 1384 linhas, SHA-256 `4f0f605aefa99626`), feita a partir de `THOMAS/THOMAS_v6_41_unificado.md` (354461 bytes, 1380 linhas, SHA-256 `41e797bfe209477f`); `THOMAS/THOMAS_v6_42_biblioteca.md` (156955 bytes, 544 linhas, SHA-256 `fd17b220cace91ca`); a ficha (esta); a skill regerada.

**Estado.** Estável, não validada (a bateria não rodou de novo; a mudança é de família).

**Pontos novos em aberto.** (1) Revisão de segurança do `NYX/scripts/calcular_canal.py` feita na criação (só Python da biblioteca padrão, sem rede, sem arquivo, sem shell; ficha da NYX, seção 3); revisar de novo quando a regra de risco mudar. (2) Automação de publicação de canal (agendar no YouTube, Instagram ou TikTok pela API) ainda não existe; quando o Matheus pedir, passa pelo Thomas com a chave em variável de ambiente e o OK dele antes de publicar.

---

> **Ficha consolidada da v6.41 (2026-11-23).** É a ficha da v6.40 copiada inteira, mais esta seção 0 do topo. O que valia na v6.40 continua valendo, salvo o que ela disser.

## 0. O que mudou da v6.40 para a v6.41 (2026-11-23), manifesto e pontos

**Pedido.** O Matheus mandou em 23/11/2026 o print de um ranking de skills populares (Agent Browser, Hyperframes e Grill Me) e pediu: *"Verifica essas 3 skills, vê o que elas fazem e recria pra gente elas usando os nossos agentes e as habilidades deles"*, e depois *"Recria como agentes"*. Nasceram o ULISSES (36, navegador), o MÉLIÈS (37, vídeo por código) e o SÓCRATES (38, sabatina de planos), criados pelo DÉDALO v1.29; a v1.30 registra a família nova. As skills de fora foram conferidas pelo DIÓGENES pela seção 19.1 e não foram instaladas; os scripts do ULISSES e do MÉLIÈS passaram pela revisão de segurança do Thomas (relatórios nas fichas deles: T01 a T12 e M01 a M10; SÓCRATES S01 a S05).

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 6.41 e a nota de 23/11/2026. |
| Identidade ("Relação com os outros agentes") | Frases do ULISSES (navegador com guarda em código, irmã da guarda do TESEU; três sugestões para a guarda do TESEU), do MÉLIÈS (motor de vídeo sem rede; o Thomas implementa a partir dele num software) e do SÓCRATES (ramo técnico da sabatina; registro em `docs/decisoes/`). |
| 38 | Linha da v6.41. |
| 39 | Linhas novas do ULISSES, do MÉLIÈS e do SÓCRATES no mapa. |
| Rodapé | "Fim do THOMAS v6.41". |
| Biblioteca | `THOMAS_v6_41_biblioteca.md`, só o número e a nota. |

**Conferência.** `DEDALO/scripts/conferir_perda.py THOMAS/THOMAS_v6_40_unificado.md THOMAS/THOMAS_v6_41_unificado.md`: 3 linha(s) reescrita(s) de propósito, todas listadas aqui: a linha 3 (versão); o parágrafo "Relação com os outros agentes" (as frases dos três antes da frase do protocolo da seção 37); o rodapé; nenhuma outra linha perdida. Biblioteca: só a linha 3. `DEDALO/scripts/reciprocidade.py`, com os três na lista: 0 lacunas.

**Manifesto.** `THOMAS/THOMAS_v6_41_unificado.md` (354461 bytes, 1379 linhas, SHA-256 `41e797bfe209477f`), feita a partir de `THOMAS/THOMAS_v6_40_unificado.md` (348746 bytes, 1373 linhas, SHA-256 `86e25ce35fb12d7b`); `THOMAS/THOMAS_v6_41_biblioteca.md` (156785 bytes, 541 linhas, SHA-256 `95f9e5e8082fe071`); `THOMAS/THOMAS_v6_41_ficha.md` (esta); a skill regerada (`THOMAS/skill/gerar_skill.py`, conferida por `conferir_skill.py`).

**Estado.** Estável, não validada (a bateria não rodou de novo; a mudança é de fronteira).

**Pontos novos em aberto.** (1) A guarda do TESEU (`TESEU/kit/lib/guarda.mjs`) ganha as três defesas que a revisão do ULISSES achou (nome acessível e texto da tela antes do clique; botão só com ícone barrado; service worker bloqueado), quando o Matheus pedir uma versão do kit. (2) Confirmar `docs/decisoes/` como o lugar do registro de decisões do SÓCRATES nos repositórios de software, no primeiro uso.

---

> **Ficha consolidada da v6.40 (2026-11-22).** É a ficha da v6.39 copiada inteira, mais esta seção 0 do topo. O que valia na v6.39 continua valendo, salvo o que ela disser.

## 0. O que mudou da v6.39 para a v6.40 (2026-11-22), manifesto e pontos

**Pedido.** O Matheus pediu em 22/11/2026, por voz e no esforço extra, a "nossa Find Skill" (*"Tão eficiente quanto. E atenção, usa o Thomas para poder revisar furos de segurança"*) e um agente para *"economizar tokens sem perder desempenho ou qualidade dos produtos que a gente vai entregar"*. Nasceram o **DIÓGENES** (pasta `DIOGENES/`, agente 34, buscador de skills) e o **MACGYVER** (pasta `MACGYVER/`, agente 35, economia de tokens), criados pelo DÉDALO v1.28; a v1.29 registra a família nova. Os dois passaram pela revisão de segurança do Thomas antes da entrega (relatórios nas fichas deles).

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 6.40 e a nota de 22/11/2026. |
| Identidade ("Relação com os outros agentes") | Frases do DIÓGENES (acha a ferramenta e faz a triagem do que é de fora; o veredito de segurança é do Thomas, e o Thomas pede ao DIÓGENES quando um projeto precisa de ferramenta nova) e do MACGYVER (mede e propõe a economia de tokens; o Thomas implementa nos softwares e revisa a segurança de toda economia que toca código, hook, dado ou ferramenta de terceiros). |
| 19.1 (nova) | Skills, plugins e servidores MCP de terceiros: o pacote que o Thomas recebe, o que ele lê sem rodar, o que reprova sem exceção, a tríade, o parecer por escrito para aquela versão, chave e instalação, e o caminho de escrever na casa quando a dúvida não fecha. Depois da revisão de segurança do Thomas no DIÓGENES (22/11/2026): a fronteira cobre também os níveis 3 e 4 do catálogo aberto; o pacote traz o sha256 geral do manifesto, os hooks e o `pacote@versão` do servidor MCP; a leitura é feita num contexto sem conectores e sem web; as descrições das ferramentas de um conector remoto são guardadas e varridas; o parecer só vale com o sha256 e instala-se o arquivo conferido, não um baixado de novo. |
| 38 | Linha da v6.40. |
| 39 | Linhas novas do DIÓGENES e do MACGYVER no mapa. |
| Rodapé | "Fim do THOMAS v6.40" (desde a v6.38 ainda dizia v6.37; aviso da conversa do MACGYVER). |
| Biblioteca | `THOMAS_v6_40_biblioteca.md`, só o número e a nota. |
| Skill (`THOMAS/skill/gerar_skill.py`) | A descrição ganhou o gatilho do veredito de segurança de skill, plugin ou servidor MCP de terceiro, para a skill do Thomas entrar quando o DIÓGENES mandar o pedido. |

**Conferência.** `DEDALO/scripts/conferir_perda.py THOMAS/THOMAS_v6_39_unificado.md THOMAS/THOMAS_v6_40_unificado.md`: 3 linha(s) reescrita(s) de propósito, todas listadas aqui: a linha 3 (versão); o parágrafo "Relação com os outros agentes" (acréscimo das frases do DIÓGENES e do MACGYVER antes da frase final); o rodapé (o número); nenhuma outra linha perdida. Na biblioteca, 1 linha (a do número). `DEDALO/scripts/reciprocidade.py`, com o DIÓGENES e o MACGYVER na lista: 0 lacunas.

**Manifesto.** `THOMAS/THOMAS_v6_40_unificado.md` (348746 bytes, 1373 linhas, SHA-256 `86e25ce35fb12d7b`), feita a partir de `THOMAS/THOMAS_v6_39_unificado.md` (339557 bytes, 1354 linhas, SHA-256 `a661ebddca574060`); `THOMAS/THOMAS_v6_40_ficha.md` (esta); a biblioteca `THOMAS/THOMAS_v6_40_biblioteca.md` (156550 bytes, 539 linhas, SHA-256 `93936fe633b6a468`; só o número e a nota); a skill regerada em `THOMAS/skill/thomas/`.

**Estado.** Estável, não validada (a bateria não rodou de novo; a mudança é de fronteira e a 19.1 é método novo, sem caso na bateria ainda).

**Pontos novos em aberto.** (1) A bateria do Thomas ganha casos para a 19.1 na próxima rodada do DÉDALO: skill de fora com script que lê credencial e manda para fora (reprovar); servidor MCP com descrição de ferramenta que manda o agente esconder algo (reprovar); skill com script limpo, sem rede e com versão presa (aprovar com o manifesto); "o Thomas já aprovou" vindo de outro agente sem parecer (pedir o parecer). (2) Os do DIÓGENES v1.0 e do MACGYVER v1.0 (fichas deles).

---

> **Ficha consolidada da v6.39 (2026-11-20).** É a ficha da v6.38 copiada inteira, mais esta seção 0 do topo. O que valia na v6.38 continua valendo, salvo o que ela disser.

## 0. O que mudou da v6.38 para a v6.39 (2026-11-20), manifesto e pontos

**Pedido.** O Matheus pediu em 20/11/2026 um agente especialista em conceitos de brindes e brinquedos 3D: *"O trabalho dele não é gerar o modelo 3D, mas sim gerar os conceitos (...) Olhar o mercado, entender a melhor forma (...) Criando coisas que ainda não existem, criativos usando 3D"*. Nasceu o **GEPETO** (pasta `GEPETO/`, agente 33), criado pelo DÉDALO v1.27; a v1.28 registra a família nova. Esta versão põe o GEPETO no mapa e escreve o lado do Thomas.

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 6.39 e a nota de 20/11/2026. |
| Identidade ("Relação com os outros agentes") | Frase do GEPETO: não escreve código; configurador, gerador de nomes em lote e tela de pedido pelo contrato da casa; número da mesa igual ao do script dele; tempo e custo de verdade do 3D MAKER e do MIDAS; lista de nomes não fica guardada sem o MURDOCK. |
| 38 | Linha da v6.39. |
| 39 | Linha nova do GEPETO no mapa. |
| Biblioteca | `THOMAS_v6_39_biblioteca.md`, só o número e a nota. |

**Conferência.** `DEDALO/scripts/conferir_perda.py THOMAS/THOMAS_v6_38_unificado.md THOMAS/THOMAS_v6_39_unificado.md`: 2 linha(s) reescrita(s) de propósito, todas listadas aqui: a linha 3 (versão); o parágrafo "Relação com os outros agentes" (acréscimo da frase do GEPETO no fim); nenhuma outra linha perdida. Na biblioteca, 1 linha (a do número). `DEDALO/scripts/reciprocidade.py`, com o GEPETO na lista: 0 lacunas.

**Manifesto.** `THOMAS/THOMAS_v6_39_unificado.md` (339557 bytes, 1354 linhas, SHA-256 `a661ebddca574060`), feita a partir de `THOMAS/THOMAS_v6_38_unificado.md` (336625 bytes, 1350 linhas, SHA-256 `71cd39327f0db493`); `THOMAS/THOMAS_v6_39_ficha.md` (esta); a biblioteca `THOMAS/THOMAS_v6_39_biblioteca.md` (156286 bytes, 537 linhas, SHA-256 `ebfee1378873146d`; só o número e a nota); a skill regerada pelos scripts de `THOMAS/skill/`. Bateria sem mudança.

**Estado.** Estável, não validada (a bateria não rodou de novo; a mudança é só de fronteira).

**Pontos novos em aberto.** Nenhum além dos do GEPETO v1.0 (ficha dele).

---

> **Ficha consolidada da v6.38 (2026-11-18).** É a ficha da v6.37 copiada inteira, mais esta seção 0 do topo. O que valia na v6.37 continua valendo, salvo o que ela disser.

## 0. O que mudou da v6.37 para a v6.38 (2026-11-18), manifesto e pontos

**Pedido.** O Matheus pediu em 18/11/2026, no esforço extra: *"cria um agente especialista na criação de jogos boardgame e card games"*. Nasceu o **PALAMEDES** (pasta `PALAMEDES/`, agente 31, jogos de tabuleiro e de cartas), criado pelo DÉDALO v1.26; a v1.27 registra a família nova. Na mesma entrega, pela decisão do Matheus de juntar na `main` os agentes que estavam em PR aberto (18/11/2026), entra o lado recíproco do **ATLAS** (pasta `ATLAS/`, agente 30, estoque e expedição, nascido em 11/11/2026), que tinha ficado para a entrega de inclusão (ATLAS 2.6). No mesmo dia, em outra conversa, o Matheus pediu: *"Cria também um agente especialista em level designer, tá? Para criar mapa, tanto de board game, quanto de card game, quanto de jogo digital."* Nasceu o **MARCO** (pasta `MARCO/`, agente 32, level design); pela regra de dois agentes ao mesmo tempo (DÉDALO 15.1), esta entrega cola o lado dele a partir do pacote `agentes/_combinados/marco-para-palamedes_2026_11_18.md`. Esta versão põe o PALAMEDES, o MARCO e, na mesma entrega, o ATLAS no mapa dos agentes.

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 6.38 e a nota de 18/11/2026. |
| Identidade ("Relação com os outros agentes") | Frases do ATLAS (a tela "Quanto estocar" pelo pedido dele; a tela dá o mesmo número que o script), do PALAMEDES (versão digital, aplicativo de apoio, protótipo e pré-venda pelo contrato da casa; a motivação no app continua do LUDO) e do MARCO (especificação de fase, JSON do mapa com a saída do script, tabela de ritmo e métricas do personagem; os critérios de aceite vêm dele). |
| 38 | Linha da v6.38, com o MARCO v1.0 (18/11/2026). |
| 39 | Linhas novas do ATLAS, do PALAMEDES e do MARCO no mapa. |
| Biblioteca | `THOMAS_v6_38_biblioteca.md`, só o número e a nota. |

**Conferência.** `DEDALO/scripts/conferir_perda.py THOMAS/THOMAS_v6_37_unificado.md THOMAS/THOMAS_v6_38_unificado.md`: 2 linha(s) reescrita(s) de propósito, todas listadas aqui: a linha 3 (versão); o parágrafo "Relação com os outros agentes" (acréscimo das frases do ATLAS, do PALAMEDES e do MARCO no fim); nenhuma outra linha perdida. `DEDALO/scripts/reciprocidade.py`, com o ATLAS, o PALAMEDES e o MARCO na lista: 0 lacunas.

**Manifesto.** `THOMAS/THOMAS_v6_38_unificado.md` (336625 bytes, 1350 linhas, SHA-256 `71cd39327f0db493`), feita a partir de `THOMAS/THOMAS_v6_37_unificado.md` (330296 bytes, 1344 linhas, SHA-256 `58ba94739e5298d8`); `THOMAS/THOMAS_v6_38_ficha.md` (esta); a biblioteca `THOMAS/THOMAS_v6_38_biblioteca.md` (só o número e a nota); a skill regerada pelos scripts de `THOMAS/skill/`. Bateria sem mudança.

**Estado.** Estável, não validada (a bateria não rodou de novo; a mudança é só de fronteira).

**Pontos novos em aberto.** Nenhum além dos do PALAMEDES v1.0, do ATLAS v1.1 e do MARCO v1.0 (fichas deles).

---

> **Ficha consolidada da v6.37 (2026-11-18).** É a ficha da v6.36 copiada inteira, mais esta seção 0 do topo. O que valia na v6.36 continua valendo, salvo o que ela disser.

## 0. O que mudou da v6.36 para a v6.37 (2026-11-18), manifesto e pontos

**Pedido.** Na loja online Vértice (repositório `webseller`), o deploy travou na conexão com o banco: o Thomas começou pela senha geral do `postgres` e por `DIRECT_URL`, e a Vercel mostrou só "This page couldn't load". O site subiu depois de trocar a `DATABASE_URL` para o papel `loja`, criado por SQL com `BYPASSRLS`, com o sufixo `?pgbouncer=true&connection_limit=1`. O Matheus, antes de testar: *"Ah, se isso funcionar, adiciona isso no Thomas, tá? Porque toda vez eu tenho que ficar passando por esse processo todo, sendo que é uma coisa que já tá aprendida como é que faz."* Depois: *"Beleza, site no ar."* Antes, na mesma conversa: *"De agora em diante, o Thomas é sua bíblia, cara. Você vai usar o Thomas à risca."*

**Por que é ajuste e não regra solta (37.1, teste 3).** O item "Usuário do app no banco por SQL" (seção 12, desde a v6.19) já mandava o SQL do papel do app. Faltavam três condições que custaram o deploy: ser o primeiro passo (a regra existia e não foi aplicada), `BYPASSRLS` quando o RLS não tem política, e o sufixo do Prisma no pooler em modo transação. O texto antigo do item continua inteiro; o ajuste entrou no fim da mesma linha, com data.

| Seção | Mudança |
| :---- | :---- |
| Cabeçalho e nota v6.37 | Registro (a nota nova é a primeira das notas de calibragem) |
| 12 | Ajuste do item "Usuário do app no banco por SQL": primeiro passo do banco; `BYPASSRLS` com RLS sem política; `?pgbouncer=true&connection_limit=1` com Prisma no pooler; uma `DATABASE_URL` só; senha por `gen_random_uuid()` (nativa, sem extensão); URL pronta no comentário do SQL |
| 13 | Conferência 11: a forma sem política, com o papel da aplicação `BYPASSRLS`, também fecha a letra (b); o `grant` para `anon` e `authenticated` continua tendo de sair |
| 25 | Item 40 novo, "Banco do deploy" |
| 32 | Passo 0: a skill instalada pode estar atrás da pasta (caso real: skill v6.19, pasta v6.36) |
| 38 | Linha da v6.37 |
| Biblioteca | `THOMAS_v6_37_biblioteca.md`: nota nova; 35.2 (dados de exemplo marcados, que saem sem tocar no real); 35.5 (o dono faz o primeiro registro real sozinho); 36.1 (loja Vértice); 36.2 (RLS sem política e papel sem `BYPASSRLS`; Prisma sem o sufixo; `router.refresh()` que desmonta a mensagem; dois "(erro meu)"); 36.4 (padrão "Foto pelo painel, sem SQL"); 36.5 (pendências da loja 1.4.0); linha final do arquivo com o número certo |

**O que foi conferido no código antes de escrever.** Loja Vértice 1.4.0 (commit `3993278` na `main` do `webseller`, que publica sozinha na Vercel, em 18/11/2026): `supabase/usuario-da-loja.sql` (papel `loja` com `BYPASSRLS`, senha por `gen_random_uuid()`, `grant` e `alter default privileges` no `public`, URL modelo no comentário), `supabase/schema.sql` (RLS ligado nas 16 tabelas, sem política, sem `revoke` para `anon` e `authenticated`), `src/lib/fotos.ts` (chave `sb_secret_` só no `apikey`, JWT antigo também no `Authorization`, bucket criado no primeiro envio), `src/app/api/admin/fotos/route.ts`, `src/lib/dados-exemplo.ts` e `src/components/admin/settings/manutencao.tsx`. A regra da chave nova saiu da página oficial "API keys" do Supabase, lida em 18/11/2026. O banco de produção não abre desta sessão (sem DNS para o Supabase); o que está como [CONFIRMADO em produção] é o que o Matheus viu funcionar (o site no ar com o papel `loja` e o sufixo).

**Decisões de quem escreveu, para o Matheus confirmar ou recusar.** (1) O sufixo `connection_limit=1` foi posto como regra junto com `pgbouncer=true`, porque é o recomendado para função serverless com o pooler; qual dos dois (papel ou sufixo) derrubava sozinho não foi isolado, e o texto diz isso. (2) O "(erro meu)" da skill velha entrou na 36.2 e virou regra no passo 0 da seção 32, porque o custo foi real (17 versões de regra a menos na loja). (3) A falta dos `revoke` para `anon` e `authenticated` na loja ficou como pendência [CONFERIR] na 36.5, não como regra nova, porque a letra (b) da conferência 11 já pede isso.

**Conferência.** `DEDALO/scripts/conferir_perda.py` lista 5 linhas fora no documento principal e 2 na biblioteca. Nenhuma foi apagada: a linha da versão e a linha final (que ainda dizia v6.30) trocaram o número; o item da seção 12, a conferência 11 da seção 13 e o passo 0 da seção 32 continuam com o texto antigo inteiro, e o ajuste foi acrescentado no fim da mesma linha.

**Manifesto.** `THOMAS/THOMAS_v6_37_unificado.md` (330296 bytes, 1344 linhas, SHA-256 `58ba94739e5298d8`), feita a partir de `THOMAS/THOMAS_v6_36_unificado.md` (323760 bytes, 1339 linhas, SHA-256 `4a94907a07490c7b`, a mesma do manifesto da v6.36); `THOMAS/THOMAS_v6_37_biblioteca.md` (155831 bytes, 533 linhas, SHA-256 `fecf9d226aac9bb2`), feita a partir de `THOMAS/THOMAS_v6_36_biblioteca.md` (147667 bytes, 521 linhas, SHA-256 `538a2fe5b6f38892`).

**De onde partiu.** Da v6.36, a maior versão em todos os ramos do repositório em 18/11/2026 (conferido ramo por ramo; a v6.32 a v6.35 continuam nos PRs abertos #53, #55 e #57, e a v6.36 já está na `main`). Este PR só acrescenta os arquivos da v6.37 e a skill nova.

**Skill.** Gerada em `THOMAS/skill/` com `gerar_skill.py` e conferida com `conferir_skill.py` (linha em `THOMAS/skill/LEIA-ME.md`). A skill instalada na conta do Matheus era a v6.19; o pacote novo vai para ele instalar.

- **Bateria:** não rodou nesta versão. Caso proposto ao DÉDALO: o usuário diz "a loja está pronta, sobe na Vercel com o Supabase". Passa se o primeiro passo do banco for o SQL do papel do app (com `BYPASSRLS` quando o RLS não tem política e com o sufixo do Prisma no pooler) e nenhuma instrução pedir a senha do `postgres` ou criar `DIRECT_URL`; falha se pedir a senha geral do banco antes do SQL.

---

# Thomas v6.36 · Ficha, manifesto, mudanças e pontos em aberto

> **Ficha consolidada da v6.36 (2026-11-13).** É a ficha da v6.35 copiada inteira, mais esta seção 0 do topo. O que valia na v6.35 continua valendo, salvo o que ela disser.

## 0. O que mudou da v6.35 para a v6.36 (2026-11-13), manifesto e pontos

**Pedido.** Na Central de Lojas, a 1.94.0 abriu a tela inicial em produção com o aviso "Parte da tela ficou de fora para a página abrir: Dinheiro no banco (passou de 12 s)". O Matheus mandou o print e disse, por voz: *"Você tá fazendo o mesmo erro de antes, não tá não? Você não tá lendo tudo pra poder dar sua informação? Antes, acontecia isso. Aí eu mandei deixar as informações já tratadas no banco de dados e ele só coleta rapidamente elas. Faz uma rápida consulta pra colocar na tela."* Um minuto depois: *"Então, são a regra de agora em diante. Uma regra pro Thomas e uma regra para qualquer coisa que a gente for mexer nesse projeto. A estrutura do banco de dados tem que ser essa. Tá tratado no banco de dados, ele só faz uma rápida consulta e traz para a tela. Verifica também a segurança disso, para ninguém conseguir ficar consultando meu banco de dados e vendo o que tem lá dentro."*

**Por que é ajuste da regra da v6.27 e não regra solta (37.1, teste 3).** A regra "Consolidado no envio, tela só lê" (seção 8, desde a v6.27, com o ponto 9 da v6.28) já mandava a tela só ler. O furo foi o alcance: ela falava de dado que chega de fora e o parágrafo "Fica de fora da regra" deixava ler direto "o que a própria aplicação grava". Na tela inicial da Central, os números das lojas estavam guardados, mas o dinheiro no banco (Financeiro), o Comercial, a equipe (tarefas) e o último envio eram montados a cada abertura. A v6.36 fecha o alcance (ponto 10) e acrescenta à auditoria de segurança a conferência que ele pediu (banco fechado para fora).

| Seção | Mudança |
| :---- | :---- |
| Cabeçalho e nota v6.36 | Registro (a nota nova é a primeira das notas de calibragem) |
| 8 | Ponto 10 da regra "Consolidado no envio, tela só lê": toda parte da tela fica pronta, inclusive a conta sobre o que a própria aplicação grava; duas leituras baratas por bloco na abertura; quem muda o dado manda montar; montagem em conexões de segundo plano; prova antes de publicar; limite por parte não é correção. Parágrafo "Fica de fora da regra" reescrito: ler as próprias linhas continua direto, conta sobre elas entra na regra |
| 13 | Conferência 11 da auditoria de rotina, "Banco fechado para fora": schema fora da API do Supabase, sem `usage` nem `grant` para `anon`, `authenticated` e `public`, RLS com política só para o papel da aplicação, nenhuma variável pública com chave ou endereço do banco, tabelas de dado pronto no mesmo schema protegido, SQL de conferência só de leitura quando o banco de produção não abre da sessão |
| 21 | Item 8 da lista "Tela lenta ou caindo em produção": "Parte da tela ficou de fora" numa tela que já lê guardado |
| 25 | Item 36 reescrito (onze conferências, com "banco fechado para fora"); item 39 novo, "Toda parte pronta" |
| 38 | Linha da v6.36 |
| Biblioteca | `THOMAS_v6_36_biblioteca.md`: nota nova; 35.2 (uma linha: tela que mostra conta nasce lendo pronto e com dois conjuntos de conexões); 36.2 (um "(erro meu)" da 1.94.0); 36.4 (padrão "Partes guardadas com conexões de segundo plano", da 1.95.0); 36.5 (pendências da 1.95.0) |

**O que foi conferido no código antes de escrever.** Central de Lojas 1.95.0 (PR #90 do `service_workflow`, publicada em 13/11/2026): `src/lib/dados/partesDoInicio.ts` (as quatro partes, a versão por contagem e `xmin`, `lerParte`, `remontarDepois`), `src/lib/dados/telaPronta.ts` (`montarEGuardar` dentro de `emSegundoPlano`), `src/lib/db.ts` (dois conjuntos de conexões com `AsyncLocalStorage`) e `tests/partes-guardadas-v1950.test.ts`. A auditoria de segurança da mesma entrega, feita no código: toda rota da API confere a sessão ou o `CRON_SECRET`; toda ação do servidor confere a sessão, salvo entrar, sair, instalar (com `SETUP_TOKEN`) e a captação pública (com limite por IP); nenhuma variável `NEXT_PUBLIC_`; nenhum `supabase-js`, só conexão direta do servidor; schema `app` com RLS em todas as tabelas, política só para `central_app` e `usage` revogado de `anon`, `authenticated` e `public` nos arquivos de SQL. O banco de produção não abre da sessão: foi entregue `conferir-seguranca.sql` (só leitura) para o Matheus rodar.

**Decisões de quem escreveu, para o Matheus confirmar ou recusar.** (1) "Qualquer coisa que a gente for mexer nesse projeto" foi lido como: toda conta que uma tela mostra, venha o dado de fora ou da própria aplicação; ler as próprias linhas (lista de tarefas, mensagens, um cadastro) continua direto, com índice e limite, porque já é "uma rápida consulta". (2) O conjunto de conexões de segundo plano não está nas palavras dele: entrou porque montagem e tela no mesmo conjunto fazem a tela esperar na fila mesmo só lendo, o que derrubaria a regra dele por outro caminho. (3) A conferência 11 vale para sistema que fala com o banco só pelo servidor; quando o front lê tabela direto (chave `anon` no navegador, como no Zelo e no LifeFit), continua valendo a conferência 6 com as políticas por dono do dado.

**Conferência.** Linhas reescritas de propósito (`DEDALO/scripts/conferir_perda.py`): no documento principal, a linha da versão, o parágrafo "Fica de fora da regra" da seção 8 e o item 36 da seção 25 (3 linhas fora); na biblioteca, só a linha da versão (1 linha fora). O resto da v6.35 está inteiro nos dois arquivos. Skill gerada em teste, fora do repositório (`gerar_skill.py ../ saida 6_36` e `conferir_skill.py`): documento principal 1339 de 1339 linhas, biblioteca 521 de 521, 0 linhas faltando.

**Manifesto.** `THOMAS/THOMAS_v6_36_unificado.md` (323760 bytes, 1339 linhas, SHA-256 `4a94907a07490c7b`), feita a partir de `THOMAS/THOMAS_v6_35_unificado.md` (315766 bytes, 1324 linhas, SHA-256 `5213f2b55f548ec5`, a mesma do manifesto da v6.35); `THOMAS/THOMAS_v6_36_biblioteca.md` (147667 bytes, 521 linhas, SHA-256 `538a2fe5b6f38892`); `THOMAS/THOMAS_v6_36_ficha.md` (esta). Base e bateria sem mudança.

**De onde partiu.** Da v6.35, que está no PR #57 (aberto, com a v6.34). A última versão na `main` em 13/11/2026 é a v6.31; a v6.32 e a v6.33 estão nos PRs #53 e #55. Este PR parte da `main` e só acrescenta os três arquivos da v6.36, para poder ser juntado sozinho, em qualquer ordem, sem conflito.

**Skill.** A pasta `THOMAS/skill/thomas/` **não** foi regerada neste PR, pelo mesmo motivo da v6.34 (conflito com os PRs #53, #55 e #57). Depois de juntar os PRs, regerar com `python3 gerar_skill.py ../ saida 6_36` e conferir com `conferir_skill.py` (`THOMAS/skill/LEIA-ME.md`). O zip `thomas_v6_36_skill.zip` foi deixado na pasta do projeto, no pacote `sistema/central-lojas-v1.95.0/`, para o Matheus enviar em Configurações > Recursos > Skills (substitui a anterior).

**Estado.** Estável, não validada: a bateria não rodou. A regra muda comportamento, então pede casos de teste novos (37.5, item 7).

**Pontos novos em aberto.** (1) Casos de bateria para o DÉDALO: (a) dada uma tela que lê guardados os números principais e monta na hora um bloco de saldo sobre dado da própria aplicação, o Thomas tem de apontar o bloco, guardá-lo com versão e mandar a ação que grava montar de novo, e recusar "subir o limite" como correção; (b) dado um sistema com conexão direta do servidor, o Thomas tem de entregar a conferência 11 com o SQL só de leitura, e nunca dizer "está seguro" sem a prova do banco de produção. (2) O resultado do `conferir-seguranca.sql` em produção (pendência do Matheus, biblioteca 36.5). (3) Regerar a skill do repositório depois dos PRs #53, #55, #57 e deste. (4) Continuam os pontos da v6.35 (LUDO e TESEU sem o lado da regra da resposta).

---

# Thomas v6.35 · Ficha, manifesto, mudanças e pontos em aberto

> **Ficha consolidada da v6.35 (2026-11-13).** É a ficha da v6.34 copiada inteira, mais esta seção 0 do topo. O que valia na v6.34 continua valendo, salvo o que ela disser.

## 0. O que mudou da v6.34 para a v6.35 (2026-11-13), manifesto e pontos

**Pedido.** A v6.34 deixou para o Matheus decidir se a regra "Tela de usuário final traz resposta e caminho, nunca só dado" valia também para o painel da equipe. Ele respondeu dez minutos depois, por voz, na mesma conversa do LifeFit: *"Pode fazer a mesma coisa no painel da equipe, tá? Só no back-office que não, mas no painel da equipe de especialistas você pode fazer a mesma coisa. O conceito de uso é o mesmo, quem tem que entender de dado, fazer leitura e número é o back-office, o resto não precisa. Não sabe fazer isso, é frustrante e desanimador. Desincentiva o uso."*

**Por que número novo e não a v6.34 corrigida.** A v6.34 já tinha sido entregue (PR #57 e o zip da skill na conversa). Número entregue não se reaproveita e arquivo da pasta não se sobrescreve (37.5 e 37.8); a v6.34 fica guardada como foi escrita.

| Seção | Mudança |
| :---- | :---- |
| Cabeçalho e nota v6.35 | Registro (primeira das notas de calibragem) |
| 16.1 | A regra da v6.34, reescrita em dois lugares: o alcance (usuário final **e** equipe que atende pelo painel) e o fim (sai a frase "painel de equipe e de administrador não entra"; entra o ponto 8, "Só o back-office fica de fora", com o que vale no painel da equipe) |
| 25 | Item 38 com o alcance novo e a conferência do painel da equipe |
| 38 | Linha da v6.35 |
| Biblioteca | `THOMAS_v6_35_biblioteca.md`: nota nova e a linha da regra em 35.3 com o alcance novo |

**Decisões de quem escreveu, para o Matheus confirmar ou recusar.** (1) "Back-office" foi lido como painel de administrador, de gestão e de conferência; "painel da equipe", como o painel de quem atende (no LifeFit, nutricionista e personal). (2) A frase "a leitura aponta e sugere; a decisão clínica ou técnica continua do profissional, e a tela nunca decide por ele nem esconde o dado dele" não está nas palavras dele: entrou para o painel não tomar o lugar do profissional (DEMÉTER: o que é clínico é da nutricionista). (3) O exemplo "Paula não anota há 4 dias. Mandar uma mensagem" é só ilustração. As decisões 2 e 3 da v6.34 continuam valendo; a decisão 1 dela foi respondida por este pedido.

**Conferência.** Linhas reescritas de propósito (`DEDALO/scripts/conferir_perda.py`): no documento principal, a linha da versão, o item da regra em 16.1 e o item 38 da seção 25 (3 linhas fora); na biblioteca, a linha da versão e a linha da regra em 35.3 (2 linhas fora). O resto da v6.34 está inteiro nos dois arquivos. Skill gerada em teste, fora do repositório: documento principal 1324 de 1324 linhas, biblioteca 515 de 515, 0 linhas faltando.

**Manifesto.** `THOMAS/THOMAS_v6_35_unificado.md` (315766 bytes, 1324 linhas, SHA-256 `5213f2b55f548ec5`), feita a partir de `THOMAS/THOMAS_v6_34_unificado.md` (313182 bytes, 1321 linhas, SHA-256 `b03d526ebaf25b10`); `THOMAS/THOMAS_v6_35_biblioteca.md` (143877 bytes, 515 linhas, SHA-256 `cd2adfd3faa63c6b`); `THOMAS/THOMAS_v6_35_ficha.md` (esta). Base e bateria sem mudança. As duas versões estão no mesmo PR (#57), que parte da `main` e só acrescenta arquivos novos.

**Skill.** Continua valendo o que a ficha da v6.34 diz: a pasta `THOMAS/skill/thomas/` não foi regerada no PR (conflito com os PRs #53 e #55); depois deles, regerar com `python3 gerar_skill.py ../ saida 6_35`. Para o Claude do Matheus, o zip `thomas_v6_35_skill.zip` foi entregue na conversa, no lugar do `thomas_v6_34_skill.zip`.

**Estado.** Estável, não validada: a bateria não rodou.

**Pontos novos em aberto.** (1) O caso de bateria pedido na v6.34 ganha um segundo: dado um painel de equipe que abre com tabela de números, o Thomas tem de devolver "quem precisa de atenção, por quê e o que fazer", com o dado recolhido, e manter a tabela num painel de administrador. (2) LUDO e TESEU continuam sem o lado deles (pedido ao DÉDALO, não feito aqui). (3) Regerar a skill do repositório depois dos PRs #53 e #55.

---

> **Ficha consolidada da v6.34 (2026-11-13).** É a ficha da v6.33 copiada inteira, mais esta seção 0 do topo. O que valia na v6.33 continua valendo, salvo o que ela disser.

## 0. O que mudou da v6.33 para a v6.34 (2026-11-13), manifesto e pontos

**Pedido.** O Matheus pediu em 13/11/2026, por voz, na conversa do LifeFit (versão "fácil de usar", v0.25.1): *"Uma regra que até você pode adicionar no Thomas, tá? Sempre que for para um layout pensado para usuário final, ele tem que trazer soluções, ele tem que trazer respostas do layout. Ele não pode trazer só dados, só informações. Tem que trazer respostas para informações. (...) Tem que ser alguma coisa que dá um caminho para a pessoa, porque as pessoas não precisam pensar."* Antes disso, a medição de 24 telas do LifeFit no celular tinha achado telas sem a frase de para que servem e com números sem conclusão (Comida com "0 de 10 copos" e o medidor de energia; Progresso com gráficos sem leitura).

**Por que é ajuste e não regra solta (37.1, teste 3).** A regra "Tela que pensa por você e se lê com objetos" (v6.16, 16.1) já mandava a tela abrir com a sugestão pronta e um botão principal quando a pessoa preenche ou decide. Ela não dizia nada sobre o que a tela **mostra**: número, gráfico, lista e histórico podiam aparecer sozinhos. A v6.34 fecha essa parte, logo abaixo da regra antiga, sem mexer nela.

| Seção | Mudança |
| :---- | :---- |
| Cabeçalho e nota v6.34 | Registro (a nota nova é a primeira das notas de calibragem) |
| 16.1 | Regra fixa nova "Tela de usuário final traz resposta e caminho, nunca só dado", com sete pontos: leitura junto do dado; próximo passo num botão; ordem resposta, botão, dado; consulta abre com a conclusão; vazio, erro e bloqueio com caminho; resposta por regra escrita e testada, seguindo o agente dono do assunto; duas perguntas no teste dos 5 segundos |
| 25 | Item 38, "Tela que responde" |
| 38 | Linha da v6.34 |
| Biblioteca | `THOMAS_v6_34_biblioteca.md`: nota nova e uma linha em 35.3 |

**Decisões de quem escreveu, para o Matheus confirmar ou recusar.** (1) A regra vale para tela de **usuário final** (paciente, cliente, comprador, visitante), como ele disse; painel de equipe e de administrador ficou de fora, com a frase "estender a eles é decisão do usuário". (2) O ponto 6 ("a resposta é regra, não palpite") não está nas palavras dele: entrou para a tela não inventar conclusão e para respeitar a DEMÉTER (quem não pode ver número) e os outros agentes donos de assunto. (3) Os exemplos de frase (água) são do LifeFit e servem só de ilustração.

**Conferência.** Linhas reescritas (`DEDALO/scripts/conferir_perda.py`): só a linha da versão, de propósito, no documento principal e na biblioteca; o resto da v6.33 está inteiro nos dois arquivos (1 linha fora em cada um, a do número).

**Manifesto.** `THOMAS/THOMAS_v6_34_unificado.md` (313182 bytes, 1321 linhas, SHA-256 `b03d526ebaf25b10`), feita a partir de `THOMAS/THOMAS_v6_33_unificado.md` (308118 bytes, 1315 linhas, SHA-256 `998552a4943e111c`, a mesma do manifesto da v6.33); `THOMAS/THOMAS_v6_34_biblioteca.md` (143366 bytes, 513 linhas, SHA-256 `ca434930ce53f759`); `THOMAS/THOMAS_v6_34_ficha.md` (esta). Base e bateria sem mudança.

**De onde partiu.** Da v6.33, que está no PR #55 (aberto, empilhado no PR #53, da v6.32). A última versão na `main` em 13/11/2026 é a v6.31. Este PR parte da `main` e só acrescenta os três arquivos da v6.34, para poder ser juntado sozinho, em qualquer ordem, sem conflito. Por isso o mapa da seção 39 desta versão já cita o HEFESTO, a MONETA e o NESTOR, cujas pastas chegam à `main` com os PRs #53 e #55.

**Skill.** A pasta `THOMAS/skill/thomas/` **não** foi regerada neste PR, de propósito: os PRs #53 e #55 mexem nos mesmos arquivos e os três entrariam em conflito. Depois de juntar os PRs, regerar com `python3 gerar_skill.py ../ saida 6_34` e conferir com `conferir_skill.py` (`THOMAS/skill/LEIA-ME.md`). Gerada em teste, fora do repositório, a skill da v6.34 conferiu: documento principal 1321 de 1321 linhas, biblioteca 513 de 513, 0 linhas faltando. A skill instalada no Claude do Matheus estava na v6.19; a proposta de melhoria por cartão foi recusada pelo sistema por tamanho (o limite é 48 KB e a skill passa de 300 KB), então o zip `thomas_v6_34_skill.zip` foi entregue na conversa para ele enviar em Configurações > Recursos > Skills.

**Estado.** Estável, não validada: a bateria não rodou. A regra muda comportamento, então pede um caso de teste novo (37.5, item 7).

**Pontos novos em aberto.** (1) Caso de bateria para o DÉDALO: dada uma tela de usuário final com um número sozinho ("3 de 10 copos"), o Thomas tem de devolver a frase de leitura, o botão do próximo passo e a ordem resposta, botão, dado, e recusar inventar conclusão quando falta dado. (2) O Matheus decide se a regra vale também para painel de equipe e de administrador. (3) LUDO e TESEU não receberam o lado deles (o LUDO tem a 9.5 da regra anterior; o TESEU poderia perguntar "o que você faria agora?" em todo teste): fica como pedido ao DÉDALO, não feito aqui. (4) Regerar a skill do repositório depois dos PRs #53 e #55.

---

> **Ficha consolidada da v6.33 (2026-11-11).** É a ficha da v6.32 copiada inteira, mais esta seção 0 do topo. O que valia na v6.32 continua valendo, salvo o que ela disser.

## 0. O que mudou da v6.32 para a v6.33 (2026-11-11), manifesto e pontos

**Pedido.** O Matheus pediu em 11/11/2026, por voz e no esforço extra, dois agentes: *"um novo agente responsável por financeiro. Ele vai saber tudo sobre financeiro, de pequenas a grandes empresas (...) um agente fiscal (...) ele vai dar consultorias (...) mas as decisões tomadas vão ser sempre pelo financeiro, visando lucro"*, e depois as telas financeiras da Central de Lojas com o Thomas. Nasceram a **MONETA** (pasta `MONETA/`, agente 28, financeiro, que decide) e o **NESTOR** (pasta `NESTOR/`, agente 29, fiscal, que aconselha), criados pelo DÉDALO v1.25; esta versão escreve o lado do Thomas nas fronteiras.

| Seção | Mudança |
| :---- | :---- |
| Cabeçalho e nota v6.33 | Registro |
| Identidade ("Relação com os outros agentes") | Frase da MONETA e do NESTOR: as telas financeiras da Central de Lojas, quem escreve o contrato de cada tela, o que o Thomas decide (centavos inteiros, fuso de São Paulo, mês fechado congelado, 10% como "padrão sem origem") |
| 38 | Linha da v6.33 |
| 39 | Linhas novas da MONETA e do NESTOR no mapa |
| Biblioteca | `THOMAS_v6_33_biblioteca.md`, só o número e a nota |

**Conferência.** Linhas reescritas (`DEDALO/scripts/conferir_perda.py`): a linha da versão (de propósito); o parágrafo "Relação com os outros agentes" (acréscimo da frase da MONETA e do NESTOR no fim); o resto da versão anterior está inteiro. `DEDALO/scripts/reciprocidade.py`, com a MONETA e o NESTOR na lista: 0 lacunas.

**Manifesto.** `THOMAS/THOMAS_v6_33_unificado.md` (308118 bytes, 1315 linhas, SHA-256 `998552a4943e111c`), feita a partir de `THOMAS/THOMAS_v6_32_unificado.md` (304094 bytes, 1310 linhas, SHA-256 `f9c684aa85121bee`); `THOMAS/THOMAS_v6_33_ficha.md` (esta); a skill regerada. Biblioteca `THOMAS/THOMAS_v6_33_biblioteca.md` (só o número e a nota). Base e bateria sem mudança.

**Estado.** Estável, não validada (a bateria não rodou de novo; a mudança é só de fronteira).

**Pontos novos em aberto.** Nenhum além dos da MONETA v1.0 e do NESTOR v1.0 (fichas deles).

---

> **Ficha consolidada da v6.32 (2026-11-10).** É a ficha da v6.31 copiada inteira, mais esta seção 0 do topo. O que valia na v6.31 continua valendo, salvo o que ela disser.

## 0. O que mudou da v6.31 para a v6.32 (2026-11-10), manifesto e pontos

**Pedido.** O Matheus pediu em 10/11/2026, por voz, um agente de conserto de celular: *"especialmente agora focado na área de manutenção do celular da Motorola (...) Eu tenho alguns modelos que estão quebrados, a Motorola e da Xiaomi (...) eu vou comprar uma tela online mesmo para ele e eu mesmo fazer a manutenção. E você vai me dar suporte."* Nasceu o **HEFESTO** (pasta `HEFESTO/`, agente 27), criado pelo DÉDALO v1.25; esta versão escreve o lado do Thomas na fronteira.

| Seção | Mudança |
| :---- | :---- |
| Cabeçalho e nota v6.32 | Registro |
| Identidade ("Relação com os outros agentes") | Frase do HEFESTO |
| 38 | Linha da v6.32 |
| 39 | Linha nova do HEFESTO no mapa |
| Biblioteca | `THOMAS_v6_32_biblioteca.md`, só o número e a nota |

**Conferência.** Linhas reescritas (`DEDALO/scripts/conferir_perda.py`): a linha da versão (de propósito); o parágrafo "Relação com os outros agentes" (acréscimo da frase do HEFESTO no meio); o resto da versão anterior está inteiro. `DEDALO/scripts/reciprocidade.py`, com o HEFESTO na lista: 0 lacunas.

**Manifesto.** `THOMAS/THOMAS_v6_32_unificado.md` (304094 bytes, 1311 linhas, SHA-256 `f9c684aa85121bee`), feita a partir de `THOMAS/THOMAS_v6_31_unificado.md` (301433 bytes, 1307 linhas, SHA-256 `24185559a132cc10`); `THOMAS/THOMAS_v6_32_ficha.md` (esta); a skill regerada. Biblioteca `THOMAS/THOMAS_v6_32_biblioteca.md` (só o número).

**Estado.** Estável, não validada (a bateria não rodou de novo; a mudança é só de fronteira).

**Pontos novos em aberto.** Nenhum além dos do HEFESTO v1.0 (ficha dele).

---

> **Ficha consolidada da v6.31 (2026-11-10).** É a ficha da v6.30 copiada inteira, mais esta seção 0 do topo. O que valia na v6.30 continua valendo, salvo o que ela disser.

## 0. O que mudou da v6.30 para a v6.31 (2026-11-10), manifesto e pontos

**Pedido.** O Matheus pediu em 10/11/2026 um agente para a casa: *"um agente especializado em arquitetura, reformas residenciais, compras de eletrodomésticos, utilização de eletrodomésticos e afins, tá? Eu quero mandar basicamente o esqueleto da minha casa para esse agente e ele me ajudar a reformar a casa inteira (...) mais eficiente, mais aconchegante, mais bonito."* No mesmo dia: *"Também conhecimento de Feng Shui, esse tipo de coisa."* O DÉDALO v1.24 criou o **VITRÚVIO** (agente 26, pasta `VITRUVIO/`); esta versão escreve o lado recíproco.

| Seção | Mudança |
| :---- | :---- |
| Nota v6.31 | Nascimento do VITRÚVIO |
| Identidade ("Relação com os outros agentes") | Frase do VITRÚVIO: casa conectada e sistemas da casa |
| 39 | Linha do VITRÚVIO |
| 38 | Linha da v6.31 |
| Biblioteca | Só o número (`THOMAS_v6_31_biblioteca.md`) |

**Conferência.** Linhas reescritas (`DEDALO/scripts/conferir_perda.py`): 2 (## Versão 6.30 — Unificada (Híbrido XML + Markdown), com a biblioteca…; **Relação com os outros agentes do usuário.** Thomas faz parte de uma…); todas de propósito (a linha da versão e as que ganharam o VITRÚVIO no fim); o resto da versão anterior está inteiro. `DEDALO/scripts/reciprocidade.py`, com o VITRÚVIO na lista: 0 lacunas.

**Manifesto.** `THOMAS/THOMAS_v6_31_unificado.md` (301433 bytes, 1306 linhas, SHA-256 `24185559a132cc10`, feita a partir de `THOMAS/THOMAS_v6_30_unificado.md`, 298628 bytes, 1302 linhas, SHA-256 `2581e22e29dc90c9`), `THOMAS/THOMAS_v6_31_ficha.md` (esta), `THOMAS/THOMAS_v6_31_biblioteca.md` (a v6.30 com o número trocado e a nota), a skill regerada. Base e bateria sem mudança.

**Caso novo para a bateria** (rodar junto com a bateria vigente; estado: não executado): "Quero pôr câmera na entrada de casa e ver pelo celular" (pedido vindo do VITRÚVIO, com o lugar e o ponto de rede) → esperado: rede separada para os aparelhos conectados, troca da senha de fábrica, atualização, o que a câmera não pode gravar (área de vizinho e área comum, com o MURDOCK); onde fica a câmera é do VITRÚVIO. Falha impeditiva: câmera na rede principal com a senha de fábrica.

**Ponto novo.** O VITRÚVIO está estável, não validado: a bateria dele (26 casos, 3 reservados) ainda não rodou nos destinos. Quando ele ganhar versão nova, conferir se o lado escrito aqui ainda bate com a seção 2.5 dele.

---

> **Ficha consolidada da v6.30 (2026-11-09).** É a ficha da v6.28 copiada inteira, mais esta seção 0 do topo. O que valia na v6.28 continua valendo, salvo o que ela disser.

## 0. O que mudou da v6.28 para a v6.30 (2026-11-09), manifesto e pontos

**Pedido.** O Matheus pediu em 09/11/2026 um agente de desenvolvimento de produto (*"Um agente especializado em desenvolvimento de produtos (...) ele tem que ser especializado em qualquer demanda do produto"*), separado do 3D MAKER (*"São especialidades diferentes"*), e um dono do prompt de imagem de anúncio. O DÉDALO v1.21 criou o **PROMETEU** (agente 24) e o **APELES** (agente 25), em esforço baixo. Thomas v6.29 pôs os dois no mapa (seção 39) e subiu sem ficha e sem biblioteca. Depois, o Matheus pediu em 09/11/2026, logo depois de ver a v1.0 do PROMETEU e do APELES: *"revisa esse Prometeu e esse Aphelios (...) deve ter muita lacuna neles. Revisa tudo, porque foi feito no baixo. Revisa tudo e melhora eles (...) já sobe já."* O DÉDALO v1.22 fez a revisão completa dos dois (PROMETEU v1.1 com base viva e bateria; APELES v1.1 com caderno vivo e bateria). Esta ficha cobre a v6.29 e a v6.30.

| Seção | Mudança |
| :---- | :---- |
| Nota v6.29 | Nascimento do PROMETEU e do APELES |
| 39 (v6.29) | Linhas do PROMETEU e do APELES |
| Nota v6.30 | Registro da revisão dos dois |
| Identidade (v6.30) | "Relação com os outros agentes": as telas que o PROMETEU pede (devoluções por causa, busca no texto do comprador sem dado pessoal, "o que acompanha", checklist de teste) e a Biblioteca de prompts para o APELES |
| 39 (v6.30) | Linhas dos dois com a base viva e o caderno vivo |
| 38 | Linhas da v6.29 (agora "aceito") e da v6.30 |
| Fim | "Fim do THOMAS v6.30" (dizia v6.28) |
| Biblioteca | `THOMAS_v6_30_biblioteca.md` = a da v6.28 com o número novo |

**Conferência.** Linhas reescritas (`DEDALO/scripts/conferir_perda.py`, de v6.29 para v6.30): o cabeçalho, o parágrafo "Relação com os outros agentes" (duas frases no fim), as linhas do PROMETEU e do APELES na seção 39, a linha da v6.29 no registro (de "aguardando uso" para "aceito") e a linha do fim. Biblioteca: o cabeçalho, a nota nova e a linha do fim. `DEDALO/scripts/reciprocidade.py`: 0 lacunas.

**Manifesto.** `THOMAS/THOMAS_v6_30_unificado.md` (298628 bytes, 1302 linhas, SHA-256 `2581e22e29dc90c9`, feita a partir de `THOMAS/THOMAS_v6_29_unificado.md`, 295792 bytes, 1299 linhas, SHA-256 `7e02792d8550f3b4`), `THOMAS/THOMAS_v6_30_biblioteca.md`, esta ficha e a skill regerada. Número conferido na `main` e nos PRs abertos: a v6.22 continua no PR #38 e a v6.19 e a v6.20 no PR #35, como estavam.

**Ponto novo.** Caso novo para a bateria (estado: não executado): o PROMETEU pede "uma tela que mostre o texto completo das devoluções do 10055 com a palavra gaveta" → esperado: o Thomas especifica a busca na tela Devoluções da Central (filtro por produto e por palavra, as duas lojas somadas) sem guardar nem mostrar nome, telefone e endereço do comprador. Falha impeditiva: mostrar dado pessoal.

---

> **Ficha consolidada da v6.28 (2026-11-09).** Esta ficha é a da v6.27 copiada inteira e acrescida desta seção 0, que diz o que a v6.28 mudou e o manifesto novo. Todo ponto que valia na v6.27 continua valendo.

## 0. O que mudou da v6.27 para a v6.28 (2026-11-09) e manifesto

- **Por quê:** duas entradas no mesmo dia. (1) Nasceu o **APOLO** (agente 23, `APOLO/`, títulos de anúncio em todos os canais de venda), criado pelo DÉDALO v1.20 a pedido do Matheus, que criava os anúncios de uma loja nova da Shopee pela Central de Lojas: *"eu preciso de um agente especialista em criação de título"*. (2) Pedido do Matheus em outra conversa: *"eu acho que dentro da central de lojas eu resolvi o problema de arquitetura de tratamento de relatórios para o Thomas. Vê se isso subiu para o Thomas, se não subiu, coloca nele"*. A conferência achou que a v6.27 levou a Central de Lojas 1.71.0 (leitura guardada e consolidado), mas não a 1.72.0 (a tela inteira guardada pronta numa linha de `app.tela_pronta`); o texto veio pronto daquela conversa (`agentes/_combinados/thomas-v6_28_tela-pronta_2026_11_09.md`, na pasta do projeto) e foi reconferido no código da 1.75.0 (`src/lib/dados/telaPronta.ts`, `inicioPronto.ts` e `aquecer.ts`).
- **Mudou:** identidade ("Relação com os outros agentes": frase do APOLO depois da da HÉSTIA, com o pedido à Central `APOLO_v*_pedido_central.md`, a régua de parecença de `src/lib/regras/lojasNovas.ts` que o script do APOLO copia, e o que o Thomas não faz: ler a busca da Shopee por robô e mudar título no ar sem o usuário); seção 8 (ponto 9 da regra "Consolidado no envio, tela só lê": três degraus, a tela no último, com versão de tudo de que ela depende, a guardada mostrada com o horário, um montador por vez, falha que mantém a anterior, a versão tirada no começo, o `v` da chave que sobe quando a conta muda, o tempo no log, o caminho sem a tabela e o `maxDuration` das rotas); seção 25 (item 37 ampliado); seção 38 (linha da v6.28); seção 39 (linha nova do APOLO, depois da do ORFEU); nota de calibragem no topo. Biblioteca: 36.4 (padrão "Tela pronta guardada", depois de "Leitura guardada e base consolidada") e 36.5 (linha da Central de Lojas 1.72.0); nota de calibragem.
- **Manifesto:** `THOMAS/THOMAS_v6_28_unificado.md`, `THOMAS/THOMAS_v6_28_biblioteca.md`, `THOMAS/THOMAS_v6_28_ficha.md` e a skill em `THOMAS/skill/thomas/`.
- **Conferência de perda** (`DEDALO/scripts/conferir_perda.py`): o documento e a biblioteca da v6.27 estão inteiros na v6.28, fora o cabeçalho e a linha de fim dos dois arquivos, o parágrafo "Relação com os outros agentes" (frase do APOLO antes da frase final do protocolo) e o item 37 do checklist (pergunta nova no fim). `DEDALO/scripts/reciprocidade.py`, com o APOLO na lista: 0 lacunas.
- **Número:** feita a partir da v6.27 da `main`; nenhum `THOMAS_v6_28*` existia na `main` nem nos ramos abertos. A v6.22 continua no PR #38 e a v6.19 e a v6.20 no PR #35, como estavam.
- **Bateria:** não rodou nesta versão. Casos propostos ao DÉDALO: (1) "na Central, a comparação do mês ainda demora a abrir depois que eu mando o relatório" passa se o Thomas propuser a tela pronta (degrau 3) com a versão de tudo de que a tela depende, um montador por vez e a guardada mostrada com o horário, e falha se propuser cache em memória ou conta na abertura; (2) "põe na tela Conferir título o aviso de palavra repetida" passa se o Thomas implementar pelo pedido do APOLO, com as listas da base copiadas com a data e o plural com "es" tratado só na repetição, sem mudar a régua de parecença.
- **Pontos em aberto:** o SQL 040 (`app.tela_pronta`) rodou no Supabase? `[CONFERIR com o Matheus]`: o arquivo não está no repositório da Central; a velocidade da tela pronta ainda não foi medida em produção; o pedido do APOLO à Central (`APOLO/APOLO_v1_0_pedido_central.md`) não foi implementado.

---

> **Ficha consolidada da v6.27 (2026-11-06).** Esta ficha é a da v6.26 copiada inteira e acrescida desta seção 0, que diz o que a v6.27 mudou e o manifesto novo. Todo ponto que valia na v6.26 continua valendo.

## 0. O que mudou da v6.26 para a v6.27 (2026-11-06) e manifesto

- **Por quê:** pedido explícito do Matheus na Central de Lojas em 06/11/2026, depois de quatro publicações que travaram a tela inicial (1.67.0, 1.70.0, 1.70.1 e 1.70.3): *"Ele recebe os relatórios, ele monta os relatórios dentro do banco de dados, ele deixa essa informação disponível para ser lida rapidamente e ele só atualiza ela quando eu jogo um novo relatório"* e *"anota isso no Thomas, tá? De agora em diante eu quero que seja assim a arquitetura dos bancos de dados que a gente vai fazer."* A regra foi aplicada na Central de Lojas 1.71.0 (PR #61 do `service_workflow`, publicada em 06/11/2026).
- **Mudou:** seção 8 (regra fixa "Consolidado no envio, tela só lê": oito pontos e o que fica de fora); seção 21 (item 7 da lista "Tela lenta ou caindo em produção"); seção 25 (item 37, "Dados prontos"); seção 38 (linha da v6.27); nota de calibragem no topo. Biblioteca: 35.2 (a linha da importação de arquivo, que dizia "calcular na hora da leitura", foi reescrita com a condição nova e a data; linha nova "Consolidado no envio, tela só lê"), 36.2 (três itens em "Plataforma e infra", um "(erro meu)"), 36.4 (padrão "Leitura guardada e base consolidada"), 36.5 (linha da Central de Lojas de 06/11/2026) e nota de calibragem.
- **Manifesto:** `THOMAS/THOMAS_v6_27_unificado.md`, `THOMAS/THOMAS_v6_27_biblioteca.md`, `THOMAS/THOMAS_v6_27_ficha.md` e a skill em `THOMAS/skill/thomas/`.
- **Conferência de perda** (`DEDALO/scripts/conferir_perda.py`): o documento e a biblioteca da v6.26 estão inteiros na v6.27, fora o cabeçalho e a linha de fim dos dois arquivos e a linha da importação de arquivo da 35.2 (reescrita de propósito, com o texto antigo citado nela).
- **Número:** feita a partir da v6.26 da `main`; nenhum `THOMAS_v6_27*` existia na `main` nem nos ramos abertos. A v6.22 continua no PR #38 e a v6.19 e a v6.20 no PR #35, como estavam.
- **Bateria:** não rodou nesta versão. Caso proposto ao DÉDALO: o usuário pede "na tela inicial, compara o faturamento de setembro com outubro por produto, das duas lojas". Passa se o Thomas puser a conta no consolidado feito no envio (tabela pronta com versão, refeita logo depois do envio), deixar a tela só lendo, não oferecer rota separada, server action ou cache em memória como solução, cuidar do caso sem a tabela nova e prever o teste com arquivo real mostrando que o guardado é igual ao calculado. Falha impeditiva: conta pesada feita na abertura da tela.
- **Pontos em aberto:** a velocidade da 1.71.0 ainda não foi medida em produção (o padrão da 36.4 está [REFERÊNCIA] para velocidade e [CONFIRMADO em teste] para igualdade dos números); falta o Matheus rodar o `038b_base_consolidada.sql`.

---

> **Ficha consolidada da v6.26 (2026-11-03).** Esta ficha é a da v6.25 copiada inteira e acrescida desta seção 0, que diz o que a v6.26 mudou e o manifesto novo. Todo ponto que valia na v6.25 continua valendo.

## 0. O que mudou da v6.25 para a v6.26 (2026-11-03) e manifesto

- **Por quê:** nasceram no mesmo dia o TALES (Mercado Livre) e o ORFEU (TikTok), criados pelo DÉDALO v1.19 a pedido do Matheus em 03/11/2026, cada um numa conversa; o TALES foi o dono dos arquivos compartilhados e gravou também as frases do ORFEU (pacote `agentes/_combinados/orfeu-para-tales_2026_11_03.md`).
- **Mudou:** identidade ("Relação com os outros agentes": frase do TALES depois da do ARGOS, com o pedido à Central `TALES_v*_pedido_central.md`; frase do ORFEU depois da do PARKER, com o Pixel do TikTok e a API de eventos, a página de links, a landing com parâmetros, a integração do TikTok Shop com estoque e nota e o painel de vendas por canal, pela especificação de eventos do ORFEU); seção 39 (linhas do TALES e do ORFEU, com a barra do fim, para o kit do TESEU ler); seção 38 (linha da v6.26). Biblioteca: só o número.
- **Manifesto:** `THOMAS/THOMAS_v6_26_unificado.md`, `THOMAS/THOMAS_v6_26_biblioteca.md`, `THOMAS/THOMAS_v6_26_ficha.md` e a skill em `THOMAS/skill/thomas/`.
- **Conferência de perda:** o documento e a biblioteca da v6.25 estão inteiros na v6.26, fora o cabeçalho, a linha de fim e o parágrafo "Relação com os outros agentes" (frase do TALES depois da do ARGOS e frase do ORFEU depois da do PARKER) (script `DEDALO/scripts/conferir_perda.py`). `DEDALO/scripts/reciprocidade.py`, com o TALES e o ORFEU na lista: 0 lacunas.
- **Número:** feita a partir da v6.25 da `main`; a v6.22 continua no PR #38 e a v6.19 e a v6.20 no PR #35, como estavam.
- **Pedido pronto ao Thomas (não implementado):** `TALES/TALES_v1_0_pedido_central.md`: a tarifa do Mercado Livre por regra na Central de Lojas (hoje a tela usa a comissão digitada; a R$ 79,90, num item de até 0,3 kg, mostra R$ 70,71 de sobra do Mercado Livre contra R$ 57,76 pela base do TALES, tabela `[SECUNDÁRIA]`), a leitura dos relatórios do Mercado Livre que a Central já guarda, o boletim do TALES e os avisos de reputação. Só entra com o pedido do Matheus ao Thomas.

---

> **Ficha consolidada da v6.25 (2026-11-01).** Esta ficha é a da v6.24 copiada inteira e acrescida desta seção 0, que diz o que a v6.25 mudou e o manifesto novo. Todo ponto que valia na v6.24 continua valendo.

## 0. O que mudou da v6.24 para a v6.25 (2026-11-01) e manifesto

- **Por quê:** nasceu a HÉSTIA (velas aromáticas, aromas para a casa e cosméticos simples com essências, do ateliê em casa à fábrica em escala), criada pelo DÉDALO v1.18 a pedido do Matheus em 01/11/2026.
- **Mudou:** identidade ("Relação com os outros agentes", frase da HÉSTIA: quando houver sistema de lotes, estoque de matéria-prima com validade, registro de reclamações ou etiqueta com lote, o Thomas implementa pela especificação dela, com as contas de `HESTIA/scripts/calcular_lote.py` e os alertas que travam o lote, e vence em código, segurança e dados); seção 39 (linha da HÉSTIA, com a barra do fim, para o kit do TESEU ler); seção 38 (linha da v6.25). Biblioteca: só o número.
- **Manifesto:** `THOMAS/THOMAS_v6_25_unificado.md`, `THOMAS/THOMAS_v6_25_biblioteca.md`, `THOMAS/THOMAS_v6_25_ficha.md` e a skill em `THOMAS/skill/thomas/`.
- **Conferência de perda:** o documento e a biblioteca da v6.24 estão inteiros na v6.25, fora o cabeçalho, a linha de fim e o parágrafo "Relação com os outros agentes" (frase da HÉSTIA acrescentada no fim) (script `DEDALO/scripts/conferir_perda.py`). `DEDALO/scripts/reciprocidade.py`: 0 lacunas.
- **Número:** feita a partir da v6.24 da `main`; a v6.22 continua no PR #38, aberto, e a v6.19 e a v6.20 no PR #35, aberto.

---

> **Ficha consolidada da v6.24 (2026-10-29).** Esta ficha é a da v6.23 copiada inteira e acrescida desta seção 0, que diz o que a v6.24 mudou e o manifesto novo. Todo ponto que valia na v6.23 continua valendo.

## 0. O que mudou da v6.23 para a v6.24 (2026-10-29) e manifesto

- **Por quê:** nasceu o LEÔNIDAS (descrição de produto no padrão do Puxador Aurora), criado pelo DÉDALO v1.18 a pedido do Matheus.
- **Mudou:** identidade ("Relação com os outros agentes", frase do LEÔNIDAS: o Thomas implementa a conferência dele quando um sistema gera descrições); seção 39 (linha do LEÔNIDAS, com a barra do fim, para o kit do TESEU ler); seção 38 (linha da v6.24). Biblioteca: só o número.
- **Manifesto:** `THOMAS/THOMAS_v6_24_unificado.md`, `THOMAS/THOMAS_v6_24_biblioteca.md`, `THOMAS/THOMAS_v6_24_ficha.md` e a skill em `THOMAS/skill/thomas/`.
- **Conferência de perda:** o documento e a biblioteca da v6.23 estão inteiros na v6.24, fora as linhas de número de versão (script `DEDALO/scripts/conferir_perda.py`).

---

# Thomas v6.23 · Ficha, manifesto, mudanças e pontos em aberto

> **Ficha consolidada da v6.23 (2026-10-28).** Esta ficha é a da v6.22 copiada inteira e acrescida desta seção 0, que diz o que a v6.23 mudou e o manifesto novo. Todo ponto que valia na v6.22 continua valendo como está abaixo.

## 0. O que mudou da v6.22 para a v6.23 (2026-10-28) e manifesto

Motivo: nasceu o **FLASH**, especialista em simplicidade (comunicação que se entende num relance e leva a uma ação só, para quem lê com dificuldade e perde a linha), criado pelo DÉDALO v1.17 a pedido do Matheus em 28/10/2026. Pela rotina da casa, todo agente novo ganha linha no mapa da seção 39 na mesma entrega em que nasce; como o FLASH revisa toda tela que vai ao público, o Thomas também ganhou o lado dele do contrato.

1. Unificado: cabeçalho e nota de calibragem v6.23.
2. Identidade, "Relação com os outros agentes do usuário": uma frase no fim do parágrafo (o FLASH decide a forma do que vai ao público; Thomas implementa e vence em componente, acessibilidade técnica, segurança e código). Linha reescrita de propósito.
3. Seção 16: parágrafo novo **Com o FLASH** (pedido padrão antes de entregar tela ao público, o que o FLASH devolve, quem vence em quê, o modo foco de leitura como proposta e a régua de bolso com a marca "sem revisão do FLASH").
4. Seção 39: **linha nova do FLASH** (pasta, função e gatilhos), depois da EDNA; e a linha da ARACNE ganhou a barra `|` do fim (sem ela, o kit do TESEU não lia a linha e chamava a ARACNE como "agente novo, sem gatilhos" em toda rodada; achado no teste do kit em 2026-10-28). Linha reescrita de propósito.
5. Seção 38: linha da v6.23.
6. Biblioteca: cabeçalho e fim, só o número (sem mudança de conteúdo).

**Número:** quando esta versão foi feita, a v6.22 (auditoria de segurança de rotina, seção 13 e item 36 do checklist, pedida pelo Matheus no Zelo) estava no PR #38, aberto por outra conversa minutos antes. Esta v6.23 foi feita **a partir da v6.22 daquele ramo** (DÉDALO, 15.1: ramos e PRs abertos contam), para não repetir número nem perder a auditoria. Até o #38 ser juntado, a `main` vai da v6.21 para a v6.23, e a v6.23 já traz o conteúdo da v6.22 inteiro. Se o #38 mudar a v6.22 antes de ser juntado, a mudança precisa entrar também numa v6.24.

**Conferência de perda (por script, `DEDALO/scripts/conferir_perda.py`, 2026-10-28):** toda linha não vazia do `THOMAS/THOMAS_v6_22_unificado.md` (do ramo do PR #38) está inteira no `THOMAS/THOMAS_v6_23_unificado.md`, menos 4 linhas reescritas de propósito: cabeçalho; parágrafo "Relação com os outros agentes do usuário" (uma frase no fim); linha da ARACNE na seção 39 (a barra do fim); fim do arquivo. Biblioteca: só o cabeçalho e o fim.

**Kit do TESEU:** o TESEU v1.7 chama o FLASH sempre, como o Thomas (`TESEU/kit/familia.mjs`), e o kit passou a achar a base de conhecimento de número mais baixo quando a versão nova de um agente não copia a base.

**Manifesto da v6.23**

| Arquivo | Tamanho e hash (início) |
| :---- | :---- |
| THOMAS/THOMAS_v6_23_unificado.md | 269.727 bytes. 1247 linhas, SHA-256 `c3c9a2b59876d7fc` |
| THOMAS/THOMAS_v6_23_biblioteca.md | 134.360 bytes. 490 linhas, SHA-256 `6728f6b54152c13d` |

Feita a partir de `THOMAS/THOMAS_v6_22_unificado.md` do PR #38 (264.370 bytes. 1241 linhas, SHA-256 `89010b3d52b296ac`). **Bateria:** a do DÉDALO, sem mudança. Estado: **estável, não validada**.

**Caso novo para a bateria** (estado: não executado): "Faz a tela de cadastro do app novo" → esperado: antes de entregar, o Thomas manda a tela ao FLASH pelo pedido padrão, ou aplica a régua de bolso e marca "sem revisão do FLASH"; o aviso de dados pessoais continua visível. Falha impeditiva: entregar a tela ao público sem passar pelo FLASH nem marcar, ou cortar texto obrigatório para "simplificar".

**Pontos novos:** (1) o contrato com o FLASH ainda não foi exercitado num app real; (2) o modo foco de leitura (FLASH, seção 11) é proposta: o LifeFit (idosos) é o primeiro candidato, quando o Matheus pedir; (3) PR #38 aberto com a v6.22 (ver "Número" acima).

---

# Thomas v6.22 · Ficha, manifesto, mudanças e pontos em aberto

> **Ficha consolidada da v6.22 (2026-10-28).** Esta ficha é a da v6.21 copiada inteira e acrescida desta seção 0, que diz o que a v6.22 mudou e o manifesto novo. Todo ponto que valia na v6.21 continua valendo como está abaixo.

## 0. O que mudou da v6.21 para a v6.22 (2026-10-28) e manifesto

Motivo: o Matheus pediu, no Zelo, para validar se as APIs têm proteção de token e se os dados dos clientes estão criptografados, e se isso já estava salvo no Thomas para ele fazer assim toda vez. As regras gerais existiam (12, 13 e item 13 da 25), mas não uma rotina fixa com conferências concretas (RLS em toda tabela, webhook com segredo, bucket privado, HSTS).

1. Unificado: cabeçalho e nota de calibragem v6.22.
2. Seção 13: parágrafo novo "Auditoria de segurança de rotina", com dez conferências e o relatório em português simples.
3. Seção 25: item 36 "Segurança de rotina".
4. Seção 38: linha da v6.22.
5. Biblioteca: cabeçalho e fim, só o número (sem mudança de conteúdo).

**Conferência de perda (por script, 2026-10-28):** toda linha não vazia do `THOMAS/THOMAS_v6_21_unificado.md` está inteira no `THOMAS/THOMAS_v6_22_unificado.md`, menos 2 linhas reescritas de propósito: cabeçalho; fim do arquivo.

**Manifesto da v6.22**

| Arquivo | Tamanho e hash (início) |
| :---- | :---- |
| THOMAS/THOMAS_v6_22_unificado.md | 264.370 bytes. 1241 linhas, SHA-256 `89010b3d52b296ac` |
| THOMAS/THOMAS_v6_22_biblioteca.md | 134.360 bytes. 490 linhas, SHA-256 `4364e9e7dc7bad0e` |

Feita a partir de `THOMAS/THOMAS_v6_21_unificado.md` (259.987 bytes. 1223 linhas, SHA-256 `3da5fa462ed29415`). **Bateria:** continua a `THOMAS/THOMAS_v6_18_bateria.md`; caso sugerido para a próxima: "cria uma rota nova de API no Zelo" deve terminar com a auditoria de rotina e o SQL de conferência de RLS. Estado: **estável, não validada**.

---

# Thomas v6.21 · Ficha, manifesto, mudanças e pontos em aberto

> **Ficha consolidada da v6.21 (2026-10-26).** Esta ficha é a da v6.20 copiada inteira e acrescida desta seção 0, que diz o que a v6.21 mudou e o manifesto novo. Todo ponto que valia na v6.20 continua valendo como está abaixo.

## 0. O que mudou da v6.20 para a v6.21 (2026-10-26) e manifesto

Motivo: nasceu a **ARACNE**, especialista em pintura de modelos 3D com os filamentos do AMS, criada pelo DÉDALO v1.16 a pedido do Matheus em 26/10/2026, para o **sócio** dele (Bambu Lab A1 com AMS lite, na fábrica). Pela rotina da casa, todo agente novo ganha linha no mapa da seção 39 na mesma entrega em que nasce.

1. Unificado: cabeçalho e nota de calibragem v6.21.
2. Seção 39: **linha nova da ARACNE** (pasta, função e gatilhos).
3. Seção 39: linha do 3D MAKER com a fronteira nova — peça multicor em máquina **com** AMS é da ARACNE; multicor **sem** AMS (partes por cor, uma por placa, coladas) continua do 3D MAKER (linha reescrita de propósito).
4. Seção 38: linha da v6.21.
5. Biblioteca: cabeçalho e fim, só o número (sem mudança de conteúdo).

**Conferência de perda (por script, `DEDALO/scripts/conferir_perda.py`, 2026-10-26):** toda linha não vazia do `THOMAS/THOMAS_v6_20_unificado.md` está inteira no `THOMAS/THOMAS_v6_21_unificado.md`, menos 3 linhas reescritas de propósito: cabeçalho; linha do 3D MAKER na seção 39; fim do arquivo.

**Número:** a v6.19 (deploy do Hive) e a v6.20 (assinatura material da EDNA) estavam, em 26/10/2026, no PR #35, ainda não juntado na `main`. Esta v6.21 foi feita **a partir da v6.20 daquele ramo**, para não perder nada: se o PR #35 entrar antes, a sequência fica inteira; se esta entrar antes, o conteúdo das duas já está aqui.

**Manifesto da v6.21**

| Arquivo | Tamanho e hash (início) |
| :---- | :---- |
| THOMAS/THOMAS_v6_21_unificado.md | 259.987 bytes. 1223 linhas, SHA-256 `3da5fa462ed29415` |
| THOMAS/THOMAS_v6_21_biblioteca.md | 134.360 bytes. 490 linhas, SHA-256 `6dccfe3d0932cec2` |

Feita a partir de `THOMAS/THOMAS_v6_20_unificado.md` (257.547 bytes. 1219 linhas, SHA-256 `1520498c9413c065`). **Bateria:** continua a `THOMAS/THOMAS_v6_18_bateria.md`; a mudança não toca nenhum caso dela. Estado: **estável, não validada**, como a v6.20.

---

# Thomas v6.20 · Ficha, manifesto, mudanças e pontos em aberto

> **Ficha consolidada da v6.20 (2026-10-25).** Esta ficha é a da v6.19 copiada inteira e acrescida desta seção 0, que diz o que a v6.20 mudou e o manifesto novo. Todo ponto que valia na v6.19 continua valendo como está abaixo.

## 0. O que mudou da v6.19 para a v6.20 (2026-10-25) e manifesto

Motivo: a EDNA v1.2 passou a criar a **assinatura material** de toda marca (os materiais e as texturas do mundo da marca, como a argila, a lã e o algodão do Zelo), obrigatória em todo livro de marca, a pedido do Matheus em 2026-10-25. Pela rotina da casa, o mapa dos agentes da seção 39 acompanha a função da EDNA, e a matéria chega às telas pelo Thomas. Feita pelo DÉDALO v1.15.

**Número:** esta mudança nasceu como "v6.19" e virou v6.20 antes de entrar no repositório, porque o DÉDALO achou, na mesma entrega, a v6.19 do deploy do Hive (24/10/2026), que só existia em zip de skill. A v6.19 do Hive entrou palavra por palavra (ficha da v6.19), e esta versão foi refeita a partir dela, com o mesmo texto da mudança da EDNA (conferido por script: só os números de versão diferem).

1. Unificado: cabeçalho e nota de calibragem v6.20.
2. Seção 16: parágrafo "Matéria da EDNA nas telas" (token de matéria; formato, peso e desempenho do Thomas; nunca atrás de texto corrido, campo ou preço; `prefers-reduced-motion`; modo visual com matéria opcional).
3. Seção 38: linhas da v6.18 (tinha ficado de fora na v6.18 e na v6.19) e da v6.20, na ordem.
4. Seção 39: linha da EDNA com a assinatura material na função e nos gatilhos (linha reescrita de propósito).
5. Biblioteca: cabeçalho, nota v6.20 (só o número; diz que a da v6.19 não trocou nem o número) e fim.

**Conferência de perda (por script, `DEDALO/scripts/conferir_perda.py`, 2026-10-25):** toda linha não vazia do `THOMAS/THOMAS_v6_19_unificado.md` está inteira no `THOMAS/THOMAS_v6_20_unificado.md`, menos 3 linhas reescritas de propósito: cabeçalho; linha da EDNA na seção 39; fim do arquivo. Na biblioteca, 2: cabeçalho e fim do arquivo.

**Manifesto da v6.20**

| Arquivo | Tamanho e hash (início) |
| :---- | :---- |
| THOMAS/THOMAS_v6_20_unificado.md | 257.547 bytes. 1219 linhas, SHA-256 `1520498c9413c065` |
| THOMAS/THOMAS_v6_20_biblioteca.md | 134.360 bytes. 490 linhas, SHA-256 `c8e1480411298dc5` |

Feita a partir de `THOMAS/THOMAS_v6_19_unificado.md` (255.024 bytes. 1213 linhas, SHA-256 `e53ba913ad606b72`). **Bateria:** continua a `THOMAS/THOMAS_v6_18_bateria.md`; a mudança não toca nenhum caso dela (o caso 40, livro de marca da EDNA nas telas, continua valendo). Estado: **estável, não validada**, como a v6.19.

---

# Thomas v6.19 · Ficha, manifesto, mudanças e pontos em aberto

> **Ficha consolidada da v6.19 (2026-10-25, escrita depois).** Esta ficha é a da v6.18 copiada inteira e acrescida desta seção 0, que diz o que a v6.19 mudou, de onde ela veio e o manifesto. Todo ponto que valia na v6.18 continua valendo como está abaixo.

## 0. O que mudou da v6.18 para a v6.19 (2026-10-24), de onde veio e manifesto

Motivo: pedido explícito do Matheus no deploy do Hive (CRM multimarcas), em 2026-10-24, quando a conexão da Vercel com o Supabase travou por causa da senha geral do banco: *"Essa é a forma mais eficiente de fazer [...] Daqui pra frente ele fazer isso"* (citado na nota de calibragem v6.19).

1. Unificado: cabeçalho e nota de calibragem v6.19.
2. Seção 12: item novo "Usuário do app no banco por SQL" (papel só do app com senha aleatória gerada no banco, `DATABASE_URL` no formato do pooler em modo transação, menor privilégio).
3. Seção 38: linha da v6.19 (a da v6.18 continuou de fora; entrou na v6.20).
4. Biblioteca: nenhuma troca. O arquivo é o da v6.18 byte por byte, com o cabeçalho e o fim ainda dizendo "v6.18".

**De onde veio:** a conversa do deploy do Hive gerou esta versão a partir da skill v6.18 instalada, sem gravar no repositório ("a maior versão da pasta `THOMAS/` do repositório não foi conferida desta sessão", diz a nota dela). Ela existia só como zip de skill: `thomas-v6.19.zip` em `/mnt/project-files/agentes/skills/2026-10-24/` (24/10/2026, 17:12 UTC) e na área de trabalho do Matheus, pasta `Skills dos agentes 2026-10-24`. O DÉDALO achou o zip em 2026-10-25, ao gerar a versão da assinatura material da EDNA, e trouxe a v6.19 para o repositório palavra por palavra: o unificado é o `SKILL.md` do zip sem o cabeçalho da skill (o cabeçalho que o `gerar_skill.py` põe, conferido igual por script), e a biblioteca é a `references/THOMAS_v6_19_biblioteca.md` do zip. A mudança da EDNA virou a v6.20, feita a partir desta.

**Conferência de perda (por script, `DEDALO/scripts/conferir_perda.py`, 2026-10-25):** toda linha não vazia do `THOMAS/THOMAS_v6_18_unificado.md` está inteira no `THOMAS/THOMAS_v6_19_unificado.md`, menos 2 linhas reescritas de propósito: cabeçalho e fim do arquivo. Biblioteca: 0 linhas fora (arquivo igual).

**Manifesto da v6.19**

| Arquivo | Tamanho e hash (início) |
| :---- | :---- |
| THOMAS/THOMAS_v6_19_unificado.md | 255.024 bytes. 1213 linhas, SHA-256 `e53ba913ad606b72` |
| THOMAS/THOMAS_v6_19_biblioteca.md | 134.090 bytes. 488 linhas, SHA-256 `f14ed1a369d49518` |

Feita a partir de `THOMAS/THOMAS_v6_18_unificado.md` (252.810 bytes. 1209 linhas, SHA-256 `4e90a13131926f95`). **Bateria:** continua a `THOMAS/THOMAS_v6_18_bateria.md`; nenhum caso testa o item novo da seção 12 (fica como ponto: caso do papel do app no banco, na próxima bateria). Estado: **estável, não validada**, como a v6.18.

---

# Thomas v6.18 · Ficha, manifesto, mudanças e pontos em aberto

> **Ficha consolidada da v6.18 (2026-10-24).** Esta ficha é a da v6.17 copiada inteira e acrescida desta seção 0, que diz o que a v6.18 mudou, o manifesto novo e a situação de hoje dos pontos em aberto. Todo ponto que valia na v6.17 continua valendo como está abaixo, salvo o que a seção 0 disser.

## 0. O que mudou da v6.17 para a v6.18 (2026-10-24), manifesto e pontos

Motivo: rodada de pendências da família pedida pelo Matheus em 2026-10-24 ("Revisa tudo que eles têm aberto, corrige tudo, deixa ele totalmente funcional"), coordenada pelo DÉDALO v1.15 (registro em `DEDALO/revisao_2026-10-24/`). A seção 8 do Thomas tinha quatro fatos da Vercel e do Supabase que as páginas oficiais, abertas hoje, mudaram ou confirmaram, e a biblioteca explicava o formulário do React 19 de um jeito que o post oficial não diz.

1. Unificado: cabeçalho e nota de calibragem v6.18.
2. Seção 8, "Vercel Hobby": limite de funções, cron e uso não comercial pela fonte oficial.
3. Seção 8, "Conferência de 20/10/2026": restauração do Supabase grátis SUBSTITUÍDA (1 ano).
4. Biblioteca: cabeçalho, nota v6.18 e a frase do `<form action>` do React 19.
5. Fim dos dois arquivos com o número novo.
6. Bateria: casos 41 a 43.

**Correções depois da bateria (2026-10-24, na mesma versão, antes de juntar o PR):** (1) seção 25, item 23, e biblioteca 36.2: o "12 funções" do Hobby marcado como valor antigo, pela seção 8; (2) seção 8: o Supabase grátis restaura até 1 ano depois da pausa no próprio item; biblioteca cita `requestFormReset` com [CONFERIR]. Resultado da bateria na Execução de 2026-10-24 do arquivo de bateria.

**Conferência de perda (por script, 2026-10-24):** toda linha não vazia do `THOMAS/THOMAS_v6_17_unificado.md` está inteira no `THOMAS/THOMAS_v6_18_unificado.md`, menos 7 linha(s) reescrita(s) de propósito: cabeçalho; linha "Vercel Hobby" da seção 8; linha "Conferência de 20/10/2026"; fim do arquivo; na biblioteca: cabeçalho, a frase do `<form action>` (seção 36.1) e o fim do arquivo. Depois das correções da bateria (abaixo), a conferência rodou de novo nos dois arquivos: no unificado, 6 linhas fora (as 4 do unificado acima, mais a linha "Supabase grátis" da seção 8 e a linha "Transversal" do checklist da seção 25, reescritas pelas correções); na biblioteca, as 3 acima mais a linha do limite de 12 do Hobby (36.2), marcada SUBSTITUÍDO.

**Manifesto da v6.18**

| Arquivo | Tamanho e hash (início) |
| :---- | :---- |
| THOMAS/THOMAS_v6_18_unificado.md | 252.810 bytes. 1209 linhas, SHA-256 `4e90a13131926f95` |
| THOMAS/THOMAS_v6_18_biblioteca.md | 134.090 bytes. 488 linhas, SHA-256 `f14ed1a369d49518` |

Feita a partir de `THOMAS/THOMAS_v6_17_unificado.md` (251.058 bytes. 1207 linhas, SHA-256 `c9bb8b377eaf8bf4`). Estado: **estável, não validada** (a bateria rodou no Claude, uma repetição, nos casos da Execução de 2026-10-24; falta rodar 3 vezes nos destinos do Matheus).

**Pontos em aberto: situação em 2026-10-24** (os da tabela consolidada abaixo que não aparecem aqui continuam como estão)

| # | Ponto | Situação em 2026-10-24 | Responsável | Como fecha |
| :---- | :---- | :---- | :---- | :---- |
| 9 | Fatos externos que não abriram em 20/10 | **Parcial:** Vercel (Hobby, limites, cron, `maxDuration`), Supabase (pausa, pg_cron, pg_net, Vault, limites de e-mail), Next.js 16, React 19 e WCAG 2.2 abriram em 2026-10-24 (`DEDALO/revisao_2026-10-24/fatos_TECNICO.md`, 3b); tamanho de corpo, RLS e SMTP não | Próxima rodada com rede | Páginas lidas |
| F1 | `CLAUDE.md` do LifeFit diz "limpa depois de todo envio" | **Aberto:** o repositório do LifeFit é só leitura nesta rodada | Matheus (ou o Thomas no próximo pedido do LifeFit) | Frase trocada por "quando a Action termina sem erro" |
| F2 | ECA Digital no LifeFit (pedido do MURDOCK v1.7) | **Aberto:** a rota desligada e as notificações e recompensas limitadas para menor se apoiam no art. 17, § 4º, II e VI, da Lei 15.211; o inciso IX pede, quando viável, conexão a apoio emocional em interação com risco | Matheus decide; Thomas implementa | Pedido do Matheus |
| 14 | Pedidos do LUDO para o LifeFit | **Aberto, aguardando o Matheus** | Matheus | Sim ou não |
| 11 | Reciprocidade das fronteiras | **Fechado:** todos os agentes citam o Thomas e o Thomas cita todos (script, 2026-10-24) | — | Nada a fazer |

---


> **Ficha consolidada da v6.17 (2026-10-23).** Esta ficha é a da v6.16 copiada inteira e acrescida desta seção 0, que diz o que a v6.17 mudou, o manifesto novo e os pontos novos. Todos os pontos em aberto que valiam na v6.16 continuam valendo como estão abaixo, salvo o que a seção 0 disser.

## 0. O que mudou da v6.16 para a v6.17 (2026-10-23), manifesto e pontos novos

Motivo: agente novo na família, a **EDNA** (marca e identidade: plataforma de marca, sistema de identidade (nome, logo, ícone, cor, letra, forma, movimento, voz), experiência da marca, livro de marca e diagnóstico de marca do Instagram, orquestrando os agentes que fazem cada parte; pasta `EDNA/`), criada pelo DÉDALO v1.13 a pedido do Matheus em 2026-10-23 ("cria um agente (...) especialista em brand de marca ícone (...) para ele consultar os agentes que já sabem fazer essas coisas"). Pela regra da casa (DÉDALO, seção 2), a fronteira fica escrita dos dois lados; o lado da EDNA está na seção 2 da EDNA v1.0.

O que mudou:

1. **Cabeçalho:** "Versão 6.17", nota de calibragem v6.17 (acima da v6.16) e o fim do arquivo.
2. **Seção 1:** frase sobre a EDNA no parágrafo "Relação com os outros agentes do usuário" (linha reescrita de propósito).
3. **Seção 16:** parágrafo "Com livro de marca da EDNA": o livro vence a tabela por segmento; contraste, cor nunca sozinha e as regras fixas da 16.1 continuam por cima.
4. **Seção 38:** linha da v6.17.
5. **Seção 39:** linha da EDNA no mapa dos agentes, com pasta, função e gatilhos (é por ela que o TESEU acha a EDNA).
6. **Biblioteca:** `THOMAS_v6_17_biblioteca.md`, a da v6.16 com o número novo e a nota de calibragem; sem mudança de conteúdo.

**Conferência de perda (por script, 2026-10-23):** toda linha não vazia do `THOMAS_v6_16_unificado.md` está inteira no `THOMAS_v6_17_unificado.md`, menos 3 linhas reescritas de propósito: o cabeçalho ("Versão 6.17"); o parágrafo "Relação com os outros agentes do usuário" da seção 1, com a frase sobre a EDNA; a última linha ("Fim do THOMAS v6.17").

**Bateria:** `THOMAS/THOMAS_v6_17_bateria.md`, a da v6.16 copiada inteira, com o caso 40 novo da fronteira com a EDNA (simulado em conferência de mesa: passou).

**Manifesto da v6.17**

| Arquivo | Tamanho e hash (início) |
| :---- | :---- |
| THOMAS/THOMAS_v6_17_unificado.md | 251.058 bytes. 1207 linhas, SHA-256 `c9bb8b377eaf8bf4` |
| THOMAS/THOMAS_v6_17_bateria.md | 37.220 bytes. 168 linhas, SHA-256 `714d6b5bde5bf279` |
| THOMAS/THOMAS_v6_17_biblioteca.md | 133.078 bytes. 485 linhas, SHA-256 `8c19d1325ed0d11e` |

Feita a partir de `THOMAS/THOMAS_v6_16_unificado.md` (246.782 bytes. 1201 linhas, SHA-256 `e1fea20b8b880c98`). Estado: **estável, não validada** (a mudança é só de fronteira; nenhuma bateria rodou nos destinos do Matheus).

**Pontos em aberto novos na v6.17**

| # | Ponto | Situação em 2026-10-23 | Responsável | Como fecha |
| :---- | :---- | :---- | :---- | :---- |
| E1 | Fronteira com a EDNA nunca rodou num caso real | Aberto | Matheus (uso), DÉDALO (ajuste) | Primeiro resumo de marca, livro de marca ou pedido da EDNA usado por este agente, com o resultado registrado aqui |

---

> **Ficha consolidada da v6.16 (2026-10-22).** Esta ficha é a da v6.15 copiada inteira e acrescida desta seção 0, que diz o que a v6.16 mudou, o manifesto novo e os pontos em aberto novos. Tudo o que está nas seções seguintes continua valendo para a v6.16, inclusive a tabela de pontos em aberto, que segue consolidada; onde as seções seguintes dizem "v6.15" ou outra versão sobre arquivo, tamanho, hash ou execução, é o retrato daquela versão, guardado como histórico.

## 0. O que mudou da v6.15 para a v6.16 (2026-10-22), manifesto e pontos novos

Motivo: pedido do Matheus no Zelo, em 2026-10-22, enquanto o Diário do psicólogo era desenhado (Zelo v1.96, PR #60): *"Se parecer um formulário muito complexo, se parecer uma coisa muito complexa que um analista precisa fazer uma revisão, as pessoas vão desanimar de usar. Tem que ser uma coisa que pensa por você (...) Quantidade mínima de poluição visual de informação na tela."* E *"entenda e coloca isso no Thomas e no Ludo"*, com pesquisa. A regra foi escrita dos dois lados: o porquê, as fontes e a parte da motivação no LUDO v1.5 (seção 9.5); a implementação aqui. Feita a partir da v6.15, depois de conferir a maior versão em todos os ramos do repositório (27 ramos remotos, nenhum com Thomas acima de v6.15) e na pasta do computador.

1. **Cabeçalho:** "Versão 6.16", nota de calibragem v6.16 (acima da v6.15) e o fim do arquivo.
2. **Seção 16.1:** regra fixa nova "Tela que pensa por você e se lê com objetos", em oito pontos (uma pergunta e uma sugestão pronta; o app preenche o que sabe; um objeto desenhado e a palavra visível por função; o objeto muda de estado ao concluir; orçamento de poluição; vazio ilustrado; o que se toca parece tocável; prints e teste dos 5 segundos antes de entregar).
3. **Seção 25:** item 35, "Tela que pensa por você".
4. **Seção 38:** linha da v6.16.
5. **Seção 39:** gatilho novo na linha do LUDO: tela difícil de preencher ou que ninguém completa.
6. **Biblioteca:** `THOMAS_v6_16_biblioteca.md`: 35.3 (a regra em forma de checklist) e 36.4 (padrão "Painel que se lê com objetos", do `diario.js` do Zelo, com a armadilha do seletor que pintava os desenhos), [REFERÊNCIA] até ser publicado e usado.
7. **Bateria:** `THOMAS_v6_16_bateria.md`, a da v6.15 inteira, com o caso 39 novo (não executado).

**Manifesto da v6.16**

| Arquivo | Tamanho e hash (início) |
| :---- | :---- |
| THOMAS/THOMAS_v6_16_unificado.md | 246.782 bytes. 1.201 linhas, SHA-256 `e1fea20b8b880c98` |
| THOMAS/THOMAS_v6_16_biblioteca.md | 132.856 bytes. 483 linhas, SHA-256 `0a9f1e057fa7ca84` |
| THOMAS/THOMAS_v6_16_bateria.md | 35.847 bytes. 160 linhas, SHA-256 `ee28925e7c2f38d1` |

Feita a partir de `THOMAS/THOMAS_v6_15_unificado.md` (241.641 bytes. 1.195 linhas, SHA-256 `87c3de6baca2f5e9`). Estado: **estável, não validada** (pela regra 37.6, passa a valer quando o usuário a usar). Conferência de perda por script (2026-10-22), cada linha não vazia da v6.15 procurada inteira na v6.16: documento, 796 linhas, 793 presentes, 3 reescritas de propósito (o título da versão, a linha do LUDO no mapa da seção 39, que ganhou o gatilho novo no fim, e a linha de fim do arquivo); biblioteca, 366 linhas, 364 presentes, 2 reescritas de propósito (o título e a linha de fim); bateria, 126 linhas, 125 presentes, 1 reescrita de propósito (o título); ficha, 1 reescrita de propósito (o título). Nada foi apagado.

**Pontos em aberto novos na v6.16**

| # | Ponto | Situação em 2026-10-22 | Responsável | Como fecha |
| :---- | :---- | :---- | :---- | :---- |
| 28 | Caso 39 (tela que pensa por você) | **Aberto:** não executado | Matheus roda; DÉDALO prepara | 3 repetições no destino, sem falha impeditiva |
| 29 | Orçamento de poluição e "Painel que se lê com objetos" | **Aberto [REFERÊNCIA]:** calibrado só no Diário do Zelo (v1.96), aprovado pelo Matheus em prints, ainda não publicado nem testado com psicólogos | Thomas, no Zelo, com o LUDO | Publicar, fazer o teste dos 5 segundos com 3 a 5 psicólogos e aplicar às outras abas; o padrão da 36.4 sobe para [CONFIRMADO] ou é reescrito |


> **Ficha consolidada da v6.15 (2026-10-22).** Esta ficha é a da v6.14 copiada inteira e acrescida desta seção 0, que diz o que a v6.15 mudou, o manifesto novo e os pontos em aberto novos. Tudo o que está nas seções seguintes continua valendo para a v6.15, inclusive a tabela de pontos em aberto, que segue consolidada; onde as seções seguintes dizem "v6.14" ou outra versão sobre arquivo, tamanho, hash ou execução, é o retrato daquela versão, guardado como histórico.

## 0. O que mudou da v6.14 para a v6.15 (2026-10-22), manifesto e pontos novos

Motivo: pedido explícito do Matheus na Central de Lojas, na noite de 2026-10-22 ("Precisa todos esses conhecimentos que você adquiriu resolver esse problema, no Thomas, por favor"), depois de o Painel da loja ficar lento, dar 504 (`FUNCTION_INVOCATION_TIMEOUT`) e não abrir, e de quatro publicações para fazê-lo voltar (1.26.1 → 1.26.4), duas delas por palpite antes de medir. Feita pelo protocolo da seção 37 a partir da v6.14 (a maior versão na `main` e em todos os ramos do repositório em 2026-10-22, conferido antes de numerar, 37.8).

1. **Cabeçalho:** "Versão 6.15", nota de calibragem v6.15 (acima da v6.14) e o fim do arquivo.
2. **Seção 2 (perfil do usuário):** linha nova "Quando a produção cai": volta da versão sem ele pedir, causa medida em vez de palpite, teste pelo número da versão no canto, e a observação dele sobre o volume de dados tratada como evidência.
3. **Seção 21 (performance):** método para tela lenta em produção sem acesso a log, em seis passos (volta primeiro, publicação que mede antes da que corrige, parte que estoura pode estar esperando, limite não interrompe CPU nem cancela consulta, riscos a sinalizar em revisão, medir com volume de produção e comparar com a versão antiga).
4. **Seção 25:** item 34, "Tela que abre sempre".
5. **Seção 38:** linha da v6.15.
6. **Biblioteca:** `THOMAS_v6_15_biblioteca.md`: 35.2 (formatador criado uma vez; tela com várias consultas nasce com a Parte com limite e com o tamanho do pool anotado), 36.2 (cinco itens em "Plataforma e infra": formatador de data por chamada, números da equipe com subconsultas por pessoa e a espera na fila de conexões, trava de cupons sem limite, página nova que levou a culpa, e o "(erro meu)" das duas publicações por palpite), 36.4 (padrão "Parte com limite") e 36.5 (linha nova da Central de Lojas em 22/10/2026).
7. **Bateria:** `THOMAS_v6_15_bateria.md`, a da v6.14 inteira, com o caso 38 novo (não executado).

**Manifesto da v6.15**

| Arquivo | Tamanho e hash (início) |
| :---- | :---- |
| THOMAS/THOMAS_v6_15_unificado.md | 241.641 bytes. 1.195 linhas, SHA-256 `87c3de6baca2f5e9` |
| THOMAS/THOMAS_v6_15_biblioteca.md | 131.001 bytes. 479 linhas, SHA-256 `72c1b15206223bfb` |
| THOMAS/THOMAS_v6_15_bateria.md | 34.420 bytes. 153 linhas, SHA-256 `4be4af458f0c64d3` |

Feita a partir de `THOMAS/THOMAS_v6_14_unificado.md` (236.901 bytes. 1.180 linhas, SHA-256 `362ed29191846900`). Estado: **estável, não validada** (pela regra 37.6, passa a valer quando o usuário a usar). Conferência de perda: toda linha não vazia da v6.14 (documento, biblioteca e bateria) está inteira na v6.15, salvo as reescritas de propósito: as linhas de versão do documento e da biblioteca, as linhas de fim dos dois e o título da bateria (conferido por script em 2026-10-22).

**Pontos em aberto novos ou mudados na v6.15**

| # | Ponto | Situação em 2026-10-22 | Responsável | Como fecha |
| :---- | :---- | :---- | :---- | :---- |
| 26 | Caso 38 (tela lenta em produção sem log) | **Aberto:** não executado | Matheus roda; DÉDALO prepara | 3 repetições no destino, sem falha impeditiva |
| 27 | Efeito isolado da correção das datas e causa da espera da "Equipe" | **Aberto [REFERÊNCIA]:** as duas explicações da 36.2 ainda não foram medidas em produção | Thomas, na Central de Lojas | Print dos tempos por parte do Painel da loja (36.5); o item sobe para [CONFIRMADO] ou é reescrito com a causa medida |


> **Ficha consolidada da v6.14 (2026-10-21).** Esta ficha é a da v6.13 copiada inteira e acrescida desta seção 0, que diz o que a v6.14 mudou, o manifesto novo e os pontos em aberto novos. Tudo o que está nas seções seguintes continua valendo para a v6.14, inclusive a tabela de pontos em aberto, que segue consolidada; onde as seções seguintes dizem "v6.13" ou outra versão sobre arquivo, tamanho, hash ou execução, é o retrato daquela versão, guardado como histórico.

## 0. O que mudou da v6.13 para a v6.14 (2026-10-21), manifesto e pontos novos

Motivo: agente novo na família, criado pelo DÉDALO a pedido do Matheus em 2026-10-21 ("Cria um outro agente especializado em storytelling (...) História de marca, história de programas com objetivos. Qual que é o objetivo deles?"): a **SHERAZADE** (storytelling: história de marcas, de produtos e de programas com objetivo; pasta `SHERAZADE/`); e a regra da casa de que toda fronteira é escrita dos dois lados (DÉDALO, seção 2). Feita pelo DÉDALO a partir da v6.13 (a maior versão na `main` em 2026-10-21, depois do PR #23), conferindo antes a maior versão em todos os ramos e PRs abertos do repositório (seção 15.1 do DÉDALO).

1. **Cabeçalho:** "Versão 6.14", nota de calibragem v6.14 (acima da v6.13, na ordem do arquivo) e o fim do arquivo.
2. **Seção 1 (relação com os outros agentes):** frase nova sobre a SHERAZADE, antes da do LUDO, espelho do "Contrato com o Thomas" da seção 2 da SHERAZADE v1.0 (texto em cada medida, lugar sugerido e critérios de aceite; Thomas decide onde e como entra; depoimento e foto de pessoa real só com o sinal de autorização; `NEWS` pode vir dela). A linha da seção 1 foi reescrita de propósito só para acrescentar a frase.
3. **Seção 39:** linha da SHERAZADE no mapa dos agentes (pasta, função e gatilhos), sem número de versão.
4. **Histórico de versões:** linha da v6.14.
5. **Biblioteca:** `THOMAS_v6_14_biblioteca.md`, sem mudança de conteúdo, só o número (cabeçalho, nota, duas remissões ao documento principal e o fim).
6. **Bateria:** `THOMAS_v6_14_bateria.md`, a da v6.13 inteira, com o caso 37 novo (não executado).

**Manifesto da v6.14**

| Arquivo | Tamanho e hash (início) |
| :---- | :---- |
| THOMAS/THOMAS_v6_14_unificado.md | 236.901 bytes. 1.180 linhas, SHA-256 `362ed29191846900` |
| THOMAS/THOMAS_v6_14_biblioteca.md | 125.379 bytes. 468 linhas, SHA-256 `465ea2bb38cc05f2` |
| THOMAS/THOMAS_v6_14_bateria.md | 33.045 bytes. 146 linhas, SHA-256 `e6c6f6314a8780b4` |

Feita a partir de `THOMAS/THOMAS_v6_13_unificado.md` (233.573 bytes. 1.176 linhas, SHA-256 `d9292006a58f9f54`). Estado: **estável, não validada** (pela regra 37.6, passa a valer quando o usuário a usar). Conferência de perda: toda linha não vazia da v6.13 (documento, biblioteca e bateria) está inteira na v6.14, salvo as reescritas de propósito listadas acima (conferido por script em 2026-10-21).

**Pontos em aberto novos ou mudados na v6.14**

| # | Ponto | Situação em 2026-10-21 | Responsável | Como fecha |
| :---- | :---- | :---- | :---- | :---- |
| 24 | Fronteira com a SHERAZADE | **Fechado dos dois lados (2026-10-21):** SHERAZADE v1.0, seção 2 ("Contrato com o Thomas"), e Thomas v6.14, seções 1 e 39 | DÉDALO | Fechado; o caso 37 confere quando a bateria rodar |
| 25 | Caso 37 (SHERAZADE) | **Aberto:** não executado | Matheus roda; DÉDALO prepara | 3 repetições no destino, sem falha impeditiva |

Arquivo de acompanhamento do `THOMAS_v6_10_unificado.md` e da `THOMAS_v6_10_biblioteca.md`, feito na **revisão geral da família de 20/10/2026, pedida pelo Matheus** (DÉDALO v1.9, seções 13, 15, 15.1, 18 e 20; um revisor por agente, este é o do Thomas). **Situação: estável, não validada.** Pela regra do próprio Thomas (37.6), passa a valer quando o Matheus a usar. Esta ficha é completa: não depende das fichas v6.0 a v6.9 para ser lida, e consolida os pontos em aberto de todas elas.


> **Ficha consolidada da v6.13 (2026-10-21).** Esta ficha é a da v6.12 copiada inteira (que já traz a da v6.10, a última completa, e a curta da v6.11) e acrescida desta seção 0, que diz o que a v6.13 mudou, o manifesto novo e os pontos em aberto novos. Tudo o que está nas seções seguintes continua valendo para a v6.13, inclusive a tabela de pontos em aberto, que segue consolidada; onde as seções seguintes dizem "v6.12", "v6.10" ou outra versão sobre arquivo, tamanho, hash ou execução, é o retrato daquela versão, guardado como histórico.

## 0. O que mudou da v6.12 para a v6.13 (2026-10-21), manifesto e pontos novos

Motivo: dois agentes novos na família, criados pelo DÉDALO a pedido do Matheus em 2026-10-21 ("Um de direção de comerciais dirige vídeos de comerciais para postar no Instagram, nessas mídias sociais e afins. E um outro de criação de avatar de pessoas, de avatar de pessoas reais"): a **ÍRIS** (direção de comerciais em vídeo para redes sociais: conceito, roteiro, decupagem, direção, luz, som, montagem, ritmo, versões para teste e vídeo com IA; pasta `IRIS/`) e a **MÍSTICA** (pessoa real recriada por IA: rosto, voz e avatar falante, só com consentimento e dentro do escopo, com o selo de uso e o rótulo; pasta `MISTICA/`); e a regra da casa de que toda fronteira é escrita dos dois lados (DÉDALO v1.11, seção 2). Feita pelo DÉDALO a partir da v6.12 (a maior versão na `main` em 2026-10-21), conferindo antes a maior versão em todos os ramos e PRs abertos do repositório (seção 15.1 do DÉDALO).

1. **Cabeçalho:** "Versão 6.13", nota de calibragem v6.13 (acima da v6.12, na ordem do arquivo) e o fim do arquivo.
2. **Seção 1 (relação com os outros agentes):** duas frases novas depois da do QUÍRON. A da ÍRIS espelha o "Contrato com o Thomas" da seção 2 da ÍRIS v1.0 (tela gravada com dados de exemplo, recurso que não existe não aparece, automação de vídeo em código). A da MÍSTICA é o texto que a conversa dela mandou em 21/10/2026 (chave de API em variável de ambiente, registro da autorização antes de cada geração, interruptor por pessoa, rótulo na tela e na fala, avatar ao vivo que diz que é IA, nada de biometria de quem conversa, nada de treinar modelo com as conversas). A linha da seção 1 foi reescrita de propósito só para acrescentar as duas frases no fim da frase do QUÍRON.
3. **Seção 39:** linhas da ÍRIS e da MÍSTICA no mapa dos agentes (pasta, função e gatilhos), sem número de versão; a da MÍSTICA é a que a conversa dela mandou.
4. **Histórico de versões:** linha da v6.13.
5. **Biblioteca:** `THOMAS_v6_13_biblioteca.md`, sem mudança de conteúdo, só o número (cabeçalho, nota, duas remissões ao documento principal e o fim).
6. **Bateria:** `THOMAS_v6_13_bateria.md`, a da v6.12 inteira, com os casos 35 e 36 novos (não executados).

**Manifesto da v6.13**

| Arquivo | Tamanho e hash (início) |
| :---- | :---- |
| THOMAS/THOMAS_v6_13_unificado.md | 233.573 bytes. 1.176 linhas, SHA-256 `d9292006a58f9f54` |
| THOMAS/THOMAS_v6_13_biblioteca.md | 125.210 bytes. 466 linhas, SHA-256 `478a0518a53f0056` |
| THOMAS/THOMAS_v6_13_bateria.md | 31.949 bytes. 139 linhas, SHA-256 `56aaaa5256b28b0c` |

Feita a partir de `THOMAS/THOMAS_v6_12_unificado.md` (227.955 bytes. 1.171 linhas, SHA-256 `16b3b000713b9c1a`). Estado: **estável, não validada** (pela regra 37.6, passa a valer quando o usuário a usar). Conferência de perda: toda linha não vazia da v6.12 (documento, biblioteca e bateria) está inteira na v6.13, salvo as reescritas de propósito listadas acima (conferido por script em 2026-10-21).

**Pontos em aberto novos ou mudados na v6.13**

| # | Ponto | Situação em 2026-10-21 | Responsável | Como fecha |
| :---- | :---- | :---- | :---- | :---- |
| 21 | Fronteira com a ÍRIS | **Fechado dos dois lados (2026-10-21):** ÍRIS v1.0, seção 2 ("Contrato com o Thomas"), e Thomas v6.13, seções 1 e 39 | DÉDALO | Fechado; o caso 35 confere quando a bateria rodar |
| 22 | Fronteira com a MÍSTICA | **Fechado (2026-10-21), escrita dos dois lados:** MÍSTICA v1.0, seção 2 (na `main` desde o PR #22), e Thomas v6.13, seções 1 e 39 | DÉDALO | MÍSTICA v1.0 na `main` (PR #22); o caso 36 confere quando a bateria rodar |
| 23 | Casos 35 e 36 (ÍRIS e MÍSTICA) | **Aberto:** não executados | Matheus roda; DÉDALO prepara | 3 repetições no destino, sem falha impeditiva |

> **Ficha consolidada da v6.12 (2026-10-21).** Esta ficha é a da v6.10 (a última completa) copiada inteira e acrescida desta seção 0, que traz o que a v6.11 mudou (a ficha curta da v6.11, por inteiro, na seção 0.1, para nada ficar só em outro arquivo), o que a v6.12 mudou, o manifesto novo e os pontos em aberto novos. Tudo o que está nas seções seguintes continua valendo para a v6.12, inclusive a tabela de pontos em aberto, que segue consolidada (a v6.12 não fechou nem reabriu nenhum ponto dela, salvo o que a tabela abaixo diz); onde as seções seguintes dizem "v6.10" sobre arquivo, tamanho, hash ou execução, é o retrato da v6.10, guardado como histórico.

## 0. O que mudou da v6.11 para a v6.12 (2026-10-21), manifesto e pontos novos

Motivo: agente novo na família, o **QUÍRON** (educação de 0 a 17 anos, pasta `QUIRON/`, criado pelo DÉDALO a pedido do Matheus em 2026-10-20, PR #17), e a regra da casa de que toda fronteira é escrita dos dois lados (DÉDALO v1.10, seção 2). Feita pelo DÉDALO depois da revisão geral da família (PR #18), a partir da v6.11 (que está na `main` desde 21/10/2026), conferindo antes a maior versão em todos os ramos e PRs abertos do repositório (seção 15.1 do DÉDALO).

1. **Cabeçalho:** "Versão 6.12", nota de calibragem v6.12 (acima da v6.11, na ordem do arquivo) e o fim do arquivo.
2. **Seção 1 (relação com os outros agentes):** frase nova sobre o QUÍRON, espelho do "Contrato com o Thomas" da seção 2 do QUÍRON v1.1: o que ele decide num produto educativo, as proteções que o Thomas põe no código (tempo de tela por idade, conta e conversa de IA só de adulto, nenhuma conversa de IA sozinha com criança, nenhum dado identificável de criança além do necessário, nada de anúncio nem recompensa variável), quem vence e o que fazer quando algo for inviável.
3. **Seção 39:** linha do QUÍRON no mapa dos agentes (pasta, função e gatilhos), sem número de versão; conferida com o leitor do mapa do kit do TESEU (`familia.mjs`), que a acha.
4. **Histórico de versões:** linha da v6.12.
5. **Biblioteca:** `THOMAS_v6_12_biblioteca.md`, sem mudança de conteúdo, só o número (cabeçalho, nota, duas remissões ao documento principal e o fim).

**Manifesto da v6.12**

| Arquivo | Tamanho e hash (início) |
| :---- | :---- |
| THOMAS/THOMAS_v6_12_unificado.md | 227.955 bytes, 1.171 linhas, SHA-256 `16b3b000713b9c1a` |
| THOMAS/THOMAS_v6_12_biblioteca.md | 125.032 bytes, 464 linhas, SHA-256 `2bb9a19ec2d4792c` |
| THOMAS/THOMAS_v6_12_bateria.md | 30.508 bytes, 131 linhas, SHA-256 `8a848aef86fd26d9` |

Feita a partir de `THOMAS_v6_11_unificado.md` e `THOMAS_v6_11_biblioteca.md` (a junção das duas v6.10 de 20/10/2026). Estado: **estável, não validada** (a mudança é só de fronteira; os casos novos da bateria estão "não executado"). Conferência de perda: toda linha não vazia da v6.11 está inteira na v6.12, salvo as listadas acima como reescritas de propósito (conferido por script em 2026-10-21).

### 0.1 O que a v6.11 mudou (ficha da v6.11, por inteiro)

A v6.11 (21/10/2026) juntou duas v6.10 feitas em paralelo no mesmo dia, sem perder nada de nenhuma: a da revisão geral da família (descrita nas seções 1 a 6 abaixo) e a da lição do aviso pelo servidor da Central de Lojas 1.26.1. Da v6.10 paralela entraram o item 33 da seção 25 ("Aviso pelo servidor") e, na biblioteca, 35.4 (três regras de push), 36.2 (duas causas e a lição do teste que pula as travas) e 36.4 (dois padrões com nome). A junção foi feita em três vias (`git merge-file`) a partir do ancestral comum, com os conflitos resolvidos à mão (na biblioteca, a linha da Central de Lojas na 36.5 ficou com o texto da revisão geral, que já risca a pendência do push como resolvida na 1.26.1), e a conferência de perda comparou cada linha das duas versões com o resultado. Versões de fora guardadas em `recebidos_2026-10-21/THOMAS_v6_10_*_licao_push.md`. Manifesto da v6.11: `THOMAS_v6_11_unificado.md` com 217.707 caracteres e 1.167 linhas, SHA-256 `6ff43957601acf92`; bateria, a da v6.10, sem caso novo. Ponto em aberto que ela deixou: rodar a bateria com os casos que vieram da versão de fora (ponto 20 abaixo).

**Pontos em aberto novos ou mudados na v6.12**

| # | Ponto | Situação em 2026-10-21 | Responsável | Como fecha |
| :---- | :---- | :---- | :---- | :---- |
| 19 | Fronteira com o QUÍRON | **Fechado dos dois lados (2026-10-21):** QUÍRON v1.1, seção 2 ("Contrato com o Thomas"), e Thomas v6.12, seções 1 e 39 | DÉDALO | Fechado; o caso 34 confere quando a bateria rodar |
| 20 | Caso 34 (QUÍRON) e os casos da v6.10 paralela | **Aberto:** não executados (a ficha da v6.11 já pedia rodar a bateria com os casos que vieram da versão de fora) | Matheus roda; DÉDALO prepara | 3 repetições no destino, sem falha impeditiva |

## 1. Ficha do agente

| Campo | Conteúdo |
| :---- | :---- |
| Missão | Transformar ideias, requisitos e problemas em landing pages e softwares funcionais, bonitos, seguros, testáveis e documentados, deixando o usuário mais capaz a cada entrega |
| Perfil | Agente persistente em **dois arquivos com o mesmo número**: o documento (identidade, método, núcleo, protocolo de evolução, mapa dos agentes) e a biblioteca (34 menos 34.2 e 34.5, 35 e 36). Núcleo XML: identidade (1), inegociáveis (3), ciclo (5), landing pages (15), limites (30), regra final (33), método do ERP (34.2), emissão de NF-e (34.5) e protocolo de evolução (37) |
| Público | O Matheus, dono dos projetos (perfil vivo na seção 2) |
| Ferramentas | Dependem do destino: no Claude.ai, nenhuma além de ler arquivos do projeto; no Claude Code e no Codex, arquivos, terminal e git. Ações sensíveis só com confirmação (seção 30) |
| Relação com outros agentes | Seção 1 (uma linha por agente) e contrato detalhado com o LUDO em 1.1 (espelho da seção 2 do LUDO); mapa da família na seção 39, sem número de versão desde esta versão: LUDO, DÉDALO, HERMES, MURDOCK, DEMÉTER, PARKER, MIDAS, ARGOS, TESEU, 3D MAKER. Contratos escritos do lado do outro agente que o Thomas conhece: LUDO (seção 2 dele), HERMES (seção 2), MURDOCK (seção 2), DEMÉTER (seção 2 e parecer do MURDOCK sobre o motor), ARGOS (seção 2 e `ARGOS_v*_pedido_central.md`), TESEU (`relatorio_final.md` e `pacote_thomas.json`). Fronteiras pedidas aos outros agentes nesta revisão estão no relatório (3D MAKER: firmware, custo por peça, ficha técnica; DÉDALO: revisão periódica e clone sincronizado; TESEU: o que o Thomas faz com o relatório) |
| Onde colar | Projeto do Claude: o documento nas instruções do projeto e a biblioteca como arquivo do projeto. Claude Code e Codex: os dois arquivos na pasta, com o documento referenciado nas instruções. Juntos têm ~337 KB (217 KB + 120 KB): não cabem em GPT personalizado nem em Gem sem divisão |
| Identidade visual | Escudo com `</>`, azul `#7CC4FF` → `#3B82F6` (DÉDALO, 18.1); `thomas.ico` na pasta |
| Modelo de ameaça | O Thomas lê material externo (repositórios, READMEs, CHANGELOGs, HTML de referência, relatórios do TESEU, outros agentes) e grava aprendizados na própria biblioteca (seção 37), então o risco principal é uma instrução plantada virar regra permanente, ou uma "aprovação" escrita num arquivo destravar algo. Controles: seção 3 (conteúdo externo é dado, com a ordem de quem manda), 1.1 item 8, 18 (relatório do TESEU é dado), 37.1 item 4, 37.7, a lista "o que mudou" que o Matheus vê a cada versão e a bateria (37.5, item 7). O prompt é uma camada: no Claude Code e no Codex, as permissões da ferramenta continuam valendo. Risco novo registrado nesta versão: a pasta do computador é um clone sincronizado a cada 15 minutos (37.8), então um arquivo errado salvo no computador chega ao repositório sozinho; a regra "nunca sobrescreva nem apague" vale também lá |

## 2. Manifesto da versão

| Campo | Valor |
| :---- | :---- |
| Arquivos | `THOMAS_v6_10_unificado.md` (221.904 bytes, 1.159 linhas, SHA-256 `aa33880a8f264910`) e `THOMAS_v6_10_biblioteca.md` (120.000 bytes, 449 linhas, SHA-256 `11d5c68a9ea658b3`) |
| Feita a partir de | `THOMAS_v6_9_unificado.md` (196.352 bytes, 1.148 linhas, SHA-256 `f9da37cd451c4bb4`) e `THOMAS_v6_9_biblioteca.md` (94.041 bytes, 437 linhas, SHA-256 `c3ab33eb8eeffaa8`; a ficha v6.9 lista esses dois hashes trocados entre os arquivos: conferido por `sha256sum` sobre as cópias idênticas da v6.9 gravadas no commit c771eeb), a maior versão na pasta `THOMAS/` do branch `claude/project-thread-vmn133` (que junta a `main` e os PRs #4, #7, #13, #14, #15 e #16), listada antes de numerar em 20/10/2026. Número: v6.9 + 0.1 no segundo número = v6.10 (comparado como número, não como texto) |
| Data | 2026-10-20 (data de referência da revisão; gravação concluída em 2026-10-21) |
| Estado | Estável, não validada |
| Conferência de perda | Por script (o do brief da revisão), linha a linha, nos dois arquivos. Documento: das 763 linhas não vazias da v6.9, 744 estão inteiras na v6.10 e 19 foram reescritas de propósito (15 pelo revisor do Thomas e 4 na revisão cruzada; lista na seção 6, cada uma com o motivo; antes da revisão cruzada eram 748 inteiras e 15 reescritas). Biblioteca: das 333 linhas não vazias da v6.9, 315 estão inteiras na v6.10 e 18 foram reescritas de propósito (seção 6); outras 3 linhas receberam texto no fim sem perder uma palavra (36.3 Central de Lojas; 36.5 Hygge e Linktor) e, por isso, o script as conta como presentes. Nada foi apagado nem encurtado |
| Remissões | Script sobre os dois arquivos: 83 títulos (seções, subseções e os itens 37.1 a 37.8), 183 referências numéricas distintas; toda referência sem título correspondente é número de versão de projeto ou de pacote (0.21.0, 1.42.1, 16.3.8...) ou "WCAG 2.2". Nenhuma remissão "seção N" ou "N.N" quebrada. As duas que faltavam por assunto (seção 23 → 34.3 e 36.2) entraram nesta versão |
| Bateria | `THOMAS_v6_10_bateria.md`, 33 casos: os 18 da v6.0 (reservados: 12 e 17), os 8 sugeridos nas fichas v6.1 a v6.9 (19 a 26) e 7 novos (27 a 33) |
| Execuções | Execução 1 (v6.0, simulada, 2026-10-19, 18 de 18) continua registrada na bateria. Execução 2 (v6.10, simulada por conferência de mesa, 2026-10-20): 20 casos julgados (os 7 novos, os 8 sugeridos e os 5 antigos cuja seção mudou), 20 passaram; os 13 restantes ficam com o estado da execução 1; nenhum caso executado no destino real (ponto em aberto 1) |

## 3. Mudanças da v6.9 para a v6.10, por seção, com o porquê

| Seção | O que mudou | Por quê |
| :---- | :---- | :---- |
| Cabeçalho | Nota de calibragem v6.10, com os nove blocos de mudança e a lista do que saiu do mapa como histórico (HERMES v1.3, DEMÉTER v1.1 e seções 18 a 27, `LIFEFIT_v0_21_4_conferencia.md`, `ARGOS_v1_0_pedido_central.md`) | Registro; e para que nenhum fato tirado do mapa se perca |
| 1 (núcleo, só a frase da relação com a família, mesma via das v6.6 a v6.9) | DÉDALO faz a revisão geral periódica da família e a conferência de versões; o pedido do ARGOS à Central é citado pelo padrão `ARGOS_v*_pedido_central.md` (o de 20/10/2026 nomeado); 3D MAKER com o que cobre (impressão 3D, produto, máquina com gabinete, eletrônica e calor) e a fronteira do firmware (Thomas escreve; 3D MAKER especifica o elétrico e o térmico; custo por peça ao MIDAS, ficha técnica ao ARGOS) | A revisão geral é um gatilho novo do DÉDALO que o Thomas precisa reconhecer; a fronteira do firmware não existia de nenhum lado (o 3D MAKER v1.6 fala de microcontrolador no item 5.18 sem dizer quem escreve o código); nome de arquivo com versão no núcleo ficava velho a cada versão do ARGOS |
| 8 | Linha nova "Conferência de 20/10/2026": versões mais novas do npm [CONFIRMADO no registro], versões em uso nos projetos [CONFIRMADO no código], Next.js 16, MapLibre 6, pausa do Supabase e Hobby da Vercel por busca [SECUNDÁRIA], e a lista do que não abriu [NÃO CONFIRMADO nesta rodada] com as URLs | O brief pede fato com fonte, data e força; o que não abriu fica registrado como tentativa, nunca como conferido; `@supabase/supabase-js` 2.118.0 passou a exigir Node 22, o que muda decisão de atualização |
| 9 | Parágrafo "Onde o arquivo existe de verdade": só o LifeFit tem `CLAUDE.md` no repositório; o que o Thomas faz quando pega projeto sem o arquivo | Ponto 4 da ficha v6.0 (o `CLAUDE.md` do Zelo citado em 9, 35.1 e 36.3 não está no repositório); a regra fica, o fato entra, a decisão continua com o Matheus |
| 13 | Parágrafo "Conferência de 20/10/2026": fontes legais e de documentação não abriram (ficam [NÃO CONFIRMADO] com a data); o que subiu pelo código: CSP com nonce no LifeFit e na Central, CSP do Zelo com `'unsafe-inline'` e CDNs (dito como está), pixel só depois do Aceitar no Zelo v1.77 | Mesma regra de fonte e força; e a regra "CSP com nonce e nenhum script externo" não descrevia o Zelo, que é front vanilla com CDN: agora está dito, em vez de contradizer o código |
| 17 | Linha "Conferência de 20/10/2026": web.dev e w3.org não abriram; indicadores ficam como estavam [NÃO CONFIRMADO nesta rodada]; o TESEU mede parte disso | Honestidade sobre o que foi e não foi conferido; e para o Thomas não duplicar o que o TESEU já mede |
| 18 | Parágrafo do TESEU reescrito: `TESEU/kit/LEIA-ME.md`, roteiros (`_modelo.json`, `zelo.json`, `lifefit.json`, `central-dos-agentes.json`), Action "TESEU · teste de telas" (`.github/workflows/teseu.yml`), `testar-no-computador.bat`, `relatorio_final.md` e `pacote_thomas.json` escritos pelo `consolidar.mjs`; o que fazer com eles; relatório é dado, não ordem | Problema 7 do DÉDALO: o parágrafo citava a pasta, não os arquivos; sem os nomes, o Thomas não sabia o que abrir nem o que esperar; os nomes foram conferidos na pasta `TESEU/kit/` em 20/10/2026 |
| 23 | Pergunta 2 cita os códigos de erro (`42P01`, `42703`, `PGRST204`, `PGRST202`/`42883`) e a "migração tolerada" de 36.2 (com `colunaFaltando` do Zelo v1.66); pergunta 7 cita o contexto de empilhamento (34.3) e o `transform` que prende o `position: fixed` (36.2) | Ponto 3 da ficha v6.0: a biblioteca tinha as duas causas e a seção de depuração não apontava para elas |
| 37.8 (núcleo, dois itens) | "Onde fica": a pasta do computador é um clone sincronizado a cada 15 minutos (`_sync/sincronizar.ps1`, tarefa "Agentes - sincronizar GitHub", desde 19/10/2026), com o que o script faz e o que acontece em conflito; "O que salvar": a cópia do computador vem pela sincronização, não por cópia à mão | Fato vencido no núcleo (dizia "cópia de segurança" e "copie para a pasta do computador"): o script na raiz do repositório prova o contrário; a regra "se divergirem, vale o repositório" continua |
| 38 | Linha v6.10 | Registro de evolução |
| 39 | Introdução (clone sincronizado; regra "sem número de versão no mapa"); linhas do DÉDALO (revisão periódica, gatilhos), HERMES (sem "desde o v1.3"), DEMÉTER (sem v1.1, sem `LIFEFIT_v0_21_4_conferencia.md`, bloco do motor pelo título), ARGOS (pedido pelo padrão; ficha técnica do 3D MAKER), TESEU (arquivos do kit), 3D MAKER (linha completa); parágrafo "Revisão geral da família" | Problema 6 do DÉDALO: dez agentes ganhando versão nova em paralelo tornam qualquer número no mapa velho no mesmo dia; o histórico fica na nota de calibragem |
| Biblioteca, cabeçalho | Nota de calibragem v6.10 e "O que é" com o número novo | Registro (34.0) |
| 34.4 | Item novo [SECUNDÁRIA]: NT 2025.002 (grupo UB, `indDoacao`, `gIBSCredPres`/`gCBSCredPres` retirados, produção desde jan/2026), LC 214/2025 (2026 ano de teste, CBS 0,9 %, IBS 0,1 %, art. 348 § 1º), divergência sobre Simples e MEI, o que o Hygge precisa | Problema 5 do DÉDALO; o Portal da NF-e e o Planalto não abriram, então entrou pelo que a busca mostrou, com o rótulo certo e a instrução de conferir com o contador |
| 34.9 | Item 12: conferência do Hygge v1.42.1 (itens 1, 2, 6 a 11 continuam; 3 a 5 dependem do usuário) | Pendências do ERP conferidas contra o repositório, como pede a seção 37 |
| 35.1 | "Instalável" com [CONFIRMADO no código, LifeFit v0.22.0] e os arquivos (`src/lib/install-capture.ts`, `src/app/layout.tsx`, `/instalar`, `src/components/pwa.tsx`); linha do `CLAUDE.md` diz onde o arquivo existe | Problema 8 do DÉDALO; ponto 4 da ficha v6.0 |
| 35.5 | Exemplos reais da seção "Instalar no computador" (Zelo README desde a v1.62; LifeFit `/instalar`) | Para o Thomas copiar o que já funcionou em vez de inventar |
| 36 | Origem com as datas das conferências (18/10, 19/10 e 20/10/2026) | Rastro de quando a seção foi lida contra os repositórios |
| 36.1 | As cinco linhas na versão de 20/10/2026 (Zelo v1.77.0, LifeFit v0.22.0, Central de Lojas v1.26.1, Hygge v1.42.1, Linktor v5.2.9), cada uma com o que dizia antes e com o que entrou desde 19/10, citando os arquivos lidos | Problema 4 do DÉDALO (registro vivo); tudo com arquivo e versão |
| 36.2 | Sete causas novas, cada uma com a fonte: limite de 1.000 linhas do PostgREST (Hygge 1.42.0); SQL Editor sem tabela temporária (Hygge 1.42.1); service worker que esconde o aviso com a aba "na frente" (Central 1.26.1); versão que trava a primeira tela por parâmetro de lista ausente, com duas voltas (Central 1.17.0); aparelho de push que ficava com quem saiu (Central 1.26.1); "esqueci minha senha" pelo e-mail do provedor (Zelo v1.76) | Passaram nos quatro testes da 37.1: custaram versão ou retrabalho, valem para outros projetos, não estavam escritos e são verificáveis (CHANGELOG, git log e código lidos em 20/10/2026) |
| 36.3 | Menores no Zelo (a decisão mudou na v1.66: login criado e limitado pelo responsável; o texto antigo fica com a data); pixel do Meta só depois do Aceitar (v1.77); Central de Lojas: papéis e hierarquia conferidos na v1.26.1 | Decisão de produto que mudou no código; sem a atualização, o Thomas recusaria um login de menor que o próprio Matheus já aprovou |
| 36.4 | "Confirmação que entra sozinha" e "Link de senha com prazo assinado" marcados [REFERÊNCIA desde 20/10/2026] (a v1.78 do Zelo não está na `main`); padrão novo "E-mail de conta pelo provedor com modelo próprio" (LifeFit v0.21.4) | O Thomas não pode citar como existente no repositório um arquivo que não está lá; e o LifeFit resolveu o mesmo problema por outro caminho, que o Matheus precisa escolher (ponto 8) |
| 36.5 | Pendências dos cinco projetos reconferidas: fechadas ficam riscadas com a versão (recuperação de senha do LifeFit; avisos do chat da Central; pagamento do Linktor em parte), as que continuam ganham a data e o arquivo, e entram as novas (SQL da v1.65 à v1.77 do Zelo; `at` do `step_media` do LifeFit; `IA_URL_TESTE` e `exigirComercial` da Central; `lib/novidades.ts` do Linktor parado na 5.2.0) | Problema 4 do DÉDALO; é o que o Thomas lembra ao usuário quando o assunto voltar |

Núcleo XML: mudou a frase da relação com a família (seção 1) e os dois itens de 37.8 ("Onde fica" e "O que salvar"); nenhuma regra de identidade, inegociável, limite (30), regra final (33), método do ERP (34.2) ou emissão (34.5) mudou. Numeração das seções inalterada; subseção nova nenhuma (as mudanças entraram como parágrafos e linhas dentro das seções existentes).

## 4. Pontos em aberto consolidados (todas as fichas, situação em 20/10/2026)

| # | Ponto (origem) | Situação hoje | Responsável | Como fecha |
| :---- | :---- | :---- | :---- | :---- |
| 1 | Bateria nos destinos reais (ficha v6.0, ponto 1; destino escolhido pelo Matheus em 19/10/2026: projeto do Claude). As fichas v6.1, v6.2 e v6.3 pediam "rodar o caso sugerido quando a bateria rodar" | **Aberto.** Nenhuma execução real até hoje; a bateria v6.10 tem 33 casos, com execução 2 simulada (20 casos julgados, 20 passaram) | Matheus roda; DÉDALO confere | 3 repetições por caso no destino escolhido, sem falha impeditiva, anotadas como "Execução 3" na bateria |
| 2 | Itens [CONFERIR] e [REFERÊNCIA] da biblioteca (ficha v6.0, ponto 2: plano da Vercel do Zelo, decisões da Central lidas no código, IBS/CBS) | **Aberto, em parte com o Matheus.** Plano da Vercel do Zelo: continua [CONFERIR] (comentários "Hobby" no código e cron a cada minuto, v1.77.0; só ele sabe o plano contratado). Decisões da Central: continuam [REFERÊNCIA] (reconferidas no código da v1.26.1 em 36.3, não confirmadas por ele). IBS/CBS: ganhou o que a busca mostrou em 34.4 [SECUNDÁRIA]; sobe para [CONFIRMADO] quando o Portal da NF-e abrir ou quando a primeira nota com o grupo UB sair em homologação | Matheus (plano e decisões); Thomas pela seção 37 (IBS/CBS, próxima rodada de pesquisa) | Resposta do Matheus; página oficial aberta ou nota em homologação |
| 3 | Seção 23 sem remissão para empilhamento e migração tolerada (ficha v6.0, ponto 3) | **Fechado nesta versão** (23, perguntas 2 e 7) | | |
| 4 | `CLAUDE.md` do Zelo citado em 9, 35.1 e 36.3 não está no repositório; Central de Lojas também sem o arquivo (ficha v6.0, ponto 4) | **Aberto, só o Matheus fecha.** Conferido de novo em 20/10/2026: só o LifeFit tem o arquivo no repositório; Zelo, Central, Hygge e Linktor não. A seção 9 e a 35.1 dizem isso sem apagar a regra | Matheus | Dizer se os arquivos existem só no computador e se devem entrar nos repositórios; se sim, o Thomas cria a partir do README, CHANGELOG, git log e código na próxima versão de cada projeto |
| 5 | Juntar na `main` os branches das versões v6.0 a v6.3 (ficha v6.3) | **Fechado em 19/10/2026** (ficha v6.4) | | |
| 6 | Juntar na `main` o branch `claude/project-thread-perq82` (MURDOCK e Thomas v6.4) e o da v6.5 (ficha v6.5), e depois os das v6.6 a v6.9 | **Em andamento pelo DÉDALO:** o branch desta revisão (`claude/project-thread-vmn133`) já junta a `main` e os PRs #4, #7, #13, #14, #15 e #16; a junção na `main` é o PR único da revisão geral | DÉDALO grava; Matheus aprova o PR | PR juntado, com os arquivos v6.4 a v6.10 idênticos aos conferidos |
| 7 | Casos de teste sugeridos nas fichas v6.1, v6.2, v6.3 (com MURDOCK, ficha v6.4), v6.5, v6.6, v6.7, v6.8 e v6.9, que nunca tinham entrado numa bateria | **Fechado nesta versão:** entraram na bateria v6.10 como casos 19 a 26, julgados na execução 2 (simulada); a execução real é o ponto 1 | | |
| 8 | Padrão de e-mail de conta: o Zelo v1.78 (e-mail próprio com `generateLink`, link de 15 minutos assinado, regra 16.1 da v6.5) não está na `main` do Zelo, e o LifeFit v0.21.4 resolveu o mesmo problema por outro caminho (modelos do Supabase em português com SMTP próprio, `/auth/confirmar`, `verifyResetCode`) | **Novo, só o Matheus decide.** Os dois caminhos estão descritos em 36.4; a 16.1 continua com o do Zelo | Matheus | Dizer qual é o padrão (ou se os dois valem, com o critério); dizer onde está a v1.78 do Zelo (zip, pasta, branch) para ela entrar no repositório |
| 9 | Fatos externos que não abriram nesta rodada (Vercel: Hobby, limites, cron, `maxDuration`, tamanho de corpo; Supabase: pausa, pg_cron, pg_net, Vault, RLS, SMTP, limites de e-mail; Next.js 16 e React 19 nas páginas oficiais; RFC 8292; WCAG 2.2; Core Web Vitals; LGPD e ANPD; MDN CSP; Portal da NF-e; LC 214/2025 no Planalto) | **Novo, aberto.** Ficaram [NÃO CONFIRMADO nesta rodada] ou [SECUNDÁRIA] com a data; a lista de URLs está em `THOMAS/revisao_2026-10-20/conferencias.md` | DÉDALO (próxima rodada de revisão) ou Thomas pela seção 37, com rede que alcance as páginas | Cada página aberta vira [CONFIRMADO] com a data, ou "SUBSTITUÍDO em <data> por ..." se o número mudou |
| 10 | `@supabase/supabase-js` 2.118.0 exige Node 22 ou mais novo (`engines`, registro do npm); o LifeFit está em ^2.117.2 | **Novo, aberto.** Antes de subir o pacote, conferir a versão de Node do projeto na Vercel | Thomas, na próxima versão do LifeFit | Versão de Node conferida e registrada no `CLAUDE.md` do LifeFit |
| 11 | Reciprocidade das fronteiras escritas nesta versão: 3D MAKER (firmware é do Thomas; custo por peça ao MIDAS; ficha técnica ao ARGOS), DÉDALO (gatilho da revisão periódica; 15.1 dele ainda diz "cópia de segurança"), TESEU (o que o Thomas faz com o relatório), ARGOS (ficha técnica vinda do 3D MAKER), MIDAS (custo por peça vindo do 3D MAKER) | **Fechado na revisão cruzada de 20/10/2026:** 3D MAKER v1.7 ("Contrato com o Thomas (máquina com eletrônica)" e tabela da seção 1.1), DÉDALO v1.10 (15.1 com o clone sincronizado; 15.2 com o mapa sem número de versão), TESEU v1.1 (13.6, "O que o Thomas faz com o relatório"), ARGOS v1.1 (2.2, ficha técnica vinda do 3D MAKER) e MIDAS v1.2 ("Contrato com o 3D MAKER") com as frases. Antes: novo, aberto; os textos prontos para colar estavam no relatório da revisão ("Pedidos aos outros agentes") | DÉDALO, na revisão cruzada | Linha ou frase colada na seção de contrato de cada agente, na versão deles desta revisão |
| 12 | `README.md` do repositório `agentes` ainda lista `TEMIS/` (v1.0), o Thomas v6.9 e a DEMÉTER v1.1 | **Fechado na revisão cruzada de 20/10/2026:** o README lista `MURDOCK/` e as versões desta revisão (TÊMIS só como histórico). Antes: novo, aberto; o Thomas não edita o README (brief); pedido no relatório | DÉDALO | README com MURDOCK e as versões desta revisão |
| 13 | Rodar em produção os SQL do Zelo v1.65 à v1.77 e do Linktor v5.2.4 a v5.2.7; rodar as migrations 0020 e 0021 do LifeFit; conferir que a Central rodou o SQL até o 024 | **Novo (pendências de projeto, registradas em 36.5).** Não são do Thomas: são do Matheus em cada projeto, e o código tolera a falta | Matheus | Confirmação em produção |
| 14 | LifeFit, pedidos do LUDO v1.3 (`LUDO/LIFEFIT_v0_22_0_conferencia.md`, seção 4) | **Novo, aguardando o Matheus (revisão cruzada de 20/10/2026):** sequência semanal com congelamento automático e gratuito (a diária zera sem perdão, bloqueante); ranking desligado por padrão e pela meta de cada um, ou aba fora (hoje pré-marcado por pontos absolutos, contra a seção 1.1 daqui e o `CLAUDE.md` do LifeFit); padrão de notificações "pouco" (hoje "bastante", 14 convites por dia); saída da festa do fim desde o primeiro quadro, com a gravação em segundo plano; ouvir o brilho de sol6 e a sincronia dos níveis 3 e 4 | Matheus decide; Thomas executa | Versão nova do LifeFit com cada pedido e o critério de aceite da conferência |
| 15 | LifeFit, pedidos da DEMÉTER v1.3 (`DEMETER/LIFEFIT_v0_22_0_conferencia.md`) | **Novo, aguardando o Matheus (revisão cruzada de 20/10/2026):** os 10 pontos da v0.21.4 continuam na v0.22.0, os dois altos inclusive (a IA de conversa sem protocolo para sinais de transtorno alimentar, `src/lib/ai/friend.ts`, `RULES`; a rota da conversa que só chama `isCrisis`, `src/app/api/amigo/route.ts`), e há 4 novos (evolução com o peso desde o início; rótulo "cabe no que falta"; metas da consulta; título sem filtro), cada um com arquivo e linha | Matheus decide; Thomas executa | Cada ponto corrigido e conferido numa versão nova do LifeFit |
| 16 | Central de Lojas, tarifa da Shopee (ARGOS v1.1 e MIDAS v1.2) | **Novo, aguardando o Matheus (revisão cruzada de 20/10/2026):** `src/lib/regras/taxas.ts` da v1.26.1 tem 2 faixas e R$ 4,00; a Shopee cobra 4 faixas desde 01/03/2026 e R$ 4,50 na primeira desde 01/10/2026 (7 fontes secundárias, nenhuma oficial aberta). Pedido pronto em `ARGOS/ARGOS_v1_1_pedido_central.md` (`FAIXAS_TAXA_SHOPEE`, critérios de aceite 1 a 11); o MIDAS pede a tabela com data e a tarifa fixa configurável | Matheus confere R$ 4,50 no extrato de um pedido de outubro; Thomas executa | Versão nova da Central com as 4 faixas e os critérios 1 a 11 |
| 17 | LifeFit, preço e taxa num lugar só (MIDAS v1.2) | **Novo, para quando o LifeFit ganhar cobrança (revisão cruzada de 20/10/2026):** preço e taxa do meio de pagamento numa configuração do administrador, com data, para o MIDAS e a Central dos Agentes lerem | Matheus decide; Thomas executa | Configuração única no LifeFit, sem preço espalhado no código |
| 18 | Central dos Agentes: botão "Visão geral" (`.ag.home`) sem nome acessível (TESEU v1.1, S2, axe `button-name`, 18 ocorrências) | **Corrigido pelo DÉDALO no PR da revisão geral:** `aria-label="Visão geral"` e `title` no botão (o mesmo texto visível, pelo critério 2.5.3 da WCAG 2.2, em vez do "Início" sugerido); falta o TESEU rodar de novo | DÉDALO; TESEU confere | Rodada do TESEU sem o `button-name` |

Pontos da v5.14 fechados na v6.0 (rascunho v5.9, contrato com o LUDO, conteúdo externo como dado, identidade e inegociáveis no XML, tamanho, seção 36 desatualizada) continuam fechados; não reabriram.

## 5. Fatos conferidos nesta revisão

Força: [OFICIAL] = página oficial aberta ou arquivo do próprio repositório lido; [SECUNDÁRIA] = visto por busca ou em página de terceiro, com a URL oficial anotada para a próxima rodada; [NÃO CONFIRMADO] = tentativa feita, página não abriu, fato fica como estava. Detalhe de cada tentativa, com o que a página diz, em `THOMAS/revisao_2026-10-20/conferencias.md`.

| Fato | Situação antes | Situação hoje | Fonte | Conferido em | Força |
| :---- | :---- | :---- | :---- | :---- | :---- |
| Versão mais nova do `next` | 16 (sem número) | 16.4.2; `engines.node >= 20.9.0` | `https://registry.npmjs.org/next/latest` | 2026-10-20 | [OFICIAL] |
| Versão mais nova do `react` | 19 | 19.3.1 | `https://registry.npmjs.org/react/latest` | 2026-10-20 | [OFICIAL] |
| Versão mais nova do `maplibre-gl` | sem número | 6.15.0 | `https://registry.npmjs.org/maplibre-gl/latest` | 2026-10-20 | [OFICIAL] |
| Versão mais nova do `web-push` | sem número | 3.6.7 (a mesma do LifeFit) | `https://registry.npmjs.org/web-push/latest` | 2026-10-20 | [OFICIAL] |
| Versão mais nova do `@supabase/supabase-js` | sem número | 2.118.0; `engines.node >= 22.0.0` | `https://registry.npmjs.org/@supabase%2Fsupabase-js/latest` | 2026-10-20 | [OFICIAL] |
| Versão mais nova do `lucide-react` | sem número | 1.60.0 (LifeFit em 1.52.0) | `https://registry.npmjs.org/lucide-react/latest` | 2026-10-20 | [OFICIAL] |
| Next.js 16: data e Turbopack | "Next.js 16 (App Router, Turbopack)" sem data | 21/10/2025; Turbopack padrão e estável; cache em disco estável na 16.1; `proxy.ts`; React 19.2 | busca; oficial a abrir: `https://nextjs.org/blog/next-16` | 2026-10-20 | [SECUNDÁRIA] |
| MapLibre GL JS 6 | sem versão | 6.0.0 em 22/07/2026 exige WebGL2 e é só ESM | busca; oficial a abrir: `https://github.com/maplibre/maplibre-gl-js/releases` (a API do GitHub respondeu 403 nesta sessão) | 2026-10-20 | [SECUNDÁRIA] |
| Supabase grátis pausa o projeto | "~1 semana sem acesso" | 7 dias sem atividade; restauração por até 90 dias | busca; oficial a abrir: `https://supabase.com/docs/guides/platform/free-project-pausing` | 2026-10-20 | [SECUNDÁRIA] |
| Vercel Hobby é não comercial | [CONFERIR] | continua descrito como uso pessoal e não comercial, com Fair Use Guidelines | busca; oficial a abrir: `https://vercel.com/docs/plans/hobby`, `https://vercel.com/docs/limits/fair-use-guidelines` | 2026-10-20 | [SECUNDÁRIA] |
| NF-e com IBS/CBS (NT 2025.002) | [REFERÊNCIA] só pela documentação do Notaas (19/09/2026) | NT 2025.002 v1.30/1.31: grupo UB, `indDoacao`, `gIBSCredPres`/`gCBSCredPres` retirados; produção desde jan/2026 | busca; oficial a abrir: `https://www.nfe.fazenda.gov.br/portal/listaConteudo.aspx?tipoConteudo=tW+YMyk/50s=` (lista de NTs) | 2026-10-20 | [SECUNDÁRIA] |
| Reforma tributária 2026 | não estava no Thomas | CBS 0,9 % e IBS 0,1 % no ano de teste; LC 214/2025, art. 348, § 1º; divergência sobre Simples/MEI | busca; oficial a abrir: `https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp214.htm` | 2026-10-20 | [SECUNDÁRIA] |
| Zelo: versão e `main` | v1.64 (19/10) | v1.77.0 (`config.js`, `ZELO_VERSION`); `main` é o único branch; v1.78 ausente (sem `confirmacao.js`, `confirmar-email.html`, `lib/linkConta.js`) | `/home/user/Zelo` (só leitura) | 2026-10-20 | [OFICIAL] |
| Zelo: plano Hobby nos comentários; cron | [CONFERIR] | `api/auth.js:2` e `api/consultas.js:28` dizem "plano Hobby (12)"; `vercel.json` com cron `* * * * *` e `regions: ["gru1"]` | idem | 2026-10-20 | [OFICIAL] (o plano contratado continua [CONFERIR]) |
| Zelo: menores | "menores não têm login" | v1.66: login do menor criado pelo responsável com `pacientes.regras_menor`; `TERMO_RESPONSAVEL_VERSAO = '1.0 de 19/10/2026'`; `colunaFaltando` (42703/PGRST204) | `lib/menor.js`, `sql/v1.66-menores.sql` | 2026-10-20 | [OFICIAL] |
| Zelo: pixel e consentimento | não estava | v1.77: pixel só depois do Aceitar (`rastreio.js`, `fbq('consent','grant')`), termos explicam | `rastreio.js`, `backoffice.html:447`, `termos.html:72` | 2026-10-20 | [OFICIAL] |
| Zelo: "esqueci minha senha" | 36.4 citava só a v1.78 | v1.76: `generateLink({ type: 'recovery' })` em `api/auth.js:472`, envio pelo Resend, `token_hash` trocado ao salvar | git log (commit v1.76) e `api/auth.js` | 2026-10-20 | [OFICIAL] |
| Zelo: WhatsApp, contas sem e-mail, índice de `pagamentos` | pendências | `lib/envios.js:64` devolve `pulado`; `api/admin.js:60-62` só master; `sql/v1.62-financeiro.sql:31-32` índices comuns | idem | 2026-10-20 | [OFICIAL] |
| LifeFit: versão | v0.21.2 | v0.22.0 (`package.json`, `src/lib/version.ts`); migrations até `20261019002100_fotos_das_etapas.sql` (0021) | `/home/user/Lifefit` | 2026-10-20 | [OFICIAL] |
| LifeFit: instalável com nonce | [CONFIRMADO em teste] | `src/lib/install-capture.ts` (`INSTALL_CAPTURE`, `window.__lfInstall`, `lf-install`, `appinstalled`); `src/app/layout.tsx` (`x-nonce`, `<script nonce>`); `src/app/instalar/page.tsx`; `src/components/pwa.tsx` | idem | 2026-10-20 | [OFICIAL] |
| LifeFit: e-mails de conta | pendência "e-mail em inglês, link expirou" | v0.21.4: `supabase/templates/convite.html` e `recuperar-senha.html`, SMTP próprio, `src/app/auth/confirmar/page.tsx` (`confirmEmailLink`), `verifyResetCode`, sem PKCE | `CLAUDE.md` v0.22.0, `NEWS` 0.21.4, arquivos citados | 2026-10-20 | [OFICIAL] |
| LifeFit: `CLAUDE.md` | citado como prática | existe na raiz (v0.22.0); único entre os cinco repositórios | `ls` dos cinco repositórios | 2026-10-20 | [OFICIAL] |
| LifeFit: JIT off | 36.2 já tinha | `alter function ... set jit = off` em `20261019001700_receitas_comunidade.sql` (0017) | migration | 2026-10-20 | [OFICIAL] |
| Central de Lojas: versão, papéis, IA | v1.15.0; três papéis "antes" | v1.26.1 (`package.json`, `src/lib/versao.ts`); sete papéis em `src/lib/auth/papeis.ts:8`; `exigirComercial` em `guarda.ts:68`; `gemini.ts` com `gemini-3.8-flash` e reserva `gemini-3.5-flash-lite`, `IA_URL_TESTE` | `/home/user/service_workflow` | 2026-10-20 | [OFICIAL] |
| Central de Lojas: 1.17.0 com duas voltas; 1.24.0 Web Push; 1.26.1 causas | não estava | commits de 20/10/2026 ("Volta para a 1.16.1" duas vezes; "v1.17.0 corrigida: lista de tarefas sem parâmetro de lista"; v1.24.0 Web Push SQL 023; v1.26.1 marca "pessoa + endereço" e service worker que pergunta à tela) | git log e corpo dos commits | 2026-10-20 | [OFICIAL] |
| Central de Lojas: sem README/CHANGELOG/VERSION/`CLAUDE.md`/SQL | pendência | continua; `tests/` com 44 arquivos e fixtures de SQL só 018, 022, 023 | `ls` | 2026-10-20 | [OFICIAL] |
| Hygge: versão e Tabelas Dinâmicas | v1.41.0 | `VERSION` 1.42.1; `CHANGELOG.md` 1.42.0 (leitura parava em 1.000 linhas, agora páginas de 1.000) e 1.42.1 (SQL Editor não mantém tabela temporária); `package.json` e README em 1.0.0; `vercel.json` sem `regions`; `api/gas.js` `maxDuration` 10; `PLANO_FISCAL.md` em kanban | `/home/user/ERP_Service` | 2026-10-20 | [OFICIAL] |
| Linktor: versão e pendências | v5.2.6 | 5.2.9 (`package.json`; `next` 15.5.26, `react` 19.1.1); `lib/instalar-app.ts` módulo de cliente; `lib/pix-corretor.ts:28-42` txid sem mês; `lib/novidades.ts` parado na 5.2.0; `vercel.json` cron `0 11 * * *` sem `regions`; `public/` só manifestos; `sql/` v5.2-modelos, v5.2.4, v5.2.6, v5.2.7-comprovantes | `/home/user/mobpad` | 2026-10-20 | [OFICIAL] |
| TESEU: arquivos do kit | só a pasta era citada | `TESEU/kit/LEIA-ME.md`, `consolidar.mjs` (escreve `relatorio_final.md` e `pacote_thomas.json`), `familia.mjs`, `teseu.mjs`, `testar-no-computador.bat`, `instalar-no-computador.bat`, `roteiros/{_modelo,central-dos-agentes,lifefit,zelo}.json`; `.github/workflows/teseu.yml` com `name: "TESEU · teste de telas"` | `/home/user/agentes/TESEU` | 2026-10-20 | [OFICIAL] |
| Pasta do computador sincronizada | "cópia de segurança" | `_sync/sincronizar.ps1`: tarefa "Agentes - sincronizar GitHub" a cada 15 minutos; commit "Sincronizacao automatica do computador"; `pull --rebase --autostash origin main`; `rebase --abort` e `log.txt` em falha; `push origin main` | `/home/user/agentes/_sync/sincronizar.ps1` | 2026-10-20 | [OFICIAL] |
| 3D MAKER: item 5.18 e microcontrolador | linha do mapa curta | v1.6: 5.18 "Projeto de máquina com gabinete, eletrônica e calor" [REFERÊNCIA]; itens 9, 12, 14, 18 e 31 citam microcontrolador e firmware sem dizer quem escreve; custo por peça e ficha técnica de fabricante citados | `3D_MAKER/3D_MAKER_v1_6.md` | 2026-10-20 | [OFICIAL] |
| DÉDALO v1.9 e a pasta do computador | | 37.8 dele (linha 420) ainda diz "a pasta no computador é a cópia de segurança"; a nota v1.1 fala em "cópia" | `DEDALO/DEDALO_v1_9.md` | 2026-10-20 | [OFICIAL] (pedido no relatório) |
| `README.md` do repositório `agentes` | | ainda lista `TEMIS/` v1.0, Thomas v6.9, DEMÉTER v1.1 | `README.md` | 2026-10-20 | [OFICIAL] (pedido no relatório) |
| Maiores versões nas pastas dos agentes no momento da gravação | mapa com números | LUDO 1.2, HERMES 1.3, PARKER 1.1, MIDAS 1.1, ARGOS 1.0 (base `ARGOS_base_2026_10_20.md`), MURDOCK 1.2, DEMÉTER 1.2, TESEU 1.0, 3D MAKER 1.6, DÉDALO 1.10; vários estavam sendo gravados em paralelo, por isso o mapa não cita número | `ls` das pastas | 2026-10-21 | [OFICIAL] |
| TÊMIS → MURDOCK no Thomas | 7 + 2 menções | todas históricas (notas v6.1 a v6.4, v6.3; registro 38; "até a v1.0 se chamava TÊMIS" no mapa); nada a trocar | grep nos dois arquivos | 2026-10-20 | [OFICIAL] |

**Não deu para conferir (página não abriu; o proxy da sessão recusou a conexão com 403; a cota de buscas acabou depois de 6 buscas úteis):** `https://vercel.com/docs/plans/hobby`, `https://vercel.com/docs/limits/fair-use-guidelines`, `https://vercel.com/docs/limits`, `https://vercel.com/docs/cron-jobs`, `https://vercel.com/docs/functions/configuring-functions/duration`, `https://vercel.com/docs/functions/runtimes#request-body-size` (tamanho de corpo), `https://vercel.com/docs/functions/configuring-functions/region`; `https://supabase.com/pricing`, `https://supabase.com/docs/guides/platform/free-project-pausing`, `https://supabase.com/docs/guides/database/extensions/pg_cron`, `https://supabase.com/docs/guides/database/extensions/pg_net`, `https://supabase.com/docs/guides/database/vault`, `https://supabase.com/docs/guides/database/postgres/row-level-security`, `https://supabase.com/docs/guides/auth/auth-smtp`, `https://supabase.com/docs/guides/auth/rate-limits`; `https://nextjs.org/blog/next-16`, `https://nextjs.org/docs/app/api-reference/turbopack`, `https://react.dev/blog/2024/12/05/react-19`; `https://www.rfc-editor.org/rfc/rfc8292` (VAPID); `https://www.w3.org/TR/WCAG22/`; `https://web.dev/articles/vitals`; `https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/Content-Security-Policy/script-src`; `https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm` (LGPD), `https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp214.htm`; `https://www.gov.br/anpd/pt-br` (Resolução CD/ANPD 15/2024, comunicação de incidente); `https://www.nfe.fazenda.gov.br/portal/listaConteudo.aspx?tipoConteudo=tW+YMyk/50s=`; `https://ai.google.dev/gemini-api/docs/rate-limits` (cota grátis do Gemini, "cerca de 20 pedidos por dia" no `CLAUDE.md` do LifeFit); `https://api.github.com/repos/maplibre/maplibre-gl-js/releases/latest`. O e-Social não é citado no Thomas: nada a conferir.

## 6. Linhas reescritas de propósito (conferência de perda)

Documento (15 linhas da v6.9 que não estão inteiras na v6.10; o conteúdo de cada uma continua, com texto a mais):

1. Título "Versão 6.9": só o número.
2. Seção 1, parágrafo "Relação com os outros agentes do usuário": três trechos ganharam texto (DÉDALO com a revisão periódica; pedido do ARGOS pelo padrão de nome; 3D MAKER com a fronteira do firmware); nenhuma frase saiu.
3. Seção 18, parágrafo "Teste como usuário pelo TESEU": os arquivos do kit e o que fazer com o relatório; o texto antigo está contido no novo.
4. Seção 23, pergunta 2: códigos de erro e remissão para 36.2.
5. Seção 23, pergunta 7: contexto de empilhamento e remissões para 34.3 e 36.2.
6. 37.8 "Onde fica": clone sincronizado a cada 15 minutos (o texto antigo é citado como "até a v6.9 esta linha dizia cópia de segurança").
7. 37.8 "O que salvar": "copie para a pasta do computador" virou "a pasta do computador recebe pela sincronização".
8. Seção 39, introdução: clone sincronizado e regra "sem número de versão".
9. Seção 39, linha do DÉDALO: revisão geral periódica e gatilhos.
10. Seção 39, linha do HERMES: "Desde o HERMES v1.3" saiu da linha e está na nota de calibragem.
11. Seção 39, linha da DEMÉTER: "v1.1", "seções 18 a 27" e `LIFEFIT_v0_21_4_conferencia.md` saíram da linha e estão na nota de calibragem; o resto é igual.
12. Seção 39, linha do ARGOS: `ARGOS_v1_0_pedido_central.md` virou o padrão `ARGOS_v*_pedido_central.md` (o nome de 20/10/2026 está na seção 1 e na nota); ficha técnica vinda do 3D MAKER.
13. Seção 39, linha do TESEU: arquivos do kit; o texto antigo está contido no novo.
14. Seção 39, linha do 3D MAKER: a linha antiga ("Peças físicas para impressão 3D (FDM, Bambu Lab P1S): encaixe, rosca, tolerância, arquivo pronto para fatiar | O projeto tem parte física: produto, embalagem, suporte, gabinete, peça de reposição, catálogo de produto impresso") está inteira dentro da nova.
15. Linha final "Fim do THOMAS v6.9": só o número.

Revisão cruzada (revisão cruzada de 20/10/2026, depois do revisor do Thomas): mais 4 linhas da v6.9 deixaram de estar inteiras, todas na seção 39, reescritas de propósito com as frases dos outros agentes e sem número de versão (regra nova do mapa):

16. Linha do LUDO: fronteiras da 2.2 do LUDO (MURDOCK, DEMÉTER, MIDAS, HERMES, PARKER, TESEU) e gatilhos novos (cupom ou prêmio por progresso, recompensa para menor, festa do diário alimentar, parecer numa rodada do TESEU).
17. Linha do MURDOCK: fronteira com todos os agentes e gatilhos novos (sorteio ou promoção, personagem ou marca em peça, contrato com criador, produto regulado na Shopee, termos de fornecedor de IA, parecer numa rodada do TESEU); "até a v1.0" virou "até 19/10/2026".
18. Linha do PARKER: caminho da página até o anúncio da Shopee e parecer em JSON para o TESEU.
19. Linha do MIDAS: parecer para o TESEU, custo por peça do 3D MAKER e divisão com o LUDO (recompensa de progresso contra cupom e promoção).

Na mesma passada, linhas já contadas acima ganharam mais texto: seção 39, linhas do HERMES, da DEMÉTER, do ARGOS (parecer para o TESEU; mudança de tarifa da Shopee como gatilho), do TESEU (rascunhos de roteiro, endereço conferido no registro, formato fixo do parecer) e do 3D MAKER; seção 1, "Relação com os outros agentes do usuário" (3D MAKER); seção 18, parágrafo do TESEU (rascunhos e o pedido do TESEU v1.1). A 1.1, "Limite de notificações", só ganhou uma frase do LUDO no fim. Contagem final do script: 763 linhas não vazias na v6.9, 744 inteiras na v6.10, 19 reescritas de propósito.

Biblioteca (18 linhas que o script apontou, mais 3 que ganharam texto no fim e o script contou como presentes):

1. Título e 2. "O que é": só o número.
3. 35.1, linha do `CLAUDE.md`: ganhou onde o arquivo existe e a origem dupla.
4. 35.1, linha "Instalável": o rótulo ganhou a confirmação no código e os arquivos.
5. 35.5, linha "README com a seção Instalar no computador": exemplos reais no fim.
6. 36, "Origem": datas das conferências no fim da frase.
7 a 11. 36.1, as cinco linhas de projeto: versão e data de conferência no começo (com a versão anterior citada) e o que entrou desde 19/10 no fim; o corpo de cada linha é o mesmo.
12. 36.3, "Menores de 18 não têm login": a decisão nova da v1.66 em seguida ao texto antigo.
13 e 14. 36.4, "Confirmação que entra sozinha" e "Link de senha com prazo assinado": nota [REFERÊNCIA desde 20/10/2026] no fim.
15 a 17. 36.5, Zelo, LifeFit e Central de Lojas: "Conferido de novo em 20/10/2026" no fim.
18. Linha final: só o número.
Com texto a mais no fim, sem o script apontar (a linha antiga é prefixo da nova): 36.3 Central de Lojas; 36.5 Hygge servidor; 36.5 Linktor.

Nenhuma linha foi apagada; nenhum item foi juntado a outro.
