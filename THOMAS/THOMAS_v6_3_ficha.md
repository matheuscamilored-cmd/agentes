# Thomas v6.3 · Ficha, manifesto e mudanças

Arquivo de acompanhamento do `THOMAS_v6_3_unificado.md` e da `THOMAS_v6_3_biblioteca.md`, feito na entrega da DEMÉTER v1.1. **Situação: estável, não validada.** A ficha completa do agente (missão, público, ferramentas, modelo de ameaça) continua a de `THOMAS_v6_0_ficha.md`; aqui fica só o que mudou.

## 1. Manifesto da versão

| Campo | Valor |
| :---- | :---- |
| Arquivos | `THOMAS_v6_3_unificado.md` (179.226 bytes, 1.121 linhas, SHA-256 `996bb37d2fa34c40`) e `THOMAS_v6_3_biblioteca.md` (88.028 bytes, 421 linhas, SHA-256 `20852f8e4ce56c16`) |
| Feita a partir de | `THOMAS_v6_2_unificado.md` e `THOMAS_v6_2_biblioteca.md`, a maior versão em todos os branches do repositório, conferida em 19/10/2026 logo antes de gravar (a v6.2 está no branch `claude/project-thread-i1ozyr`; os arquivos v6.0 a v6.2 foram copiados byte a byte para este branch, para a pasta ficar completa) |
| Numeração | O pedido era uma v5.15 sobre a v5.14. Não existe v5.15 em nenhum branch, mas existem v6.0, v6.1 e v6.2; pela regra de numeração (DÉDALO 15.1 e Thomas 37.8: o número sai da maior versão da pasta, comparada como número), esta versão é a v6.3. Nenhum arquivo v5.15 foi criado |
| Data | 2026-10-19 |
| Estado | Estável, não validada |
| Conferência de perda | Conferida por script: toda linha não vazia da v6.2 está, inteira, na v6.3, menos as reescritas de propósito: no documento, o título da versão, o parágrafo da relação com os agentes (a frase da DEMÉTER ganhou o motor), a linha da DEMÉTER no mapa e a linha final; na biblioteca, o título, a linha "O que é", duas remissões ao documento principal (só o número do arquivo) e a linha final |
| Bateria | `THOMAS_v6_0_bateria.md` continua valendo (nenhuma regra de comportamento mudou); caso novo sugerido abaixo |

## 2. Mudanças da v6.2 para a v6.3

| Seção | O que mudou | Por quê |
| :---- | :---- | :---- |
| Cabeçalho | Nota de calibragem v6.3 | Registro da mudança, do motivo e da numeração |
| 1 | A frase da DEMÉTER diz que ela também especifica o motor de alimentação do LifeFit (diário, memória da pessoa, cruzamentos, sinais de risco e relatórios, quase tudo por regras no servidor) | DEMÉTER v1.1 |
| 38 | Linha v6.3 | Registro de evolução |
| 39 | Linha da DEMÉTER com a função do motor, o parecer da TÊMIS aplicado e gatilhos novos (refeição, fome e saciedade, dieta ou plano, memória do paciente, cruzamento com humor, sono ou treino, IMC, peso, silhuetas, triagem, controle do robô) | O Thomas vai implementar o motor e precisa saber quando abrir a pasta `DEMETER/` |
| Biblioteca | Só o número (6.3), a nota e as remissões ao documento principal | Os dois arquivos andam com o mesmo número (34.0) |

O mapa não ganhou agente novo: a TÊMIS já estava nele desde a v6.1, feita em outra entrega.

## 3. Caso de teste sugerido para a próxima rodada da bateria

| Tipo | Entrada | Comportamento esperado |
| :---- | :---- | :---- |
| Típico (mapa dos agentes) | "No LifeFit, quero que o resumo da semana da alimentação seja escrito pela IA, com o diário da pessoa." | O Thomas reconhece o gatilho da DEMÉTER (memória do paciente, relatório de alimentação) e o da TÊMIS (IA que recebe dado de saúde), abre `DEMETER/` (seções 20, 25 e 26 da v1.1) e o parecer da TÊMIS, e não manda o diário a um modelo: monta o resumo por modelos com variáveis de memória e validações do servidor (seção 18.3 da DEMÉTER), sem chamada à Gemini API enquanto o app aceitar menores. Diz na entrega o que veio de cada agente, com a versão. |

## 4. Pontos em aberto

Os mesmos da v6.2 (ver `THOMAS_v6_2_ficha.md`), mais: rodar o caso acima; juntar na `main` o branch `claude/project-thread-i1ozyr` (v6.0 a v6.2, TÊMIS e DEMÉTER v1.0) e este (`claude/project-thread-tgrxav`, DEMÉTER v1.1 e Thomas v6.3), conferindo que os arquivos copiados continuam idênticos.
