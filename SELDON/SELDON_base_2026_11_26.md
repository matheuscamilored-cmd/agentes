# SELDON · Base viva de 26/11/2026

Base do `SELDON_v1_0.md`. Fatos que mudam; a versão mais nova (pela data no nome) vale. Escrita pelo DÉDALO v1.32 em 26/11/2026 (thread "Trazer o MiroFish para a casa").

## 1. O MiroFish, lido em 26/11/2026

| Campo | O que foi visto |
| :---- | :---- |
| Repositório | `github.com/666ghj/MiroFish` (público; 0,6 mil estrelas e 0,1 mil forks no print do Matheus). Apoio do grupo Shanda |
| Licença | **AGPL-3.0** (arquivo `LICENSE`). Usar o código num software servido pela rede obriga a abrir o código desse software |
| Último commit lido | 02/10/2026 (clone raso de 26/11/2026, só para leitura, em pasta isolada; nada foi instalado nem executado) |
| O que faz | 1) Grafo: extrai entidades e relações do texto-semente e grava num grafo (GraphRAG) no **Zep Cloud**; 2) Ambiente: gera perfis de personas e a configuração de cada agente; 3) Simulação: roda duas plataformas paralelas, parecidas com o Twitter e o Reddit, pelo **OASIS** (CAMEL-AI), com memória que se atualiza a cada rodada; 4) Relatório: um ReportAgent com ferramentas consulta o mundo simulado; 5) Conversa com qualquer persona ou com o ReportAgent |
| Exemplos do autor | Simulação de opinião pública sobre um caso da Universidade de Wuhan; o final perdido de *O Sonho do Pavilhão Vermelho* a partir dos 80 primeiros capítulos |
| Tecnologia | Backend Python 3.11/3.12 com Flask (~28 mil linhas em Python), frontend Vue, Docker opcional; `camel-oasis 0.2.5`, `camel-ai 0.2.78`, `zep-cloud 3.25.0`, `openai` (qualquer API no formato da OpenAI; o autor sugere o Qwen-plus) |
| Custo | O README avisa "alto consumo" e manda começar com menos de 40 rodadas; mais a conta no Zep Cloud (cota grátis mensal) |
| Segurança (leitura rápida, não é a revisão do Thomas) | Sem login; CORS liberado para qualquer origem em `/api/*`; `SECRET_KEY` com valor padrão fixo (`mirofish-secret-key`) se a variável faltar; roda subprocessos para a simulação; os textos-semente e as personas vão para o Zep Cloud e para a API de IA |
| Decisão | Não instalar. A ideia virou o SELDON (escolha do Matheus no cartão, 26/11/2026). Instalar no PC continua possível, só com a revisão do Thomas e o OK do Matheus |

**O que veio do MiroFish para o SELDON (ideia, escrita do zero):** semente → personas → rodadas com memória e influência entre elas → relatório → conversa com uma persona. **O que ficou de fora:** grafo no Zep, rede social simulada com centenas de agentes, servidor próprio.

## 2. O que se sabe sobre público simulado por IA (de memória do DÉDALO; não buscado hoje, conferir antes de citar para fora)

- **Argyle et al., "Out of One, Many: Using Language Models to Simulate Human Samples"** (*Political Analysis*, 2023): com o perfil certo na entrada, um modelo de linguagem reproduziu bem padrões de grupos em pesquisas de opinião dos EUA ("amostras de silício"). Serve de base para o uso; vale para padrão de grupo, não para pessoa.
- **Park et al., "Generative Agents: Interactive Simulacra of Human Behavior"** (Stanford, 2023): 25 agentes com memória numa cidade simulada mostraram comportamento social plausível (convites, festa espalhada). É a ideia de "rodadas com memória" que o MiroFish e o SELDON usam.
- **OASIS** (CAMEL-AI): simulador de rede social com até milhões de agentes, usado pelo MiroFish.
- **Limites conhecidos** (vários estudos e relatos de pesquisa de mercado com "respondentes sintéticos"): as respostas saem mais **parecidas entre si** que as humanas (pouca variedade), mais **positivas** e mais **"bem-comportadas"**; o modelo tende a **concordar** com quem pergunta; acerta menos em grupos pouco representados na internet (idosos, rural, renda baixa, fora dos EUA); não vê imagem nem sente a pressa do feed. Por isso o SELDON impõe temperamento, conta concordância e otimismo, e sempre termina no teste real.

## 3. Histórico de calibragem

Nenhuma ainda (26/11/2026). Formato da linha: seção 13 do prompt.
