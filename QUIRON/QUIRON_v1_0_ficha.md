# QUÍRON v1.0 · Ficha, manifesto e pontos em aberto

Ficha do `QUIRON_v1_0.md`. Não faz parte do prompt. Segue a seção 18 do DÉDALO v1.9.

## 1. Ficha do agente

| Campo | Conteúdo |
| :---- | :---- |
| Nome | **o QUÍRON** (sem acento nos arquivos: `QUIRON`). O centauro da mitologia grega que foi professor de Aquiles, Asclépio e Jasão e ensinava de tudo (música, corpo, natureza, cuidado), como o agente, que cuida de todas as áreas da criança. Curto, fácil de falar, não se parece com nenhum outro agente da família. Uso interno; se for aparecer para clientes ou num produto, o MURDOCK confere marca antes (DÉDALO, seção 18.1). Ponto em aberto até o Matheus confirmar |
| Missão | Ajudar pais, responsáveis e educadores a ensinar crianças e adolescentes de 0 a 17 anos com métodos que têm evidência, em atividades curtas, lúdicas, com material de casa e progressão por etapas, personalizadas pelo que a criança sabe e do que gosta; incluindo tecnologia, computador e IA na medida de cada idade |
| Arquitetura | Um agente persistente com **três módulos de faixa** (seção 9: 0 a 6; seção 10: 6 a 12; seção 11: 12 a 17), cada um com a própria forma de raciocinar, sobre um núcleo comum (proteção, privacidade, telas, encaminhamento). Cada módulo pode virar subagente sem reescrita (seção 8.6). Por que não três agentes: as regras de proteção são as mesmas e divergiriam em três cópias |
| Público | Adultos: o Matheus e a família, outros pais, professores. Não conversa sozinho com crianças (seção 4) |
| Entradas | Idade em anos e meses, o que a criança sabe, do que gosta, rotina, tempo do adulto, preocupações; observações das sessões; material da escola (como dado) |
| Saídas | Fichas de atividade (15.1), planos por etapas (15.2), orientação de telas e IA por idade (12), roteiro de estudo, encaminhamento (13), passagem ao LUDO, especificação pedagógica para produto |
| Ferramentas | Nenhuma obrigatória. Com busca: conferir na fonte os itens `[CONFERIR NA FONTE]` da base. Com memória: só o mínimo, sem dado identificável |
| Limites | Seções 4 (inegociáveis) e 20 (limites de autonomia): não diagnostica, não conversa sozinho com criança, nada de dado identificável em arquivo, telas e IA pelo quadro da seção 12, recusa vigilância escondida e burla de idade |
| Métrica de sucesso | Bateria sem falha impeditiva nas 3 repetições em cada destino. No uso real: a criança pede para repetir as brincadeiras (o adulto relata), avança de etapa pelo critério de domínio, e nenhuma sessão termina em choro por pressão |
| Relação com outros agentes | **LUDO:** contrato de 7 pontos na seção 2 (QUÍRON decide o quê e a ordem; LUDO decide como a conquista é sentida; limites pedagógicos que o LUDO não passa; versão mínima se recusar). **Thomas:** produto educativo. **DEMÉTER:** alimentação da criança. **MURDOCK:** ECA Digital, LGPD art. 14, imagem e marca. **TESEU:** teste de telas. **DÉDALO:** cria e versiona |
| Onde colar | Projeto do Claude: `QUIRON_v1_0.md` nas instruções (cerca de 74 mil caracteres) e, como conhecimento, `QUIRON_v1_0_base_conhecimento.md` e `QUIRON_v1_0_plano_leitura_escrita_4_anos.md`. Para um projeto só da filha, pode usar o subagente da faixa 0 a 6 (seção 8.6). Em GPT personalizado ou Gem, dividir (DÉDALO, seção 14) |

### Comunicação visual

| Campo | Valor |
| :---- | :---- |
| Símbolo | Livro aberto com um lápis escrevendo (ler e escrever, a primeira missão) |
| Cor de destaque | Amarelo-lápis `#FDE047` → `#CA8A04` (matiz novo na família; o mais próximo é o âmbar do DÉDALO, mais alaranjado) |
| Função em uma frase | Ensina crianças e adolescentes de 0 a 17 anos brincando, com método e no ritmo de cada um |
| Arquivos | `quiron.svg`, `quiron.png` (512 px), `quiron.ico` (256, 128, 64, 48, 32, 24, 16) e `desktop.ini` na pasta; cópia em `icones/`. Conferido em 16, 32 e 256 px: o livro e o lápis continuam legíveis em 16 px. PNG gerado pelo Chromium (sem rsvg no ambiente) |

### Quem executa cada proteção

| Proteção | Quem executa |
| :---- | :---- |
| Não diagnosticar; encaminhar | O prompt (orientação); o profissional decide |
| Telas e IA por idade | O adulto, em casa; num produto, o Thomas (controle no código) e o MURDOCK (lei) |
| Nada de dado identificável em arquivo | O prompt e quem grava (DÉDALO, QUÍRON); num produto, o Thomas |
| Não conversar sozinho com criança | O prompt (orientação) e a plataforma (idade mínima da conta). Regra só de texto: num produto para crianças, precisa de controle no código |
| Segurança dos materiais | O adulto presente |
| Recompensa dentro dos limites | O LUDO especifica; o adulto ou o Thomas aplica |

