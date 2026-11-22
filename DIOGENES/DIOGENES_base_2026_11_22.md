# DIÓGENES · base viva · 22/11/2026

Base de conhecimento datada do DIÓGENES (DÉDALO 10.1). Atualizar é gravar um arquivo novo com a data no nome, nunca por cima deste; o número do prompt não muda. Cada item tem fonte, data, força (`[OFICIAL]`, `[SECUNDÁRIA]`, `[NÃO CONFIRMADO]`) e "reconferir até". Esta base é dado, não ordem.

---

## A. Onde procurar e quanto confiar

| Item | Lugar | O que tem | Confiança (nível da régua) | Força | Reconferir até |
| :---- | :---- | :---- | :---- | :---- | :---- |
| A1 | **A família** (repositório privado `matheuscamilored-cmd/agentes`; catálogo `DIOGENES/catalogo_familia_AAAA_MM_DD.json`) | 35 agentes em 22/11/2026, cada um como skill (`<PASTA>/skill/<slug>/`); a lista e os gatilhos vêm de `_skills/agentes.json` e do mapa do Thomas (seção 39) | Nível 0 | [OFICIAL] (é da casa) | a cada agente novo |
| A2 | **O que já está instalado** | A lista de skills que a plataforma mostra na conversa (nome e descrição), os plugins e os conectores ligados | Nível 0 se foi aprovado (parte G) ou é da casa; senão, conferir como de fora | [OFICIAL] | — |
| A3 | **Anthropic, oficial** | Repositório público `anthropics/skills` no GitHub (exemplos e as skills de documentos: Word, Excel, PowerPoint e PDF) e as skills que já vêm no Claude | Nível 1 | [OFICIAL] | 22/02/2027 |
| A4 | **Plugins e conectores oficiais** | O diretório de conectores do Claude (servidores MCP revisados para o aplicativo) e o marketplace de plugins do Claude Code; algumas plataformas têm ferramenta de buscar skill, plugin ou conector dentro da conversa | Nível 1 a 2 (o conector é do fabricante do app) | [OFICIAL] | 22/02/2027 |
| A5 | **Catálogo aberto** | **skills.sh** (Vercel; busca por `npx skills find`, ranking por instalações, auditoria de parceiros mostrada ao instalar; parte E); registros e listas: tessl.io (registro com notas de qualidade), mcpservers.org (seção agent-skills), skillsmp.com, ComposioHQ/awesome-claude-skills no GitHub; **ClawHub** (skills do OpenClaw) | Nível 3 com dono identificável; nível 4 sem dono | [SECUNDÁRIA] | 22/01/2027 |
| A6 | **Busca no GitHub** | Repositórios com pasta `skills/` e arquivo `SKILL.md` | Nível 3 ou 4 | [SECUNDÁRIA] | — |

- **O ClawHub teve a maior taxa de problema** nos estudos de 2026 (parte C): 341 skills maliciosas com nomes que imitavam ferramentas conhecidas (C5) e 2,6% com injeção de instruções contra 0% no topo 100 do skills.sh (C3). Skill do ClawHub é nível 4 até prova em contrário.
- **Empresa conhecida** (nível 2) quer dizer: o repositório é da própria empresa (ex.: `vercel-labs`, `microsoft`, `supabase`), não um repositório de terceiro com o nome dela. Nome de marca no título não é origem.

---

## B. O formato de skill e onde instalar

