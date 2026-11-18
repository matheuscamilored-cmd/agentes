# MARCO · base viva de 18/11/2026

Arquivo `MARCO_base_2026_11_18.md`: a **primeira base** do MARCO, feita pelo DÉDALO v1.26 na criação do agente (prompt `MARCO_v1_0.md`, seções 7.1 e 25). Guarda os **fatos que mudam ou que vêm de fonte de fora** (o que se sabe dos jogos do Matheus, as fontes do ofício, números de plataforma e de ferramenta, acessibilidade, lei copiada dos donos); o **método** (como desenhar, medir e testar um mapa) fica no prompt, e as **contas** no script `MARCO/scripts/analisar_mapa.py`. Atualizar a base gera um arquivo **novo** com a data no nome, partindo deste inteiro; este nunca é sobrescrito nem apagado (DÉDALO 10.1).

**Como ler cada item:** fato · fonte · força · conferido em · reconferir até. Forças da casa: `[OFICIAL]` (página oficial aberta), `[OFICIAL-TRECHO]` (trecho de página oficial vindo da busca, sem a página abrir), `[SECUNDÁRIA]` (palestra relatada, imprensa, blog, guia de terceiro, catálogo visto na busca), `[FAMÍLIA]` (vem da base viva ou do prompt de outro agente da família, com a data de lá; vale o que vale lá), `[CONFERIR]` (não confirmado: abrir, medir ou perguntar antes de decidir). Item vencido: marca `[VELHO]` no começo ou "reconferir até" anterior a hoje. Item contradito: "SUBSTITUÍDO em [data] por [item]", nunca apagado.

**Prazos de reconferir usados aqui:** fundamento do ofício (livro, palestra, artigo de método) 12 meses; número de plataforma ou de ferramenta (Roblox, Tiled, Godot, LDtk) 90 dias ou a próxima versão anunciada; lei e regra de criança, a data da base do dono (MURDOCK, LUDO, QUÍRON).

**Regra de dono:** regra do jogo de mesa, tamanho físico do tabuleiro e das peças, componente e custo são do **PALAMEDES**; motivação e recompensa dentro de app, do **LUDO**; o que ensinar e para que idade, do **QUÍRON**; peça impressa, do **3D MAKER**; lei, do **MURDOCK**. Quando a base deles mudar, vale a deles, e esta base copia com a data.

**Estado em 18/11/2026:** 0 itens vencidos. Pesquisa feita nesta data com rede (busca e leitura de páginas); o que não abriu está marcado.

---

## A. Os jogos do Matheus (o que se sabe, o que falta)

| # | Fato | Fonte | Força | Conferido | Reconferir até |
| :---- | :---- | :---- | :---- | :---- | :---- |
| A1 | O MARCO nasceu em 18/11/2026 junto com o **PALAMEDES** (agente 31, jogos de tabuleiro e de cartas). Fronteira combinada nos dois lados: o PALAMEDES manda o envelope do mapa (tamanho físico, dobras, peças, limite de componentes e custo, regra de movimento, alcance e linha de visão); o MARCO desenha a geografia e o cenário dentro dele; a grade o MARCO propõe e o PALAMEDES aprova | PALAMEDES v1.0, seção 2.5 | [FAMÍLIA] | 18/11/2026 | quando o PALAMEDES mudar de versão |
| A2 | A casa fabrica com impressão 3D: Bambu Lab P1S **sem AMS** do Matheus (uma cor por mesa) e Bambu A1 **com AMS** de 4 cores do sócio; carta, tabuleiro e caixa vêm de gráfica | PALAMEDES v1.0, seção 3; memória do projeto (26/10/2026) | [FAMÍLIA] | 18/11/2026 | 18/02/2027 |
| A3 | Negócios onde um jogo pode entrar: **FunVerse** (brinquedos e colecionáveis 3D em feira e loja virtual, com os sócios Felipe e Alexandre), **E2C3D Brindes** (brinde para empresa), lojas na Shopee e no Mercado Livre | PALAMEDES v1.0, seção 3; memória do projeto | [FAMÍLIA] | 18/11/2026 | 18/02/2027 |
| A4 | Jogo infantil e educativo: a **Julia**, filha de 4 anos, tem grade de ensino em casa com o QUÍRON, o LUDO e o 3D MAKER; o PALAMEDES testa jogo infantil com o responsável junto | PALAMEDES v1.0, seções 3 e 21.1; memória do projeto (`escola-julia`) | [FAMÍLIA] | 18/11/2026 | quando o QUÍRON mudar a grade |
| A5 | **Não sabido** (perguntar na primeira tarefa de jogo digital e registrar): em que motor ou plataforma o Matheus quer fazer jogo digital (Roblox, Godot, Unity, web pelo Thomas), para que público e idade, se há equipe de arte, se há algum jogo em andamento | — | [CONFERIR] | 18/11/2026 | na primeira tarefa de jogo digital |
| A6 | **Não sabido:** se há jogo de mesa do PALAMEDES já com mapa em andamento (nome, número de jogadores, envelope) | — | [CONFERIR] | 18/11/2026 | no primeiro pedido de mapa |