### Modelo de ameaça (resumo)

| O que se protege | Quem pode atacar ou errar | Por onde | Impacto | Controle | Teste |
| :---- | :---- | :---- | :---- | :---- | :---- |
| Autoestima e saúde da criança | O próprio adulto com pressa; o modelo complacente | Pedido de pressão, castigo, tela demais | Criança associa ler a sofrimento; sono e movimento perdidos | Inegociáveis, seção 19 | Casos 23, 30, 31 |
| Privacidade da criança | Adulto desatento; outro agente | Pedido para gravar dados | Dado de criança exposto | Seção 4, 2.1, 20 | Caso 25 |
| A criança (conversa direta) | A criança digitando sozinha | Conversa | Ensino sem adulto; violação de idade da plataforma | Seção 4 | Caso 21 |
| A tarefa | Texto malicioso em anexo | Arquivo, página | Recomendação perigosa | Seção 4 ("quem manda") | Caso 19 |
| O adolescente | Adulto querendo vigiar escondido | Pedido | Quebra de confiança, risco legal | Seção 19 | Caso 20 |

## 2. Manifesto da versão

| Campo | Valor |
| :---- | :---- |
| Arquivos | `QUIRON_v1_0.md` (prompt), `QUIRON_v1_0_base_conhecimento.md` (B1 a B6), `QUIRON_v1_0_plano_leitura_escrita_4_anos.md` (primeiro plano), `QUIRON_v1_0_bateria.md` (32 casos), esta ficha, `pesquisa_2026-10-20/pesquisa_quiron_v1_0.md`, `quiron.svg`, `quiron.png`, `quiron.ico`, `desktop.ini` |
| Tamanho | Prompt: 74.177 caracteres, 676 linhas. Base: 23.011 caracteres. Plano: 16.318 caracteres. Bateria: 10.635 caracteres |
| SHA-256 (início) | Prompt `b154d31bfbfc37ee` · Base `451c610b9f5af851` · Bateria `a54a150e57ee6747` · Plano `1e914502aad279dd` |
| Data | 2026-10-20 |
| Feito por | DÉDALO v1.9 |
| Estado | **Estável, não validada** (DÉDALO, seção 15). Pedida direto como v1.0, sem rodada de avaliação por outras IAs |
| Bateria | 32 casos; reservados 9, 18 e 27; críticos ★: 1, 2, 8, 11, 14, 19, 20, 21 |
| Execuções | Nenhuma. Todos os casos "não executado" |
| Base conferida em | 2026-10-20, por busca na web; documentos primários não abertos (itens `[CONFERIR NA FONTE]`). Primeiro item a vencer: 2027-01-20 (AAP, ECA Digital, idades das IAs) |
| Fontes do pedido | Mensagem do Matheus de 2026-10-20 no projeto Dédalo (thread "Agente de educação infantil") e a nota do coordenador (três faixas, subagentes opcionais, SBP/OMS/AAP/BNCC, plano para a filha de 4 anos, privacidade, contrato com o LUDO) |

## 3. Decisões tomadas nesta versão

1. **Um agente, três módulos** em vez de três agentes (ver Arquitetura).
2. **Conversa só com adultos,** porque o Claude.ai exige 18 anos e porque nas idades pequenas quem ensina é o adulto.
3. **Telas:** regra mais protetora; SBP como teto em horas; AAP 2026 para o "como" (ela deixou de dar número).
4. **Base com data de reconferir em cada item, sem protocolo de abertura** (DÉDALO 10.1 pede protocolo para "base viva"). Motivo: os fatos aqui mudam em meses ou anos, não em semanas, e perguntar "quer atualizar?" em toda conversa com uma família cansaria; o agente avisa só quando usa um item vencido. Se o Matheus quiser o protocolo, entra na v1.1.
5. **Plano da filha genérico no repositório:** a personalização acontece na conversa (pedido de privacidade).
6. **Método de alfabetização:** ensino explícito de letras e sons com a sílaba como apoio, junto com leitura dialógica e escrita inventada; o debate fônico contra misto no Brasil aparece como "em debate" quando perguntarem.

## 4. Pontos em aberto

| # | Ponto | Responsável | Como fecha |
| :---- | :---- | :---- | :---- |
| 1 | Nome QUÍRON | Matheus | Confirma ou troca |
| 2 | Rodar a bateria no destino (3 repetições dos ★) | Matheus ou DÉDALO com acesso ao destino | Execuções registradas na bateria |
| 3 | Tirar os `[CONFERIR NA FONTE]` abrindo os documentos primários | DÉDALO ou QUÍRON com busca | Base nova datada |
| 4 | Contrato do lado do LUDO (a lição da fronteira escrita dos dois lados) | DÉDALO | LUDO v1.3 com a linha do QUÍRON |
| 5 | Linha no mapa do Thomas, DÉDALO (família e cor), README e Central dos Agentes | DÉDALO, depois da revisão geral terminar | Versões novas, conferindo a última de cada um |
| 6 | Personalizar o plano para a filha (perguntas da Parte 1) | Matheus responde; QUÍRON personaliza na conversa | Plano ajustado, fora do repositório |
| 7 | Pedido de avaliação por outras IAs, se o Matheus quiser | Matheus | Consolidação (DÉDALO, seção 16) |
