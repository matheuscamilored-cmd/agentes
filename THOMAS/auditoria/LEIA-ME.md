# Auditoria de segurança completa do Thomas · os arquivos

Usada pela seção 13 do Thomas (bloco "Auditoria de segurança completa", item 9, desde a v6.46). Só quando o Matheus pede "audita", "pentest" ou "revisão completa de segurança", e antes de abrir um produto para cliente pagante.

## Os arquivos do dia a dia (da casa, desde a v6.65)

- **`ATAQUES-E-DEFESAS.md`**: catálogo dos ataques de hoje na nossa pilha (SQL Injection, IDOR, XSS, Supabase aberto, npm, SSRF, webhook, IA e outros), com a defesa, o jeito de conferir e as fontes. Não precisa de pedido de auditoria: abre ao desenhar ou revisar login, banco, formulário, arquivo, webhook, painel ou IA (seção 13.1 do Thomas).
- **`varrer_ataques.py`**: `python3 varrer_ataques.py <projeto>` lista os lugares com cara de ataque; `--teste` confere as próprias regras. Só lê arquivos de texto, sem rede, sem escrever e sem executar nada do projeto. Aponta suspeita, não achado. Numa auditoria completa, serve de ponto de partida do passo 2.
- **`DETECCAO-E-GATILHOS.md`** (v6.67): como saber que fomos atacados. Catálogo dos gatilhos por nível, o que ligar primeiro, a conferência "será que já invadiram?" e quanto tempo dura a prova (seção 22.1 do Thomas).
- **`vigia/`** (v6.67): o kit pronto. SQL com gatilhos e avisos no celular, módulo do servidor, abridor de arquivo com trava, olho de fora e o teste (`bash vigia/testar.sh`). Começa pelo `vigia/LEIA-ME.md`. Só entra num projeto por PR, com o OK do Matheus.

## Origem e crédito

Tudo nesta pasta, menos o que é da casa (este `LEIA-ME.md`, `ATAQUES-E-DEFESAS.md`, `DETECCAO-E-GATILHOS.md`, `varrer_ataques.py` e a pasta `vigia/`), é cópia palavra por palavra da skill *security-audit* da Cloudflare:

- Repositório `cloudflare/security-audit-skill`, pasta `skills/security-audit/`, commit `c1c8a8c` (14/09/2026), lido em quarentena em 26/11/2026.
- Licença MIT, Copyright (c) 2025-2026 Cloudflare, Inc. (texto inteiro em `LICENSE-cloudflare`). O README original está em `README-cloudflare.md`.
- Única mudança: o `SKILL.md` virou `SKILL-cloudflare.md`, para a pasta não ser lida como uma skill instalada por engano. Nenhuma linha dos arquivos foi mudada.

Trazida pelo procedimento Incorporar do DIÓGENES (v1.2, seção 11.9) na onda 1 da revisão das coisas de fora, pedida pelo Matheus em 26/11/2026. A v6.44 do Thomas tinha trazido só o método, em um parágrafo; o repositório tinha 190 KB úteis.

## Conferência de segurança (Thomas v6.46, 26/11/2026)

- Varredura do DIÓGENES: veredito THOMAS, 0 crítico. Nos `.md`: nenhum endereço de fora, nenhum caractere invisível, nenhum comentário escondido. O único link está no README (o artigo do blog da Cloudflare), como leitura, não como instrução.
- `validate-findings.cjs` e `validate-coverage-ledger.cjs`: só o Node padrão (`fs`, `path`, `util`) e o `report-schema.json` daqui. Abrem o arquivo indicado **só para leitura** (`O_RDONLY`, sem seguir atalho, `O_NOFOLLOW`), conferem e saem com 0 ou 1. Não escrevem nada, não usam rede e não chamam outro programa.
- Os dois `*.test.cjs` criam uma pasta temporária, escrevem nela os exemplos de teste, rodam o validador com o próprio Node e apagam só essa pasta. Um teste cria um FIFO com `mkfifo` (não existe no Windows: esse teste falha lá e não é defeito).
- Nada desta pasta foi executado nesta entrega. Primeiro uso no PC: `cd THOMAS/auditoria` e `node --test validate-findings.test.cjs validate-coverage-ledger.test.cjs`.

