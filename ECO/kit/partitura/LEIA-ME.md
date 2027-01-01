# Partitura: o roteiro já diz COMO se fala (ECO, seção 9.3)

**Estado: aprovado de ouvido em 01/01/2027,** num trecho de 30 s do narrador do terror (o `exemplo.txt` daqui), depois de ouvir o mesmo trecho antes e depois das marcas: *"Aquela voz depois (...) ficou muito boa, viu? Acrescenta o conhecimento dela dentro dos agentes pra gente não ter mais esse problema."* É **um** trecho e **uma** voz: nas outras, comece por um trecho curto e pelo ouvido dele.

## As marcas

| Marca | O que é | Quando usar |
| :---- | :---- | :---- |
| `[suspense: contar o pior bem baixinho]` | a emoção e, depois dos dois pontos, o que a fala quer causar | no começo de toda fala |
| `*buscar*` | a palavra que a pessoa não pode perder | uma por frase; em frase de passagem, nenhuma |
| `/` | respiro curto (0,25 s) | onde a pessoa tomaria ar; trecho acima de 20 sílabas |
| `//` | pausa (0,6 s) | entre a pergunta e a resposta; depois de um detalhe estranho |
| `[pausa 1.2]` | silêncio | antes da virada, poucas vezes por vídeo |
| `(devagar)` `(rápido)` | 12% mais lento ou mais rápido, sem mudar o tom | devagar no que é novo; rápido no que já se sabe |
| `(sobe)` `(desce)` `(no ar)` | o desenho do fim da frase | só quando for diferente do normal |
| `{direct=dirécti}` | o som da palavra, só naquela fala | nome ou palavra estrangeira; o que se repete vai para o dicionário da casa, `receitas/pronuncia.json` |
| `# virada: ele fala baixinho` | onde a história vira | uma ou duas por vídeo; exige silêncio antes |

A linha `# atuacao:` (9.2) continua em cima da fala: ela diz quem fala, com quem e o que esconde. As marcas são a parte que a máquina executa e confere.

## O desenho normal do português do Brasil (o programa já sabe)

- **Afirmação:** fica alta no meio e desce na última sílaba forte.
- **Pergunta de sim ou não** ("Você abriu?"): sobe **na** última sílaba forte e cai logo depois. Não é a subida comprida do inglês.
- **Pergunta com quem, onde, por que:** começa alta, na palavra da pergunta, e desce.
- **"Corre ou fica?":** a primeira opção sobe, a última desce.
- **Espanto** ("O quê??"): termina lá em cima.

A palavra forte se destaca por três coisas juntas: tom mais alto, mais volume e sílaba mais comprida.

## As regras de escrita (o `confere` avisa quase todas)

1. Uma ideia por frase, até 20 sílabas sem respiro.
2. Uma palavra forte por frase. Se tudo é forte, nada é.
3. Alternar frase comprida e curta: quatro seguidas do mesmo tamanho dão cara de robô.
4. Pergunta nunca colada na resposta.
5. Silêncio antes da virada, e raro no resto.
6. Terror: o estranho é dito com calma. A palavra da revelação fica mais devagar e mais baixa, não gritada.
7. Escrever como se fala: "tá", "pra", "a gente"; número por extenso.
8. Ler em voz alta antes de gravar. Onde a língua tropeça, a voz gerada tropeça.

## Passo a passo

```
python3 partitura.py confere roteiro.txt --vozes vozes.json       # avisos e tempo de fala, antes de gastar gravação
python3 partitura.py plano   roteiro.txt plano.json --vozes vozes.json
python3 partitura.py lista   plano.json lista.json 5,5M,12 --vozes vozes.json     # 3 gravações de cada fala
python3 grava.py     lista.json tomadas/                          # VoxCPM2, no Kaggle ou no PC
python3 escolhe.py   plano.json tomadas/ escolha.json 5,5M,12     # mede e fica com a que mais obedeceu
python3 monta.py     plano.json escolha.json fala.wav             # junta com as pausas escritas; fala.json = tempo de cada palavra
python3 partitura.py limpo   roteiro.txt > roteiro_limpo.txt      # sem as marcas: legenda, eco.py, conferir.py do HERGÉ, medir_fala.py
```

- **Nunca mande o roteiro marcado direto para outro programa** nem para o gerador: o asterisco e a barra iriam para a voz. Use o `limpo`.
- `vozes.json`: copie o `vozes_modelo.json` para a pasta do projeto. Cada emoção aponta para uma gravação da **mesma voz** que já atua daquele jeito, com o texto exato e a amostra limpa (seção 15). A fala nova sai como continuação dela, sem direção no texto (9.2.2).
- Fala antiga que já é boa fica: dá para misturar com as novas.
- Testes sem modelo e sem áudio: `--testar` no `partitura.py`, no `escolhe.py` e no `monta.py`.

## O que o gerador obedece (31 gravações do trecho, 01/01/2027; indício, não lei)

| Medida do narrador | Antes | Com as marcas |
| :---- | :---- | :---- |
| Velocidade | 6,4 sílabas por segundo | 5,8 |
| Palavra marcada com mais destaque que antes | | 9 de 10 frases |

- **Amostra mais calma deixa a fala mais calma.** A guia do suspense é a mesma amostra, só que tocada a 90% da velocidade, sem mudar o tom.
- **Gravar três ou mais e escolher pela medida** ajudou a palavra forte mais do que qualquer truque de escrita.
- **MAIÚSCULA na palavra forte** ajuda às vezes e às vezes atrapalha: vale como uma das versões (`5M`), nunca como a única.
- **A pausa quem garante é o `monta.py`.** Vírgula e ponto só sugerem.
- **Limite:** em "Tem um *homem* de boné", nenhuma gravação nova destacou "homem" melhor que a antiga. Quando a palavra forte não sai, mude a frase (ponha a palavra no fim) ou grave mais. Mudar a frase é ideia da casa, ainda não provada.
- Conferência desta cópia: nas 6 tomadas do narrador, o `escolhe.py` deu à versão que ele aprovou nota maior que à antiga (91 a 100 contra 65 a 86). De 8 a 13 pontos dessa diferença são do chiado da antiga, e não da entonação.

**O que ele não mede:** se a emoção convence, sussurro (não há tom: use `../atuacao.py`) e sotaque fora do que o `../pronuncia/pron.py` pega. Número bom não é aprovação.

## Fontes

Entonação: [Moraes](https://linguistics.ucla.edu/people/jun/Workshop2007ICPhS/Moraes-BP.pdf) e [GEL](https://revistas.gel.org.br/estudos-linguisticos/article/download/1449/1029). Palavra forte: [Gradus 2025](https://www.ufrgs.br/gradusjournal/wp-content/uploads/2026/02/06-Lima-Goncalves-e-Soncin.pdf). Suspense e pausa: [Theune](https://foreman.virt.dacs.utwente.nl/~theune/PUBS/Generating_Expressive_Speech_IEEE2006.pdf). Voz sem sobe e desce soa artificial: [Interspeech 2025](https://www.isca-archive.org/interspeech_2025/bakkouche25_interspeech.pdf). Marcar roteiro: [NPR](https://www.npr.org/sections/npr-training/2025/09/29/g-s1-90460/how-marking-scripts-can-help-you-sound-more-natural). Lidas pela conversa que gravou as vozes; não foram relidas aqui.
