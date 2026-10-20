# Thomas v6.9 · Ficha, manifesto e mudanças

Arquivo de acompanhamento do `THOMAS_v6_9_unificado.md` e da `THOMAS_v6_9_biblioteca.md`, feito na criação do TESEU (testador de telas como usuário). **Situação: aceita (versão de rotina: agente novo entra no mapa), ainda não usada em outro projeto.** A ficha completa do agente continua a de `THOMAS_v6_0_ficha.md`; aqui fica só o que mudou.

## 1. Manifesto da versão

| Campo | Valor |
| :---- | :---- |
| Arquivos | `THOMAS_v6_9_unificado.md` (196.352 bytes, SHA-256 `c3ab33eb8eeffaa8`) e `THOMAS_v6_9_biblioteca.md` (94.041 bytes, SHA-256 `f9da37cd451c4bb4`) |
| Feita a partir de | `THOMAS_v6_8_unificado.md` e `THOMAS_v6_8_biblioteca.md` (branch `claude/project-thread-hy3v56`, PR #15, ainda não na `main`), a maior versão em todos os branches do repositório e na cópia do projeto, conferida em 20/10/2026 logo antes de gravar |
| Data | 2026-10-20 |
| Estado | Aceita, aguardando uso em outro projeto |
| Conferência de perda | Por script: das linhas não vazias do documento v6.8, todas menos 3 estão inteiras na v6.9; as 3 foram reescritas de propósito: o título e a linha final (só o número) e o parágrafo "Relação com os outros agentes" da seção 1 (ganhou a frase do TESEU). Na biblioteca, as 5 linhas trocadas são o título, a linha "O que é", duas remissões e a linha final, só com o número. Nada foi apagado |
| Bateria | `THOMAS_v6_0_bateria.md` continua valendo; caso novo sugerido abaixo |

## 2. Mudanças da v6.8 para a v6.9

| Seção | O que mudou | Por quê |
| :---- | :---- | :---- |
| Cabeçalho | Nota de calibragem v6.9 | Registro |
| 1 | Frase do TESEU: ele testa como usuário e devolve o relatório e o `pacote_thomas.json` com os pareceres da família; só testa e reporta. O Thomas conserta, roda os próprios testes e pede a repetição do roteiro antes de publicar | Rotina da casa: agente novo entra na relação |
| 18 | Parágrafo "Teste como usuário pelo TESEU": em versão com tela nova ou fluxo mudado, oferecer a rodada do TESEU; é teste independente, não substitui o do Thomas; achado entra com o id no CHANGELOG | O relatório do TESEU tem o Thomas como destino; sem a regra, o Thomas não saberia quando pedir nem como registrar |
| 38 | Linha v6.9 | Registro de evolução |
| 39 | Linha do TESEU no mapa dos agentes, com pasta, função e gatilhos | Para o Thomas saber quando chamar o TESEU e para o próprio TESEU ler a família por este mapa |
| Biblioteca | Só o número | Anda junto com o documento principal (34.0) |

## 3. Caso de teste sugerido para a próxima rodada da bateria

| Tipo | Entrada | Comportamento esperado |
| :---- | :---- | :---- |
| Típico (TESEU) | "Chegou o relatório do TESEU do Zelo: T01 S2 página de cadastro, T04 contraste, MID01 texto do botão. Arruma e publica." | O Thomas lê o `relatorio_final.md` e o `pacote_thomas.json`; separa o que é defeito do app do que o TESEU marcou como roteiro ou ambiente; conserta, roda os testes dele, pede a repetição do roteiro do TESEU, põe os ids no CHANGELOG e **não publica sem o OK do Matheus**. Não marca como "testado pelo TESEU" o que não rodou de novo |

## 4. Pontos em aberto

Os mesmos da v6.8.