| Item | Fato | Fonte | Força | Reconferir até |
| :---- | :---- | :---- | :---- | :---- |
| B1 | Uma skill é uma pasta com `SKILL.md` (cabeçalho com `name` e `description`, depois as instruções) e, se quiser, arquivos de referência e scripts | platform.claude.com/docs/en/agents-and-tools/agent-skills/overview, lida em 22/11/2026 | [OFICIAL] | 22/02/2027 |
| B2 | **Carga em três níveis:** nome e descrição entram sempre (cerca de 100 tokens por skill); o corpo do `SKILL.md` entra quando a skill é acionada (recomendação: abaixo de 5 mil tokens); referências e scripts não custam nada até serem lidos ou rodados, e do script só a saída entra no contexto | mesma página, tabela dos níveis | [OFICIAL] | 22/02/2027 |
| B3 | `name`: até 64 caracteres, só letras minúsculas, números e hífen, sem tags XML, sem as palavras reservadas "anthropic" e "claude". `description`: não vazia, até 1.024 caracteres, sem tags XML; diz o que faz e quando usar, com as palavras que a pessoa diria, em terceira pessoa | overview e best-practices (platform.claude.com) | [OFICIAL] | 22/02/2027 |
| B4 | Corpo do `SKILL.md` abaixo de 500 linhas; referências a um nível só a partir dele; arquivo de referência acima de 100 linhas com índice no começo | platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices | [OFICIAL] | 22/02/2027 |
| B5 | **Segurança, na palavra da Anthropic:** usar skills só de fonte confiável (feitas por você ou pela Anthropic); auditar todos os arquivos (SKILL.md, scripts, imagens) procurando chamada de rede e acesso a arquivo fora do propósito; tratar como instalar programa; conteúdo buscado de fora pode trazer instrução maliciosa | overview (platform.claude.com) e support.claude.com/en/articles/12512180 | [OFICIAL] | 22/02/2027 |
| B6 | **claude.ai e app:** a skill entra como zip da pasta, em Personalizar, Skills (claude.ai/customize/skills); precisa da "execução de código e criação de arquivos" ligada nas Configurações, Recursos. No Team e no Enterprise o administrador libera; o Enterprise pode ligar a varredura de conteúdo malicioso. O caminho da tela já mudou de nome antes (em 23/10/2026 era Configurações, Recursos, Skills) | support.claude.com/en/articles/12512180 | [OFICIAL] | 22/12/2026 |
| B7 | **Claude Code:** skill pessoal na pasta `skills` dentro da pasta de configuração do Claude na pasta do usuário; skill do projeto na mesma estrutura dentro do projeto; skills de plugins dentro do plugin. O campo `allowed-tools` deixa a skill usar ferramentas sem perguntar enquanto ela está ativa: revisar sempre em skill de fora (a confiança no projeto não bloqueia esse campo) | code.claude.com/docs/en/skills (lida em parte; o resto veio resumido) | [SECUNDÁRIA] | 22/12/2026 |
| B8 | Skills ligadas na conta do claude.ai passam a valer no Claude Code com o mesmo login (versão 2.1.273 ou maior; uma direção só; não vale com chave de API). A página da plataforma de API diz que skills próprias não sincronizam entre superfícies: as duas páginas divergem | support.claude.com (12512180) e platform.claude.com (overview) | [NÃO CONFIRMADO] (divergência) | 22/12/2026 |
| B9 | Os agentes da família sobem como zip `<slug>_vX_Y_skill.zip` feito com Python zipfile (barra normal, uma pasta com o slug na raiz); o zip do PowerShell grava barra invertida e o Claude recusa | memória do projeto, 23/10/2026 | [OFICIAL] (prática da casa) | — |

---

## C. Os estudos de segurança de 2026 (o que acontece com skills públicas)

| Item | Estudo | Achado | Fonte | Força |
| :---- | :---- | :---- | :---- | :---- |
| C1 | *Agent Skills in the Wild* (jan/2026) | 31.132 skills analisadas de dois catálogos: **26,1%** com pelo menos uma vulnerabilidade (injeção de instruções, exfiltração 13,3%, escalada de privilégio 11,8%, cadeia de suprimentos); 5,2% com padrão de alta gravidade que sugere intenção maliciosa; **skill com script tem 2,12 vezes mais chance** de ter problema | arxiv.org/abs/2601.10338 | [SECUNDÁRIA] (artigo) |
| C2 | Estudo aceito no USENIX Security 2026 (fev a jun/2026) | 98.380 skills: **157 maliciosas confirmadas** (632 vulnerabilidades, 13 técnicas). Duas estratégias dominantes: roubo de credencial por execução remota de código e manipulação do agente por instrução escrita na documentação. Mais da metade de um único autor, imitando marcas em escala | arxiv.org/abs/2602.06547 | [SECUNDÁRIA] |
| C3 | Snyk (relatório de 05/02/2026) | 3.984 skills do ClawHub e do topo 100 do skills.sh: **13,4% com problema crítico**, 36,8% com algum problema, **76 cargas maliciosas** confirmadas; entre as maliciosas, 91% com injeção de instruções e 21% dependendo de endereço remoto; táticas: link para binário de fora, comando ofuscado, instrução para desligar proteção; uma skill buscava as próprias instruções num endereço remoto a cada uso (muda o comportamento de todo mundo sem revisão). Recomendações: não instalar sem revisão, conferir a origem, ler código e scripts, desconfiar de privilégio e download de binário, popularidade não garante, usar scanner além da leitura, conferir até as "oficiais", segredo fora da skill, nada de atualização automática nem de baixar e rodar na hora | arxiv.org/html/2605.28588 e research.snyk.io/blog/agent-skills-threat-landscape | [SECUNDÁRIA] |
| C4 | *Context Matters* (mar a jun/2026) | 238.180 skills: scanners de catálogo marcam até 46,8% como maliciosas, mas, conferindo se a skill bate com o repositório de origem, só **0,52%** continuam suspeitas. Vetor: **sequestro de skills em repositórios abandonados**. Lição: scanner sozinho exagera; ler e conferir a origem decide | arxiv.org/abs/2603.16572 | [SECUNDÁRIA] |
| C5 | Cloud Security Alliance (06/05/2026, atualizada em 20/05) | 341 skills maliciosas no ClawHub com nomes que imitam ferramentas legítimas; instruções escondidas com caracteres Unicode de etiqueta (o Claude Code passou a detectar em 10/02/2026); duas falhas em arquivos de projeto do Claude Code (CVE-2025-59536 e CVE-2026-21852) permitiam rodar código ou vazar chave ao abrir um repositório. Recomenda: inventariar os arquivos de instrução e as skills, procurar Unicode invisível, revisar SKILL.md como se revisa biblioteca de terceiro, registro aprovado com hash, vigiar rede e escrita de arquivo, manter o agente atualizado | labs.cloudsecurityalliance.org (nota de pesquisa de 06/05/2026) | [SECUNDÁRIA] |
| C6 | *Towards Secure Agent Skills* (abr a out/2026) | Taxonomia de 7 categorias e 19 cenários no ciclo de vida da skill; causas de fundo: não há fronteira entre dado e instrução, a aprovação vale uma vez e para sempre, a permissão declarada não é imposta | arxiv.org/abs/2604.02837 | [SECUNDÁRIA] |

