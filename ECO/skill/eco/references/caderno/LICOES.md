# ECO · caderno de lições

Uma linha por lição: data · motor · voz · causa -> efeito · correção que funcionou. Lido no passo 0 de toda voz.

## Lições de base (do estudo, não provadas na casa)

- 24/12/2026 · Chatterbox pt-BR · — · frase por frase com 3 tomadas e escolher a de duração mais normal -> tomada com erro sai comprida ou cortada · usar a duração como filtro (guia VOZES_ABERTAS).
- 24/12/2026 · Chatterbox · — · exaggeration acima de 1 -> teatro · 0,6 a 0,8.
- 24/12/2026 · qualquer · — · som limpo de estúdio num vídeo "de celular" -> entrega a IA · filtro de celular do `voz_web_gratis_v1_0.py`.
- 24/12/2026 · Qwen3 VoiceDesign · — · descrição dá uma pessoa diferente a cada vez -> série inconsistente · guardar a referência e falar por ela.
- 04/2026 (teste do Akita) · Qwen3-TTS · — · pt-BR com entonação plana e ritmo uniforme · instrução de estilo e várias tomadas; o pago quando o canal pede.
- 30/12/2026 · VoxCPM2 · — · o cartão recomenda 1 a 3 gerações por resultado -> variação natural · tomadas por frase.

## Lições provadas na casa

Primeira rodada: as oito aulas do Curso, 29 e 30/12/2026 (ECO v1.1, seção 9.1).

- 30/12/2026 · Supertonic 3 · menino robozinho (sid 5) · velocidade baixa para afinar a voz -> 22 das 44 pausas de uma aula no meio da frase, e o Matheus recusou · gerar em ritmo natural (0,96) e pôr o timbre depois, sem mexer no ritmo.
- 30/12/2026 · Supertonic 3 · menino robozinho · frase curta gerada sozinha -> todas com a mesma melodia · gerar o bloco de ideia inteiro, 4 a 8 tomadas, e escolher pela melodia.
- 30/12/2026 · Supertonic 3 · menino robozinho · pausa igual em todo lugar -> parece leitura · vírgula 0,3 s, entre frases 0,45 a 0,75 s, passo novo 1,1 s ou mais com respiro.
- 30/12/2026 · Supertonic 3 · menino robozinho · o motor às vezes repete uma palavra -> só aparece na transcrição · mudar um pouco a frase e gerar de novo.
- 29/12/2026 · Supertonic 3 · quatro candidatas · o Matheus ouviu quatro vozes curtas antes de fechar -> escolha na primeira leva · mostrar amostras curtas antes da série.

Segunda e terceira rodadas: três vozes novas no Kaggle e no PC, 30/12/2026 (ECO v1.2).

- 30/12/2026 · VoxCPM2 e Qwen3 · três vozes · descrição com "gravado no celular" e "perto do fogão" -> chiado na amostra (21 a 35 dB) e em toda tomada · descrição só da voz, com "clean studio recording... no background noise", e piso de 38 dB na amostra.
- 30/12/2026 · Qwen3-TTS · narrador, Silas · fala com sotaque de Portugal (o Matheus ouviu, o medidor deu 0) · Chatterbox ou VoxCPM2 para falar.
- 30/12/2026 · Chatterbox · Silas · amostra com sotaque 0 -> texto longo escorrega (37 em 63 s) · amostra com 80 ou mais; 3 a 4 tomadas de cada bloco, escolhidas pelo sotaque.
- 30/12/2026 · Qwen3-TTS Base com a transcrição · narrador · perde a pessoa (parecença 0,29) enquanto o Chatterbox com a mesma amostra guarda (0,83) · nascer num motor, falar no Chatterbox. Só o timbre (`x_vector_only_mode`) não consertou.
- 30/12/2026 · Whisper · — · "39,90 reais", "3:17", "WhatsApp" e "pra" contavam como erro de leitura · o `conferir` agora iguala as formas faladas.
- 30/12/2026 · qualquer · narrador · "três e dezessete" ouvido como "treze e dezessete" · "três horas e dezessete" no `preparar`.
- 30/12/2026 · UTMOS · amiga, contadora · voz aguda, idosa ou rouca tira nota menor sem defeito · usar só para pegar defeito (piso 2,3).
- 30/12/2026 · qualquer · — · 14 caracteres por segundo para todas -> duração "estranha" em voz lenta · medir o ritmo na amostra (12 a 20) e passar em `--ritmo`.
- 15/12/2026 (Marmiteca) · ElevenLabs · Chef calmo · lote de falas curtas · uma geração por receita, com 3 s de pausa entre os passos, cortada pelo ffmpeg: 224 de 226 passos certos; o custo verdadeiro é o `price.credits` de cada geração, nunca o contador da conta.
- 30/12/2026 (relato de outra thread) · vozes grátis · personagem apresentadora · o Matheus reprovou as grátis e aprovou a Sofia, do ElevenLabs · para rosto que fala em vídeo, mostrar a grátis e a paga lado a lado antes de decidir.
- 30/12/2026 · VoxCPM2 · narrador do terror · o Matheus trocou o Silas (amostra do Qwen) pelo "homem vilão" criado no VoxCPM2 · voz de personagem nasce no VoxCPM2; o Silas fica na biblioteca.
- 30/12/2026 · Chatterbox no PC · blocos de ideia · escolher tomada sem conferir as palavras pegou 1 de 9 blocos com palavra comida · conferir as palavras em toda tomada, também no PC, e medir o sotaque da fala já montada.
- 30/12/2026 · faster-whisper no Python 3.14 do PC · o PyAV novo quebra a leitura do arquivo ("metadata_errors") · entregar o áudio já em 16 kHz (`onda16k`).