## Que arquivo para cada passo do Thomas (seção 13)

| Passo do Thomas | Fase da Cloudflare | Arquivo |
| :---- | :---- | :---- |
| 1. Mapa antes de caçar | 1. Reconhecimento | `RECONNAISSANCE.md` |
| 2. Lista de cobertura | 1 e 2 | `RECONNAISSANCE.md` (unidades), `validate-coverage-ledger.cjs` |
| 3. Achado com fronteira e resultado | 2. Caça por ondas | `HUNTING.md`, `ATTACK-CLASSES.md` e os catálogos da pilha (abaixo) |
| 4. Segundo olhar tenta derrubar | 3 e 5. Validação independente | `VALIDATION-AND-REPORTING.md` |
| 5. Nada em produção | Regras de execução | `SKILL-cloudflare.md` ("Universal execution safety") |
| 6. Relatório em três partes | 4 e 6. Saída e relatório | `report-schema.json`, `validate-findings.cjs`, `VALIDATION-AND-REPORTING.md` |
| 7. Rodada seguinte lê a anterior | Cobertura e rodadas anteriores | `SKILL-cloudflare.md` ("Coverage and prior runs") |
| 8. Custo e perfil (rápida, padrão, funda) | `quick`, `standard`, `deep` | `SKILL-cloudflare.md` ("Run profiles", "Cost budget") |

## Só os catálogos da pilha do projeto (a melhoria da casa)

A Cloudflare carrega o catálogo de cada domínio que o reconhecimento escolher. Na casa, a pilha já é conhecida, então se lê só o que se aplica (menos token, mesma exigência de prova):

| Projeto | Pilha | Catálogos |
| :---- | :---- | :---- |
| LifeFit, Central de Lojas | Next.js na Vercel, Supabase, IA (Gemini) no LifeFit | `WEB-PROTOCOL-AND-AUTH`, `CLIENT-SIDE`, `DATA-ISOLATION-AND-LIFECYCLE`, `CLOUD-AND-DEPLOYMENT`, `SUPPLY-CHAIN-AND-RELEASE`, `RESOURCE-EXHAUSTION-AND-AVAILABILITY`; `AI-AND-LLM` no LifeFit |
| Zelo, Estúdio de Vídeo | HTML e JS puros, funções na Vercel, Supabase; IA de vídeo e texto (MiniMax, Venice) no Estúdio | os mesmos seis; `AI-AND-LLM` no Estúdio |
| Agentes e skills da casa | Markdown e scripts Python | `AI-AND-LLM` (injeção de instrução, ferramenta), `SUPPLY-CHAIN-AND-RELEASE` |
| App de computador ou celular, extensão | | `DESKTOP-MOBILE-AND-LOCAL-IPC`, `CLIENT-SIDE` |
| Serviço com fila, webhook entre sistemas, RPC | | `PROTOCOLS-RPC-AND-MESSAGING` |
| Código nativo (C, C++, Rust sem `unsafe` revisado), binário | | `MEMORY-SAFETY-AND-BINARY` |

Outras melhorias da casa: começar pelas 11 conferências da auditoria de rotina (seção 13 do Thomas), que já sabem onde o nosso jeito costuma errar (RLS, Vercel, webhook, cron); relatório em português simples, nas três partes (confirmado, a conferir, o que ficou de fora); e, no lugar da maquinaria de descritores da Cloudflare (feita para muitos agentes escrevendo ao mesmo tempo), a regra simples: os subagentes que caçam e conferem **só leem** o código, e só o Thomas escreve os arquivos da rodada.

## Onde fica cada rodada e como validar

Numa pasta fora do repositório auditado: `~/auditorias/<projeto>/rodada-N/` (no Windows, `C:\Users\mathe\auditorias\<projeto>\rodada-N\`). Os campos dos JSON ficam em inglês, como pede o esquema; o texto do relatório, em português.

```
node THOMAS/auditoria/validate-coverage-ledger.cjs ~/auditorias/<projeto>/rodada-N/coverage-ledger.json
node THOMAS/auditoria/validate-findings.cjs ~/auditorias/<projeto>/rodada-N/findings.json
```

Saída 0 = passou. Validador que não passa = rodada incompleta, dito no topo do relatório. Nunca "está tudo seguro": o relatório diz o que não foi olhado.
