# HERGÉ · modelos

Para começar um episódio ou uma série sem partir do zero. Tudo segue o HERGÉ v1.0 (seções 8 a 12).

| Arquivo | Para quê |
|---|---|
| `biblia_modelo.json` | Bíblia visual de uma série (paleta com o papel de cada cor, traço, sombra, legenda, câmera) |
| `personagem_modelo.json` | Molde de personagem (a Nina), com as opções de cabeça, cabelo, nariz e corpo |
| `roteiro_modelo.txt` | Roteiro com gancho, virada, laço, fonte e o final declarado |
| `montar_modelo.py` | Gera o `episodio.json` de um episódio de 4 planos (~10 s) que roda de ponta a ponta |
| `decupagem_modelo.md` | Tabela plano a plano com a conferência da decupagem |
| `canal_modelo.md` | Bíblia do canal (promessa, molde, assinatura, pautas, leitura) |
| `prompt_ia_modelo.md` | Prompts da rota de IA (folha de referência, imagem inicial, movimento) e a conferência |
| `avaliacao_modelo.md` | A nota de 45 com o porquê de cada critério |
| `folha_modelo.jpg`, `conferencia_modelo.md` | O que o episódio modelo dá: 12 quadros e a conferência (0 falhas; o aviso de duração é esperado, o modelo tem 10,6 s) |

O vídeo do episódio modelo está na pasta do projeto: `agentes/herge-videos-flat/modelo/episodio_modelo.mp4`.
A primeira versão deste modelo levou duas reprovações do `conferir.py` (3,5 s sem nada novo no plano 1; laço em
0,735 porque uma chave de câmera sem `x` deslocava o quadro 0): as correções estão comentadas no `montar_modelo.py`.

Passo a passo completo: `../kit/LEIA-ME.md`.
