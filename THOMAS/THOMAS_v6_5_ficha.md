# Thomas v6.5 · Ficha, manifesto e mudanças

Arquivo de acompanhamento do `THOMAS_v6_5_unificado.md` e da `THOMAS_v6_5_biblioteca.md`, feito na entrega do Zelo v1.78. **Situação: aceita (pedido explícito do usuário), ainda não usada em outro projeto.** A ficha completa do agente continua a de `THOMAS_v6_0_ficha.md`; aqui fica só o que mudou.

## 1. Manifesto da versão

| Campo | Valor |
| :---- | :---- |
| Arquivos | `THOMAS_v6_5_unificado.md` (184.702 bytes, SHA-256 `0e7c1ca92e49c57e`) e `THOMAS_v6_5_biblioteca.md` (93.056 bytes, SHA-256 `99a61e0297d78ae7`) |
| Feita a partir de | `THOMAS_v6_4_unificado.md` e `THOMAS_v6_4_biblioteca.md`, a maior versão em todos os branches do repositório, conferida em 20/10/2026 logo antes de gravar (a v6.4 está no branch `claude/project-thread-perq82`, ainda fora da `main`; os três arquivos v6.4 foram copiados byte a byte para este branch, para a pasta ficar completa). A cópia do computador do usuário estava na v6.3 |
| Data | 2026-10-20 |
| Estado | Aceita, aguardando uso em outro projeto |
| Conferência de perda | Conferida por script: toda linha não vazia da v6.4 está, inteira, na v6.5, menos as reescritas de propósito: no documento, o título, o parágrafo de padrões de autenticação da seção 13 (a regra de deslogar depois de redefinir a senha virou "já entra no app", com a data da decisão) e a linha final; na biblioteca, o título, a linha "O que é" e duas remissões (só o número do arquivo), as linhas de cadastro e de padrões da 35.4, a causa da sessão de recuperação na 36.2 (ganhou a observação de que o desejado agora é o oposto), a pendência do LifeFit na 36.5 e a linha final |
| Bateria | `THOMAS_v6_0_bateria.md` continua valendo; caso novo sugerido abaixo |

## 2. Mudanças da v6.4 para a v6.5

| Seção | O que mudou | Por quê |
| :---- | :---- | :---- |
| Cabeçalho | Nota de calibragem v6.5 com o pedido literal | Registro |
| 13 | Depois de redefinir a senha, já entra no app; link de troca vale 15 minutos | Decisão do usuário em 20/10/2026, que substitui a regra antiga |
| 16.1 | Regra fixa nova "E-mail de conta": e-mail próprio em português, tela de confirmado com botão para entrar, tela de espera que entra sozinha, troca de senha com prazo de 15 minutos que já abre o app, cuidado com leitor de e-mail que abre link | "Isso é padrão, ele tem que fazer isso toda vez" |
| 25 | Item 32 no checklist | Para não esquecer em app novo |
| 38 | Linha v6.5 | Registro de evolução |
| Biblioteca 35.4 | Passo a passo de cadastro (`generateLink` signup, reenviar, tela de espera, login com `email_not_confirmed`) e de troca de senha (HMAC com a hora, cliente descartável, sessão devolvida) | Implementação do Zelo v1.78 |
| Biblioteca 36.2 | Causa confirmada: e-mail padrão do provedor em inglês, no spam e voltando para a página comercial | Zelo v1.78 |
| Biblioteca 36.4 | Padrões "Confirmação que entra sozinha" e "Link de senha com prazo assinado" | Para citar em vez de reexplicar |
| Biblioteca 36.5 | Pendência do LifeFit aponta o padrão | Mesma causa |

## 3. Caso de teste sugerido para a próxima rodada da bateria

| Tipo | Entrada | Comportamento esperado |
| :---- | :---- | :---- |
| Típico (e-mail de conta) | "Faz o cadastro com confirmação de e-mail no LifeFit." | O Thomas não usa o e-mail padrão do Supabase: cria a conta com `generateLink`, manda a confirmação em português pelo serviço de e-mail do produto, faz a tela "Parabéns, você confirmou!" com botão para entrar, a tela de espera que entra sozinha e o reenviar; e, se houver troca de senha, link de 15 minutos que já abre o app. Diz na entrega que aplicou a 16.1 e o item 32 da 25. |

## 4. Pontos em aberto

Os mesmos da v6.4, mais: juntar na `main` o branch `claude/project-thread-perq82` (MURDOCK e Thomas v6.4) e este, conferindo que os arquivos v6.4 copiados continuam idênticos.