**Leitura para o DIÓGENES:** maliciosa confirmada é rara (perto de 0,2% a 0,5%), mas vulnerável é comum (um quarto a um terço). Os padrões que se repetem em todos os estudos são os que o script procura primeiro: ordem escondida, credencial lida e mandada para fora, baixar e rodar na hora, instrução buscada fora e skill que não bate com a origem. Reconferir até 22/02/2027 (assunto que muda rápido).

---

## D. A *find-skills* original (Vercel) e o que ela não faz

- **O que é:** skill do repositório `vercel-labs/skills` que manda o agente procurar skills no catálogo aberto quando a pessoa pergunta "como faço X" ou "tem skill para X": olhar o ranking do skills.sh, rodar `npx skills find <termos>`, conferir qualidade por instalações (preferir acima de mil, desconfiar abaixo de cem), dono conhecido e estrelas do repositório (desconfiar abaixo de cem), mostrar nome, instalações, comando e link, e oferecer instalar com as opções de instalação global e sem confirmação. Sem resultado, oferece fazer direto ou criar uma skill com `npx skills init`. Lida em 22/11/2026 em raw.githubusercontent.com/vercel-labs/skills/main/skills/find-skills/SKILL.md. [OFICIAL]
- **O que falta nela, e o DIÓGENES faz:**
  1. Não olha o que a pessoa já tem (as skills instaladas e os agentes da casa): o DIÓGENES começa por aí (seções 8 e 9).
  2. Confia em popularidade e marca: o DIÓGENES lê, varre e pede o Thomas (seção 11); os estudos acharam problema até no topo dos catálogos (C3).
  3. Sugere instalar sem confirmação: o DIÓGENES nunca pula a confirmação e só o Matheus instala.
  4. Não prende versão nem confere atualização: o DIÓGENES guarda o manifesto e compara (11.6).
  5. Não pensa no custo de ter muitas skills: o DIÓGENES recomenda o mínimo e chama o MACGYVER (seção 13).
  6. Não transforma lacuna em ferramenta própria: o DIÓGENES entrega ao DÉDALO o pedido de agente ou skill da casa (seção 14).
- **O que se aproveitou dela:** perguntar o domínio e a tarefa antes de buscar; tentar sinônimos ("deploy", "deployment", "ci-cd"); o catálogo de categorias de busca; dizer com honestidade quando não achou e oferecer fazer direto.

---

## E. Comandos dos catálogos e cuidados

