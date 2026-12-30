# ECO v1.1 · ficha de ferramentas e ameaças (30/12/2026)

Decisão: **usar** (entra no roteador), **programa** (roda separado, sem copiar código), **conferir** (ler a licença ou testar antes), **fora**.

| Ferramenta | Decisão | Licença | Uso na casa | Risco e cuidado |
|---|---|---|---|---|
| VoxCPM2 | usar | Apache-2.0 | fala, voz por descrição, clone | instalar em venv no Kaggle; pesos da OpenBMB |
| Chatterbox pt-BR | usar | MIT | narração pt-BR, troca de voz | sem conserto desde ago/2026; marca PerTh fica |
| Qwen3-TTS (+ GGUF) | usar só para criar amostra | Apache-2.0 / MIT | VoiceDesign | **sotaque de Portugal** (medido 0 no narrador e ouvido pelo Matheus em 30/12/2026); fora da fala até ele aprovar o conserto |
| Libra-TTS | usar | Apache-2.0 | voz rápida no PC | vozes fixas |
| Pocket TTS | conferir | MIT + CC BY 4.0 com termos | voz no processador | pesos com acesso pedido; ler os termos de uso; crédito CC BY |
| Kokoro | usar | Apache-2.0 | Voz da casa | vozes fixas |
| Piper | conferir | GPL-3.0 (motor) + por voz | voz leve em app | licença de cada voz |
| Seed-VC | programa | GPL-3.0 | troca de voz, canto | nada de código na casa; saída de áudio livre |
| Applio | usar | MIT | troca com treino | treino só com voz inventada ou com a MÍSTICA |
| pyVideoTrans | programa | GPL-3.0 | dublagem pronta | idem Seed-VC |
| faster-whisper, whisperX | usar | MIT, BSD-2 | conferência, legenda, dublagem | — |
| Demucs | usar | MIT | separar e limpar | — |
| UVR | conferir | própria | separar | ler o texto da licença |
| LatentSync 1.5, MuseTalk | usar (pelo MORFEU ou pela MÍSTICA) | Apache-2.0, MIT | boca | pessoa real: MÍSTICA |
| Wav2Lip | fora | proíbe comercial | — | — |
| ACE-Step 1.5 | usar | MIT | música | estilo de artista vivo pelo nome: não |
| Stable Audio Open | conferir | comunitária da Stability | efeito | teto de receita; anúncio |
| Woosh (Sony) | conferir | não dita na página | efeito | não usar até ler |
| AudioSeal | usar | MIT | marca d'água | nunca tirar marca de motor |
| Classificador de sotaque (lgris/portuguese-accent-classifier) | usar | Apache-2.0 | sotaque Brasil x Portugal | só separa os dois; erra mais em trecho curto, sussurro e criança |
| Estúdio de Voz (da casa, PC) | usar | da casa | falar e guardar vozes no PC | é de outra thread: só acrescentar |
| SpeechMOS (UTMOS) | usar | MIT | nota de naturalidade | nota de modelo, não de ouvido |
| Voicebox | conferir | MIT | estúdio no PC | ocupa disco; DIÓGENES antes de instalar |
| ElevenLabs (conector) | usar com OK | termos do plano (Starter comercial) | quando o aberto não chega | crédito: regra de 15/12 |
| Leitor do Edge (edge-tts) | fora para canal | sem licença comercial oficial | só teste | — |

## Ameaças do ofício

1. **Golpe e deepfake por voz** (clonar sem autorização, ligação falsa): inegociáveis 1 e 6; MÍSTICA; marca d'água.
2. **Licença que muda ou é dupla** (código livre, pesos NC): ler as duas; base viva datada.
3. **Código de fora com risco** (script de instalação, rede, credencial): DIÓGENES varre, Thomas aprova; venv isolado; nada de `curl | sh`.
4. **Texto sensível em servidor de fora** (Spaces, ElevenLabs): nada de dado pessoal sem necessidade.
5. **Regra de plataforma** (rótulo de conteúdo sintético no YouTube, Meta, TikTok): o dono do canal confere; o ECO lembra.
6. **Regra do Kaggle**: nada de pessoa real sem autorização escrita nem conteúdo adulto (a conta cai sem aviso).
