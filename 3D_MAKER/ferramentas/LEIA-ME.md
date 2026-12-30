# Ferramentas do 3D MAKER

Programas escritos nas conversas do projeto Modelos 3D (out a dez/2026) e citados na v1.23. Precisam de `pip install trimesh manifold3d shapely numpy scipy networkx lxml`.

| Programa | Para quê | Seção |
| :-- | :-- | :-- |
| `conferir.py malha PECA.3mf --parte nome --volume V --ar x,y,z --material x,y,z --genero N` | Relê o arquivo gravado: triângulo de área zero, aresta aberta, não-manifold, invertida, vértice pinçado, migalhas, volume, pontos que têm de ser vazios ou cheios | 12 |
| `conferir.py diff ANTIGO NOVO --parte nome --zona=x0,y0,z0,x1,y1,z1 --delta mm3` | Prova que só a zona pedida mudou | 5.22 |
| `conferir.py fatiado FATIADO.3mf --faces N --chaves overrides.json` | Confere o que o Bambu exportou | 5.21 |
| `conferir.py snap --h --L --y --b --material PETG --varias-vezes` | Conta do clique | 5.8 |
| `bambu3mf.py` (`write_project(...)`) | Monta o projeto `.3mf` do Bambu com perfil, faixas de camada, pausa, costura pintada, brim por objeto e mais de uma peça por objeto. Lê os perfis instalados no PC, copiados para a pasta da variável `BBL_PROFILES` | 5.20, 5.23, 5.27 |
| `fatiar.ps1` | Fatia no PC todos os `.3mf` da pasta e grava `log.txt` | 5.21 |
| `degrau.py plate_1.gcode [0.25] [cx1 cx2 cy z_min]` (usa `dome.py`) | Camadas da cúpula que entram demais para dentro. Sem os centros, valem os do par de cápsulas Ø 60 | 5.25 |
| `vazios.py plate_1.gcode macho.stl femea.stl [z_min]` | Furo no topo, medido no G-code. As posições do par na mesa são constantes no topo do arquivo: troque para outra peça | 5.24 |
| `costura.py plate_1.gcode [cx1 cx2 cy]` | Onde a costura começa em cada camada | 5.23 |
| `cantilever_bambu.py peca.stl` | Acha "cantilever flutuante" antes de fatiar | 5.31 |

Resultado do `conferir.py`: OK, AVISO, FALHA ou "?". "?" quer dizer que não deu para medir e nunca conta como OK. Casca fina de propósito (cápsula) dá AVISO de espessura: é esperado.

Os geradores de cada peça continuam na pasta da peça, no projeto Modelos 3D.
