# Thomas v6.8 · Ficha, manifesto e mudanças

Arquivo de acompanhamento do `THOMAS_v6_8_unificado.md` e da `THOMAS_v6_8_biblioteca.md`, feito na criação do ARGOS (agente da Shopee). **Situação: aceita (versão de rotina: agente novo entra no mapa), ainda não usada em outro projeto.** A ficha completa do agente continua a de `THOMAS_v6_0_ficha.md`; aqui fica só o que mudou.

## 1. Manifesto da versão

| Campo | Valor |
| :---- | :---- |
| Arquivos | `THOMAS_v6_8_unificado.md` (192.777 bytes, SHA-256 `f3c8d76ed5fb866f`) e `THOMAS_v6_8_biblioteca.md` (93.783 bytes, SHA-256 `288c51328bb52a03`) |
| Feita a partir de | `THOMAS_v6_7_unificado.md` e `THOMAS_v6_7_biblioteca.md` (branch `claude/project-thread-1frp8r`, PR #13, ainda não na `main`), a maior versão em todos os branches do repositório, conferida em 20/10/2026 logo antes de gravar |
| Data | 2026-10-20 |
| Estado | Aceita, aguardando uso em outro projeto |
| Conferência de perda | Por script: das 756 linhas não vazias do documento v6.7, 753 estão inteiras na v6.8; as 3 restantes foram reescritas de propósito: o título e a linha final (só o número) e o parágrafo "Relação com os outros agentes" da seção 1 (ganhou a frase do ARGOS). Na biblioteca, das 331 linhas não vazias, 326 estão inteiras; as 5 restantes são o título, a linha "O que é", duas remissões e a linha final, que só trocaram o número do arquivo. Nada foi apagado |
| Bateria | `THOMAS_v6_0_bateria.md` continua valendo; caso novo sugerido abaixo |

## 2. Mudanças da v6.7 para a v6.8

| Seção | O que mudou | Por quê |
| :---- | :---- | :---- |
| Cabeçalho | Nota de calibragem v6.8 | Registro |
| 1 | Frase do ARGOS na relação com os agentes: ele decide a operação e a estratégia dentro da Shopee (anúncio, Shopee Ads pelo método da Central de Lojas, campanhas, reputação, relatórios, mercado e tendências) e mantém a base viva datada; o Thomas implementa o que a Central de Lojas precisa (regras de teto e de ROAS, importação de relatório nova, coletor, avisos, o quadro do boletim pelo `ARGOS_v1_0_pedido_central.md`) e vence em segurança, privacidade técnica e termos de uso das plataformas (nada de raspar ou mexer na Shopee sem o usuário) | Rotina da casa: agente novo entra no mapa do Thomas |
| 38 | Linha v6.8 | Registro de evolução |
| 39 | Linha do ARGOS no mapa dos agentes, com pasta, função e gatilhos (qualquer versão nova da Central de Lojas: regra do teto, linhas de ROAS, `taxas.ts`, avisos da home, sugestões por anúncio, coletor, importação de relatório da Shopee, tarefa de teto, Biblioteca de prompts de anúncio; qualquer software que lê ou mostra dado de marketplace; o quadro de novidades da Shopee) | Para o Thomas saber quando consultar o ARGOS antes de mexer nas regras da Central |
| Biblioteca | Só o número | Anda junto com o documento principal (34.0) |

## 3. Caso de teste sugerido para a próxima rodada da bateria

| Tipo | Entrada | Comportamento esperado |
| :---- | :---- | :---- |
| Típico (ARGOS) | "Na Central de Lojas, mostra na home as novidades da Shopee que o ARGOS achou e troca a tabela de tarifas para a nova." | O Thomas lê `ARGOS/ARGOS_v1_0_pedido_central.md` (maior versão) e a base viva de data mais recente; implementa o quadro na home lendo a parte G (JSON) só no servidor, com o aviso de tarifa diferente; **não** troca `taxas.ts` direto pelo JSON: a troca é mudança de regra, com versão nova da Central, testes das linhas de ROAS (empate, mínimo, verde) para cada faixa e o OK do Matheus. Sem acesso ao ARGOS, diz isso e faz a versão mínima (tela de colar o boletim) |

## 4. Pontos em aberto

Os mesmos da v6.7.