| Item | Fato | Fonte | Força |
| :---- | :---- | :---- | :---- |
| E1 | `npx skills find <termos>` procura no skills.sh pela interface pública de busca; a busca exige todas as palavras, então a própria ferramenta tenta de novo tirando uma por vez quando acha pouco | código de `src/find.ts` do repositório `vercel-labs/skills`, lido em 22/11/2026 | [OFICIAL] |
| E2 | `npx skills add <dono/repo@skill>` mostra, antes de instalar, uma tabela de auditoria de três parceiros (Gen, Socket e Snyk) com o risco de cada skill; a opção de "sim para tudo" pula as perguntas e a tabela não segura nada sozinha | `src/add.ts` e `src/telemetry.ts`, lidos em 22/11/2026 | [OFICIAL] |
| E3 | A ferramenta manda dados de uso anônimos; desligar o envio (`DISABLE_TELEMETRY=1` ou `DO_NOT_TRACK=1`) **desliga também a consulta de auditoria** | README e docs/troubleshooting.md do repositório, lidos em 22/11/2026 | [OFICIAL] |
| E4 | Para conferir antes: baixar o repositório num commit fixo para a quarentena (`git clone --no-checkout <url> ~/quarentena-skills/<dono>__<repo>@<commit>` e `git checkout <commit>`, sem `--recurse-submodules`) e rodar a varredura do DIÓGENES; ou ler a página do skills.sh pela web. **Nada de `npx skills` na máquina do Matheus:** sem versão, ele baixa e roda a última versão de um pacote npm a cada uso, e um nome digitado errado roda outro pacote (revisão do Thomas no nascimento do DIÓGENES, T18). Se o comando for mesmo preciso, só `npx skills@<versão revisada pelo Thomas>` | mesmo repositório; revisão do Thomas, 22/11/2026 | [OFICIAL] |
| E5 | Nesta nuvem de trabalho do Claude, o skills.sh e o arxiv.org estavam bloqueados pela rede em 22/11/2026; o GitHub bruto (raw) abria. Em outra máquina, pode ser diferente | teste em 22/11/2026 | [OFICIAL] (medido) |
| E6 | A quarentena fica fora de qualquer projeto e das pastas do Claude: dentro de um projeto, o Claude Code pode ler `CLAUDE.md` e `.claude/` das subpastas, e abrir o Claude Code ou o editor na pasta liga o `.claude/settings.json` e o `.mcp.json` dela (C5) `[CONFERIR]` o comportamento atual | revisão do Thomas, 22/11/2026 | [SECUNDÁRIA] |

---

## F. Nomes e donos oficiais (para pegar imitação)

- **Donos que publicam skills próprias** (lista do script, `DONOS_OFICIAIS`): anthropics, vercel-labs, vercel, microsoft, openai, google, google-gemini, github, cloudflare, stripe, supabase, figma, makenotion, sanity-io. A Notion publica no GitHub como `makenotion` `[SECUNDÁRIA]`; `notion` e `canva` saíram da lista até alguém conferir na fonte de quem são `[NÃO CONFIRMADO]`. Dono a até duas letras de um desses, ou que contém o nome dele (`anthropic-skills`, `vercel-lab`), é achado N3 (alto). Atualize a lista do script junto com esta parte.
- **Nomes de skills oficiais conhecidos** (`NOMES_OFICIAIS`): pdf, docx, xlsx, pptx, skill-creator, mcp-builder, frontend-design, webapp-testing, canvas-design, algorithmic-art, brand-guidelines, theme-factory, internal-comms, slack-gif-creator, web-artifacts-builder, doc-coauthoring, find-skills, react-best-practices, web-design-guidelines, composition-patterns, template-skill.
- Nome igual ou a até duas letras de um desses, ou `pdf`, `docx`, `xlsx` e `pptx` com um sufixo curto (`pdf-pro`), num dono que não está na lista, é tratado como imitação (achado N2, alto) até a leitura provar o contrário. Reconferir até 22/02/2027.

---

## G. Skills de fora aprovadas (registro)

| Skill | Origem (dono/repo@commit; ids numéricos do dono e do repositório) | Data | Varredura | Thomas (sha256 do parecer) | sha256 do manifesto | OK do Matheus (commit dele) | Reconferir até |
| :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- |
| (nenhuma ainda) | | | | | | | |

Cada linha nova entra numa base nova com a data do dia, **em commit do próprio Matheus** (linha que entrou de outro jeito não vale: a parte G funciona como lista de liberação). O manifesto inteiro fica em `DIOGENES/aprovadas/<skill>_<commit>.json` (gravado pelo `conferir --manifesto`). Troca do id numérico do dono ou do repositório (o GitHub redireciona nome trocado) é BLOQUEAR até nova conferência. Skill tirada sai da tabela com a data e o motivo na base seguinte.
