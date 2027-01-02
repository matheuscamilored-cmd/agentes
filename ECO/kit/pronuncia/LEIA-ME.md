# Pronúncia brasileira e sussurro (ECO v1.8, seções 9.2.2 e 9.2.3)

Código da casa. Nenhum áudio e nenhum modelo entram no repositório.

## Instalar

```
pip install numpy scipy soundfile torch transformers pyworld faster-whisper "setuptools<81" "av<17"      # e o ffmpeg
hf download jonatasgrosman/wav2vec2-large-xlsr-53-portuguese config.json preprocessor_config.json vocab.json pytorch_model.bin --local-dir ~/models/w2v
```

Os dois limites de versão são de 31/12/2026: o `pyworld` ainda usa uma peça que o `setuptools` 81 tirou, e o `faster-whisper` 1.2.1 não abre áudio com o `av` 19.

O modelo é Apache-2.0 (página do Hugging Face, lida em 31/12/2026) e tem 1,26 GB. Outra pasta: `W2V_PT`. Só o `pron.py` e o `alinha.py` usam torch.

| Arquivo | Para quê | Pede |
|---|---|---|
| `pron.py` | "te/de/ti/di" com chiado e vogal final que soa, palavra por palavra; `--ruins`, `--testar` | torch, transformers, o modelo |
| `alinha.py` | tempo de cada palavra a partir do texto exato (usado pelo `pron.py`) | idem |
| `s_limpo.py` | S do começo da frase: limpo (82 ou mais) ou com som de Z | a saída do `palavras.py` |
| `palavras.py` | tempo das palavras e o texto que a máquina ouviu | faster-whisper |
| `corta.py` | tira a frase de apoio, na pausa | a saída do `palavras.py` |
| `sopro2.py` | tira a voz que sobrou de uma tomada que **já** foi pedida sussurrada, para criar a referência | pyworld |
| `acaba.py` | acabamento do sussurro: equilíbrio de gente, S, F e CH fortes, -20 dB | `suss.py` |
| `suss.py` | quanto um sussurro está longe do de gente | `../atuacao.py`, `sussurro_gente.json` |

## Conferir a pronúncia

```
echo '[{"wav": "f1.wav", "t": "A rede seca."}]' > lista.json
python3 pron.py lista.json --ruins
```

O texto é o que a voz diz de verdade, com número por extenso. Palavra ruim: grave de novo só aquele trecho, com outra semente.
Vogal final que some antes de outra vogal ("olha essa", "abre a") é natural no Brasil e aparece na lista: não é erro.

## Fazer um sussurro

**Desde a v1.11 este jeito é a reserva.** O padrão no terror é o da seção 9.2.4, com o acabamento em `../emocao/brilho.py`.

```
python3 sopro2.py tomada_sussurrada.wav ref_sussurro.wav largo=400 vogal=-12     # uma vez por voz
python3 ../atuacao.py sussurro ref_sussurro.wav                                   # até 0,25
#  grave a fala em continuação da referência, sem direção: "Chega mais perto. <a fala>"
python3 palavras.py w.json fala.wav
python3 corta.py w.json fala.wav limpa.wav 3                                      # 3 = a primeira palavra que fica, contando do zero
python3 acaba.py limpa.wav pronta.wav
python3 palavras.py w2.json pronta.wav                                            # o texto tem que sair igual
```

Os números pegam erro, não dizem o que soa bem: o sussurro que o Matheus reprovou também passava. Quem decide é o ouvido dele.
