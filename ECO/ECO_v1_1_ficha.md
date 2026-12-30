# ECO v1.1 · Ficha, manifesto, mudanças e pontos em aberto

> **Ficha consolidada da v1.1 (2026-12-30).** É a ficha da v1.0 copiada inteira, mais esta seção 0 do topo. O que valia antes continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.0 para a v1.1 (2026-12-30), manifesto e pontos

**Pedido.** Pedido do Matheus em 30/12/2026, no projeto Curso (curso pronto para leigo pôr uma página no ar, vendido pela Hotmart): *"Revisa tudo que a gente já fez aqui, vê o que é interessante subir para os agentes e sobe para os agentes."*

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 1.1 e a nota de 30/12/2026. |
| 3 | O que o ouvido do Matheus recusou e aprovou. |
| 8 | Supertonic 3 no roteador, com a licença. |
| 9.1 (nova) | Gerar por bloco de ideia, em ritmo natural, com a tabela de pausas e a conferência. |
| 16 | Narração longa por bloco. |
| 17.1 | Três falhas novas com a causa. |
| 25 | Um item novo. |
| `caderno/LICOES.md` | Cinco lições provadas na casa. |
| `exemplos/fala-de-personagem/` | Os dois scripts da rodada e o guia. |

**De onde veio.** Conversas, código e memória do projeto Curso, relidos em 30/12/2026. Entrou como regra o que o Matheus decidiu ou aprovou; o que ainda está em prova está marcado no texto.

**Conferência.** `DEDALO/scripts/conferir_perda.py ECO/ECO_v1_0.md ECO/ECO_v1_1.md`: nada apagado além da linha da versão e do rodapé.

**Manifesto.** `ECO/ECO_v1_1.md` (49453 bytes, 487 linhas, SHA-256 `e93326d2d7e1f1e3`), a partir de `ECO/ECO_v1_0.md` (44641 bytes, SHA-256 `c4e853ad321b236f`).

**Pontos em aberto.** A comparação com a voz da ElevenLabs (Graziella) espera os créditos de 11/01/2027. VoxCPM2 e Qwen3-TTS não foram testados: o servidor de download do Hugging Face estava fechado no ambiente. O `kit/eco.py` ainda não conhece o Supertonic 3 nem mede pausa.

- *Hipótese desta versão:* a próxima narração sai aprovada na primeira amostra, sem a queixa de pausa e entonação.
- *Como vamos saber:* na próxima voz pedida (vídeo de divulgação do Curso ou canal).
- *Resultado:* na rodada de origem, a fala nova foi aprovada pelo Matheus em 30/12/2026; fora dela, sem dado ainda.

**Estado.** Estável, não validada (a bateria não rodou de novo).

---

# ECO v1.0 · ficha de ferramentas e ameaças (30/12/2026)

Decisão: **usar** (entra no roteador), **programa** (roda separado, sem copiar código), **conferir** (ler a licença ou testar antes), **fora**.

| Ferramenta | Decisão | Licença | Uso na casa | Risco e cuidado |
|---|---|---|---|---|
| VoxCPM2 | usar | Apache-2.0 | fala, voz por descrição, clone | instalar em venv no Kaggle; pesos da OpenBMB |
| Chatterbox pt-BR | usar | MIT | narração pt-BR, troca de voz | sem conserto desde ago/2026; marca PerTh fica |
| Qwen3-TTS (+ GGUF) | usar | Apache-2.0 / MIT | fala, VoiceDesign, clone | sotaque às vezes "de leitura" |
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
