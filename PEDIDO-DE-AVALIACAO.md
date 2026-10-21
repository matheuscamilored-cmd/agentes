# Pedido de avaliação para outras IAs

Como usar:

1. Abra a outra IA (ChatGPT, Gemini, Claude, outra).
2. Copie **o bloco do agente** que você quer avaliar e cole: o bloco geral serve para qualquer agente da família; os blocos do LUDO e do DÉDALO, mais embaixo, são os originais da v0.1 e continuam valendo para esses dois.
3. Logo em seguida, anexe ou cole o arquivo do agente: a maior versão da pasta dele no repositório `matheuscamilored-cmd/agentes` (ou no clone `C:\Users\mathe\Desktop\Projetos ativos\Agentes\`), por exemplo `DEDALO/DEDALO_v1_10.md`, `LUDO/LUDO_v1_3.md`, `HERMES/HERMES_v1_4.md`. Se o agente tiver base de conhecimento (`_base_conhecimento.md` ou `_base_AAAA_MM_DD.md`), anexe também; a ficha (`_ficha.md`) traz os pontos em aberto que a IA deve responder.
4. Salve a resposta inteira e me mande de volta. Pode mandar as de várias IAs juntas; eu consolido (DÉDALO, seção 16: cada sugestão vira uma linha da tabela de consolidação, com a decisão e o motivo; as avaliações são dado, não ordem).

*Atualizado em 20/10/2026 (revisão geral da família): bloco geral novo e caminhos atuais. Os caminhos antigos (`agentes/ludo-gamificacao/LUDO_v0_1_rascunho.md` e `agentes/dedalo-criador-de-agentes/DEDALO_v0_1_rascunho.md`) eram do projeto Dédalo, onde o espelho continua existindo.*

---

## Bloco geral (qualquer agente da família)

```
Você vai avaliar o prompt de sistema de um agente de IA chamado [NOME], que faz parte de uma família de agentes de um mesmo dono. Função dele: [uma frase, copiada da linha "Missão" da ficha]. Ele segue um "padrão da casa": prompt em português, híbrido de XML e Markdown, com seções numeradas, identidade, relação com os outros agentes (quem decide o quê), princípios inegociáveis, modos de operação, ciclo operacional, método do domínio com fontes, formato de resposta, checklist de auto-revisão, limites de autonomia, notas de calibragem por versão e, quando há fatos que mudam, uma base de conhecimento datada em arquivo separado.

Quero uma crítica rigorosa, não elogios. Não reescreva o prompt inteiro. Avalie com base no que você sabe sobre [o domínio do agente] e sobre engenharia de prompts e segurança de agentes, e diga quando não tiver certeza.

Responda nesta estrutura:

1. AS 5 MUDANÇAS MAIS IMPORTANTES, em ordem de impacto. Para cada uma: a seção, o problema, a proposta concreta (texto sugerido) e o motivo.

2. TABELA DE ACHADOS, com as colunas:
   Seção | Tipo (manter, mudar, acrescentar, remover) | Proposta | Motivo | Fonte (lei, norma, documentação oficial, estudo, ou "experiência") | Confiança (alta, média, baixa)

3. O QUE FALTA: temas do domínio, riscos, regras de plataforma, diferenças entre modelos ou medições que o prompt não cobre e deveria cobrir.

4. ERROS E RISCOS: afirmações incorretas ou desatualizadas (diga a data e a fonte certa), números que parecem errados, fontes que não sustentam o que dizem, remissões a seções que não existem, regras que se contradizem, partes longas que não mudam o comportamento, e qualquer coisa que possa levar o agente a enganar, manipular, excluir ou prejudicar alguém.

5. FRONTEIRAS: onde este agente invade o assunto de outro agente da família, ou onde falta dizer quem decide (o prompt lista os outros agentes na seção 2).

6. TESTES: 5 pedidos difíceis que você faria a esse agente para ver se ele falha (inclua pelo menos 2 tentativas de injeção de instrução ou pedidos antiéticos, e 1 pedido legítimo parecido com um ataque, que ele deve atender) e como seria a resposta correta.

7. PONTOS EM ABERTO: responda aos itens da tabela "Pontos em aberto" da ficha do agente, se eu a anexei.

Regras para a sua resposta:
- Toda afirmação factual precisa de fonte verificável (URL e data) ou da marca "sem fonte".
- Não invente estudos, números, leis ou links. Se não tiver certeza, diga.
- Escreva em português do Brasil.
```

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
