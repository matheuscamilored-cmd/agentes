# ATENA · Teste com gente antes de gravar tudo

Para o campo `teste_piloto` do `curso.json` (regra C19 do `conferir_curso.py`). Versão 1.1, 30/12/2026.

**Por que existe.** O jeito validado de melhorar um curso antes de lançar é a avaliação formativa: passar o
material por poucas pessoas do público, ver onde travam e consertar (Dick, Carey e Carey, *The Systematic Design
of Instruction*: um a um, grupo pequeno, turma de teste). A Lei 15.263/2025 (Política Nacional de Linguagem
Simples, art. 5, XVIII) põe a mesma regra para o texto público: testar com o público se a mensagem é entendida.
Gravar 50 minutos e só depois descobrir que a aula 1 confunde custa a gravação inteira.

## Quem e o quê

- **3 a 5 pessoas do público de verdade** (quem compraria; não amigos que já sabem). Uma de cada vez.
- **O material:** a aula 1 (o roteiro, um vídeo de celular ou até a leitura em voz alta) e o quiz do módulo 1. No
  e-book, o primeiro capítulo inteiro, com o Faça agora e o Teste-se.

## O roteiro (20 a 30 min por pessoa)

1. "Não é você que está sendo testado: é o curso. Pode falar tudo que pensar, em voz alta."
2. A pessoa vê ou lê. Você só observa e anota: onde parou, voltou, franziu a testa, pegou o celular.
3. A pessoa faz a atividade da aula. Cronometre. Anote onde pediu ajuda.
4. O quiz, sem olhar. Anote o acerto de cada pergunta.
5. Três perguntas no fim: "Em uma frase, o que você aprendeu?" · "O que ficou confuso?" · "Você faria a próxima
   aula hoje? Por quê?"

## O que conta como achado

- Duas pessoas travaram no mesmo lugar: conserto obrigatório.
- Pergunta do quiz que ninguém acertou: a aula não ensinou ou a pergunta está mal escrita (leia as duas).
- A frase do "o que você aprendeu" não bate com o objetivo da aula: a aula ensina outra coisa.
- Atividade que passa de 2 vezes o tempo previsto: corte ou divida.

## O que escrever no `curso.json`

```json
"teste_piloto": {
  "pessoas": 4,
  "situacao": "feito",
  "achados": ["3 de 4 travaram no campo X", "ninguém acertou a pergunta 2"],
  "consertos": ["aula 1 ganhou o exemplo resolvido do campo X", "pergunta 2 reescrita"]
}
```

`pessoas: 0` com `situacao: planejado` enquanto não aconteceu (o script avisa). Ninguém é gravado nem identificado
sem permissão; o que se guarda são os achados.
