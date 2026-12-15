# Rodada 1 · "Se você engolir um chiclete" · avaliação

Formato: explicador do corpo, 2ª pessoa, série de teste "Por Dentro". 29 s, 9:16, 9 planos, voz-guia grátis.
Vídeos: `/mnt/project-files/agentes/herge-videos-flat/rodada-1/` (v1 antes das correções e v2 depois).
Fatos conferidos: Mayo Clinic (não fica 7 anos, sai inteiro nas fezes; muito chiclete de uma vez já entupiu
intestino de criança) e Cleveland Clinic (cerca de 40 horas para sair).

## Nota (1 a 5) · v1 → v2

| Critério | v1 | v2 | Por quê |
|---|---|---|---|
| Gancho | 3 | 4 | v1: o chiclete só aparecia na legenda. v2: bola de chiclete crescendo no 1º quadro, "você" aos 0,28 s, pergunta. |
| Coesão visual | 4 | 4 | Mesma linha, paleta e sombreado em 4 cenários; personagens montados pelo mesmo molde. |
| Coesão de história | 4 | 4 | Mito → "mas" → mecanismo em 3 passos → resposta (2 dias) → gancho de saída (10 chicletes). |
| Imersão | 3 | 4 | v2: mergulho pela barriga e a câmera vai junto do chiclete pelo intestino, abrindo no fim. |
| Ritmo | 4 | 4 | Primeiro movimento aos 0,03 s, nenhum vão acima de 2,3 s, tela nunca parada. |
| Som | 3 | 3 | Efeitos casados com as ações; a voz-guia é robótica de propósito (a final vem da ElevenLabs com OK). |
| Legibilidade | 3 | 4 | v1: legenda em cima do rosto e do chiclete. v2: faixa da legenda livre. |
| Final | 3 | 4 | Final declarado (gancho para a parte 2). |
| **Total** | **27** | **31** | de 40 |

Conferência automática (v2): 0 falhas, 0 avisos depois da calibragem (ver `conferencia.md`).

## O que a rodada ensinou (vira regra do processo)

1. Voz-guia no ritmo da voz final (145, não 168) e pausas escritas no roteiro; senão o animatic mente.
2. Faixa da legenda reservada (52% a 70% da altura): rosto, objeto principal e rótulo nunca ali. Conferir na folha
   de quadros antes de filmar.
3. O assunto aparece no 1º quadro, em imagem (não só na legenda).
4. Rótulo na tela dá nome à coisa ou o número; não repete a frase (no máximo um verbo carimbado por cena).
5. Grupo de objetos iguais = um som; rajada de N objetos = som em um sim, um não.
6. Cena de viagem: a câmera segue o protagonista (mesmo que seja um objeto) e abre no fim para mostrar o mapa.
7. O roteiro declara o final: `# final: laço`, `gancho` ou `cta`.
8. Gente repetindo o mito: os personagens mexem a boca junto com a narração (`fala`), sem som de mastigar.
9. Motor: 5 defeitos achados e corrigidos (círculo da íris com fatia, fundo errado no chicote, legenda futura
   borrando, cor `x.luz.sombra`, risco que não desenhava) e 2 recursos novos (`mastigar`, camada `hud`).
10. Calibragem: o detector de batidas ignora a faixa da legenda; mediana de 0,83 s lê bem num explicador, então
    o aviso de "pisca-pisca" fica abaixo de 0,6 s.
