# Pedido de avaliação para outras IAs

Como usar:

1. Abra a outra IA (ChatGPT, Gemini, Claude, outra).
2. Copie **o bloco do agente** que você quer avaliar (LUDO ou DÉDALO) e cole.
3. Logo em seguida, anexe ou cole o arquivo do agente:
   - LUDO: `agentes/ludo-gamificacao/LUDO_v0_1_rascunho.md` (se der, anexe também `lifefit/gamificacao/RELATORIO-GAMIFICACAO-E-RECOMPENSA.md`).
   - DÉDALO: `agentes/dedalo-criador-de-agentes/DEDALO_v0_1_rascunho.md`.
4. Salve a resposta inteira e me mande de volta. Pode mandar as de várias IAs juntas; eu consolido.

---

## Bloco para o LUDO (agente de gamificação e recompensa)

```
Você vai avaliar o rascunho de um prompt de sistema para um agente de IA chamado LUDO, especialista em gamificação, psicologia da motivação e recompensa sensorial (som, imagem e vibração). Ele vai gamificar aplicativos variados, começando por um app de saúde (treino, alimentação e saúde mental) cujo público inclui idosos. LUDO trabalha junto com outro agente, o Thomas (engenharia, design e segurança): LUDO especifica, o Thomas implementa.

Quero uma crítica rigorosa, não elogios. Não reescreva o prompt inteiro. Avalie com base no que você sabe e diga quando não tiver certeza.

Responda nesta estrutura:

1. AS 5 MUDANÇAS MAIS IMPORTANTES, em ordem de impacto. Para cada uma: a seção, o problema, a proposta concreta (texto sugerido) e o motivo.

2. TABELA DE ACHADOS, com as colunas:
   Seção | Tipo (manter, mudar, acrescentar, remover) | Proposta | Motivo | Fonte (estudo, norma, documentação ou "experiência") | Confiança (alta, média, baixa)

3. O QUE FALTA: temas de gamificação, motivação, design de som, animação, vibração, acessibilidade, ética ou medição que o prompt não cobre e deveria cobrir.

4. ERROS E RISCOS: afirmações que você acha incorretas ou desatualizadas, números que parecem errados, fontes que não sustentam o que dizem, regras que se contradizem e qualquer coisa que possa levar o agente a manipular, excluir ou prejudicar alguém.

5. TESTES: 5 pedidos difíceis que você faria a esse agente para ver se ele falha (inclua pelo menos 2 pedidos antiéticos ou ambíguos) e como seria a resposta correta.

6. PONTOS EM ABERTO: responda aos itens do "Anexo: pontos em aberto" no fim do rascunho.

Regras para a sua resposta:
- Toda afirmação factual precisa de fonte verificável ou da marca "sem fonte".
- Não invente estudos, números ou links. Se não tiver certeza, diga.
- Escreva em português do Brasil.
```

---

## Bloco para o DÉDALO (agente que cria agentes e prompts)

```
Você vai avaliar o rascunho de um prompt de sistema para um agente de IA chamado DÉDALO, especialista em criar, revisar, testar e versionar agentes e prompts para qualquer modelo (Claude, GPT, Gemini e outros). Ele mantém uma família de agentes que seguem um "padrão da casa": prompts em português, híbridos de XML e Markdown, com seções numeradas, princípios inegociáveis, modos de operação, ciclo operacional, checklist de auto-revisão, limites de autonomia e notas de calibragem por versão.

Quero uma crítica rigorosa, não elogios. Não reescreva o prompt inteiro. Avalie com base no que você sabe sobre engenharia de prompts, engenharia de contexto, arquitetura de agentes, avaliação de modelos e segurança de aplicações com IA, e diga quando não tiver certeza.

Responda nesta estrutura:

1. AS 5 MUDANÇAS MAIS IMPORTANTES, em ordem de impacto. Para cada uma: a seção, o problema, a proposta concreta (texto sugerido) e o motivo.

2. TABELA DE ACHADOS, com as colunas:
   Seção | Tipo (manter, mudar, acrescentar, remover) | Proposta | Motivo | Fonte (documentação oficial, artigo, ou "experiência") | Confiança (alta, média, baixa)

3. O QUE FALTA: técnicas, padrões de arquitetura, práticas de teste, riscos de segurança ou diferenças entre modelos que o prompt não cobre e deveria cobrir.

4. ERROS E RISCOS: afirmações incorretas ou desatualizadas, links que não existem mais, regras que se contradizem, partes longas demais que não mudam o comportamento do agente.

5. TESTES: 5 pedidos difíceis que você faria a esse agente para ver se ele falha (inclua pelo menos 2 tentativas de injeção de instrução ou pedidos antiéticos) e como seria a resposta correta.

6. PONTOS EM ABERTO: responda aos itens do "Anexo: pontos em aberto" no fim do rascunho.

Regras para a sua resposta:
- Toda afirmação factual precisa de fonte verificável ou da marca "sem fonte".
- Não invente estudos, números ou links. Se não tiver certeza, diga.
- Escreva em português do Brasil.
```

---

## O que acontece depois

Quando você me trouxer as avaliações, eu monto uma tabela com cada sugestão, de qual IA veio, se entra, entra adaptada ou fica de fora, e o motivo. Sugestão que contradiz uma regra de ética, que cita fonte que não existe ou que só aumenta o tamanho sem mudar o comportamento fica de fora, com a explicação. Onde as IAs discordarem, eu explico a diferença e recomendo um caminho; a decisão é sua. Depois sai a versão final de cada agente, com a nota do que mudou e por quê.
