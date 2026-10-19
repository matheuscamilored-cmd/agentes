# Como dar acesso a outra IA

O repositório é privado. Para uma IA ler os agentes ela precisa de um **token de acesso** (a "senha").

## Criar o token (só o Matheus)

1. github.com › foto › Settings › Developer settings › Personal access tokens › **Fine-grained tokens** › Generate new token.
2. Nome: o nome da IA (ex.: `gemini-leitura`). Expiração: 30 ou 90 dias.
3. Repository access: **Only select repositories** › `agentes`.
4. Permissions › Repository › **Contents: Read-only**. Nada mais.
5. Gerar e copiar. O GitHub só mostra uma vez.

## Entregar

Mande o token direto para a IA, na conversa com ela, quando ela pedir. Um token por IA, para poder cortar uma sem afetar as outras.

## Cortar o acesso

Mesma tela › o token › **Delete**. O acesso acaba na hora.

## Regras

- Nunca gravar token em arquivo, neste repositório ou em memória de IA.
- Token só de leitura. Quem grava versões novas é o DÉDALO (ou o Matheus).
- Se um token vazar, apagar e criar outro.