Quarta rodada: as vozes novas de um episódio de terror, 31/12/2026 (ECO v1.3, relato e áudios do projeto "Imagens e videos").

- 31/12/2026 · VoxCPM2 · p-sussurro · voz criada com o nome e a descrição de sussurro -> corda vocal em 0,75, "parece alguém falando normal" · medir a referência com `atuacao.py` antes de usar; fala-guia sussurrada de verdade.
- 31/12/2026 · VoxCPM2 · f1-suspense · direção entre parênteses na própria fala -> "Achei" virou "Aqui" · direção só na fala-guia, e as falas em continuação dela: lenta, grave, sem trocar palavra, aprovada pelo Matheus.
- 31/12/2026 · VoxCPM2 · grito · referência de fala calma -> não grita · gerar pela direção, sem referência (tom 16 semitons acima da amostra calma; antes, 8).
- 31/12/2026 · leitor do Edge · mulher, moça e irmã na mesma voz, com distorção no grito e no sussurro -> ninguém sabe quem fala, naturalidade de 3,8 para 1,3 · uma voz por personagem e nenhum filtro para fazer emoção.
- 31/12/2026 · Chatterbox · narração de saúde · 4,4 a 4,8 sílabas por segundo -> "puxada, arrastada e robótica" · as aprovadas ficaram em 5,6 e 6,8.
- 31/12/2026 · VoxCPM2 · cochicho · guia gravada só com o som da voz e direção de cochicho, e a fala em continuação dela -> corda 0,04, **aprovado pelo Matheus** · primeira receita da 9.2.1 (ECO v1.4).
- 31/12/2026 · VoxCPM2 · choro · só o som da voz, sem o texto, com a direção -> **aprovado** · 9.2.1.
- 31/12/2026 · VoxCPM2 · sussurro com medo · dez tomadas ficaram em 0,45 a 0,75 -> direção em chinês e a corda vocal tirada com o WORLD: até 0,01, **escolhido por ele** · 9.2.1.
- 31/12/2026 · VoxCPM2 · narrador do terror, final da Festa do Pijama · "sentada", a primeira frase e mais algumas palavras -> "esquisito (...) mas não tá ruim"; o vídeo foi aprovado · causa não provada; ouvir a primeira frase separada.
- 31/12/2026 · montagem · narrador do terror, prévia de episódio · pausa aberta entre duas palavras que a voz falou emendadas, enchida com silêncio digital -> o Matheus ouviu na hora: "o som ficou mudo. Deu algum bug." · pausa na montagem (9.1, passo 5) só onde a tomada **já está quieta**, enchida com o ar da própria gravação, nunca com zero; se a voz saiu emendada, regravar com ponto antes da palavra. Antes de entregar, procurar dentro das falas trecho abaixo de -65 dB por mais de 30 ms.
- 31/12/2026 · Chatterbox · voz de banco livre · amostra de gente falando inglês, refeita uma vez no VoxCPM2 em português -> "parece que alguém de outro país tenta falar português"; o `sotaque.py` tinha dado 100 · conferir a língua da amostra original no Whisper antes de tudo (10.1, ECO v1.5).
- 31/12/2026 · Chatterbox · vozes de um banco de laboratório · "s", "f" e "ch" fracos -> "parece que tem um ovo na boca" · medir a força das consoantes como triagem; uma voz passou na medida e ele reprovou do mesmo jeito.
- 31/12/2026 · Chatterbox · amostra do Common Voice em português, acelerada até 7 sílabas por segundo, `cfg` 0,5 e o texto inteiro de uma vez -> Ingrid, Guilherme, Heloísa, Carolina, Luana e Zeca **aprovadas pelo Matheus**.
- 31/12/2026 · VoxCPM2 · narradora de saúde · referência com direção em inglês -> "rede" virou "red" e o Matheus reprovou; sem direção, em continuação de uma fala atuada da mesma voz -> **"ficou muito bom, segue aquele mesmo ritmo ali"** · 9.2.2 (ECO v1.8). Substitui a lição da "causa não provada" do final da Festa do Pijama.
- 31/12/2026 · conferência · pronúncia · Whisper com o texto certo e sotaque em 100 -> não viram o "red" · `kit/pronuncia/pron.py`, palavra por palavra.
- 31/12/2026 · VoxCPM2 · sussurro · corda tirada de fala normal -> "tá péssimo"; continuação de uma referência que já sussurra, com frase de apoio e acabamento -> **"O melhor sussurro é o A"** · padrão, 9.2.3.
- 31/12/2026 · VoxCPM2 · narrador do terror · entonação animada em tudo -> ele preferiu a antiga: medo ou suspense no geral, animada só em alguns momentos.
- 01/01/2027 · narração de terror · chiado e craquelado por trás da voz pronta -> "Tem que ser um som limpo, muito bem gravado, mas com uma voz real" · regra na seção 15 (v1.6); falta saber se veio da voz ou da mixagem.
- 01/01/2027 · VoxCPM2 · robozinho do Curso · "direct" escrito "dairéct" no roteiro -> a voz disse "dai" e o Matheus reprovou: **"A pronúncia tá errada"** · escrever **"dirécti"** (di-RÉC-ti), já no dicionário. O Whisper escreve "direct" dos dois jeitos e não acha o erro: a vogal depois do "d" se mede pelo som (o "a" de "dai" tem F1 perto de 1.000 Hz nessa voz; o "i" não tem esse trecho). Falta o ouvido dele na versão nova.
- 01/01/2027 · VoxCPM2 · narrador do terror · chiado de 4,5 a 9,5 mil Hz por baixo das vogais, já na amostra, mais 53 estalinhos em 30 falas -> veio da voz, não da mixagem; conferir só a pausa não acha · `kit/limpeza/limpa.py medir` na amostra e na tomada, e limpar antes de mixar; medido, falta o ouvido dele.
- 01/01/2027 · limpeza · sussurro aprovado passado no `limpa.py` -> perderia até 18 dB de ar, que ali é a voz · a ferramenta reconhece sussurro e para.
- 01/01/2027 · VoxCPM2 · narrador do terror · mesma fala em três versões: com chiado, filtrada, gravada a partir da amostra limpa -> **"Acho que a 3 tá melhor mesmo"**, e vale para todas daqui para frente · limpar a amostra uma vez e gravar sem filtro na fala (15, v1.7; `kit/limpeza/LEIA-ME.md`).
- 01/01/2027 · VoxCPM2 · narrador do terror · roteiro com marcas (emoção e intenção, uma palavra forte por frase, respiro, silêncio antes da virada), três gravações por fala e a escolhida por medida -> **"ficou muito boa, viu?"** · marcar o roteiro antes de gravar (9.3, v1.9; `kit/partitura/`). Guia calma e escolher entre várias ajudaram mais que truque de escrita; "homem" não ganhou força em nenhuma gravação nova.
- 02/01/2027 · Higgs TTS 3 · sussurro de terror, com gente sussurrando como amostra -> **"o sussurro ficou otimo"** · padrão no terror (9.2.4); crédito obrigatório na legenda. O jeito anterior (VoxCPM2 em continuação) tinha os mesmos números e foi reprovado num vídeo: a medida só pega erro.
- 02/01/2027 · VoxCPM2 · medo assustado, medo em pânico e suspense (narrador e voz jovem) -> **"ficou bom todas"** · gravar em continuação de uma fala já atuada e refazer pausa, ritmo e tom por trecho (9.2.5 e 9.2.6; `kit/emocao/pausa.py`).
- 01 e 02/01/2027 · VoxCPM2 · choro com soluço e suspiro colados -> **"parece um gemido de outras coisas"**; choro segurado, trêmulo do começo ao fim -> reprovado, **"tem que ser algo sutil"** · nenhum som fora das palavras e tremor leve (9.2.7).
- 01/01/2027 · troca de voz · gravação atuada com a voz trocada, para medo e suspense -> reprovado · a troca tirou o sotaque e levou a atuação; gerar na própria voz.
- 02/01/2027 · VoxCPM2 · choro com voz firme e forte, alisado no `firme.py` -> **"a mais forte ficou perfeita"** · choro padrão (9.2.7).
- 02/01/2027 · tremor na voz -> **"para de tremer a voz, zero nada tremendo"** · corrige as linhas de cima que falam em tremor leve: agora é zero, por programa ou por direção.
- 02/01/2027 · medo assustado com o "eu vi" recortado e mais baixo -> **"tá bugado, ele trava"** · não recortar no meio da frase para mudar o volume (9.2.5). Versão nova em teste.
- 02/01/2027 · narrador do terror · corte de grave em 65 a 70 Hz e compressor -> ele ouviu uma **"sombra"** em volta da fala · sem filtro, aprovou · voz nunca leva corte acima de 30 Hz nem compressor (9.2.8).
- 02/01/2027 · narrador do terror · sem filtro, com 20% da sombra -> **"Ficou bom, gostei (...) Aumente mais 10%"** · padrão com 30%, uma vez só (9.2.9).
- 02/01/2027 · voz jovem · grito curto de susto em ação -> **"ficou muito bom os audios dos gritos"** · continuação de amostra que já se assusta (9.2.5).
- 02/01/2027 · choro, medo e suspense depois do `firme.py` e do `pausa.py` -> **"um eco robotizado"** · suspeita: remontar a voz por programa. Falta o ouvido dele na versão sem isso.
