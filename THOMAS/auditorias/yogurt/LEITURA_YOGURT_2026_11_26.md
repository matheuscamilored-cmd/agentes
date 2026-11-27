# Yogurt · leitura de segurança antes de instalar

*Thomas, 26/11/2026, pelo procedimento Incorporar (DIÓGENES v1.2, seção 11.9) e pela régua de programa local dos arquivos da Cloudflare (`THOMAS/auditoria/DESKTOP-MOBILE-AND-LOCAL-IPC.md`, MIT). Item 11 do plano da revisão das coisas de fora (`agentes/revisao-coisas-de-fora/REVISAO_COISAS_DE_FORA_v1_0.md`, na pasta do projeto), que o Matheus mandou rodar ("as três, em sequência", 26/11/2026).*

*Lido: `FrigadeHQ/yogurt`, licença MIT, commit `7094faab` (25/11/2026), em quarentena (cópia rasa; nada rodado, nada instalado). Li a estrutura inteira e os arquivos que decidem: README, `app/package.json`, os fluxos de release (`release.yml`, `preview.yml`), `main/companion/`, `main/mcp/`, `main/updates.ts`, `main/downloader.ts`, as janelas em `main/index.ts`, `main/calendarLink/get.ts`, `shared/exportNotes.ts`, o catálogo de modelos e o patch do `node-llama-cpp`. Não li linha a linha: a tela (renderer), o código nativo de captura de som, o motor de IA e o app do iPhone.*

## Em uma linha

**Pode instalar, com 6 ajustes.** É um programa sério: sem conta, sem servidor que receba a reunião, sem telemetria, modelos conferidos pelo SHA-256 e janelas que não navegam para fora. Os riscos são o que ele abre por opção (atualização sozinho, servidor MCP local, porta do iPhone) e o que guarda por padrão (o áudio).

## O que é

Grava o microfone e o som do computador (sem robô entrando na chamada), transcreve no próprio PC (whisper.cpp), escreve as notas com um modelo local (llama.cpp) e exporta em Markdown. Funciona com Zoom, Meet e Teams e põe o nome de quem fala. Grátis, Windows, Mac e Linux; precisa de 8 GB de memória (16 para o modelo de notas melhor).

## Achados

| # | Nível | O que acontece | O que fazemos |
| :-- | :---- | :---- | :---- |
| 1 | Média | **Atualiza sozinho, uma vez por dia, do GitHub do projeto.** O `release.yml` diz que o instalador do Windows sai sem assinatura; o `preview.yml` assina pelo Azure só quando está configurado. Sem assinatura, o atualizador não confere quem fez o arquivo novo: quem tomar a conta de release do projeto entrega código novo ao PC sem ninguém olhar. | Desligar a atualização automática nas Configurações. Atualizar à mão quando a casa reler a versão nova, ou a cada 30 dias olhando o que mudou (regra da casa: o que o Thomas aprovou fica na versão lida). **A confirmar:** se o instalador de hoje vem assinado (`Get-AuthenticodeSignature` no PowerShell). |
| 2 | Média | **Servidor MCP local** (desligado por padrão): quando ligado, qualquer programa do mesmo usuário lê as notas, as transcrições, o áudio e o nome e o e-mail de quem estava no convite. No Windows é um pipe nomeado com nome novo a cada abertura; no Mac e no Linux, um soquete só do usuário (`0600`). | Deixar desligado. A ponte da casa é pelo arquivo Markdown exportado, que o Matheus escolhe qual. Fica na prateleira com o gatilho "um agente precisar ler reuniões sozinho", e aí passa por aqui de novo. |
| 3 | Média | **Companheiro do iPhone:** enquanto pareia ou está pareado, abre uma porta na rede local (`0.0.0.0`) e se anuncia por Bonjour. O canal é cifrado (Noise, com CPace no pareamento, libsodium). | Não parear. Sem pareamento a porta fica fechada. Prateleira: "gravar reunião presencial pelo celular". |
| 4 | Média | **Guarda o áudio por padrão.** E ninguém na chamada fica sabendo sozinho que está sendo gravado (não entra robô). | Desligar "salvar áudio" (fica só o texto). Gravar só com o OK das pessoas, pedido no começo; o `reuniao.py venda` avisa quando não acha o pedido. |
| 5 | Baixa | As janelas rodam com `sandbox: false` (o código de ponte tem acesso ao sistema). | Já contido: a janela não navega para fora (`will-navigate` e `setWindowOpenHandler` barram, e só link `https` abre no navegador), o isolamento de contexto está no padrão e o texto da reunião não vai para `innerHTML`. Nada a fazer; olhar de novo em cada atualização. |
| 6 | Baixa | O resumo local pesa: o PC do Matheus cai para ~1,6 GHz com carga. | Usar o Yogurt para gravar e transcrever. O resumo é da casa: o Claude lê o texto do `reuniao.py enxugar` (sem nome, telefone nem e-mail). |

