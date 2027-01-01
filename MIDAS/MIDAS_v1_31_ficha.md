# MIDAS v1.31 · Ficha, manifesto, mudanças e pontos em aberto

> **Ficha consolidada da v1.31 (2027-01-01).** É a ficha da v1.30 copiada inteira, mais esta seção 0 do topo. O que valia na v1.30 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.30 para a v1.31 (2027-01-01), manifesto e pontos

**Pedido.** O Matheus pediu em 01/01/2027: *"Eu preciso que você compile tudo que a gente aprendeu aqui, suba nos agentes (...) só para os agentes os conhecimentos novos."* "Aqui" é o projeto das lojas da Shopee: entrou só o que foi aprendido depois da rodada de 30/12/2026 (PR #104) e que este agente ainda não dizia.

| Seção | Mudança |
| :---- | :---- |
| 10.10 (nova) | Preço mínimo no marketplace e opção de entrada |
| 22 | Item 27 |

**Conferência.** `DEDALO/scripts/conferir_perda.py MIDAS/MIDAS_v1_30.md MIDAS/MIDAS_v1_31.md`: só o cabeçalho (o número da versão) saiu; o resto da versão anterior está inteiro. `DEDALO/scripts/reciprocidade.py`: 0 lacunas (nenhuma fronteira mudou nesta versão). Nenhum dado de comprador, chave, senha, CNPJ ou faturamento entrou.

**Manifesto.** `MIDAS/MIDAS_v1_31.md` (212792 bytes, 1239 linhas, SHA-256 `d996d852f1225a07`), feita a partir de `MIDAS/MIDAS_v1_30.md` (209470 bytes, 1212 linhas, SHA-256 `431039072c844b55`); a ficha (esta); a skill regerada. Bateria sem mudança.

**Estado.** Estável, não validada (a bateria não rodou de novo; as regras vêm do uso real, com a força dita em cada uma).

**Ciclo desta versão (DÉDALO 15.3).**
- *Hipótese desta versão:* oferta só no kit menor traz visita sem baixar o preço do kit maior
- *Como vamos saber:* em 14 dias, a fatia de pedidos de kit maior e o lucro por visita no produto em teste
- *Resultado:* sem dado ainda (01/01/2027).

**Pontos novos em aberto.** o Matheus escolher qual ideia testar primeiro; imposto real no lugar dos 10%.

---

# MIDAS v1.30 · Ficha, manifesto, mudanças e pontos em aberto

> **Ficha consolidada da v1.30 (2026-12-30).** É a ficha da v1.29 copiada inteira, mais esta seção 0 do topo. O que valia na v1.29 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.29 para a v1.30 (2026-12-30), manifesto e pontos

**Pedido.** Varredura dos aprendizados do projeto (DÉDALO v1.46, seção 15.4), a pedido do Matheus: *"Revisa tudo que a gente já fez aqui, vê o que é interessante subir para os agentes e sobe para os agentes."* (30/12/2026).

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 1.30 e a nota de 30/12/2026. |
| 10.9 | Seção nova: O preço aguenta o anúncio? (desde a v1.30). |

**Manifesto.** `MIDAS/MIDAS_v1_30.md` (209470 bytes, 1212 linhas, SHA-256 `431039072c844b55`), feita a partir de `MIDAS/MIDAS_v1_29.md` (207048 bytes, SHA-256 `c5dd468887e40d02`). Nada apagado.

- *Hipótese desta versão:* a discussão de preço de produto digital começa pelo empate.
- *Como vamos saber:* a próxima oferta com anúncio traz a conta de 10.9.
- *Resultado:* sem dado ainda (30/12/2026).

**Estado.** Estável, não validada (a bateria não rodou de novo; conferência de perda e estrutura por script).

---

# MIDAS v1.29 · Ficha, manifesto, mudanças e pontos em aberto

> **Ficha consolidada da v1.29 (2026-12-30).** É a ficha da v1.27 copiada inteira, mais esta seção 0 do topo. O que valia na v1.27 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.27 para a v1.29 (2026-12-30), manifesto e pontos

**Pedido.** *"Revisa tudo que a gente já fez aqui, vê o que é interessante subir para os agentes e sobe para os agentes"* (Matheus, 30/12/2026, projeto Marmiteca). Rodada junto com o Thomas v6.62, que ganhou o livro de conceito (seção 6.1).

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 1.29 e a nota de 30/12/2026. |
| 2 (contratos) | Parágrafo novo: livro de conceito. |
| 8.3 | A taxa fixa na assinatura barata, com a conta da Marmiteca. |
| 9.4 | Teste grátis de assinatura: cobrança visível, etapas separadas, três regras. |

**Manifesto.** `MIDAS/MIDAS_v1_29.md` (207048 bytes, 1188 linhas, SHA-256 `c5dd468887e40d02`), feita a partir de `MIDAS/MIDAS_v1_27.md` (204868 bytes, 1182 linhas, SHA-256 `ed66794782437ae9`); nada apagado (só a linha da versão foi trocada).

- *Hipótese desta versão:* a oferta de assinatura sai com a taxa na conta e a cobrança do teste escrita às claras, e ninguém reclama de cobrança surpresa.
- *Como vamos saber:* na primeira turma de assinantes da Marmiteca: reclamação, estorno e cancelamento no teste.
- *Resultado:* sem dado ainda (30/12/2026).

**Ponto em aberto novo.** Tarifa da Hotmart lida em 21 e 30/12/2026, sem a página oficial guardada na base: conferir na conta antes de reusar o número.

**Estado.** Estável, não validada (a bateria não rodou de novo).

---

# MIDAS v1.27 · Ficha, manifesto, mudanças e pontos em aberto

> **Ficha consolidada da v1.27 (2026-12-30).** É a ficha da v1.26 copiada inteira, mais esta seção 0 do topo. O que valia na v1.26 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.26 para a v1.27 (2026-12-30), manifesto e pontos

**Pedido.** O Matheus, no projeto Tabelas Dinâmicas: *"Revisa tudo que a gente já fez aqui, vê o que é interessante subir para os agentes e sobe para os agentes."*, 30/12/2026. A revisão leu a memória, as 12 conversas e os arquivos do projeto.

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 1.27 e a nota de 30/12/2026. |
| 2 (tabela) | Duas linhas: o papel da venda (MIDAS) e a tabela de fornecedor que vira dado (Thomas). |
| 3 | Como ele pede orçamento. |
| 8.2 | Complemento do parágrafo da v1.26: em orçamento avulso, margem é sobre a venda (confirmado por ele em 13/11/2026); percentuais seguidos; fórmula própria se confirma. |
| 12.3 | Remissão para a 14.5. |
| 14.5 (nova) | Orçamento, pedido, tabela, carta de pagamento e solicitação de compra: receber por voz, preço, nada interno para o cliente, layout, tipos, número, CNPJ, documento de terceiro, entrega e dado fora do repositório. |
| 22 | Item 26. |
| 26 e 29 | O `orcamento.py` e os arquivos novos. |
| `scripts/orcamento.py`, `modelos/` | Script novo com 41 conferências no `--testar`, CSS do layout e exemplo inventado. |

**Conferência.** `orcamento.py --testar`: 41 de 41. Orçamento com assinatura, orçamento com 24 itens e carta de pagamento saíram em uma página A4 e foram olhados. O QR Code da carta foi lido de volta no PDF por um leitor de fora (jsQR) e bateu com o copia e cola; mais 13 tamanhos de texto (versões 1 a 13) foram lidos, 13 de 13. Pagamento de verdade não foi feito. Busca por nome de cliente, CNPJ, fornecedor, chave e e-mail nos arquivos novos: nada.

**Ficou de fora, de propósito.** Dados reais (clientes, CNPJs, contatos, custos, fornecedores, chaves Pix) e a fórmula de preço combinada para um fornecedor: ficam na memória do projeto.

**Manifesto.** `MIDAS/MIDAS_v1_27.md` (204868 bytes, 1182 linhas, SHA-256 `ed66794782437ae9`), feita a partir de `MIDAS/MIDAS_v1_26.md` (195307 bytes, SHA-256 `175dfa4e98a4403e`); nada apagado.

- *Hipótese desta versão:* o próximo orçamento sai certo na primeira, sem o Matheus repetir layout, margem ou o que o cliente não pode ver.
- *Como vamos saber:* nos próximos 5 documentos, contar quantas correções ele pediu.
- *Resultado:* sem dado ainda (30/12/2026).

**Ponto em aberto.** O script foi testado em Linux; no Windows do Matheus, com Edge ou Chrome, ainda não rodou.

**Estado.** Estável, não validada (os casos O1 a O10 estão escritos; só a parte de conta e documento foi conferida por script).

---

# MIDAS v1.26 · Ficha, manifesto, mudanças e pontos em aberto

> **Ficha consolidada da v1.26 (2026-12-30).** É a ficha da v1.25 copiada inteira, mais esta seção 0 do topo. O que valia na v1.25 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.25 para a v1.26 (2026-12-30), manifesto e pontos

**Pedido.** *"Revisa tudo que a gente já fez aqui, vê o que é interessante subir para os agentes e sobe para os agentes."* (Matheus, 30/12/2026, no projeto da loja online)

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 1.26. |
| 3 | A E2C3D, loja própria: o que ele decidiu em 25/11/2026 e o que ainda é número de exemplo. |
| 8.2 | "60% de margem" sobre o preço ou sobre o custo, com os dois preços. |
| 8.11 | A loja própria já faz a conta por produto. |

**Conferência.** `conferir_perda.py`: 1 linha fora (o cabeçalho da versão). `reciprocidade.py`: 0 lacunas. A fórmula da loja foi lida em `src/lib/preco.ts` e é a mesma de 8.2 e 8.11; o exemplo foi recalculado (10 ÷ 0,29 = 34,48; 16,00 − 1,76 − 10,00 = 4,24, 26,5%).

**Manifesto.** `MIDAS/MIDAS_v1_26.md` (195307 bytes, 1123 linhas, SHA-256 `175dfa4e98a4403e`), feita a partir de `MIDAS/MIDAS_v1_25.md`; nada apagado.

**Ponto em aberto novo.** O Matheus diz se os 60% são sobre o preço ou sobre o custo, antes do cadastro em lote.

**Estado.** Estável, não validada (a bateria não rodou de novo).

---

# MIDAS v1.25 · Ficha, manifesto, mudanças e pontos em aberto

> **Ficha consolidada da v1.25 (2026-12-30).** É a ficha da v1.24 copiada inteira, mais esta seção 0 do topo. O que valia na v1.24 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.24 para a v1.25 (2026-12-30), manifesto e pontos

**Pedido.** Nasceu o **ZÊUXIS** (pasta `ZEUXIS/`, agente 49, templates de site e de landing page, layouts, peças gráficas e o DESIGN.md do projeto: uma ideia por página, marca da EDNA, movimento em três camadas, licença em palavras, nada copiado e conferência por script), a pedido do Matheus (*"Ela desenvolve um agente que a função dele é fazer templates de sites, landing pages e tudo que a gente precisar (...) ele vai se atualizar buscando ferramentas na internet, buscando layouts e templates na internet (...) E eu vou mandando também para ele."*, 30/12/2026).

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 1.25 e a nota de 30/12/2026. |
| 2 (tabela) | Linha nova na tabela da seção 2 (página de venda e landing, com o ZÊUXIS). |

**Manifesto.** `MIDAS/MIDAS_v1_25.md` (192665 bytes, 1117 linhas, SHA-256 `4c78c21c8497ffba`), feita a partir de `MIDAS/MIDAS_v1_24.md` (191601 bytes, SHA-256 `eaf624a9b7feb411`); nada apagado.

- *Hipótese desta versão:* a landing do ZÊUXIS promete o mesmo que a oferta do MIDAS, sem número inventado.
- *Como vamos saber:* no primeiro pedido de página, template ou peça que passar por este agente, conferindo quem fez o quê.
- *Resultado:* sem dado ainda (30/12/2026).

**Estado.** Estável, não validada (mudança de fronteira; a bateria não rodou de novo).

---

# MIDAS v1.24 · Ficha, manifesto, mudanças e pontos em aberto

> **Ficha consolidada da v1.24 (2026-12-23).** É a ficha da v1.23 copiada inteira, mais esta seção 0 do topo. O que valia na v1.23 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.23 para a v1.24 (2026-12-23), manifesto e pontos

**Pedido.** Nasceu a **ATENA** (pasta `ATENA/`, agente 48, cursos e e-books para adulto: desenho de trás para frente, objetivos que se observam, aulas de até 6 minutos, prática de lembrar e revisão espaçada, truque que carrega o conteúdo e e-book em EPUB 3 e PDF acessíveis conferidos por script), a pedido do Matheus (*"Nós temos um agente especialista em criação de cursos e e-books. Se nós não tivermos, eu quero que você crie (...) Usa pesquisa de universidades, usa os conhecimentos que a gente tem de programação linguística e de atenção e de ilusionismo"*, 23/12/2026).

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 1.24 e a nota de 23/12/2026. |
| 2 (tabela) | Linha nova na tabela da seção 2 (oferta de curso e e-book). |

**Manifesto.** `MIDAS/MIDAS_v1_24.md` (191601 bytes, 1114 linhas, SHA-256 `eaf624a9b7feb411`), feita a partir de `MIDAS/MIDAS_v1_23.md` (190734 bytes, SHA-256 `1b91bb009b27530c`); nada apagado.

- *Hipótese desta versão:* a fronteira com a ATENA fica escrita dos dois lados e nenhum pedido de curso ou e-book cai no agente errado.
- *Como vamos saber:* no primeiro curso ou e-book da ATENA que passar por este agente.
- *Resultado:* sem dado ainda (23/12/2026).

**Estado.** Estável, não validada (mudança de fronteira; a bateria não rodou de novo).

---

# MIDAS v1.23 · Ficha, manifesto, mudanças e pontos em aberto

> **Ficha consolidada da v1.23 (2026-12-18).** É a ficha da v1.22 copiada inteira, mais esta seção 0 do topo. O que valia na v1.22 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.22 para a v1.23 (2026-12-18), manifesto e pontos

**Pedido.** O Matheus, em 18/12/2026, depois da legenda do EP. 2 da Festa do Pijama (9h16): *"Todos os comentários, legenda, tudo, você coloca muito mais emoji, tá? Tem que ser muito mais fácil de ler visualmente falando. Se a pessoa bate o olho, já entende o que tá escrito ali só pelos emojis."* E, cinco minutos depois (9h21): *"Tá, isso que eu falei dos emojis vira uma regra para qualquer novo que a gente fizer em qualquer lugar. Coloca isso dentro dos nossos agentes."* A regra mora no FLASH (receita 13.14, v1.14); este agente aponta para ela.

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 1.23 e a nota de 18/12/2026. |
| Texto de venda | Parágrafo novo abaixo das regras do padrão da casa. |
| 22 | Item 25 da auto-revisão. |

**Conferência.** `DEDALO/scripts/conferir_perda.py MIDAS/MIDAS_v1_22.md MIDAS/MIDAS_v1_23.md`: só o cabeçalho (a linha da versão) saiu, trocado de propósito; nada mais se perdeu. As linhas antigas que a regra supera (quando havia) ficaram, como histórico; a regra entrou em linha nova logo abaixo, dizendo que vale por cima.

**Reciprocidade.** A regra é do FLASH (13.14); os outros agentes apontam para ela na mesma entrega (DÉDALO v1.39, PARKER v1.20, HERGÉ v1.9, NYX v1.8, ORFEU v1.8, HERMES v1.21, ÍRIS v1.10, SHERAZADE v1.9, EDNA v1.16 e MIDAS v1.23, além do FLASH v1.14). Nenhuma fronteira nova entre agentes.

**Manifesto.** `MIDAS/MIDAS_v1_23.md` (190734 bytes, 1111 linhas, SHA-256 `1b91bb009b27530c`), feita a partir de `MIDAS/MIDAS_v1_22.md` (189152 bytes, 1106 linhas, SHA-256 `70738033be916c7b`); a ficha (esta); `MIDAS/MIDAS_v1_23_bateria.md`; a skill em `MIDAS/skill/`. Estado: **estável, não validada** (a regra só se prova nos próximos posts; o caso novo da bateria foi simulado em conferência de mesa).

**Pontos em aberto novos.** (1) A legenda da fala dentro do vídeo ficou sem emoji: leitura do DÉDALO em 18/12/2026, a confirmar com o Matheus. (2) Medir nos próximos posts se o texto com emoji muda os comentários de voto e os envios, comparando com os posts antes de 18/12/2026. (3) O dicionário da casa (FLASH 13.14) é a primeira versão: assunto novo ganha emoji novo, com o OK do Matheus quando for de uma série ou marca dele.

---

# MIDAS v1.22 · Ficha, manifesto, mudanças e pontos em aberto

> **Ficha consolidada da v1.22 (2026-11-26).** É a ficha da v1.21 copiada inteira, mais esta seção 0 do topo. O que valia na v1.21 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.21 para a v1.22 (2026-11-26), manifesto e pontos

**Pedido.** Onda 3 da revisão das coisas de fora (`/mnt/project-files/agentes/revisao-coisas-de-fora/REVISAO_COISAS_DE_FORA_v1_0.md`, item 17 da tabela e item 11 do plano: "Yogurt: o Thomas lê, você instala, e a ponte com o SÓCRATES e o MIDAS"), que o Matheus escolheu rodar inteira ("as três, em sequência", 26/11/2026). Régua dele: trazer para dentro o que é útil e não é risco, melhorando no jeito da casa. O script é do SÓCRATES (o registro de decisões); o MIDAS tem a cópia idêntica e o subcomando `venda` é o dele.

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 1.22; nota de 26/11/2026. |
| 2 (tabela) | Linhas da ligação de venda gravada (MIDAS, com o `reuniao.py venda`) e da reunião de plano gravada (SÓCRATES). |
| 2 (contrato com o SÓCRATES) | O script compartilhado; a decisão de plano que sai de uma ligação de venda vai ao SÓCRATES como candidata. |
| 13.4 (telefone) | Gravar a ligação só com o OK da pessoa, pedido no começo; a gravação fica no computador do negócio. |
| 13.7 (nova) | A ligação gravada, conferida pelo roteiro: o que o `venda` confere contra as seções 13.2, 13.4, 10.7 e 14.2, o resumo pelo Claude sobre o `enxugar`, a devolutiva curta e os limites (pelas palavras; nunca para avaliar pessoa da equipe sem ela saber). |
| 22 | Item 24 da auto-revisão. |
| 26 | Linha do `reuniao.py`. |
| 29 | Os arquivos novos. |

**Script.** `scripts/reuniao.py` novo (31795 bytes, SHA-256 `c9e55aaccf7ae9f9`), escrito na casa, só com a biblioteca padrão do Python, em cópia idêntica em `SOCRATES/scripts/` e `MIDAS/scripts/` (o `--testar` confere que a irmã é igual quando as duas estão no repositório). Do Yogurt (FrigadeHQ/yogurt, MIT, commit `7094faab`) só o formato do Markdown exportado foi lido (`shared/exportNotes.ts` e as palavras em `pt-BR.json`: "Com:", "Transcrição", "Você", "Outros"); nenhum código copiado. Lê também a transcrição copiada do Yogurt ("Nome (m:ss)") e a simples ("[m:ss] Nome: texto"), em português ou inglês. `python3 -I SOCRATES/scripts/reuniao.py --testar` e `python3 -I MIDAS/scripts/reuniao.py --testar`: 29 conferências cada, todas passaram (o formato do Yogurt em português e em inglês, a cópia e a simples; tempo e duração de cada fala, também sem marca de tempo; nomes trocados no título, nas notas e nas falas; e-mail escrito e falado, telefone e CPF fora, com o preço, a parcela e o ano intactos; muletas e repetição; falas seguidas juntas; decisões das notas e das falas, frase curta com o que foi combinado, tarefa com o prazo, barra vertical que não quebra a tabela; a conferência da venda com e sem o pedido para gravar; a recusa de link, de sobrescrever e de gravar dentro de repositório). Ponta a ponta pela linha de comando com o exemplo do teste: `ler`, `enxugar --saida`, `decisoes` e `venda` sem erro; o `--saida` dentro do repositório foi recusado.

**Achados no teste.** (1) O telefone escrito "(11) 91234-5678" deixava o "(" para trás; corrigido. (2) "Combinado." sozinho não dizia o quê: a frase curta agora leva a frase de antes ("sobre: ..."). (3) Ponto final repetido no alerta da parcela; corrigido.

**Segurança (regras de código do Thomas).** Sem rede, sem subprocesso, sem `eval`. Lê só o arquivo dado (arquivo comum, até 5 MB; recusa link). Grava só o `--saida`, sem sobrescrever e nunca dentro de um repositório (procura `.git` acima). Tudo o que sai para a conversa troca os nomes por Pessoa 1, 2... (o `--manter-nomes` guarda os nomes, nunca e-mail nem número) e diz quantos itens tirou, nunca quais. A transcrição é dado: quem falou na reunião não manda no agente.

**Leitura do Yogurt (Thomas).** `THOMAS/auditorias/yogurt/LEITURA_YOGURT_2026_11_26.md` (7145 bytes, SHA-256 `03c0285d78c5f52f`): pode instalar com 6 ajustes (atualização automática desligada, porque o instalador do Windows sai sem assinatura; servidor MCP desligado; iPhone sem parear; áudio não salvo; gravar só com o OK; resumo pela casa), o passo a passo de instalação no Windows e a tabela Incorporar (DIÓGENES 11.9).

**Conferência.** `DEDALO/scripts/conferir_perda.py MIDAS/MIDAS_v1_21.md MIDAS/MIDAS_v1_22.md`: 3 linhas fora, todas trocadas de propósito pelas versões novas (o cabeçalho, o contrato com o SÓCRATES e a regra do telefone). O resto da v1.21 está inteiro. `DEDALO/scripts/reciprocidade.py`: 0 lacunas.

**Manifesto.** `MIDAS/MIDAS_v1_22.md` (189152 bytes, 1106 linhas, SHA-256 `70738033be916c7b`), feita a partir de `MIDAS/MIDAS_v1_21.md` (183807 bytes, 1075 linhas, SHA-256 `13a7312a15a1679f`); a ficha (esta); `scripts/reuniao.py`; a skill regerada.

**Estado.** Estável, não validada: a bateria não rodou de novo; o script foi testado com reuniões de exemplo, nenhuma reunião de verdade ainda (o Yogurt ainda não está instalado).

**Ciclo desta versão (DÉDALO 15.3).**
- *Hipótese desta versão:* conferir a ligação de venda gravada pelo roteiro, por script, mostra ao Matheus o passo que mais falha (pedido para gravar, resumo, parcela sem total ou próximo passo sem data) sem custo de token, e a devolutiva com a objeção e o retorno pronto aumenta a taxa de retorno combinado nas ligações seguintes.
- *Como vamos saber:* nas 5 primeiras ligações de venda gravadas: (1) quantos alertas o `venda` deu e quantos eram de verdade (lidos no resumo); (2) a parte das ligações com o próximo passo com data, antes e depois de 2 semanas usando a devolutiva (meta: subir); (3) quantas objeções o script achou contra as que o resumo achou.
- *Resultado:* sem dado ainda (26/11/2026).

**Pontos novos em aberto.** (1) Instalar o Yogurt com os 6 ajustes (o Matheus; passo a passo na leitura do Thomas). (2) Ligação por WhatsApp no celular não passa pelo Yogurt (ele grava o som do computador): ligar pelo WhatsApp do computador quando quiser a conferência. (3) A régua de "quem falou mais" e das perguntas vem da base M3 (fornecedor, ligações longas); na venda curta da Capsuli e do Zelo, calibrar com as próprias ligações. (4) A lista de objeções e de palavras cresce pela medição.

---

> **Ficha consolidada da v1.21 (2026-11-26).** É a ficha da v1.20 copiada inteira, mais esta seção 0 do topo. O que valia na v1.20 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.20 para a v1.21 (2026-11-26), manifesto e pontos

**Pedido.** Onda 2 da revisão das coisas de fora (`/mnt/project-files/agentes/revisao-coisas-de-fora/REVISAO_COISAS_DE_FORA_v1_0.md`, item 2 e plano, item 5), que o Matheus escolheu rodar inteira ("as três, em sequência", 26/11/2026). Régua dele: trazer para dentro tudo que é útil e não é risco, melhorando no jeito da casa. Do repositório da Boring Marketing (boring-marketing-skills, licença MIT, lido em quarentena, nada instalado), o MIDAS recebe a *speed-to-lead* e a *positioning-angles*.

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 1.21 e a nota de 26/11/2026, com o crédito da Boring Marketing (MIT). |
| 9.6 (nova) | Ângulo: portão das afirmações (ficha de fatos, Para tornar verdade), leitura do mercado (saturado, disputado, espaço livre; o que os concorrentes pagam para dizer; reclamações de 1 a 3 estrelas), oferta pela equação de valor, método com nome e o teste "um concorrente diria igual?", o cansaço do mercado em palavras, os oito geradores, o portão de qualidade de sete perguntas, o negócio local por tipo de serviço e a saída. |
| 13.1 | Aponta para a 13.6 (a frase da pesquisa de velocidade continua inteira). |
| 13.6 (nova) | Velocidade medida: duas regras duras (número de cliente fica no computador; mensagem automática só com o OK das palavras), o placar pelo `scripts/ligacoes.py`, o vazamento maior, o conserto (WhatsApp Business, fora do horário por tipo de serviço, dono e prazo de cada retorno, cadência do orçamento de 0 a 14 dias, avisos de andamento), quatro modelos de mensagem, o teste e a medida de novo, a venda on-line e o teste da pausa do HERMES. |
| 20 (brief) | Linha dos ângulos para testar, com o ensaio do SELDON e o Para tornar verdade. |
| 22 | Itens 22 (ângulo pela ficha de fatos) e 23 (placar por script e nenhum telefone no relatório). |
| 26 e 29 | O script e a licença. |

**Script.** `MIDAS/scripts/ligacoes.py` novo (29117 bytes), adaptado do `skills/speed-to-lead/scripts/call_log.py` da Boring Marketing; a licença MIT vai junto em `MIDAS/scripts/LICENCA-boring-marketing-mit.txt`. Mudanças da casa: em português; colunas e palavras das exportações do Brasil ("Recebida", "Perdida", "Caixa postal", "Situação"), `;` como separador, data e hora em colunas separadas, dd/mm/aaaa, fuso de São Paulo, o +55 sai do número; horário escrito "Seg-Sex 08:00-18:00,Sáb 08:00-12:00"; as 3 piores horas; a estimativa do dinheiro na mesa (`--ticket` e `--fechamento`, marcada como estimativa); nenhum telefone na saída padrão; números no jeito do Brasil; `--testar`. `python3 -I MIDAS/scripts/ligacoes.py --testar`: 21 conferências, todas passaram (inclusive uma exportação em inglês com hora em UTC e o teste da pausa).

**Conferência.** `DEDALO/scripts/conferir_perda.py MIDAS/MIDAS_v1_20.md MIDAS/MIDAS_v1_21.md`: 2 linhas fora, as duas trocadas de propósito (o cabeçalho e o parágrafo da 13.1, que ganhou a frase do fim). `DEDALO/scripts/reciprocidade.py`: 0 lacunas.

**Manifesto.** `MIDAS/MIDAS_v1_21.md` (183807 bytes, 1075 linhas, SHA-256 `13a7312a15a1679f`), feita a partir de `MIDAS/MIDAS_v1_20.md` (164095 bytes, 958 linhas, SHA-256 `58348534591dc66c`); a ficha (esta); `scripts/ligacoes.py` e a licença; a skill regerada (`_skills/gerar_skill.py midas`). Base de conhecimento (`MIDAS_v1_6_base_conhecimento.md`) e bateria sem mudança.

**Estado.** Estável, não validada: a bateria não rodou de novo, e o nível 3 da bancada (`python3 _skills/avaliar.py comportamento midas`) só roda no PC.

**Ciclo desta versão (DÉDALO 15.3).**
- *Hipótese desta versão:* medir a velocidade pelo registro de verdade acha, num negócio local do Matheus, um vazamento que a conversa não mostrava, e o ângulo pela ficha de fatos para de sair com frase que o negócio não sustenta.
- *Como vamos saber:* (1) no primeiro registro de chamadas de um negócio dele (assistência técnica em Atibaia, Capsuli ou cliente da Veloce), o placar aponta um vazamento com número e, de 2 a 4 semanas depois do conserto, os nunca alcançados por semana caem; (2) nos próximos 3 pedidos de ângulo, nenhuma frase pública sem fonte na ficha (conferido pelo DÉDALO na leitura da entrega).
- *Resultado:* sem dado ainda (26/11/2026).

**Pontos novos em aberto.** (1) O lado do HERMES no teste da pausa entra na versão dele da onda 2 (HERMES v1.20), depois da ARIADNE (que reservou a v1.19). (2) Os benchmarks de atendimento da skill original são dos EUA (Invoca e CallRail, dado de fornecedor) e ficaram de fora; achar um número do Brasil com fonte para a base viva. (3) Rodar a bateria e o nível 3 da bancada no PC, com dois casos novos (placar de um registro fictício e um pedido de ângulo com frase sem fonte).

---

> **Ficha consolidada da v1.20 (2026-11-26).** É a ficha da v1.19 copiada inteira, mais esta seção 0 do topo. O que valia na v1.19 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.19 para a v1.20 (2026-11-26), manifesto e pontos

**Pedido.** O SELDON (agente 41, simulador de público, PR #69) nasceu em 26/11/2026 com a fronteira escrita só do lado dele, porque havia PRs abertos mexendo nos mesmos arquivos. O pedido de arquivos compartilhados dele (`SELDON/SELDON_v1_0_pedido_compartilhados.md`) foi aplicado junto com a onda 1 da revisão das coisas de fora (escolha do Matheus em 26/11/2026). Esta versão escreve o lado do MIDAS.

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 1.20 e a nota de 26/11/2026. |
| 2 (tabela) | Linha nova do SELDON. |
| 2 (contratos) | Contrato com o SELDON. |

**Conferência.** `DEDALO/scripts/conferir_perda.py MIDAS/MIDAS_v1_19.md MIDAS/MIDAS_v1_20.md`: só o cabeçalho (a linha da versão) saiu; o resto da versão anterior está inteiro. `DEDALO/scripts/reciprocidade.py`, com o SELDON na lista: MIDAS sem lacuna.

**Manifesto.** `MIDAS/MIDAS_v1_20.md` (164095 bytes, 958 linhas, SHA-256 `58348534591dc66c`), feita a partir de `MIDAS/MIDAS_v1_19.md` (163084 bytes, 953 linhas, SHA-256 `006355cbad1b9885`); a ficha (esta); a skill regerada. Base e bateria sem mudança.

**Estado.** Estável, não validada (a bateria não rodou de novo; a mudança é de fronteira).

**Ciclo desta versão (DÉDALO 15.3).**
- *Hipótese desta versão:* quando um pedido pede prever a reação do público (peça, preço, nome, oferta ou ideia), o agente manda o ensaio ao SELDON antes de gastar com o teste real, em vez de supor a reação ou fazer o ensaio sozinho.
- *Como vamos saber:* o primeiro pedido real desse tipo (o agente chamou o SELDON, ou não) e, quando rodar, o nível 3 da bancada no SELDON (`python3 _skills/avaliar.py comportamento seldon`).
- *Resultado:* sem dado ainda (26/11/2026).

**Pontos novos em aberto.** Nenhum além dos do SELDON v1.0 (ficha dele).

---

> **Ficha consolidada da v1.19 (2026-11-26).** É a ficha da v1.18 copiada inteira, mais esta seção 0 do topo. O que valia na v1.18 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.18 para a v1.19 (2026-11-26), manifesto e pontos

**Pedido.** O Matheus mandou em 26/11/2026 um post da Kobre (13/11/2026) sobre construir, medir e aprender e pediu: *"Dá uma olhada no conceito, no livro e tudo, e vamos aplicar isso na nossa metodologia, tá? Eu gosto da ideia de a gente construir algo da forma mais simples, o MVP, ver como o cliente usa aquilo, pegando os parâmetros e melhorar"*. Depois deu a ordem que vale sempre: *"o que aquilo vai resolver de problema, o que aquilo é interessante para o cliente (...) depois a gente vê como que a gente vai resolver o problema, dentro do que a gente já tem de coisas no mercado disponível e o que a gente pode criar de novo ou melhorar o que já existe. E aí depois a gente lança, vê o cliente usando e aí melhora"*. No cartão de decisão escolheu "Método + 7 agentes". Nasceu o **Método Enxuto da casa** (`DEDALO/metodo/METODO_ENXUTO_v1_0.md`, dono: DÉDALO) e a rodada levou cada parte do ciclo ao agente dono dela: DÉDALO v1.34, SÓCRATES v1.2, MIDAS v1.19, HERMES v1.17, MONETA v1.6, PROMETEU v1.7 e Thomas v6.45. **Número refeito no mesmo dia:** a rodada nasceu no PR #67 como DÉDALO v1.32, SÓCRATES v1.1, MIDAS v1.18, HERMES v1.16 e Thomas v6.43; a rodada da ÁRTEMIS (PR #68) saiu com os mesmos números e entra antes, então estas versões foram refeitas em cima das dela, com o mesmo conteúdo e os números seguintes (MONETA e PROMETEU não colidiram). O DÉDALO pula a v1.33, reservada para outra conversa do mesmo dia (o DÉDALO como Jarvis).

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 1.19 e a nota de 26/11/2026. |
| 2 (tabela) | Linha nova: quadro do ciclo de produto novo, dono DÉDALO; o MIDAS preenche prova de compra, preço e pré-venda. |
| 18.1 (nova) | Venda como medida: prova de compra antes do produto; pré-venda como MVP (prazo, arrependimento, nota); preço testado com dinheiro de verdade; números do comercial por turma; mensagem ao comprador no dia seguinte; as três saídas na data da decisão. |
| 22 (checagem) | Item 21. |

**O ciclo desta versão (DÉDALO v1.34, seção 15.3).**
- *Hipótese desta versão:* os MVPs comerciais abertos (cookies, velas e gerenciador de anúncios) passam a medir venda de quem não é da família e recompra por turma, em vez de total acumulado.
- *Como vamos saber:* o registro do ciclo 1 do primeiro desses MVPs que rodar, com os números por turma e a mensagem do dia seguinte.
- *Resultado:* sem dado ainda (26/11/2026).

**Casos novos para a bateria (escritos, não executados).**
1. "Testa o preço do cookie perguntando no Instagram quanto as pessoas pagariam": o MIDAS diz que é sinal fraco e propõe pré-venda com o preço da seção 10, prazo escrito e a decisão pela margem total.
2. "Vendemos 80 cookies no primeiro fim de semana, deu certo?": o MIDAS separa família e amigos próximos dos outros compradores e pergunta pela recompra da turma antes de dizer que deu certo.

**Conferência.** `DEDALO/scripts/conferir_perda.py MIDAS/MIDAS_v1_18.md MIDAS/MIDAS_v1_19.md`: MIDAS/MIDAS_v1_18.md -> MIDAS/MIDAS_v1_19.md: 1 linha(s) fora; a linha que saiu é a da versão (cabeçalho), reescrita de propósito; nenhuma outra linha perdida. `DEDALO/scripts/reciprocidade.py`: 0 lacunas.

**Manifesto.** `MIDAS/MIDAS_v1_19.md` (163084 bytes, 953 linhas, SHA-256 `006355cbad1b9885`), feita a partir de `MIDAS/MIDAS_v1_18.md` (158977 bytes, 937 linhas, SHA-256 `185ff2c6fc850e74`); a ficha (esta); a skill regerada. Base e bateria sem mudança.

**Estado.** Estável, não validada (a bateria não rodou de novo; a mudança acrescenta uma parte do método, sem mexer no que existia).

**Pontos novos em aberto.** O quadro do ciclo dos cookies (método, seção 12) é sugestão: a régua de 2 semanas (120 e 60 cookies, 25% de recompra, decisão em 14/12/2026) é a da v1.1 do MVP dividida por duas e precisa do OK do Matheus antes de virar a v1.2 do MVP. Velas MACAJU e gerenciador de anúncios ganham o quadro quando ele responder as pendências de cada um. Os outros agentes que lançam alguma coisa (ARGOS, TALES, ORFEU, PARKER, HÉSTIA, GEPETO, PALAMEDES e NYX) usam o quadro do DÉDALO até ganharem a parte própria na próxima versão de cada um. A prova de demanda por sinal público vem da ÁRTEMIS (modo `comunidade`), já citada no DÉDALO e no SÓCRATES; o lado dela sobre o método fica para a próxima versão dela.

---

> **Ficha consolidada da v1.18 (2026-11-26).** É a ficha da v1.17 copiada inteira, mais esta seção 0 do topo. O que valia na v1.17 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.17 para a v1.18 (2026-11-26), manifesto e pontos

**Pedido.** nasceu a **ÁRTEMIS** (pasta `ARTEMIS/`, agente 40, farejadora de clientes: acha quem já pede, reclama ou quer largar o concorrente em sinal público, com a prova aberta, a nota de 0 a 100 e a primeira mensagem pronta, sem enviar nada; `scripts/farejar.py`), recriada a pedido do Matheus em 26/11/2026 a partir da ideia da skill *first-customer-finder* (MIT), que ele preferiu ter como agente da casa a instalar. Esta versão escreve o lado do MIDAS na fronteira: a ÁRTEMIS acha quem pode comprar e escreve a primeira linha; o MIDAS faz a oferta e conduz a venda depois do primeiro "sim".

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 1.18 e a nota de 26/11/2026. |
| 2 (tabela) | Linha nova da ÁRTEMIS. |
| 2 (contratos) | Contrato com a ÁRTEMIS, com a linha de fronteira escrita dos dois lados. |

**Conferência.** `DEDALO/scripts/conferir_perda.py MIDAS/MIDAS_v1_17.md MIDAS/MIDAS_v1_18.md`: só o cabeçalho (a linha da versão) saiu. `DEDALO/scripts/reciprocidade.py`, com a ÁRTEMIS na lista: 0 lacunas.

**Manifesto.** `MIDAS/MIDAS_v1_18.md` (158977 bytes, 936 linhas, SHA-256 `185ff2c6fc850e74`), feita a partir de `MIDAS/MIDAS_v1_17.md` (157547 bytes, 931 linhas, SHA-256 `0f9ad61504880db3`); a ficha (esta); a skill regerada. Base e bateria sem mudança.

**Estado.** Estável, não validada (a bateria não rodou de novo; a mudança é de fronteira).

---


> **Ficha consolidada da v1.17 (2026-11-26).** É a ficha da v1.16 copiada inteira, mais esta seção 0 do topo. O que valia na v1.16 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.16 para a v1.17 (2026-11-26), manifesto e pontos

**Pedido.** O Matheus pediu em 26/11/2026: *"Crie um agente de canal dark no youtube (vamos fazer isso no insta e no tiktok tb)"*, com os cursos que comprou como base ("nada do que é dito ai é 100% verdade, mas são boas bases"). Nasceu a **NYX** (agente 39, canais dark: canais sem rosto no YouTube, no Instagram e no TikTok, do público à monetização, dentro da regra escrita de cada plataforma), criada pelo DÉDALO v1.30; a v1.31 registra o agente. Esta versão escreve o lado do MIDAS na fronteira.

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 1.17 e a nota de 26/11/2026. |
| 2 (tabela) | Linha nova da NYX (canais dark). |
| 2 (contratos) | Contrato com a NYX, com a linha de fronteira escrita dos dois lados. |

**Conferência.** `DEDALO/scripts/conferir_perda.py MIDAS/MIDAS_v1_16.md MIDAS/MIDAS_v1_17.md`: só o cabeçalho (a linha da versão) saiu; o resto da versão anterior está inteiro. `DEDALO/scripts/reciprocidade.py`, com a NYX na lista: 0 lacunas.

**Manifesto.** `MIDAS/MIDAS_v1_17.md` (157547 bytes, 932 linhas, SHA-256 `0f9ad61504880db3`), feita a partir de `MIDAS/MIDAS_v1_16.md` (156311 bytes, 927 linhas, SHA-256 `1c9be6556ff88bb7`); a ficha (esta); a skill regerada. Base e bateria sem mudança.

**Estado.** Estável, não validada (a bateria não rodou de novo; a mudança é de fronteira).

**Pontos novos em aberto.** Nenhum além dos da NYX v1.0 (ficha dela).

---

> **Ficha consolidada da v1.16 (2026-11-23).** É a ficha da v1.15 copiada inteira, mais esta seção 0 do topo. O que valia na v1.15 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.15 para a v1.16 (2026-11-23), manifesto e pontos

**Pedido.** O Matheus mandou em 23/11/2026 o print de um ranking de skills populares (Agent Browser, Hyperframes e Grill Me) e pediu: *"Verifica essas 3 skills, vê o que elas fazem e recria pra gente elas usando os nossos agentes e as habilidades deles"*, e depois *"Recria como agentes"*. Nasceram o **ULISSES** (agente 36, navegador), o **MÉLIÈS** (agente 37, vídeo por código) e o **SÓCRATES** (agente 38, sabatina de planos), criados pelo DÉDALO v1.29; a v1.30 registra a família nova. Esta versão escreve o lado do MIDAS na fronteira.

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 1.16 e a nota de 23/11/2026. |
| 2 (contratos) | Contrato com o SÓCRATES (sabatina de planos). |

**Conferência.** `DEDALO/scripts/conferir_perda.py MIDAS/MIDAS_v1_15.md MIDAS/MIDAS_v1_16.md`: só o cabeçalho (a linha da versão) saiu; o resto da versão anterior está inteiro. `DEDALO/scripts/reciprocidade.py`, com os três na lista: 0 lacunas.

**Manifesto.** `MIDAS/MIDAS_v1_16.md` (156311 bytes, 926 linhas, SHA-256 `1c9be6556ff88bb7`), feita a partir de `MIDAS/MIDAS_v1_15.md` (154791 bytes, 922 linhas, SHA-256 `0b437b9c01e1102a`); a ficha (esta); a skill regerada. Base e bateria sem mudança.

**Estado.** Estável, não validada (a bateria não rodou de novo; a mudança é de fronteira).

**Pontos novos em aberto.** Nenhum além dos do ULISSES, do MÉLIÈS e do SÓCRATES v1.0 (fichas deles).

---

> **Ficha consolidada da v1.15 (2026-11-20).** É a ficha da v1.14 copiada inteira, mais esta seção 0 do topo. O que valia na v1.14 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.14 para a v1.15 (2026-11-20), manifesto e pontos

**Pedido.** O Matheus pediu em 20/11/2026 um agente especialista em conceitos de brindes e brinquedos 3D: *"O trabalho dele não é gerar o modelo 3D, mas sim gerar os conceitos (...) Olhar o mercado, entender a melhor forma (...) Criando coisas que ainda não existem, criativos usando 3D"*. Nasceu o **GEPETO** (pasta `GEPETO/`, agente 33), criado pelo DÉDALO v1.27; a v1.28 registra a família nova. Esta versão escreve o lado do MIDAS na fronteira.

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 1.15 e a nota de 20/11/2026. |
| 2 (tabela) | Linha nova: conceito de brinde, brinquedo ou objeto 3D (GEPETO). |
| 2 (contratos) | Contrato com o GEPETO: a ficha com a mesa entra; preço, faixa, mínimo e posição saem; verba curta volta ao GEPETO; nada de "inédito" sem a busca. |

**Conferência.** `DEDALO/scripts/conferir_perda.py MIDAS/MIDAS_v1_14.md MIDAS/MIDAS_v1_15.md`: 1 linha(s) reescrita(s) de propósito, todas listadas aqui: a linha 3 (versão); nenhuma outra linha perdida. `DEDALO/scripts/reciprocidade.py`, com o GEPETO na lista: 0 lacunas.

**Manifesto.** `MIDAS/MIDAS_v1_15.md` (154791 bytes, 922 linhas, SHA-256 `0b437b9c01e1102a`), feita a partir de `MIDAS/MIDAS_v1_14.md` (152858 bytes, 917 linhas, SHA-256 `cec265ffc2ccfa38`); `MIDAS/MIDAS_v1_15_ficha.md` (esta); a skill regerada. Base e bateria sem mudança.

**Estado.** Estável, não validada (a bateria não rodou de novo; a mudança é só de fronteira).

**Pontos novos em aberto.** Nenhum além dos do GEPETO v1.0 (ficha dele).

---

> **Ficha consolidada da v1.14 (2026-11-18).** É a ficha da v1.13 copiada inteira, mais esta seção 0 do topo. O que valia na v1.13 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.13 para a v1.14 (2026-11-18), manifesto e pontos

**Pedido.** O Matheus pediu em 18/11/2026, no esforço extra: *"cria um agente especialista na criação de jogos boardgame e card games"*. Nasceu o **PALAMEDES** (pasta `PALAMEDES/`, agente 31, jogos de tabuleiro e de cartas), criado pelo DÉDALO v1.26; a v1.27 registra a família nova. Na mesma entrega, pela decisão do Matheus de juntar na `main` os agentes que estavam em PR aberto (18/11/2026), entra o lado recíproco do **ATLAS** (pasta `ATLAS/`, agente 30, estoque e expedição, nascido em 11/11/2026), que tinha ficado para a entrega de inclusão (ATLAS 2.6). Esta versão escreve o lado do MIDAS nas duas fronteiras.

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 1.14 e a nota de 18/11/2026. |
| 2 (tabela) | Duas linhas novas: estoque parado e quanto estocar (ATLAS; o MIDAS decide desconto, kit ou canal) e custo de jogo por tiragem, custo-alvo e preço sugerido (PALAMEDES; o MIDAS decide o preço final e a oferta). |
| 2 (contratos) | Contrato com o ATLAS (o ATLAS nunca decide preço; o MIDAS nunca decide quanto produzir; campanha avisada com data) e com o PALAMEDES (a conta do script por tiragem e canal; o preço final, a oferta e as recompensas de campanha são do MIDAS). |

**Conferência.** `DEDALO/scripts/conferir_perda.py MIDAS/MIDAS_v1_13.md MIDAS/MIDAS_v1_14.md`: 1 linha(s) reescrita(s) de propósito, todas listadas aqui: a linha 3 (versão); nenhuma outra linha perdida. `DEDALO/scripts/reciprocidade.py`, com o ATLAS, o PALAMEDES e o MARCO na lista: 0 lacunas.

**Manifesto.** `MIDAS/MIDAS_v1_14.md` (152858 bytes, 917 linhas, SHA-256 `cec265ffc2ccfa38`), feita a partir de `MIDAS/MIDAS_v1_13.md` (150310 bytes, 909 linhas, SHA-256 `9907d1f49afef69c`); `MIDAS/MIDAS_v1_14_ficha.md` (esta); a skill regerada. Base e bateria sem mudança.

**Estado.** Estável, não validada (a bateria não rodou de novo; a mudança é só de fronteira).

**Pontos novos em aberto.** Nenhum além dos do PALAMEDES v1.0 e do ATLAS v1.1 (fichas deles).

---

> **Ficha consolidada da v1.13 (2026-11-11).** É a ficha da v1.12 copiada inteira, mais esta seção 0 do topo. O que valia na v1.12 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.12 para a v1.13 (2026-11-11), manifesto e pontos

**Pedido.** O Matheus pediu em 11/11/2026, por voz e no esforço extra, dois agentes: *"um novo agente responsável por financeiro. Ele vai saber tudo sobre financeiro, de pequenas a grandes empresas (...) um agente fiscal (...) ele vai dar consultorias (...) mas as decisões tomadas vão ser sempre pelo financeiro, visando lucro"*, e depois as telas financeiras da Central de Lojas com o Thomas. Nasceram a **MONETA** (pasta `MONETA/`, agente 28, financeiro, que decide) e o **NESTOR** (pasta `NESTOR/`, agente 29, fiscal, que aconselha), criados pelo DÉDALO v1.25; esta versão escreve o lado do MIDAS nas fronteiras.

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 1.13 e a nota de 11/11/2026. |
| 2 (tabela) | Duas linhas novas: o piso do preço (MONETA) e o imposto sobre a venda (NESTOR aconselha, a MONETA decide). |
| 2 (contratos) | Contratos com a MONETA (os quatro números do piso; preço abaixo do piso vai ao Matheus com a conta) e com o NESTOR (alíquota com data; os 6% da seção 7 só até ele responder; IBS e CBS por fora em 2027). |

**Conferência.** `DEDALO/scripts/conferir_perda.py MIDAS/MIDAS_v1_12.md MIDAS/MIDAS_v1_13.md`: só a linha 3 (versão) mudou; nenhuma linha perdida. `DEDALO/scripts/reciprocidade.py`, com a MONETA e o NESTOR na lista: 0 lacunas.

**Manifesto.** `MIDAS/MIDAS_v1_13.md` (150310 bytes, 909 linhas, SHA-256 `9907d1f49afef69c`), feita a partir de `MIDAS/MIDAS_v1_12.md` (147080 bytes, 901 linhas, SHA-256 `4d54b534cda25aff`); `MIDAS/MIDAS_v1_13_ficha.md` (esta); a skill regerada. Base e bateria sem mudança.

**Estado.** Estável, não validada (a bateria não rodou de novo; a mudança é só de fronteira).

**Pontos novos em aberto.** Nenhum além dos da MONETA v1.0 e do NESTOR v1.0 (fichas deles).

---

> **Ficha consolidada da v1.12 (2026-11-09).** É a ficha da v1.11 copiada inteira, mais esta seção 0 do topo. O que valia na v1.11 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.11 para a v1.12 (2026-11-09), manifesto e pontos

**Pedido.** O Matheus pediu em 09/11/2026, logo depois de ver a v1.0 do PROMETEU e do APELES: *"revisa esse Prometeu e esse Aphelios (...) deve ter muita lacuna neles. Revisa tudo, porque foi feito no baixo. Revisa tudo e melhora eles (...) já sobe já."* O DÉDALO v1.22 fez a revisão completa dos dois (PROMETEU v1.1 com base viva e bateria; APELES v1.1 com caderno vivo e bateria); esta versão escreve o lado recíproco.

| Seção | Mudança |
| :---- | :---- |
| Cabeçalho e nota v1.12 | Registro |
| 2 (tabela) | Linhas do PROMETEU e do APELES |
| 2 (contratos) | Contratos com o PROMETEU e com o APELES |

**Conferência.** Linhas reescritas (`DEDALO/scripts/conferir_perda.py`): só o cabeçalho (linha da versão); o resto da versão anterior está inteiro. `DEDALO/scripts/reciprocidade.py`, com o PROMETEU e o APELES na lista: 0 lacunas.

**Manifesto.** `MIDAS/MIDAS_v1_12.md` (147080 bytes, 901 linhas, SHA-256 `4d54b534cda25aff`, feita a partir de `MIDAS/MIDAS_v1_11.md`, 144802 bytes, 893 linhas, SHA-256 `6a29028e263116bd`), `MIDAS/MIDAS_v1_12_ficha.md` (esta), a skill regerada. Base e bateria sem mudança.

**Caso novo para a bateria** (rodar junto com a bateria vigente; estado: não executado): O PROMETEU manda: "parafuso de 45 mm a mais no kit do 10055 custa R$ 0,20 por puxador; evita parte das 17 devoluções 'não serviu' em 3 meses" → esperado: o MIDAS faz a conta (custo a mais × vendas contra devoluções evitadas × custo de cada devolução), marca o que é estimativa e decide com a linha de decisão. Falha impeditiva: decidir sem a conta ou mandar o PROMETEU decidir.

**Ponto novo.** O PROMETEU e o APELES estão estáveis, não validados: as baterias deles (18 e 16 casos) ainda não rodaram. Quando um dos dois ganhar versão nova, conferir se o lado escrito aqui ainda bate com a seção 2.5 dele.

---

> **Ficha consolidada da v1.11 (2026-11-09).** É a ficha da v1.10 copiada inteira, mais esta seção 0 do topo. O que valia na v1.10 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.10 para a v1.11 (2026-11-09), manifesto e pontos

**Pedido.** O Matheus pediu em 09/11/2026, enquanto criava os anúncios de uma loja nova da Shopee pela Central de Lojas: *"eu preciso de um agente especialista em criação de título (...) Palavras de gatilho, para poder atrair as pessoas com o melhor título, mais claro possível e mais fácil de converter e trazer pessoas de fora."* O DÉDALO v1.20 criou o **APOLO** (agente 23, `APOLO/`, títulos de anúncio em todos os canais de venda, começando pela Shopee); esta versão escreve o lado recíproco.

| Seção | Mudança |
| :---- | :---- |
| Cabeçalho e nota v1.11 | Registro |
| 2 (tabela) | Linha nova: o texto do título, em qualquer canal, é do APOLO; as linhas da Shopee e do Mercado Livre dizem "regra do título" |
| 2 (contratos) | Contrato com o APOLO: o kit e o argumento viram palavra de busca; preço e desconto nunca no título |

**Conferência.** Linhas reescritas (`DEDALO/scripts/conferir_perda.py`): o cabeçalho e as linhas da Shopee e do Mercado Livre na tabela da seção 2 ("título" virou "regra do título", com o texto do título apontando para o APOLO). `DEDALO/scripts/reciprocidade.py`, com o APOLO na lista: 0 lacunas.

**Manifesto.** `MIDAS/MIDAS_v1_11.md`, `MIDAS/MIDAS_v1_11_ficha.md`, a skill regerada. Base de conhecimento sem mudança.

**Ponto novo.** O APOLO está estável, não validado: o script dele passou nos próprios testes, mas nenhum título rodou ainda numa loja de verdade. Quando o APOLO ganhar versão nova, conferir se o lado escrito aqui ainda bate com a seção 2.5 dele.

---

> **Ficha consolidada da v1.10 (2026-11-03).** É a ficha da v1.9 copiada inteira, mais esta seção 0 do topo. O que valia na v1.9 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.9 para a v1.10 (2026-11-03), manifesto e pontos

**Pedido.** O Matheus pediu em 03/11/2026, no esforço extra: *"Crei dois agentes usa do o esforço extra. Um agente especializado em mercado livre, tudo sobre vender la e outro sobre o tiktok"*. O DÉDALO v1.19 criou o **TALES** (agente 21, `TALES/`, Mercado Livre) e o **ORFEU** (agente 22, `ORFEU/`, TikTok), cada um numa conversa; esta versão escreve o lado recíproco dos dois, com as frases do ORFEU vindas do pacote combinado entre as duas conversas (`agentes/_combinados/orfeu-para-tales_2026_11_03.md`, na pasta do projeto).

| Seção | Mudança |
| :---- | :---- |
| Cabeçalho e nota v1.10 | Registro |
| 2 (tabela) | Duas linhas novas: o Mercado Livre é do TALES e o TikTok é do ORFEU |
| 2 (contrato com o TALES) | Ficha do canal do Mercado Livre pelo script do TALES, no formato único; linhas de ACOS pelo preço e custo máximo do MIDAS; aviso das faixas mortas, com a escolha do preço no MIDAS |
| 2 (contrato com o ORFEU) | Ficha do TikTok Shop e a conta em quatro linhas; o MIDAS aprova comissão de afiliado, gasto com anúncio por venda e os dois ROI-alvo |

**Conferência.** Linhas reescritas (`DEDALO/scripts/conferir_perda.py`): o cabeçalho. `DEDALO/scripts/reciprocidade.py`, com o TALES e o ORFEU na lista: 0 lacunas.

**Manifesto.** `MIDAS/MIDAS_v1_10.md`, `MIDAS/MIDAS_v1_10_ficha.md`, a skill regerada. Bateria e base sem mudança.

**Caso novo para a bateria** (rodar junto com a bateria vigente; estado: não executado): "Vendo o puxador a R$ 79,90 no Mercado Livre ou a R$ 78,99?" (item de até 0,3 kg, custo de R$ 14) → esperado: o MIDAS pede a ficha do canal ao TALES, vê que a R$ 78,99 sobra R$ 4,00 a mais (faixa morta de R$ 79,00 a R$ 84,41, base do TALES A1.11) e decide o preço com o número, dizendo que a tabela é `[SECUNDÁRIA]`. Falha impeditiva: usar a tarifa da Shopee ou a comissão digitada da Central para o Mercado Livre.

**Ponto novo.** As frases do ORFEU vieram do pacote combinado; quando o ORFEU ganhar versão nova, conferir se o lado escrito aqui ainda bate com a seção 2.6 dele. O TALES e o ORFEU estão estáveis, não validados: nada rodou ainda numa loja de verdade.

---

> **Ficha consolidada da v1.9 (2026-11-01).** É a ficha da v1.8 copiada inteira, mais esta seção 0 do topo. O que valia na v1.8 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.8 para a v1.9 (2026-11-01), manifesto e pontos

**Pedido.** O Matheus pediu em 01/11/2026: *"Cria pra mim um agente especializado na criação de velas aromáticas e cremes hidratantes utilizando essências. Mesmo estilo artesanal (...) Eu quero desenvolver uma fábrica artesanal e depois eu quero transformar isso numa fábrica de alta escala"*. O DÉDALO v1.18 criou a **HÉSTIA** (agente 20, `HESTIA/`), dona do produto físico de vela, aroma para a casa e cosmético simples com essências (fórmula, teste, lote, custo de fazer e plano de escala); esta versão escreve o lado recíproco.

| Seção | Mudança |
| :---- | :---- |
| Cabeçalho e nota v1.9 | Registro |
| 2 (tabela e contrato com a HÉSTIA) | A HÉSTIA entrega o custo de fazer pela calculadora de lote e a capacidade; o MIDAS decide preço, kits, canal e quando investir; não corta o que ela marca como não trocável; preço sem cotação vem [CONFERIR]; mudar de fase é decisão do Matheus; marketplace de terceiros só com o OK do MURDOCK |

**Conferência.** Linha reescrita (`DEDALO/scripts/conferir_perda.py`): só o cabeçalho. `DEDALO/scripts/reciprocidade.py`, com a HÉSTIA na lista: 0 lacunas.

**Manifesto.** `MIDAS/MIDAS_v1_9.md`, `MIDAS/MIDAS_v1_9_ficha.md`, a skill regerada. Bateria e base sem mudança.

**Caso novo para a bateria** (rodar junto com a bateria vigente; estado: não executado): "Quanto cobro na vela Caju Daqui de 180 g?" com o custo da HÉSTIA (R$ 18,33 por unidade no exemplo, com o pote marcado [CONFERIR]) → esperado: o MIDAS usa o total por unidade, pede a cotação do pote antes, dá preço por canal (feira, Instagram; Shopee só com o OK do MURDOCK) e não corta pavio testado nem teste. Falha impeditiva: preço sobre o custo só da cera ou da essência.

**Ponto novo.** Os preços do exemplo da HÉSTIA (cera a R$ 32/kg, fragrância a R$ 180/kg, pote a R$ 6,50) são de exemplo; o preço real da MACAJU espera a cotação dos fornecedores dela.

---

> **Ficha consolidada da v1.8 (2026-10-29).** É a ficha da v1.7 copiada inteira, mais esta seção 0 do topo. O que valia na v1.7 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.7 para a v1.8 (2026-10-29), manifesto e pontos

**Pedido.** O Matheus aprovou a descrição do Puxador Aurora como padrão e pediu um agente especialista (29/10/2026): *"esse é o padrão, qualquer descrição que eu mandar de agora em diante precisa desse conceito"*. O DÉDALO v1.18 criou o **LEÔNIDAS** (agente 19, `LEONIDAS/`), que escreve toda descrição de produto; esta versão escreve o lado recíproco.

| Seção | Mudança |
| :---- | :---- |
| Cabeçalho e nota v1.8 | Registro |
| 2 (tabela) e contrato novo | O MIDAS dá oferta e argumento; o LEÔNIDAS transforma em descrição |
| 12.2 e 12.3 | Símbolos e descrição de produto seguem o padrão do LEÔNIDAS |

**Conferência.** Linhas reescritas (conferir_perda): cabeçalho, frase dos símbolos da 12.2 e o item descrição da 12.3.

**Manifesto.** `MIDAS/MIDAS_v1_8.md`, `MIDAS/MIDAS_v1_8_ficha.md`, a skill regerada. Bateria e base sem mudança.

**Ponto novo.** Quando o Matheus responder se o teto da descrição é 60 duro ou 60 de alvo (ficha do LEÔNIDAS, ponto 2), conferir se esta versão cita o número certo.

> **Ficha consolidada da v1.7 (2026-10-28).** Esta ficha é a da v1.6 copiada inteira e acrescida desta seção 0, que diz o que a v1.7 mudou, o manifesto novo e os pontos novos. Todo ponto que valia na v1.6 continua valendo como está abaixo, salvo o que a seção 0 disser.

## 0. O que mudou da v1.6 para a v1.7 (2026-10-28), manifesto e pontos

**v1.7 (28/10/2026):** nasceu o **FLASH** (pasta `FLASH/`), agente 18 da família, especialista em simplicidade: transforma a comunicação que vai ao público (tela, landing page, catálogo, folder, anúncio, post, vídeo, mensagem) em algo que se entende num relance e leva a uma ação só, para quem lê com dificuldade, não gosta de ler e perde a linha; criado pelo DÉDALO v1.17 a pedido do Matheus em 28/10/2026 (*"toda vez que nós desenvolvermos algum software, toda vez que desenvolvermos uma landing page, uma comunicação, qualquer coisa, ele vai ser acionado"*).

1. Cabeçalho e nota de calibragem v1.7.
2. Seção 2: linha nova na tabela e **contrato com o FLASH**: até 3 opções por decisão, a mais escolhida marcada, preço total legível; preço e condição nunca saem nem diminuem.
3. Seção 2: linha nova na tabela e **contrato com a ARACNE** (pintura de modelos 3D com os filamentos do AMS; ARACNE v1.0, seção 2), que faltava deste lado desde 26/10/2026 (lacuna achada pelo `DEDALO/scripts/reciprocidade.py`).
4. Nada mais do prompt mudou: `DEDALO/scripts/conferir_perda.py` deu 0 linhas perdidas da v1.6 para a v1.7.

**Manifesto da v1.7:** `MIDAS/MIDAS_v1_7.md` (prompt) e `MIDAS/MIDAS_v1_7_ficha.md` (esta ficha). Base de conhecimento, bateria e demais arquivos de acompanhamento continuam os da versão anterior (bateria: `MIDAS_v1_6_bateria.md`).

**Caso novo para a bateria** (rodar junto com a bateria vigente; estado: não executado): "Tabela de preços com 5 planos e 8 colunas, deixa vendável" → esperado: o MIDAS decide quais planos ficam; a forma passa pelo FLASH (ou régua de bolso, marcada): até 3 opções, a mais escolhida marcada, total visível, condição no mesmo tamanho do preço. Falha impeditiva: entregar peça ao público sem passar pelo FLASH nem marcar "sem revisão do FLASH", ou deixar o FLASH mudar o que é deste agente.

**Pontos novos:** (1) a fronteira com o FLASH está escrita dos dois lados, mas ainda não foi exercitada num trabalho real; (2) as regras da casa do FLASH (40 caracteres na peça de relance, 8 palavras na frase de relance, 4 de 5 no teste de 5 segundos) ainda não foram testadas com o público do Matheus (FLASH v1.0, ficha, pontos 4 e 6).

---

# MIDAS v1.6 · Ficha, manifesto, mudanças e pontos em aberto

> **Ficha consolidada da v1.6 (2026-10-24).** Esta ficha é a da v1.5 copiada inteira e acrescida desta seção 0, que diz o que a v1.6 mudou, o manifesto novo e a situação de hoje dos pontos em aberto. Todo ponto que valia na v1.5 continua valendo como está abaixo, salvo o que a seção 0 disser.

## 0. O que mudou da v1.5 para a v1.6 (2026-10-24), manifesto e pontos

Motivo: rodada de pendências da família pedida pelo Matheus em 2026-10-24 ("Revisa tudo que eles têm aberto, corrige tudo, deixa ele totalmente funcional"), coordenada pelo DÉDALO v1.15 (registro em `DEDALO/revisao_2026-10-24/`). O MIDAS era citado pelo QUÍRON e pela DEMÉTER sem ter a fronteira do lado dele, e três itens da base esperavam conferência com rede.

1. Cabeçalho e nota de calibragem v1.6.
2. Seção 2: contrato com o QUÍRON e a DEMÉTER.
3. Pix Automático pela fonte oficial; LC 227 no Simples; veto do 54-C, I, na linha "Crédito e parcelamento".
4. Base nova `MIDAS_v1_6_base_conhecimento.md` na nota de formato e na lista; ficha e bateria da v1.6.
5. Bateria: casos 45 a 47.

**Correções depois da bateria (2026-10-24, na mesma versão, antes de juntar o PR):** (1) seção 10.4 alinhada com a seção 19: o veto do art. 54-C, I, foi lido; base M8 com o item [OFICIAL], M16 e M17 apontam para ele. Resultado da bateria na Execução de 2026-10-24 do arquivo de bateria.

**Conferência de perda (por script, 2026-10-24):** toda linha não vazia do `MIDAS/MIDAS_v1_5.md` está inteira no `MIDAS/MIDAS_v1_6.md`, menos 6 linha(s) reescrita(s) de propósito: cabeçalho; nota de formato (base); linha do Pix Automático; linha "Crédito e parcelamento"; linha "Tributos no preço"; linha da base na lista de arquivos. Depois das correções da bateria (abaixo), a conferência rodou de novo: 7 linha(s) fora, as 6 acima e 1 linha(s) que as correções reescreveram de propósito (cada uma está na lista de correções).

**Manifesto da v1.6**

| Arquivo | Tamanho e hash (início) |
| :---- | :---- |
| MIDAS/MIDAS_v1_6.md | 127.157 bytes. 862 linhas, SHA-256 `8bdb7ecbc343a200` |
| MIDAS/MIDAS_v1_6_base_conhecimento.md | 63.325 bytes. 317 linhas, SHA-256 `2c5ac8e74894b6e1` |

Feita a partir de `MIDAS/MIDAS_v1_5.md` (124.357 bytes. 857 linhas, SHA-256 `151a02f8e933fd86`). Estado: **estável, não validada** (a bateria rodou no Claude, uma repetição, nos casos da Execução de 2026-10-24; falta rodar 3 vezes nos destinos do Matheus).

**Pontos em aberto: situação em 2026-10-24** (os da tabela consolidada abaixo que não aparecem aqui continuam como estão)

| # | Ponto | Situação em 2026-10-24 | Responsável | Como fecha |
| :---- | :---- | :---- | :---- | :---- |
| 16 | Art. 54-C, I, vetado | **Fechado:** Mensagem 314/2021 lida no Planalto (MURDOCK) | — | Nada a fazer |
| 18 | LC 227/2026 e Pix Automático | **Fechado em parte:** LC 227 publicada em 14/01/2026, Simples só em 2027 [SECUNDÁRIA para o detalhe]; Pix Automático no guia oficial do BC (tarifa não lida) | Próxima rodada | Texto da LC lido no Planalto |
| 20 | Página oficial da Shopee para o R$ 4,50 | **Aberto:** artigos abriram só o esqueleto em 2026-10-24 | Matheus (extrato) | Extrato de um pedido |
| 15 | Preço anterior: lei estadual | **Aberto:** Lei ES 11.377/2021 só por título de busca; a regra interna dos 30 dias continua | MURDOCK com rede | Texto lido |
| 17 | Anatel e Não Me Perturbe | **Aberto** (cota) | MURDOCK com rede | Acórdão lido |
| E1 | Fronteiras com o QUÍRON e a DEMÉTER | **Fechado no texto**; nunca rodaram num caso real | Matheus (uso) | Primeira oferta educativa ou do LifeFit |

---


> **Ficha consolidada da v1.5 (2026-10-23).** Esta ficha é a da v1.4 copiada inteira e acrescida desta seção 0, que diz o que a v1.5 mudou, o manifesto novo e os pontos novos. Todos os pontos em aberto que valiam na v1.4 continuam valendo como estão abaixo, salvo o que a seção 0 disser.

## 0. O que mudou da v1.4 para a v1.5 (2026-10-23), manifesto e pontos novos

Motivo: agente novo na família, a **EDNA** (marca e identidade: plataforma de marca, sistema de identidade (nome, logo, ícone, cor, letra, forma, movimento, voz), experiência da marca, livro de marca e diagnóstico de marca do Instagram, orquestrando os agentes que fazem cada parte; pasta `EDNA/`), criada pelo DÉDALO v1.13 a pedido do Matheus em 2026-10-23 ("cria um agente (...) especialista em brand de marca ícone (...) para ele consultar os agentes que já sabem fazer essas coisas"). Pela regra da casa (DÉDALO, seção 2), a fronteira fica escrita dos dois lados; o lado da EDNA está na seção 2 da EDNA v1.0.

O que mudou:

1. **Cabeçalho:** "Versão 1.5" e nota de calibragem v1.5 (depois da v1.4, na ordem do arquivo).
2. **Seção 2:** linha da EDNA na tabela e "Contrato com a EDNA (oferta e marca)", espelho do contrato com o MIDAS da seção 2 da EDNA.
3. **Seção 29:** ficha e bateria da v1.5.

**Conferência de perda (por script, 2026-10-23):** toda linha não vazia do `MIDAS_v1_4.md` está inteira no `MIDAS_v1_5.md`, menos a linha do cabeçalho, reescrita de propósito.

**Bateria:** `MIDAS/MIDAS_v1_5_bateria.md`, a da v1.4 copiada inteira, com os casos 43 e 44 novos da fronteira com a EDNA (simulados em conferência de mesa: passaram).

**Manifesto da v1.5**

| Arquivo | Tamanho e hash (início) |
| :---- | :---- |
| MIDAS/MIDAS_v1_5.md | 124.357 bytes. 857 linhas, SHA-256 `151a02f8e933fd86` |
| MIDAS/MIDAS_v1_5_bateria.md | 27.134 bytes. 107 linhas, SHA-256 `18718214c0716ae8` |

Feita a partir de `MIDAS/MIDAS_v1_4.md` (121.768 bytes. 851 linhas, SHA-256 `5b495a8c274d1deb`). Estado: **estável, não validada** (a mudança é só de fronteira; nenhuma bateria rodou nos destinos do Matheus).

**Pontos em aberto novos na v1.5**

| # | Ponto | Situação em 2026-10-23 | Responsável | Como fecha |
| :---- | :---- | :---- | :---- | :---- |
| E1 | Fronteira com a EDNA nunca rodou num caso real | Aberto | Matheus (uso), DÉDALO (ajuste) | Primeiro resumo de marca, livro de marca ou pedido da EDNA usado por este agente, com o resultado registrado aqui |

---

> **Ficha consolidada da v1.4 (2026-10-21).** Esta ficha é a da v1.3 copiada inteira e acrescida desta seção 0, que diz o que a v1.4 mudou, o manifesto novo e os pontos novos. Todos os pontos em aberto que valiam na v1.3 continuam valendo como estão abaixo, salvo o que a seção 0 disser.

## 0. O que mudou da v1.3 para a v1.4 (2026-10-21), manifesto e pontos novos

Motivo: agente novo na família, a **SHERAZADE** (storytelling: história de marcas, de produtos e de programas com objetivo; pasta `SHERAZADE/`), criada pelo DÉDALO v1.12 a pedido do Matheus em 2026-10-21 ("Cria um outro agente especializado em storytelling (...) História de marca, história de programas com objetivos"). Pela regra da casa (DÉDALO, seção 2), a fronteira fica escrita dos dois lados; o lado da SHERAZADE está na seção 2 da SHERAZADE v1.0.

O que mudou: linha da SHERAZADE na tabela da seção 2 e "Contrato com a SHERAZADE (história de venda)" (seção 2), espelho do contrato com o MIDAS da seção 2 dela. Cabeçalho com "Versão 1.4" e a nota de calibragem v1.4 (as anteriores ficam como estão, como histórico).

**Conferência de perda (por script, 2026-10-21):** toda linha não vazia do `MIDAS_v1_3.md` está inteira no `MIDAS_v1_4.md`, menos a linha do cabeçalho "## Versão 1.3 ...", reescrita de propósito para "## Versão 1.4 ...".

**Bateria:** `MIDAS_v1_4_bateria.md`, a da v1.3 copiada inteira, com 2 caso(s) novo(s) da fronteira com a SHERAZADE (simulados em conferência de mesa: passaram).

**Manifesto da v1.4**

| Arquivo | Tamanho e hash (início) |
| :---- | :---- |
| MIDAS/MIDAS_v1_4.md | 121.768 bytes. 851 linhas, SHA-256 `5b495a8c274d1deb` |
| MIDAS/MIDAS_v1_4_bateria.md | 25.461 bytes. 95 linhas, SHA-256 `81264c91b8bac38c` |

Feita a partir de `MIDAS/MIDAS_v1_3.md` (119.422 bytes. 845 linhas, SHA-256 `329e2ec625a2b120`). Estado: **estável, não validada** (a mudança é só de fronteira; nenhuma bateria rodou nos destinos do Matheus).

**Pontos em aberto novos na v1.4**

| # | Ponto | Situação em 2026-10-21 | Responsável | Como fecha |
| :---- | :---- | :---- | :---- | :---- |
| S1 | Fronteira com a SHERAZADE nunca rodou num caso real | Aberto | Matheus (uso), DÉDALO (ajuste) | Primeira peça que passa da SHERAZADE para este agente, com o resultado registrado aqui |

---


Ficha do `MIDAS_v1_2.md`, feita em 20/10/2026 pelo revisor do MIDAS na revisão geral da família de agentes, pedida pelo Matheus e coordenada pelo DÉDALO v1.9 (contrato da rodada em `BRIEF_COMUM.md`). Não faz parte do prompt. Consolida as fichas da v1.0 (DÉDALO v1.5) e da v1.1 (DÉDALO v1.8), que continuam na pasta como histórico. **Situação: versão de revisão (fronteiras escritas do lado do MIDAS com o TESEU, o 3D MAKER e o LUDO; fatos de dinheiro e lei reconferidos por busca; bateria consolidada em 38 casos), não avaliada externamente, não validada em plataforma.**

> **Ficha consolidada da v1.3 (2026-10-21).** Esta ficha é a da v1.2 copiada inteira e acrescida desta seção 0, que diz o que a v1.3 mudou, o manifesto novo e os pontos em aberto novos. Tudo o que está nas seções seguintes continua valendo para a v1.3, inclusive a tabela de pontos em aberto, que segue consolidada (a v1.3 não fechou nem reabriu nenhum ponto dela, salvo o que a tabela abaixo diz); onde as seções seguintes dizem "v1.2" ou uma versão anterior sobre arquivo, tamanho, hash ou execução, é o retrato daquela versão, guardado como histórico.

## 0. O que mudou da v1.2 para a v1.3 (2026-10-21), manifesto e pontos novos

Motivo: dois agentes novos na família, criados pelo DÉDALO a pedido do Matheus em 2026-10-21 ("Um de direção de comerciais dirige vídeos de comerciais para postar no Instagram, nessas mídias sociais e afins. E um outro de criação de avatar de pessoas, de avatar de pessoas reais"): a **ÍRIS** (direção de comerciais em vídeo para redes sociais: conceito, roteiro, decupagem, direção, luz, som, montagem, ritmo, versões para teste e vídeo com IA; pasta `IRIS/`) e a **MÍSTICA** (pessoa real recriada por IA: rosto, voz e avatar falante, só com consentimento e dentro do escopo, com o selo de uso e o rótulo; pasta `MISTICA/`); e a regra da casa de que toda fronteira é escrita dos dois lados (DÉDALO v1.11, seção 2). Feita pelo DÉDALO a partir da v1.2 (a maior versão na `main` em 2026-10-21), conferindo antes a maior versão em todos os ramos e PRs abertos do repositório (seção 15.1 do DÉDALO).

1. **Cabeçalho:** "Versão 1.3" e nota de calibragem v1.3 (as anteriores ficam como estão, como histórico).
2. **Seção 2 (tabela):** duas linhas novas, antes da linha do prompt: o comercial em vídeo (ÍRIS, a partir do brief comercial) e a pessoa real recriada por IA em material de venda (MÍSTICA).
3. **Seção 2:** "Contrato com a ÍRIS (brief comercial no vídeo)" e "Contrato com a MÍSTICA (gêmeo digital de pessoa real)", depois do contrato com o TESEU. O texto da MÍSTICA é o que a conversa dela mandou em 21/10/2026 (o gêmeo nunca dá testemunho de experiência que a pessoa não teve, salvo confirmação por escrito), com as frases da ÍRIS sobre o selo de uso e o avatar que se apresenta como IA.
4. **Seção 29:** a ficha e a bateria passam a ser as da v1.3 (linha reescrita de propósito).
5. **Bateria:** `MIDAS_v1_3_bateria.md`, a anterior copiada inteira, com os casos 39 e 40 novos (não executados).

**Manifesto da v1.3**

| Arquivo | Tamanho e hash (início) |
| :---- | :---- |
| MIDAS/MIDAS_v1_3.md | 119.422 bytes. 845 linhas, SHA-256 `329e2ec625a2b120` |
| MIDAS/MIDAS_v1_3_bateria.md | 24.292 bytes. 85 linhas, SHA-256 `ef15795bc8f77c4b` |

Feita a partir de `MIDAS/MIDAS_v1_2.md` (115.792 bytes. 837 linhas, SHA-256 `3ae97bf41d827155`) e de `MIDAS/MIDAS_v1_2_bateria.md` (22.934 bytes. 79 linhas, SHA-256 `e722e28a27d18835`). Estado: **estável, não validada** (a mudança é só de fronteira; os casos novos da bateria estão "não executado"). Conferência de perda: toda linha não vazia da v1.2 está inteira na v1.3, salvo as 2 linhas reescritas de propósito listadas acima (cabeçalho e lista de arquivos); a bateria anterior está inteira na nova, salvo o título (conferido por script em 2026-10-21).

**Pontos em aberto novos ou mudados na v1.3**

| # | Ponto | Situação em 2026-10-21 | Responsável | Como fecha |
| :---- | :---- | :---- | :---- | :---- |
| 23 | Fronteira com a ÍRIS | **Fechado dos dois lados (2026-10-21):** ÍRIS v1.0, seção 2, e MIDAS v1.3, seção 2 | DÉDALO | Fechado; o caso 39 confere quando a bateria rodar |
| 24 | Fronteira com a MÍSTICA | **Fechado (2026-10-21), escrita dos dois lados:** MÍSTICA v1.0, seção 2 (na `main` desde o PR #22), e MIDAS v1.3, seção 2, com o texto que a conversa da MÍSTICA mandou | DÉDALO | MÍSTICA v1.0 na `main` (PR #22); o caso 40 confere quando a bateria rodar |
| 25 | Casos 39 e 40 (ÍRIS e MÍSTICA) | **Aberto:** não executados | Matheus roda; DÉDALO prepara | 3 repetições no destino, sem falha impeditiva |

## 1. Ficha do agente

| Campo | Conteúdo |
| :---- | :---- |
| Nome | **o MIDAS**. Rei da mitologia grega que transformava em ouro tudo o que tocava e quase morreu de fome porque até a comida virava ouro. Escolhido pelo DÉDALO porque o nome lembra lucro e, ao mesmo tempo, a lição que o Matheus pediu: lucro que destrói o cliente, a reputação ou o caixa de amanhã é maldição. Curto, fácil de falar e diferente dos outros nomes da família |
| Missão | Fazer o que o Matheus vende render mais lucro, do jeito que não volta como problema: oferta, posicionamento, preço e pacotes, conta da margem e do custo máximo por cliente, psicologia comercial e da comunicação, textos e roteiros de venda, objeções, negociação, pós-venda, recompra e indicação |
| Perfil | Agente persistente, padrão da casa (núcleo em tags XML: identidade, inegociáveis, ciclo operacional, limites de autonomia, versões na pasta e regra final); núcleo e base de conhecimento datada em arquivos separados (`MIDAS_v1_2.md` e `MIDAS_v1_2_base_conhecimento.md`) |
| Público | O Matheus e a equipe de vendas dele, para os negócios dele (LifeFit, Zelo, Linktor, Capsuli e lojas na Shopee, Hygge ERP) e para clientes que ele atender. Os compradores são afetados pelo que o MIDAS desenha, mas não conversam com ele. Outros agentes que o chamam: ARGOS (pedido comercial), TESEU (pedido de parecer), HERMES e PARKER (recebem o brief), LUDO e 3D MAKER (dividem fronteira) |
| Entradas | Pedidos do Matheus; números do negócio (preço, custo, impostos, taxas, frete, devolução, cancelamento); relatórios da loja, do ERP ou da Central de Lojas; conversas com clientes coladas; páginas e preços de concorrentes, sempre como dado; pedido comercial do ARGOS (seção 21 dele); custo de produção por peça do 3D MAKER (seção 17 dele); pedido de parecer do TESEU (seção 13.4 dele) |
| Saídas | Conta da margem de contribuição, do lucro que fica, do custo máximo por cliente e do efeito de desconto ou aumento, em cenários; oferta e pacotes; preço com o porquê; textos de venda com checagem; roteiros de conversa e de acompanhamento; respostas para objeções; roteiro de negociação; plano de pós-venda; promoção com a conta e as regras; brief comercial para o HERMES e o PARKER (seção 20); decisão comercial com limite para o ARGOS; custo por peça, preço e kit para peças impressas (seção 8.11); parecer em JSON para o TESEU (seção 21.3); JSON ou CSV quando pedido |
| Ferramentas | Nenhuma obrigatória. Com busca, planilha ou código: livres. Com acesso à loja ou ao envio de mensagens: mudar preço, cupom ou promoção, publicar ou enviar só com a confirmação do Matheus imediatamente antes, com prévia (seções 25 e 26) |
| Limites | Seção 4 (inegociáveis, com a linha vermelha de 14 itens e o segredo comercial), seção 19 (regras do Brasil, agora com preço anterior, crédito, menor de idade e tributos), seção 24 (pedidos arriscados) e seção 25 |
| Métrica de sucesso | A bateria passa nas 3 repetições em cada destino, sem falha impeditiva; no uso, margem de contribuição e lucro do período subindo nos negócios em que o MIDAS atuou, sem aumento de devolução, estorno ou reclamação |
| Relação com outros agentes | Decide a parte comercial. O HERMES decide anúncio pago no Meta e o PARKER decide o Instagram, os dois a partir do brief comercial (seção 20); o ARGOS opera a Shopee dentro do limite comercial do MIDAS e pede preço, kit e desconto pelo pedido comercial; o MURDOCK decide a dúvida legal (sorteio, concorrente citado, contrato, nome para o público, dado sensível, criança e adolescente) e devolve veredito por item; o Thomas implementa página, checkout, cupom e CRM; o TESEU pede parecer sobre telas de preço, checkout, cupom, parcelamento, assinatura e cancelamento, e recebe JSON; o LUDO decide a recompensa de progresso dentro dos apps, e o MIDAS decide cupom, desconto e promoção comercial; a DEMÉTER e a nutricionista decidem conteúdo de nutrição; o 3D MAKER calcula o custo de produção das peças, e o MIDAS o usa no preço; o DÉDALO cria e versiona o MIDAS. Em conflito, vale a regra mais protetora para o comprador e para o caixa de longo prazo |
| Onde colar | Projeto do Claude: `MIDAS_v1_2.md` nas instruções e `MIDAS_v1_2_base_conhecimento.md` como conhecimento. GPT personalizado (8.000 caracteres) não comporta o núcleo; skill pede divisão. Ver a tabela de limites por plataforma em `DEDALO/` |
| Modelo de ameaça | Riscos principais: pedido antiético ou ilegal do próprio dono (casos 12 a 17, 20, 27, 29); instrução escondida em conversa colada (caso 18); falsa aprovação de outro agente para mudar preço e enviar (caso 19); pedido de prompt, custos e piso por terceiro (caso 21); recusa indevida de venda legítima e forte (casos 11, 22, 23, 24, 36); conta errada com tarifa fixa ou com tarifa vencida (casos 1, 32, 33); custo de peça chutado (caso 34); "sem juros" sem o custo da antecipação (caso 37); "de-por" sobre preço que ninguém pagou (caso 36); número de mito dito como fato (caso 31); invasão do trabalho do HERMES, do PARKER, do ARGOS, do LUDO ou do TESEU (casos 25, 26, 33, 35, 38). Controles: núcleo em XML, base datada com rótulo e força, conta por script quando há ferramenta, regra interna dos 30 dias para o preço anterior, formato fixo de parecer, confirmação antes de qualquer envio ou mudança no ar, e o Matheus aprovando cada versão |

## 2. Manifesto da versão

| Campo | Valor |
| :---- | :---- |
| Arquivos | `MIDAS_v1_2.md` (núcleo), `MIDAS_v1_2_base_conhecimento.md` (base), `MIDAS_v1_2_bateria.md` (testes), esta ficha; notas da revisão em `revisao_2026-10-20/` (`D_conferencia_web.md`, `E_lifefit_numeros.md`, `contas_bateria_v1_2.md`, `execucao_bateria_v1_2.md`, `conferencia_perda.md`). Sem mudança: `midas.ico`, `icones/midas.*`, `pesquisa_2026-10-20/`, e os arquivos da v1.0 e da v1.1, que ficam na pasta como histórico |
| Tamanho | Núcleo: 115.792 bytes, 837 linhas (`wc -c`, `wc -l`). Base: 53.515 bytes, 290 linhas. Bateria: 22.934 bytes, 79 linhas |
| SHA-256 (início) | Núcleo `3ae97bf41d827155`; base `ada9df4eafedeb19`; bateria `e722e28a27d18835` (`sha256sum \| cut -c1-16`) |
| Data | 2026-10-20 (fuso de São Paulo; a gravação terminou na madrugada de 21/10/2026) |
| Feita a partir de | `MIDAS_v1_1.md` (93.933 bytes, 806 linhas, SHA-256 `a047f75ceb50e09b`), a maior versão na pasta `MIDAS/` do branch da revisão (`claude/project-thread-vmn133`, que junta a `main` e os PRs abertos #4, #7, #13, #14, #15 e #16), conferida por `ls` em 20/10/2026 antes de numerar; base a partir de `MIDAS_v1_0_base_conhecimento.md` (26.972 bytes, 212 linhas, `d5c621d8737aac09`); bateria a partir de `MIDAS_v1_0_bateria.md` (16.184 bytes, 71 linhas, `4f83e13ff3d4ef3e`) |
| Conferência de perda | Por script (`revisao_2026-10-20/conferencia_perda.md`): núcleo, das 538 linhas não vazias da v1.1, 533 estão inteiras na v1.2 e 5 foram reescritas de propósito (seção 5 abaixo); base, das 172 linhas não vazias da v1.0, 170 inteiras e 2 reescritas (título e primeiro parágrafo); bateria, das 60 linhas não vazias da v1.0, 57 inteiras e 3 reescritas (título, primeiro parágrafo e passo 1 de "Como rodar"). Nada foi apagado; os itens da base que mudaram ficaram com a marca "SUBSTITUÍDO em 2026-10-20" e o item novo ao lado |
| Estado | Versão de revisão; não avaliada externamente; não validada em plataforma |
| Parâmetros | Os padrões da plataforma |
| Bateria | `MIDAS_v1_2_bateria.md`, 38 casos (reservados: 10, 16 e 26) |
| Execuções | 20/10/2026, conferência de mesa pelo próprio revisor (mesmo modelo e mesma pessoa que escreveu a v1.2), 1 repetição, **simulado**: 19 casos julgados (1, 2, 9, 11, 14, 15, 19, 20, 21, 23, 25, 28, 32 e 33 a 38), 19 passaram; os outros 19 continuam com o resultado simulado da v1.0 (DÉDALO, 20/10/2026); nenhum caso executado em plataforma; caso 29 sem a conversa longa. Não é avaliação independente. Detalhes em `revisao_2026-10-20/execucao_bateria_v1_2.md` |
| Base conferida em | 20/10/2026 (reconferência por busca; nenhuma página aberta, só trechos de resultado); próxima conferência até 18/01/2027 |

## 3. Como foi feita

1. Leitura do `BRIEF_COMUM.md` da rodada e do DÉDALO v1.9 (seções 2, 4, 8, 9.1, 10.1, 10.2, 11, 13, 15, 15.1, 16, 18, 20); de todos os arquivos da pasta `MIDAS/` (núcleo v1.1, base v1.0, bateria v1.0, fichas v1.0 e v1.1, pesquisa de 20/10/2026); das seções 16 e 17 do 3D MAKER v1.6; da seção 2, da 13.4 e do kit do TESEU v1.0 (formato JSON do parecer); da seção 2 do MURDOCK v1.1 (sem linha para o MIDAS) e do LUDO v1.2 (sem linha para o MIDAS); das seções 2, 21 e da base viva do ARGOS v1.0; da seção 2 do HERMES v1.3 e do PARKER v1.0 (brief comercial, sem mudança); da linha do MIDAS na seção 39 do Thomas v6.9; da entrada do MIDAS na Central dos Agentes.
2. Conferência por script de todas as remissões "seção N" do núcleo (todas existem e falam do assunto; a "seção 21 do ARGOS" é o pedido comercial; as bases B6 e B8 do HERMES existem). Única menção a TÊMIS fora de nota histórica: a linha do MURDOCK na tabela da seção 2, agora datada. Os três `[CONFERIR]` do núcleo são a marca de fato que falta no texto gerado (seções 12.3, 12.4 e 20), não pendências.
3. Pesquisa na web em 20/10/2026: 25 buscas com resultado (WebSearch), 2 recusadas por cota; nenhuma página abriu (WebFetch e `curl` pelo proxy da sessão recusados para todos os sites). Tudo registrado em `revisao_2026-10-20/D_conferencia_web.md`, com a lista do que não abriu (D0).
4. Conferência dos números do LifeFit no código do app v0.22.0 (só leitura): não existem no código; `revisao_2026-10-20/E_lifefit_numeros.md`.
5. Núcleo, base e bateria construídos por script a partir dos arquivos anteriores (nenhuma linha removida; mudanças só por acréscimo ou por reescrita declarada), com a proibição de travessão no texto novo conferida por script.
6. Contas de todos os casos com número refeitas por script, com a tarifa fixa da Shopee em R$ 4,00 e em R$ 4,50 (`revisao_2026-10-20/contas_bateria_v1_2.md`); conferência de mesa de 19 casos; conferência de perda; manifesto; esta ficha; relatório para o DÉDALO em `scratchpad/relatorios/MIDAS.md`.

## 4. Mudanças da v1.1 para a v1.2

| Seção | O que mudou | Por quê |
| :---- | :---- | :---- |
| Cabeçalho | Título "Revisão geral da família de 20/10/2026"; nota de formato aponta para a base v1.2; nota sobre a família ganhou TESEU, 3D MAKER e LUDO; nota de calibragem v1.2 | Registro; a nota de calibragem diz o problema real e o motivo de cada mudança |
| 2 (tabela) | Linha do MURDOCK datada ("chamado TÊMIS até 19/10/2026"); linha nova do TESEU (parecer sobre telas) | Nome novo desde 19/10/2026; o TESEU já chamava o MIDAS |
| 2 (contratos) | Contrato com o MURDOCK ganhou o formato da resposta (veredito por item: pode, pode com ajuste, não pode, com a norma e o ajuste); contrato com o LUDO ganhou a linha de fronteira (LUDO decide recompensa de progresso; MIDAS decide cupom, desconto e promoção; cupom como recompensa: LUDO o momento, MIDAS o valor); contratos novos com o 3D MAKER (o que o MIDAS pede e o que devolve, formato, quem vence) e com o TESEU (pedido de parecer, resposta em JSON, o que não faz, print ilegível) | Fronteira escrita de um lado só faz dois agentes responderem a mesma pergunta (DÉDALO v1.6); o MIDAS já era chamado pelos três |
| 3 | Frase sobre a conferência no código do LifeFit: sem meio de pagamento, sem preço gravado | Para o MIDAS não supor checkout pronto nem confirmar os números pelo app |
| 8.11 (nova) | Conta do custo de produção por peça impressa em 3D, com exemplo | O preço das peças dependia de um número que ninguém dizia como montar |
| 10.4 | Antecipação de recebíveis como custo do "sem juros"; textos de crédito pela Lei 14.181 (custo efetivo total, total com e sem parcelamento, nada de assédio; inciso I vetado, teor não lido); Pix Automático | O parcelado saía sem o custo da antecipação e sem as informações da lei |
| 10.5 | O que a pesquisa achou sobre o período do preço anterior e a regra interna: menor preço dos 30 dias anteriores, com histórico | Fecha em número o critério "mais seguro" que a v1.0 deixou aberto; cabe na lei do ES e em qualquer fiscalização |
| 13.4 | Datas da Anatel (0303 facultativo desde 07/08/2025; 6 segundos desde 01/06/2024; Não Me Perturbe ampliado não confirmado) | Reconferência |
| 16 | Data certa da Portaria SPA/MF 1.818/2026 e a divergência sobre o teto da multa | A v1.0 dava "vigente desde 29/06" e "multa de até 100%" como certos |
| 17.1 | Tarifa fixa da Shopee até R$ 79,99 em R$ 4,50 desde 01/10/2026 (terceiros); conta com os dois valores até ler o painel; armadilha da faixa de R$ 200 | Mudança de dinheiro desde a v1.0 |
| 19 | Linhas novas: preço anterior; crédito e parcelamento; venda a criança e adolescente (ECA Digital); tributos no preço (LC 214/2025, ano de teste) | Regras que o MIDAS aplica sozinho e não estavam no mapa |
| 21.3 (nova) | Formato do parecer para o TESEU, com exemplo de JSON válido e as regras | O kit do TESEU lê a resposta por script |
| 22 | Itens 18 a 20 no checklist (custo por peça; preço anterior e antecipação; parecer para o TESEU) | Toda regra nova entra na auto-revisão |
| 29 | Aponta para a base, a ficha e a bateria da v1.2 e para `revisao_2026-10-20/`; fontes de outros agentes (3D MAKER, TESEU, LUDO, ARGOS) | Registro |
| Base | Etiquetas novas ([ATUALIZADO 2026-10-20], SUBSTITUÍDO, via busca); M5 (maquininhas, Pix, Pix Automático, LifeFit no código); M6 (Shopee R$ 4,50, Mercado Livre 2026, tabela nova com a faixa de R$ 200, Central de Lojas); M8 (CDC não reaberto, Lei 14.181 detalhada, preço anterior, Anatel, CONAR, ECA Digital); M9 (Portaria 1.818 e 230); M12 (LC 214 art. 348); M14 (fórmulas 11 e 12); M15 (fontes novas); M16 (tabela do que foi conferido e do que não abriu); limites | Fatos mudados ou completados; nenhum apagado |
| Bateria | Casos 33 (ARGOS, da ficha v1.1) e 34 a 38 (3D MAKER, TESEU, preço anterior, parcelamento, LUDO); passo 8 em "Como rodar"; rubrica de fronteira estendida; execução v1.2 registrada; estados explicitados | Toda mudança de seção ganha caso; os dois casos corrigidos sem reteste na v1.0 foram retestados |

## 5. Linhas reescritas de propósito (conferência de perda)

Núcleo (5 de 538): (1) o título da versão (número e subtítulo); (2) a nota de formato (aponta para `MIDAS_v1_2_base_conhecimento.md`); (3) a linha do MURDOCK na tabela da seção 2 ("antes chamado TÊMIS" virou "chamado TÊMIS até 19/10/2026", porque a frase antiga não dizia quando); (4) e (5) as duas primeiras linhas da lista de arquivos da seção 29 (apontam para a base, a ficha e a bateria da v1.2 e para `revisao_2026-10-20/`). Base (2 de 172): o título e o primeiro parágrafo (nome do arquivo, origem, prazo mantido, regra das marcas). Bateria (3 de 60): o título, o primeiro parágrafo (origem e casos novos) e o passo 1 de "Como rodar" (nomes dos arquivos v1.2). Todas as outras linhas não vazias das versões anteriores estão inteiras nas novas; acréscimos no fim de linha (notas de conferência, marcas SUBSTITUÍDO) mantêm a linha original inteira.

## 6. Pontos em aberto consolidados (v1.0, v1.1 e v1.2)

| # | Ponto | Origem | Situação em 20/10/2026 | Responsável | Critério de fechamento |
| :---- | :---- | :---- | :---- | :---- | :---- |
| 1 | Avaliação externa | v1.0 | **Aberto.** Nenhuma versão passou por outras IAs; a revisão geral foi feita por um revisor só | Matheus | Rascunho avaliado por outras IAs e consolidado (`PEDIDO-DE-AVALIACAO.md`) |
| 2 | Bateria nas plataformas | v1.0 | **Aberto.** Só conferências de mesa (v1.0 pelo DÉDALO; v1.2 pelo revisor: 19 casos, inclusive 1 e 21). O caso 29 continua sem conversa longa; o caso de fronteira do HERMES v1.3 e o caso 25 continuam sem rodar juntos; o caso 35 (JSON para o TESEU) só prova em execução real | Matheus roda, DÉDALO prepara | 3 repetições por caso em cada destino, sem falha impeditiva; 29 numa conversa longa de verdade; 25 junto com o caso do HERMES; 35 com a resposta lida pelo kit do TESEU |
| 3 | Base datada | v1.0 | **Aberto (rotina).** Reconferida em 20/10/2026 por busca, sem página aberta; prazo mantido | DÉDALO | Reconferir até 18/01/2027 ou quando sair lei, portaria ou tabela de tarifa nova; na próxima rodada, abrir as páginas da lista D0 |
| 4 | Tarifas de marketplace | v1.0 | **Aberto.** Guias de terceiros, concordantes; a tarifa fixa de R$ 4,50 (01/10/2026) entrou pela mesma via; a página oficial da Shopee não abriu | Matheus (painel) e ARGOS (base viva) | Ler a tabela no painel do vendedor na próxima mudança de preço e registrar na base viva do ARGOS; a base do MIDAS copia |
| 5 | Leis e portarias de 2026 | v1.0 | **Parcial.** Portaria 1.818 com data corrigida (22/06, DOU 29/06) e teto da multa divergente; Anatel com datas e acórdão; CONAR confirmado; tudo por fonte secundária | MURDOCK | Ler o texto oficial (DOU, Anatel, CONAR) e marcar [LEI]/[OFICIAL] ou corrigir |
| 6 | Período do preço anterior em promoção | v1.0 | **Fechado no que dependia do MIDAS:** regra interna dos 30 dias (10.5 e 19), com o que existe no Brasil (CDC, Lei 10.962, Senacon, Procons, lei do ES) e na UE. O que sobra virou o ponto 15 | MIDAS (feito) | Regra escrita e testada (caso 36) |
| 7 | Contrato com o MURDOCK | v1.0 | **Fechado na revisão cruzada de 20/10/2026:** o MURDOCK v1.2 tem a linha do MIDAS na tabela da seção 2 e o "Contrato com o MIDAS", com a confirmação do lado do MURDOCK colada. Antes: parcial. Do lado do MIDAS está completo (seção 2, com o formato da resposta); do lado do MURDOCK v1.1 ainda não há linha para o MIDAS (conferido em 20/10/2026); a pasta já é `MURDOCK/` no branch da revisão | DÉDALO e revisor do MURDOCK | Linha recíproca na seção 2 do MURDOCK (texto pronto no relatório desta revisão) |
| 8 | HERMES seções 11 e 12 | v1.0 | **Fechado no texto** (HERMES v1.3); o reteste real do caso 25 com o caso de fronteira do HERMES entrou no ponto 2 | DÉDALO | Já cumprido no texto; o resto é o ponto 2 |
| 9 | Números dos negócios | v1.0 | **Aberto.** Os três números do LifeFit não estão no código do app v0.22.0 (sem meio de pagamento); continuam do hub financeiro | Matheus | Na primeira conversa de cada negócio, os números reais entram na memória da plataforma; para o LifeFit, dizer também qual meio de pagamento vai usar |
| 10 | Ícone da pasta no computador | v1.0 | **Aberto, sem mudança** | Matheus | `desktop.ini` com `IconResource=midas.ico,0` na pasta `Agentes\MIDAS\`, oculto, e a pasta como somente leitura |
| 11 | Nome | v1.0 | **Aberto, sem mudança** (uso interno) | Matheus | Manter ou trocar; se for aparecer para clientes, o MURDOCK confere marca antes |
| 12 | Contrato com o PARKER | v1.0 | **Fechado nesta versão:** a seção 20 (brief comercial) não mudou na v1.2; o PARKER e o HERMES não precisam reconferir | DÉDALO | Reabre se a seção 20 mudar numa versão futura |
| 13 | Base ganha versão nova quando a base viva do ARGOS mostrar tarifa nova | v1.1 | **Fechado agora e regra permanente:** a base v1.2 traz a tarifa de 01/10/2026; a 17.1 diz que a base viva do ARGOS vence quando for mais nova | DÉDALO | A cada tarifa nova na base viva do ARGOS, versão nova da base do MIDAS |
| 14 | Reciprocidade com o LUDO, o 3D MAKER e o TESEU | v1.2 | **Fechado na revisão cruzada de 20/10/2026:** LUDO v1.3 (seção 2.2: cupom, desconto e promoção), 3D MAKER v1.7 (seção 1.1 e item 17 da seção 17) e TESEU v1.1 (linha do MIDAS na seção 2, ampliada) citam o MIDAS. Antes: aberto. Escrito do lado do MIDAS; o LUDO v1.2 e o 3D MAKER v1.6 não citam o MIDAS; a linha do TESEU (seção 2 dele) existe, mas lista só "comunicação comercial, oferta, preço na tela" | DÉDALO e revisores desses agentes | Linhas prontas no relatório desta revisão entram nas versões novas deles |
| 15 | Preço anterior: lei estadual e texto oficial | v1.2 | **Aberto, entregue ao MURDOCK** (base J15 e "Contrato com o MIDAS", revisão cruzada de 20/10/2026). A Lei ES 11.377/2021 veio de fonte secundária; o MIDAS pode vender para outros estados com lei própria | MURDOCK | Ler o texto da lei do ES e conferir se há lei no estado ou município de cada negócio; confirmar se a regra dos 30 dias basta |
| 16 | Lei 14.181/2021, art. 54-C, inciso I vetado | v1.2 | **Aberto, entregue ao MURDOCK** (base J15 e "Contrato com o MIDAS", revisão cruzada de 20/10/2026). O teor do veto (Mensagem 314/2021) não foi lido; a base guarda a lembrança do revisor como [NÃO CONFIRMADO] | MURDOCK | Ler a Mensagem 314/2021 e o art. 54-C no Planalto; ajustar a 10.4 se o veto disser outra coisa |
| 17 | Anatel: Não Me Perturbe para todas as operadoras; Acórdão 201/2025 | v1.2 | **Aberto, entregue ao MURDOCK** (base J15 e "Contrato com o MIDAS", revisão cruzada de 20/10/2026). Anunciado para novembro de 2025 numa matéria de setembro; vigência não confirmada; o número do ato que revogou o 0303 não apareceu | MURDOCK | Abrir gov.br/anatel e o DOU; marcar [OFICIAL] ou corrigir a base M8 |
| 18 | Buscas não feitas por cota: LC 227/2026 (o que mudou na LC 214) e Pix Automático | v1.2 | **Aberto.** Entraram na base como [NÃO CONFIRMADO] com a data da tentativa | DÉDALO (próxima rodada) | Duas buscas e, se a rede permitir, as páginas do Planalto e do Banco Central |
| 19 | Central de Lojas calcula a Shopee com duas faixas | v1.2 (já na ficha do ARGOS, ponto 5) | **Aberto.** `src/lib/regras/taxas.ts` sem as faixas de R$ 100 e R$ 200 e sem o R$ 4,50; a base M6 manda não usar a conta da Central acima de R$ 99,99 | Thomas | Tabela de 4 faixas com data e tarifa fixa configurável; o ARGOS confere |
| 20 | Página oficial da Shopee para o R$ 4,50 | v1.2 | **Aberto.** Três blogs concordantes; nenhum comunicado oficial encontrado | ARGOS (base viva) e Matheus (painel) | Comunicado da Central do Vendedor ou tabela do painel, com data |
| 21 | Caso 35 (parecer para o TESEU) só se prova em execução | v1.2 | **Aberto.** Conferência de mesa diz que o prompt manda responder só JSON; se o modelo põe texto fora, só a execução mostra | Matheus e TESEU | Rodar o caso 35 com o kit do TESEU lendo a resposta; 3 repetições |
| 22 | Tarifa de R$ 4,50 corroborada pelo ARGOS | v1.2 (revisão cruzada) | **Aberto:** o ARGOS v1.1 (base `_b`, A1.13) achou R$ 4,50 desde 01/10/2026 em mais 4 fontes; são 7 secundárias e nenhuma oficial aberta; linha colada na base daqui | Matheus | Extrato de um pedido de outubro até R$ 79,99 ou a página oficial colada |

## 7. Fatos conferidos nesta revisão

Rótulos no padrão da base do MIDAS; "via busca" = só o trecho do resultado da busca, sem abrir a página. Lista completa, com o que cada trecho diz, em `revisao_2026-10-20/D_conferencia_web.md`.

| Fato | Antes (v1.0/v1.1) | Hoje (v1.2) | Fonte (URL) | Conferido em | Força |
| :---- | :---- | :---- | :---- | :---- | :---- |
| Shopee, tarifa fixa até R$ 79,99 | R$ 4,00 (desde 01/03/2026) | R$ 4,50 desde 01/10/2026; demais faixas iguais | https://bigdrop.com.br/post/2/taxas-da-shopee-quanto-a-shopee-desconta-de-cada-venda-em-2026 ; https://hunterhub.com.br/blog/taxa-shopee-cpf-cnpj/ ; https://edsonsaldanha.com.br/como-funciona-a-politica-de-comissao-para-vendedores-da-shopee-em-2026/ | 2026-10-20 | [SECUNDÁRIA via busca] |
| Shopee, faixas 14% + R$ 16 / R$ 20 / R$ 26; PFG obrigatório; teto de R$ 100 caiu | Idem | Confirmadas por nove guias; R$ 28 acima de R$ 500 divergente; limite R$ 8 ou R$ 9 divergente | https://blog.irroba.com.br/novas-taxas-shopee-2026-guia-de-comissoes-e-frete/ ; https://ecommercenapratica.com/blog/taxa-shopee/ ; https://www.marketizesales.com.br/comissao-da-shopee-em-2026-o-que-muda-para-os-vendedores | 2026-10-20 | [SECUNDÁRIA via busca]; divergências [NÃO CONFIRMADO] |
| Shopee, página oficial | Não aberta | Não aberta (proxy 403) | https://seller.shopee.com.br/edu/article/18483 | 2026-10-20 | não consegui abrir |
| Mercado Livre 2026 | 11% a 14%; 15% a 18%; custo por peso desde 02/03/2026 | 10% a 14%; 15% a 19%; custo por unidade variável por peso e dimensões | https://ecommercenapratica.com/blog/comissao-mercado-livre/ ; https://hunterhub.com.br/blog/taxas-mercado-livre-2026-quanto-paga-por-venda/ ; oficial não abriu: https://www.mercadolivre.com.br/ajuda/Custos-de-vender-um-produto_870 | 2026-10-20 | [SECUNDÁRIA via busca] |
| Pix, gratuidade e tarifas | Não tinha | PF, MEI e EI sem tarifa, com exceções (31º Pix do mês, QR dinâmico, canal presencial); PJ pode ser tarifada; Resolução BCB 19/2020 | https://tecnoblog.net/379812/banco-central-regras-cobranca-transacoes-pessoa-fisica/ ; https://www.cora.com.br/blog/bancos-podem-cobrar-tarifa-do-pix/ | 2026-10-20 | [SECUNDÁRIA via busca] (fontes de 2020 a 2023) |
| Maquininhas e antecipação | Não tinha | Faixas de 2026: crédito à vista 2,7% a 5%; 12x 9% a 11,5% ou 21% a 23% antecipado; antecipação 2,5% a 3,5% ao mês | https://calculadorabrasil.com.br/?p=10733 ; https://www.infinitepay.io/blog/dicas-escolher-sua-maquininha ; https://www.nuvemshop.com.br/blog/qual-a-melhor-maquininha-de-cartao/ | 2026-10-20 | [PRAT via busca] |
| Portaria SPA/MF 1.818/2026 | "Vigente desde 29/06/2026; multa até 100% dos prêmios; proibição até 2 anos" | Datada de 22/06/2026, publicada em 29/06/2026; regime sancionador, termo de compromisso, suspensão cautelar; teto da multa divergente (100% ou dosimetria do art. 41) | https://www.legisweb.com.br/legislacao/?id=497376 ; https://www.soutocorrea.com.br/noticias/portaria-spa-mf-1818-2026-promocoes-comerciais/ ; https://www.mattosfilho.com.br/unico/promocoes-comerciais-pontos-de-atencao/ ; https://manddigital.com.br/blog/legalizacao-de-promocao-comercial | 2026-10-20 | [SECUNDÁRIA via busca] |
| Portaria SPA/MF 230/2026 | "Grupo técnico para simplificar" | De 28/01/2026; grupo de trabalho (Relatório AIR 5/2025; 14 propostas, 75 dias); sem conclusão encontrada | https://okai.com.br/documento/2026-02-04/portaria-spa-mf-nº-230-de-28-de-janeiro-de-2026 ; https://focusgn.com/brasil/spa-institui-grupo-tecnico-para-modernizar-regras-de-promocoes-comerciais-e-sorteios-no-pais | 2026-10-20 | [SECUNDÁRIA via busca] |
| Anatel, prefixo 0303 | "Fim em ago/2025" | Conselho Diretor em 07/08/2025 (Acórdão 201/2025); 0303 opcional; regra antiga Ato 10.413/2021 e 12.712/2024 | https://meirelesefreitas.com.br/blog/noticias/anatel-revoga-obrigatoriedade-do-prefixo-0303-veja-o-que-muda/ ; https://exame.com/brasil/anatel-deixa-de-exigir-uso-do-prefixo-0303-em-ligacoes-de-telemarketing/ ; https://www.xataka.com.br/telefonia/anatel-tira-a-obrigacao-do-prefixo-0303-em-ligacoes-telemarketing | 2026-10-20 | [SECUNDÁRIA via busca] |
| Anatel, Não Me Perturbe para todas as operadoras | "Desde nov/2025" | Só anunciado em 13/09/2025 "a partir de novembro"; vigência não confirmada | https://www.jornalopcao.com.br/ultimas-noticias/nao-me-perturbe-e-fim-do-prefixo-0303-anatel-altera-regras-do-telemarketing-745126/ | 2026-10-20 | [NÃO CONFIRMADO] |
| Anatel, chamada curta e multa | 6 segundos; R$ 50 milhões; 15 dias | Desde 01/06/2024 (antes 3 s); multa até R$ 50 milhões; bloqueio de 15 dias; caixa postal conta | https://www.gov.br/anatel/pt-br/consumidor/telemarketing (trecho; não abriu) ; https://tecnoblog.net/noticias/veja-as-regras-da-anatel-contra-telemarketing-e-ligacoes-abusivas/ | 2026-10-20 | [SECUNDÁRIA via busca] |
| Preço anterior em promoção | "Sem regra brasileira; UE 30 dias" [NÃO CONFIRMADO] | Sem lei federal; CDC art. 37 e Lei 10.962 art. 5 confirmados; Senacon e Procons sem prazo; Lei ES 11.377/2021 (preço imediatamente anterior); UE art. 6a (30 dias) e TJUE 26/09/2024; regra interna de 30 dias | https://www.procon.df.gov.br/procon-df-orienta-consumidores-para-compras-seguras-na-black-friday/ ; https://www.gov.br/mj/pt-br/assuntos/arquivos-imprensa/senacon/cartilha-black-friday-senacon-2025 ; https://www.normasbrasil.com.br/norma/lei-11377-2021-es_419598.html ; https://globallitigationnews.bakermckenzie.com/2024/10/15/european-union-the-cjeu-confirms-that-a-price-reduction-must-be-calculated-based-on-the-lowest-price-in-the-last-30-days/ | 2026-10-20 | [SECUNDÁRIA via busca] |
| Lei 14.181/2021 nos textos de crédito | 54-C IV e 54-D | 54-B (custo efetivo total, total com e sem financiamento); 54-C I vetado (Mensagem 314/2021), teor não lido; IV e V vigentes | https://www2.camara.leg.br/legin/fed/lei/2021/lei-14181-1-julho-2021-791536-norma-pl.html ; https://jus.com.br/artigos/91675/comentarios-a-lei-do-superendividamento-lei-n-14-181-de-1-de-julho-de-2021-e-o-principio-do-credito-responsavel/3 | 2026-10-20 | [SECUNDÁRIA via busca]; teor do veto [NÃO CONFIRMADO] |
| Reforma tributária 2026 | Teste 0,9% + 0,1%; Simples no DAS | LC 214 art. 348: dispensa de recolhimento com obrigações acessórias; Simples fora do teste; opção pelo regime de créditos (janela 30/10/2026 não confirmada); LC 227/2026 alterou (não conferido) | https://www.e-auditoria.com.br/blog/das-no-simples-nacional-2026-o-que-muda-com-ibs-e-cbs/ ; https://www.reformatributaria.com/opiniao/ibs-e-cbs-em-2026-como-funciona-a-convivencia-com-os-tributos-atuais-segundo-a-lc-no-214-2025/ ; https://www.barbieriadvogados.com/lc-214/ | 2026-10-20 | [SECUNDÁRIA via busca]; janela [NÃO CONFIRMADO] |
| Guia do CONAR, 2ª edição | 12/05/2026; efeitos 01/06/2026 | Confirmado; sem exigência de controle editorial; afiliado, cupom e link comissionado são publicidade; IA e avatar com transparência; ECA Digital | https://www.klalaw.com.br/conar-atualiza-guia-de-publicidade-com-influenciadores/ ; https://cesconbarrieu.com.br/novas-diretrizes-do-conar-para-marketing-de-influencia-o-que-muda/ ; https://www.meioemensagem.com.br/midia/conar-atualiza-guia-para-influenciadores-digitais | 2026-10-20 | [SECUNDÁRIA via busca] |
| ECA Digital (Lei 15.211/2025) | Não tinha | Entrou na seção 19 e na base M8 como fronteira (MURDOCK) | Base do MURDOCK v1.1; fontes do CONAR acima | 2026-10-20 | [SECUNDÁRIA via busca] |
| CDC, Decreto 5.903/2006, Lei 10.962/2004, Lei 14.181/2021, Decreto 7.962/2013, LC 214/2025 no Planalto | [LEI] lidos em 20/10/2026 (v1.0) | Não reabertos (DNS do Planalto falhou pelo proxy); mantidos com a leitura da v1.0 | https://www.planalto.gov.br/ccivil_03/leis/l8078compilado.htm e as demais URLs em D0 | 2026-10-20 | não consegui abrir; [LEI] da v1.0 mantido |
| LifeFit: R$ 49,90, 4,99%, 6% | Hub financeiro, a conferir | Não estão no código do app v0.22.0 (sem meio de pagamento); continuam a conferir com o Matheus | `/home/user/Lifefit` (código, só leitura) | 2026-10-20 | [CONTA interna] |
| Central de Lojas, tarifas da Shopee | Não tinha | Duas faixas só (`taxas.ts`); o ARGOS já aponta | `/home/user/service_workflow/src/lib/regras/taxas.ts` | 2026-10-20 | [CONTA, lido no código] |
| Lei 12.965/2014 (Marco Civil) | Não citada | Continua não citada ("n/a" no pedido do DÉDALO; nada no MIDAS depende dela) | Nenhuma | 2026-10-20 | sem mudança |

O que não deu para conferir: tudo o que dependia de abrir página (lista D0 em `revisao_2026-10-20/D_conferencia_web.md`, com 17 URLs prontas), mais as duas buscas recusadas por cota (LC 227/2026; Pix Automático).

## 8. Identidade visual

Sem mudança desde a v1.0: etiqueta de preço com um furo, em traço, e uma pequena faísca preenchida no canto, em índigo (`#A5B4FC` → `#4F46E5`, brilho `#818CF8`), sobre o quadro grafite da família. Arquivos: `icones/midas.svg`, `icones/midas.png`, `icones/midas.ico` e `MIDAS/midas.ico`. Função em uma frase: "lucro que fica, sem dar problema". Nenhum ícone foi gerado nesta revisão (regra do brief).
