# Kit do TESEU — como rodar

O TESEU testa as telas como um usuário: abre, toca, digita, rola, confere, tira print e conta o que quebrou ou ficou ruim. Regras e método no `TESEU_v1_0.md` (seções 8 a 13). Aqui só o "como".

## 1. Na nuvem do GitHub (site publicado, nada para instalar)

1. Repositório `agentes` → aba **Actions** → **TESEU · teste de telas** → **Run workflow**.
2. Em "roteiros", escreva os nomes separados por vírgula (ex.: `zelo,lifefit`). Em "aparelhos", `celular,computador`.
3. Ao terminar, o relatório aparece no resumo da execução; os prints ficam em **Artifacts** por 30 dias.

Contas de teste: **Settings → Secrets and variables → Actions → New repository secret**, com nome `TESEU_<SOFTWARE>_EMAIL` e `TESEU_<SOFTWARE>_SENHA` (ex.: `TESEU_LIFEFIT_EMAIL`). Nunca a conta de uma pessoa real. Sem o segredo, a jornada logada aparece como "não rodou".

## 2. No computador do Matheus (Edge do Windows)

Pasta: `Desktop\Projetos ativos\Agentes\TESEU\kit\`.

1. Uma vez: dois cliques em `instalar-no-computador.bat`.
2. Cada teste: dois cliques em `testar-no-computador.bat`, escreva o roteiro (ex.: `zelo`) e diga se quer ver a janela. A pasta do relatório abre sozinha.

Ou peça ao Claude com o computador conectado: "TESEU, testa o Zelo no meu computador".

Programa que não abre em navegador (app instalado): é o modo mouse e teclado do Claude Desktop, seção 10.2 do prompt.

## 3. No terminal (Claude Code ou qualquer computador com Node 20+)

```
cd TESEU/kit
npm ci
node teseu.mjs roteiros/zelo.json                 # site publicado
node teseu.mjs roteiros/central-dos-agentes.json  # serve a pasta local sozinho
node familia.mjs relatorios/zelo --repo ../..     # pedidos de parecer para a família
node consolidar.mjs relatorios/zelo               # depois das respostas: relatório final
```

Opções: `--aparelhos celular` · `--temas claro,escuro` · `--jornada "Nome"` · `--local` · `--nova-base` · `--sem-axe` · `--mostrar` · `--navegador edge|chrome|chromium` · `--saida pasta`.

## 4. O que sai na pasta do relatório

| Arquivo | O que é |
| :-- | :-- |
| `relatorio.md` | Veredito, jornadas, achados do mais grave ao mais leve com passos para repetir, barrados pela guarda, limites do ambiente |
| `prints/` | Um print por passo `print`, por falha e por toque da exploração; página longa também em partes (`-parte1.png`...) |
| `achados.json`, `dossie.json`, `rodada.json` | O mesmo em dados, para a família e para o consolidar |
| `pareceres/` | Pedidos para cada agente da família, `COMO_RODAR.md` e as respostas |
| `relatorio_final.md`, `pacote_thomas.json` | Teste e pareceres juntos, a lista única para o Thomas |

## 5. Roteiro novo

Copie `roteiros/_modelo.json`, troque nome, endereço e jornadas. Cada jornada começa com `abrir`. Ache os elementos como o usuário vê: texto do botão, rótulo do campo, texto de exemplo; seletor CSS só em último caso. Valor secreto só como `{{env:NOME}}`. Página que deve dar erro (ex.: link com token inválido) leva `"status_esperado": 404` no passo `abrir`: aí o 404 é o esperado, e outra resposta vira achado S2.

## 6. O que o kit nunca faz

Pedido que grava (POST, PUT, PATCH, DELETE) é respondido pela guarda e não chega ao servidor, salvo endereço liberado no roteiro; endereço de pagamento é cortado sempre; botão com palavra de ação real (comprar, pagar, enviar, excluir, agendar, salvar, sair...) não é tocado sem `"autorizado": true` no passo. Tudo que foi barrado aparece no relatório. Código: `lib/guarda.mjs`.