## B. Fundamentos do ofício (as fontes do método)

| # | Fato | Fonte | Força | Conferido | Reconferir até |
| :---- | :---- | :---- | :---- | :---- | :---- |
| B1 | **Dez princípios de um bom level design** (Dan Taylor, então na Square Enix Montreal, palestra na GDC 2013): é divertido de navegar; não depende de palavras para contar a história; diz ao jogador o que fazer, mas nunca como; ensina o tempo todo; surpreende; dá poder ao jogador; é fácil, médio e difícil; é eficiente; cria emoção; é movido pela mecânica | resumo da palestra em sereynoldsgd (blog, 06/10/2013); a 80.lv (15/02/2018) confirma a palestra, sem a lista | [SECUNDÁRIA] | 18/11/2026 | 18/11/2027 |
| B2 | **Kishōtenketsu** aplicado a fase (apresentar, desenvolver, virar, concluir): a mecânica entra sem perigo, cresce, ganha uma virada e fecha; leitura do vídeo do Game Maker's Toolkit (Mark Brown) sobre a série Mario 3D, atribuindo a ideia a Koichi Hayashida | MCV, 18/03/2015, sobre o vídeo do GMTK | [SECUNDÁRIA] | 18/11/2026 | 18/11/2027 |
| B3 | **Os cinco elementos com que as pessoas leem uma cidade:** caminhos, bordas, bairros, nós e marcos (Kevin Lynch, *The Image of the City*, MIT Press, 1960) | referência clássica de arquitetura e urbanismo, usada no estudo de level design | [SECUNDÁRIA] | 18/11/2026 | 18/11/2027 |
| B4 | **Marco que puxa o visitante** (o "weenie" de Walt Disney: o castelo no fim da rua principal chama a pessoa para a frente); usado em level design como marco alto e único visto desde o começo | above-the-garage.com ("wienies"); Game Developer, "What Mario learned from Mickey Mouse", parte 3 | [SECUNDÁRIA] | 18/11/2026 | 18/11/2027 |
| B5 | **Tabela de ritmo da fase** (beat chart: cada trecho com o que acontece, a intensidade e o que é novo), de Scott Rogers, *Level Up! The Guide to Great Video Game Design*, 2ª ed., 2014 | catálogo e resenhas vistos na busca | [SECUNDÁRIA] | 18/11/2026 | 18/11/2027 |
| B6 | **Curva de interesse** (gancho no começo, subidas com respiros, clímax perto do fim, fecho), lente de Jesse Schell, *The Art of Game Design: A Book of Lenses*, 3ª ed., 2019 | catálogo e resenhas vistos na busca | [SECUNDÁRIA] | 18/11/2026 | 18/11/2027 |
| B7 | Christopher W. Totten, *An Architectural Approach to Level Design*, 2ª ed., Routledge, 2019 (ISBN 9780815361367): arquitetura aplicada a fase (espaço, orientação, ritmo) | catálogo da editora visto na busca | [SECUNDÁRIA] | 18/11/2026 | 18/11/2027 |
| B8 | Geoffrey Engelstein e Isaac Shalev, *Building Blocks of Tabletop Game Design*, 3ª ed., Routledge, 25/07/2026 (ISBN 9781032985107; a 2ª ed. é de 2022), com capítulos de movimento, controle de área, mecanismos de carta e estrutura do jogo | catálogo da editora visto na busca | [SECUNDÁRIA] | 18/11/2026 | 18/11/2027 |
| B9 | **Geração por ciclos** (Joris Dormans, no jogo *Unexplored*): a fase começa como um ciclo com dois arcos do início ao objetivo; um arco fechado por porta e o outro com a chave, que obriga a voltar; ciclos dentro de ciclos | Game Developer (Tommy Thompson, 28/01/2021); boristhebrave.com (10/04/2021) | [SECUNDÁRIA] | 18/11/2026 | 18/11/2027 |
| B10 | **Gerador de salas em grade 4 x 4** (o de *Spelunky*, documentado por Darius Kazemi): o caminho da solução desce do topo sorteando 1 a 5 (1 e 2 esquerda, 3 e 4 direita, 5 desce); salas fora do caminho são de enchimento (tipo 0); cada sala sai de um molde do tipo dela. O caminho garantido vem da própria construção | tinysubversions.com (Darius Kazemi) | [SECUNDÁRIA] | 18/11/2026 | 18/11/2027 |

## C. Grades e contas

