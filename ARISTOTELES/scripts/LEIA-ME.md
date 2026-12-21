# Scripts do ARISTÓTELES

Biblioteca padrão do Python 3, sem rede. O `raio_x.py` usa o `ffmpeg` e o `ffprobe` do computador. Cada um tem `--testar`.

| Script | Para quê | Testes |
| :-- | :-- | :-- |
| `medir_fala.py` | Roteiro falado: palavras, tempo com pausas, tempo por personagem, fôlego, número e sigla sem leitura, vícios de IA em pt-BR, conectivo de escrita, eco, travessão, abertura genérica, orçamento por duração | 11 |
| `nota_gancho.py` | Nota de 0 a 100 do gancho (concreto, você, tensão, curto; 60% média + 40% o elo mais fraco), falhas que cortam, ranking de vários | 9 |
| `ler_retencao.py` | Curva de retenção (CSV do YouTube Studio ou pontos lidos no Instagram/TikTok): gancho, quedas com a fala, sangria, decisão pela régua do canal e UM conserto | 8 |
| `conferir_serie.py` | Memória da série contra ela mesma e contra os roteiros: ids, quem saiu e volta, pistas, ritmo, voto com verdade e caminhos, a volta dos caminhos | 12 |
| `raio_x.py` | Referência e o nosso na mesma régua (cortes, plano, silêncio, palavras por minuto, gancho, pedido no fim), PADRÃO x CASO ÚNICO | 8 |

`_roteiro.py` é a leitura comum (formato da casa, o mesmo do HERGÉ: `#` anotação, `[pausa 0.5]`, `Nome: fala`; também .srt, .vtt e texto corrido).

Rodar todos os testes:

```
for s in medir_fala nota_gancho ler_retencao conferir_serie raio_x; do python3 ARISTOTELES/scripts/$s.py --testar; done
```

Origem das ideias (reescritas, nada copiado): ManjuForge (MIT-0), dramaturg (MIT), spoken-script (MIT), youtube-agent-skill (MIT), claude-stickman-shorts (MIT), drama-skills (MIT), story-skills (MIT), how-to-make-script (MIT) e projeto-canais (PolyForm Shield 1.0.0, só as ideias, com crédito). Detalhe em `/mnt/project-files/agentes/avaliacao-ferramentas-roteiro/AVALIACAO_FERRAMENTAS_ROTEIRO_v1_1.md`.
