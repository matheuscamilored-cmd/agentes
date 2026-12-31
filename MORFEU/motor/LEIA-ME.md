# Motor da placa grátis · v1.4 (31/12/2026)

Gera imagem e vídeo nas duas T4 grátis do Kaggle sem abrir o ComfyUI na tela. Baixa os modelos, trabalha a lista de
pedidos, guarda tudo em `imagens/` com um `resumo.json` e desliga sozinho.

**Pausado para imagem e vídeo em 31/12/2026**, por causa do tempo de vídeo (12 min por 5 s). O porquê e quando voltar estão
na seção 16.4 do `MORFEU_v1_9.md`. A divisão da lista entre as duas placas (v1.3) rodou no Kaggle em 31/12/2026.

## Usar

1. Escrever um `pedidos.json` (modelos em `exemplos/`): `rodada`, `horas`, `conjuntos` (fotos de entrada num conjunto
   privado do Kaggle) e a lista `pedidos`, cada um com `id`, `receita`, `texto`, `semente`, `larg`, `alt`.
2. `python montar.py pedidos.json saida/` junta tudo num `motor.py` só, com o `kernel-metadata.json`.
3. `kaggle kernels push -p saida --accelerator NvidiaTeslaT4 -t 10800` (CLI 2.2.6). Só no caderno `dedalo-motor`: versão
   nova de um caderno cancela a que está rodando.

Para animar imagens prontas, `python cenas.py lista.json rodada.json` escreve os pedidos (vídeo e Full HD) a partir de `id`,
`arquivo` e `movimento`.

`"@id"` em `imagem`, `refs`, `cond` ou `latente` usa o resultado de outro pedido da mesma rodada.

## Receitas (tempos medidos na T4)

| Receita | Para quê | Tempo |
|---|---|---|
| `flux3` | imagem 832x1472; `refs` mantém a personagem; acerta texto em português | 39 a 83 s |
| `moss`, `ming`, `zimage`, `krea2` | outros traços; `krea2` erra acento e não faz careta | 33 a 160 s |
| `ampliar` | imagem 2x | 70 a 87 s |
| `esteira()` | foto para vídeo de 5 s, 544x960, Wan 2.2 14B dividido nas duas placas | 12 min por cena |
| `wan` | o mesmo numa placa só (reserva da esteira) | 21 min |
| `hd` | vídeo para 1088x1920 e 32 quadros por segundo | 1,5 a 2 min |
| `treina_flux3` | LoRA de personagem (`dedalo_treino.py`): `conjunto` com imagem e legenda, `passos`, `lado`, `rank`, `minutos`; a LoRA sai em `loras/` e entra no `flux3` por `"lora": "@id"` | 5,4 s por passo em 768 px |
| `rapido` | Wan 5B em 4 passos: **não usar**, o rosto borra depois de 1 segundo | 7 min |

## Cuidados

- Wan em 720x1280 passa de 50 minutos na T4: gerar em 544x960 e ampliar com `hd`.
- No texto do vídeo, não citar rosto nem mandar abrir uma passagem se a personagem não aparece na imagem de entrada: o
  modelo inventa outra pessoa.
- Licenças: FLUX 3 Klein (uso comercial até US$ 5 mi por ano), Krea 2 (até US$ 1 mi, com filtro de conteúdo), Wan 2.2,
  Z-Image, MOSS-Image, RelayVSR (Apache 2.0), Ming-Image e Kandinsky (MIT). MiniMax H3 e Qwen-Image-2.1 ficam de fora.
- Nada de chave, foto particular ou dado de pessoa aqui: este repositório é público.

## Testar sem placa

`MOTOR_ENSAIO=1 MOTOR_PLACAS=2 MOTOR_SAIDA=/tmp/x MOTOR_COMFY=<pasta do ComfyUI> python motor.py` roda o laço inteiro
no processador; sem os modelos, os pedidos dão erro, mas a fila, as dependências e o desligar são os de verdade.

`envio/` guarda só o último envio, já montado, para o computador que manda ao Kaggle baixar e conferir pelo SHA256.