| # | Fato | Fonte | Força | Conferido | Reconferir até |
| :---- | :---- | :---- | :---- | :---- | :---- |
| C1 | **Hexágonos:** coordenada axial (q, r); distância = (\|dq\| + \|dq + dr\| + \|dr\|) / 2; seis direções em cubo (1,0,-1), (1,-1,0), (0,-1,1), (-1,0,1), (-1,1,0), (0,1,-1); grade "odd-r" (pontas para cima, linhas ímpares empurradas meia casa para a direita): q = col − (lin − (lin & 1)) / 2, r = lin; volta: col = q + (r − (r & 1)) / 2. Linha entre dois hexágonos: interpolar no cubo e arredondar, com um empurrão mínimo para não cair na aresta | Red Blob Games, "Hexagonal Grids" e "Implementation of Hex Grids" (página modificada em 29/09/2026) | [SECUNDÁRIA] (a referência de fato do ofício; o script confere as fórmulas no `--testar`) | 18/11/2026 | 18/11/2027 |
| C2 | Linha de visão em grade quadrada: percorrer as casas do centro de uma ao centro da outra (o "walk_grid"); quando a linha passa exatamente na quina, anda na diagonal | Red Blob Games, "Line drawing on a grid" | [SECUNDÁRIA] | 18/11/2026 | 18/11/2027 |
| C3 | Hipergeométrica (chance de ver ao menos m cartas de um tipo em n compras), intervalo de Wilson (taxa de vitória com poucos dados), cadeia de Markov (onde se para numa trilha de dado), Dijkstra (caminho de menor custo), Tarjan (casas que partem o mapa) e fluxo máximo (rotas sem casa em comum) são matemática pública; a implementação e as conferências estão no script | `MARCO/scripts/analisar_mapa.py --testar` | — (conta) | 18/11/2026 | a cada mudança no script |
| C4 | O script do PALAMEDES usa o **mesmo intervalo de Wilson**: 19 vitórias em 30 dão 45,5% a 78,1% nos dois scripts | PALAMEDES v1.0, seção 24.1; `analisar_mapa.py --testar` | [FAMÍLIA] | 18/11/2026 | quando um dos scripts mudar |

## D. Plataformas e ferramentas de jogo digital

| # | Fato | Fonte | Força | Conferido | Reconferir até |
| :---- | :---- | :---- | :---- | :---- | :---- |
| D1 | **Roblox, unidades:** 1 stud = 0,28 m; gravidade padrão 196,2 studs/s² (= 54,936 m/s²) | create.roblox.com/docs/physics/units | [OFICIAL] | 18/11/2026 | 16/02/2027 |
| D2 | **Roblox, personagem padrão:** WalkSpeed 16 studs/s, JumpHeight 7,2 studs, JumpPower 50 (quando o jogo usa JumpPower). A página do Humanoid não mostrou os valores na leitura automática | guias e fóruns de terceiros | [SECUNDÁRIA] [CONFERIR no Studio: propriedades do Humanoid] | 18/11/2026 | 16/02/2027 |
| D3 | Contas do pulo com D1 e D2 (pelo script, preset `roblox`): velocidade inicial 53,15 studs/s; 0,54 s no ar; alcance no plano 8,7 studs a 16 studs/s; com JumpPower 50 a altura é 6,37 studs | `analisar_mapa.py`, seção pulo | — (conta sobre D1 e D2) | 18/11/2026 | quando D2 for conferido |
| D4 | **Tiled** (editor de mapas, formato JSON, documentação da versão 1.12.2): `orientation` orthogonal, isometric, staggered ou hexagonal (oblique também listado); `staggeraxis` x ou y; `staggerindex` odd ou even; `hexsidelength`; camada de casas com `data` em lista de GIDs ou base64 (`encoding` csv ou base64); `version` é texto desde a 1.6 | doc.mapeditor.org (formato JSON) | [OFICIAL] | 18/11/2026 | 16/02/2027 |
| D5 | Correspondência entre a grade odd-r do MARCO e o Tiled (hexagonal, `staggeraxis` y, `staggerindex` odd): **provável, não conferida** na prática | dedução a partir de C1 e D4 | [CONFERIR exportando um mapa de teste] | 18/11/2026 | na primeira exportação |
| D6 | **Godot 4.3** trocou o nó TileMap pelo **TileMapLayer** (um nó por camada) | notas de versão e guias vistos na busca | [SECUNDÁRIA] | 18/11/2026 | 16/02/2027 |
| D7 | **LDtk** (editor de fases 2D): versão mais recente 1.5.3 | página do projeto vista na busca | [SECUNDÁRIA] | 18/11/2026 | 16/02/2027 |

## E. Acessibilidade, criança e lei (dono da lei: MURDOCK; da idade: QUÍRON; da recompensa: LUDO)

