# ATENA · Roteiro de entrevista com quem faz bem (análise de tarefa)

Para o campo `analise_tarefa` do `curso.json` (regra C18 do `conferir_curso.py`). Versão 1.1, 30/12/2026.

**Por que existe.** Quem sabe fazer esquece, quando explica, a maior parte do que decide sem pensar. Num estudo com
cirurgiões ensinando um procedimento, ficaram de fora cerca de 71% dos passos de conhecimento, 51% das ações e 73%
das decisões (Sullivan e colegas, *Academic Medicine*, 2014). Curso feito com a análise de tarefa ensina bem mais
que o feito só com a explicação do especialista (meta-análise de Tofel-Grehl e Feldon, 2013: g = 0,87). O curso
"grava tudo que eu sei" nasce com os buracos que o especialista não vê.

**Com quem.** 2 ou 3 pessoas que fazem bem e fizeram há pouco tempo (lembram onde travaram), e, se o assunto é de
lei, imposto ou saúde, 1 profissional da área (NESTOR, MURDOCK ou DEMÉTER conferem depois). Uma de cada vez, 40 min.

## Os quatro passos

1. **Ver fazer, com um caso de verdade.** "Faz na minha frente, falando o que está pensando." Não interrompa;
   anote tudo que a pessoa olha, abre ou confere sem dizer.
2. **A linha do tempo.** "Do começo ao fim, quais são os passos?" Escreva um por linha. Depois pergunte, para cada
   um: "O que precisa estar pronto antes deste passo?"
3. **As decisões de cada passo.** Para cada passo, as quatro perguntas:
   - "O que você olha para decidir o que fazer aqui?"
   - "Como você sabe que deu certo?"
   - "O que pode dar errado, e o que você faz quando dá?"
   - "Qual o atalho que você usa e que ninguém te ensinou?"
4. **O iniciante.** "Qual o erro mais comum de quem está começando? E o mais caro?" "Conta um caso difícil que
   você resolveu." "O que você gostaria que alguém tivesse te dito no primeiro dia?"

## Como vira o curso

| O que saiu da entrevista | Vai para |
| :-- | :-- |
| Passos, na ordem | A ordem dos módulos e das aulas (o pré-requisito antes) |
| Decisões ("o que você olha") | Objetivos de analisar e de avaliar, e as perguntas do quiz |
| Erros comuns e caros | O `erro_plantado` da aula, o contraste, as perguntas "o que está errado aqui?" |
| "Como sabe que deu certo" | O critério da avaliação e do projeto final |
| O caso difícil | O exemplo resolvido da aula mais difícil, ou a abertura do módulo |

## O que escrever no `curso.json`

```json
"analise_tarefa": {
  "quem": "2 pessoas que abriram o MEI sozinhas em 2026 e 1 contadora",
  "situacao": "conferida",
  "passos": ["...", "..."],
  "decisoes": ["...", "..."],
  "erros_comuns": ["...", "..."]
}
```

`situacao: rascunho` enquanto for só a leitura da ATENA (o script avisa); `conferida` depois das entrevistas.
