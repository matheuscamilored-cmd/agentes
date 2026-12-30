# TRITÃO · base viva de 30/12/2026

O que muda fica aqui. Reconferir a cada 90 dias, ou antes de abrir biblioteca nova. Nunca editar: gravar outra com a data.

## 1. Bibliotecas e licenças (lidas na fonte em 30/12/2026, salvo aviso)

| Biblioteca | Licença | Página que ganha dinheiro | Crédito | Repassar o som solto | Fonte e observação |
|---|---|---|---|---|---|
| **FSD50K, parte CC0** (o catálogo da casa) | cada som com a sua; 19.873 dos 51.197 são CC0 1.0 | sim | não | sim | contado nos arquivos `*_clips_info_FSD50K.json` de huggingface.co/datasets/Fhrozen/FSD50k. Mono, 44,1 kHz, 16 bits. O conjunto (ficha, rótulos) é CC BY 4.0: crédito a Fonseca, Favory, Pons, Font e Serra (2020). O resto: 23.506 CC BY, 6.041 BY-NC (fora), 1.777 Sampling+ (fora) |
| **Freesound** | por som: CC0, CC BY, BY-NC, Sampling+ antigo | CC0 e CC BY | CC BY | CC0 | freesound.org/help/faq. O site e a API não são para fim comercial sem acordo com a UPF; o som baixado segue a licença dele. Quem sobe garante os direitos; em disputa, vale a data de subida |
| **BigSoundBank / LaSonothèque** | CC0 1.0 | sim | opcional | sim | 3.500+ sons gravados por Joseph Sardin, estéreo |
| **Sonniss GDC Game Audio Bundle** | licença própria v2.0, de 27/08/2026 | sim, sem limite de projetos | não | **não**, nem alterado; **não** treina IA | gdc.sonniss.com; o de 2026 tem 7,47 GB, 347+ arquivos. Só o download oficial: cópias em outros sites não valem |
| **Pixabay** | Pixabay Content License | sim | não | não, sozinho | pixabay.com/service/license-summary. Som com ícone de escudo pode dar aviso de Content ID: guardar a prova |
| **Mixkit** | Free License (comercial) e Restricted (não comercial) | conferir o item | não | não | mixkit.co/license |
| **ZapSplat** | Standard License | sim, no plano grátis com crédito | "Sound from ZapSplat" | não; não treina IA | zapsplat.com/license-type/standard-license |
| **YouTube Audio Library** | da biblioteca, e CC BY em algumas faixas | seguro no YouTube; fora dele o YouTube não garante | nas CC BY | não | support.google.com/youtube/answer/3376882 |
| **Meta Sound Collection** | para Facebook e Instagram | na Meta | não | não | não é liberação geral para anúncio em outro lugar |
| **TikTok Commercial Music Library** | para o TikTok | no TikTok | não | não | música; não levar para outra rede |
| **NASA** | domínio público na maioria | sim | educado | sim | sem sugerir apoio da NASA; logotipo não |
| **BBC Sound Effects** | RemArc | **não** | | não | só pessoal, educação e pesquisa. A página de licença não abriu aqui; regra confirmada em outras duas fontes |
| **SFXMint** e outras de som gerado | CC0 | permitiria | | | fora: som feito por IA ou síntese (regra da casa) |

CC0 não cobre marca, voz reconhecível nem direito de imagem.

## 2. Catálogo da casa

- 19.873 sons, 42,4 horas, 704 marcados como de sintetizador (escondidos na busca). 14.396 têm nota humana 1,00: o som do rótulo aparece claro e na frente.
- Muito som: porta (738), vidro (492), riso (458), respiração (326), telefone (297), passo (288), baque (285), rangido (278), porta batendo (270), vento (245), batida na porta (226), trovão (184), passagem rápida (166), grito (154), vidro quebrando (149), relógio (135).
- Pouco ou nada: roupa e tecido, chinelo, papelão, mão no vidro, batimento do coração, cobertor, orquestra de suspense.
- Endereço de cada arquivo: `huggingface.co/datasets/Fhrozen/FSD50k/resolve/main/clips/<dev|eval>/<id>.wav`; página: `freesound.org/s/<id>/`. O Hugging Face segura quem pede rápido demais (erro 429): o kit espera e tenta de novo.
- O mesmo acervo, já separado em pastas, está sendo guardado pelo projeto "Imagens e videos" (`estudio-voz/efeitos`, com CSV).

## 3. Ouvido de máquina

- Modelo: CLAP `laion/clap-htsat-unfused` (Apache-2.0), na versão ONNX da Xenova (244 MB). O kit refaz a entrada do modelo só com numpy; a troca pela frase certa foi conferida abaixo.
- **Calibragem de 30/12/2026:** 97 sons CC0 sorteados em 20 tipos, cada um contra as 20 frases. Tipo certo em primeiro: 88%. Entre os três primeiros: 97%.

| Corte | Sons certos que passam | Sons errados que passam |
|---|---|---|
| 0,15 | 94% | 10% |
| 0,20 | 86% | 5% |
| 0,25 | 82% | 2,2% |
| 0,30 | 75% | 1% |
| 0,40 | 59% | 0,1% |

- Erros vistos: toque de celular que é música (acertou em estranhar), respiração curta lida como passagem rápida, fogo baixo.

## 4. Técnica e de onde veio

| Regra | Fonte |
|---|---|
| Susto = preparação, pancada, corpo, arranhado, cauda; a pancada no quadro ou um antes; parar o som crescente antes dela; alto-falante pequeno precisa de harmônico agudo | pixflow.net, guia de som de terror |
| Silêncio e quase silêncio fazem o susto; "Lewton Bus" (falso susto com som alto comum) | J. Deaville, Carleton University, sobre som em trailer de terror |
| Diferença entre a mistura inteira e a fala: até 5 LU; fala contra o programa até 4,5 LU | EBU R 128 s4 e EBU Tech Review |
| Lista de ações pelos quadros, medir cada arquivo, crédito por arquivo, conferir o MP4 e não o WAV | skills públicas Earshot, openverse-sfx, sound-effects e woven-sfx (lidas, não instaladas; recriadas sem código delas) |
| −14 LUFS, pico até −1 dB, 1 som por ação, até 3 juntos, sem fundo contínuo, rangido acima de 150 Hz | HERGÉ 8.10, 8.11 e 8.25, das rodadas do Matheus |

## 5. O que este ambiente alcança (30/12/2026)

Sim: huggingface.co, freesound.org, cdn.freesound.org, commons.wikimedia.org, YouTube. Não: bigsoundbank.com, sonniss.com, mixkit.co, pixabay.com, zapsplat.com, bbcrewind.co.uk, api.openverse.org. Para esses, baixar no computador do Matheus e usar `trazer`, ou pedir a liberação do endereço.