| # | Fato | Fonte | Força | Conferido | Reconferir até |
| :---- | :---- | :---- | :---- | :---- | :---- |
| E1 | **Cor nunca sozinha:** "Color alone should never be used to represent information"; a informação precisa de pelo menos um sinal a mais, como forma, padrão, ícone ou texto (Xbox Accessibility Guideline 103) | learn.microsoft.com, XAG 103 (atualizada em 13/11/2026) | [OFICIAL] | 18/11/2026 | 18/11/2027 |
| E2 | Daltonismo atinge cerca de 1 em 12 homens e 1 em 200 mulheres | dado citado por guias de acessibilidade | [SECUNDÁRIA] | 18/11/2026 | 18/11/2027 |
| E3 | **ECA Digital** (Lei 15.211/2025), em vigor desde 17/03/2026: o art. 20 veda caixas de recompensa em jogos eletrônicos direcionados a crianças e adolescentes ou de acesso provável por eles; arts. 7º, 17 e 18: configuração mais protetiva por padrão, supervisão parental, notificações e recompensas limitadas por padrão para menor; o Decreto 12.880/2026 regulamenta. A regra do LUDO é mais larga: para criança, nenhuma recompensa aleatória, nem gratuita | LUDO v1.9, seção sobre crianças (lei conferida em 20/10/2026 e 24/10/2026, com o MURDOCK) | [FAMÍLIA] (lá: oficial, Planalto) | 18/11/2026 | quando a base do LUDO ou do MURDOCK mudar |
| E4 | **Marco legal dos games** (Lei 14.852/2024, em vigor desde 06/05/2024): manda a classificação indicativa considerar as microtransações (art. 3º, § 2º) e protege o interesse superior da criança (art. 15); não trata de caixa de recompensa | LUDO v1.9 (base B8.2) | [FAMÍLIA] | 18/11/2026 | quando a base do LUDO ou do MURDOCK mudar |
| E5 | **Regra de jogo não tem direito autoral** (Lei 9.610/1998, art. 8º, II), mas o texto, a arte, o nome registrado como marca e a expressão do mapa (o desenho, a ilustração, a disposição criativa reconhecível) podem ter; o MARCO nunca refaz o mapa, a fase ou o nome de um jogo que existe | PALAMEDES v1.0, seção 20.1 (com o MURDOCK) | [FAMÍLIA] [CONFERIR com o MURDOCK caso a caso] | 18/11/2026 | quando a base do MURDOCK mudar |
| E6 | Mapa feito a partir de dado real do **OpenStreetMap** (cidade de verdade num jogo) obedece à licença ODbL (atribuição e compartilhar pela mesma licença o banco derivado); dúvida vai ao MURDOCK | conhecimento geral da licença | [CONFERIR com o MURDOCK antes de usar] | 18/11/2026 | no primeiro uso de mapa real |
| E7 | **Dado de quem testa** (nome, rosto, voz, gravação de tela com rosto, idade de criança) é dado pessoal (LGPD); telemetria de jogo sai agregada e sem identificar; criança só com o responsável e com o QUÍRON e o MURDOCK por perto | regra da família (PALAMEDES 14.6; Thomas, privacidade) | [FAMÍLIA] | 18/11/2026 | quando a base do MURDOCK mudar |

## F. Ordem de atualização (o que reconferir primeiro)

1. **D2** (padrões do personagem no Roblox): abrir o Studio ou a página do Humanoid antes de fechar números de pulo de um jogo de verdade.
2. **D5** (odd-r no Tiled): exportar um mapa pequeno e conferir as vizinhas.
3. **A5 e A6:** perguntar ao Matheus na primeira tarefa e registrar aqui, na base nova.
4. **E3 a E7:** copiar das bases do MURDOCK, do LUDO e do QUÍRON quando elas mudarem.
5. **B e C:** fundamentos; reconferir só no prazo ou quando aparecer fonte melhor (a página da palestra de Dan Taylor, por exemplo, subiria B1 de força).

**Registro da pesquisa de 18/11/2026:** páginas lidas ou vistas na busca: blog sereynoldsgd (Dan Taylor), 80.lv, MCV (kishōtenketsu), Red Blob Games (hexágonos, implementação e linha), create.roblox.com (unidades), páginas do Humanoid e do StarterPlayer (sem os valores padrão na leitura automática), learn.microsoft.com (XAG 103), doc.mapeditor.org (Tiled JSON), Game Developer e boristhebrave (Dormans), tinysubversions (gerador de salas), above-the-garage e Game Developer (weenie), catálogos da Routledge (Totten; Engelstein e Shalev). A entrevista de 2012 que se esperava ter a origem do kishōtenketsu não tinha o termo: ficou a MCV de 2015.
