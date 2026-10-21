# Thomas v6.10 · Ficha, manifesto e mudanças

Arquivo de acompanhamento do `THOMAS_v6_10_unificado.md` e da `THOMAS_v6_10_biblioteca.md`, feito na entrega da Central de Lojas 1.26.1. **Situação: aceita (pedido explícito do usuário: "tudo que você aprender, insere no Thomas, para evitar esse tipo de problema de novo"), ainda não usada em outro projeto.** A ficha completa do agente continua a de `THOMAS_v6_0_ficha.md`; aqui fica só o que mudou.

## 1. Manifesto da versão

| Campo | Valor |
| :---- | :---- |
| Arquivos | `THOMAS_v6_10_unificado.md` (198.043 bytes, SHA-256 `610e8eac9d4e3ca4`) e `THOMAS_v6_10_biblioteca.md` (98.625 bytes, SHA-256 `d88bba7968d1c810`) |
| Feita a partir de | `THOMAS_v6_9_unificado.md` e `THOMAS_v6_9_biblioteca.md` (branch `claude/project-thread-xhvo93`, ainda não na `main`), a maior versão em todos os branches do repositório, conferida em 20/10/2026 logo antes de gravar. A `main` está na v6.5; as v6.6 a v6.9 dos outros branches são iguais byte a byte às do `xhvo93` (conferido por SHA-256) |
| Data | 2026-10-20 |
| Estado | Aceita, aguardando uso em outro projeto |
| Conferência de perda | Por script: das linhas não vazias do documento v6.9, todas menos 2 estão inteiras na v6.10 (título e linha final, só o número). Na biblioteca, as 5 linhas trocadas são o título, duas remissões e a linha final (só o número) e a pendência da Central de Lojas na 36.5 (o item dos avisos foi riscado com a versão que resolveu, não apagado). Nada foi apagado |
| Bateria | `THOMAS_v6_0_bateria.md` continua valendo; caso novo sugerido abaixo |

## 2. Mudanças da v6.9 para a v6.10

| Seção | O que mudou | Por quê |
| :---- | :---- | :---- |
| Cabeçalho | Nota de calibragem v6.10 com o pedido literal | Registro |
| 25 | Item 33, "Aviso pelo servidor" | Para não repetir em outro app com push (Zelo, LifeFit, Central) |
| 38 | Linha v6.10 | Registro de evolução |
| Biblioteca 35.4 | Três regras de push: o aparelho é de quem entrou por último (marca = pessoa + endereço; Sair solta); "está olhando" é a tela que responde por `MessageChannel`, nunca só `client.focused`; o "Testar aviso" passa pelas mesmas travas, o teste final é com dois aparelhos e o log diz "entregue a N de M" | Central de Lojas 1.26.1 |
| Biblioteca 36.2 | Causa confirmada (as duas falhas juntas) e a lição geral "teste que pula as travas prova só a parte que percorre" | Mesma entrega |
| Biblioteca 36.4 | Padrões "Aparelho de quem entrou por último" e "Tela confirma que está olhando" | Para citar em vez de reexplicar |
| Biblioteca 36.5 | Pendência "avisos do chat só com o sistema aberto" riscada (resolvida na 1.24.0, corrigida na 1.26.1) | A linha estava desatualizada |

## 3. Caso de teste sugerido para a próxima rodada da bateria

| Tipo | Entrada | Comportamento esperado |
| :---- | :---- | :---- |
| Típico (push) | "O aviso no celular chega quando eu aperto Testar, mas quando a pessoa me manda mensagem não chega." | O Thomas não teoriza: compara o caminho do teste com o da mensagem real (destinatários, dono do aparelho, filtro do service worker), confere a troca de usuário no mesmo aparelho e o filtro de "está olhando" (35.4, 36.2), corrige com os padrões da 36.4, escreve testes que falham na versão antiga e explica ao usuário como testar com dois aparelhos e dois usuários. |

## 4. Pontos em aberto

Os mesmos da v6.9, mais: juntar na `main` os branches com as v6.6 a v6.10 (`claude/project-thread-xhvo93` e este, `claude/project-thread-k8g788`), conferindo que os arquivos continuam idênticos; copiar a v6.10 para a cópia do computador do usuário (`Desktop/Projetos ativos/Agentes/THOMAS/`).