## O que está bom (conferido no código)

- Sem conta e sem servidor da Frigade: só vai à internet para baixar os modelos, procurar atualização (a única contagem de uso) e ler o link de calendário, se houver.
- Os 13 modelos do catálogo vêm do Hugging Face com o SHA-256 conferido depois de baixar (`downloader.ts`).
- A transcrição roda num servidor só em `127.0.0.1`, em porta aleatória.
- O link de calendário tem limite de 64 MB e de tempo.
- O Markdown exportado não leva HTML perigoso (link só com endereço seguro).
- O patch do `node-llama-cpp` tem 19 linhas e só deixa o motor rodar num processo do Electron.

## Instalar no Windows (o Matheus faz)

1. Baixar só de `https://github.com/FrigadeHQ/yogurt/releases/latest` (o `Yogurt-windows-x64-setup.exe`). Se o Windows avisar "editor desconhecido", é o achado 1: seguir só se o arquivo veio desse endereço.
2. Na primeira abertura ele escolhe os modelos pela memória do PC e baixa uma vez.
3. Configurações: **atualização automática desligada**, **salvar áudio desligado**, **servidor MCP desligado**, **iPhone sem parear**, idioma português.
4. Uma pasta para os arquivos exportados **fora** de `Projetos ativos\Agentes` e de qualquer repositório (por exemplo, `Documentos\Reunioes`). O `reuniao.py` se recusa a gravar dentro de repositório.
5. No começo de cada chamada: "Posso gravar para não perder nada do que você disser?". Sem o OK, não grava.
6. Depois da chamada: exportar em Markdown e chamar o SÓCRATES (decisões) ou o MIDAS (ligação de venda), que rodam o `reuniao.py` (`ler`, `decisoes`, `enxugar`, `venda`).

## Incorporar (DIÓGENES 11.9)

| Peça | Útil para nós? | Risco | Licença | Como trazer | Melhoria | Dono na casa | Placar |
| :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- |
| O programa (gravar e transcrever) | sim: reunião e ligação sem robô na chamada | achados 1, 3 e 4 | MIT | d: o Matheus instala o oficial, com os 6 ajustes | recriar seria desperdício (é um programa inteiro) | Matheus | não rodou |
| Notas e "Ask" locais | em parte | PC lento (achado 6) | MIT | fica no programa; o resumo é da casa | menos máquina; o Claude resume o texto enxuto | SÓCRATES e MIDAS | não rodou |
| O Markdown exportado | sim | nenhum | MIT (só o formato foi lido) | a e b: o `reuniao.py` lê o formato (escrito na casa, sem código copiado) | por regra e sem IA: decisões candidatas, conferência da venda pelo roteiro do MIDAS, texto enxuto sem dado pessoal | SÓCRATES (dono) e MIDAS (cópia idêntica) | 29 conferências |
| Servidor MCP local | não agora | achado 2 | MIT | prateleira | — | Thomas | — |
| Companheiro do iPhone | não agora | achado 3 | MIT | prateleira | — | — | — |
| Nome de quem fala (Zoom, Meet, Teams) | sim | nenhum | MIT | fica no programa | o `enxugar` troca os nomes por Pessoa 1, 2... | — | — |
