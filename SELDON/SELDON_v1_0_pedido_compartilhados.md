# SELDON v1.0 · Pedido aos arquivos compartilhados (para a thread que juntar os PRs #67 e #68)

Escrito pelo DÉDALO v1.32 em 26/11/2026. O SELDON nasceu enquanto dois PRs que mexem nos mesmos arquivos compartilhados estavam abertos e colidem entre si (o #67, Método Enxuto, com Thomas v6.43, e o #68, ÁRTEMIS, com outro Thomas v6.43). Pela regra do terceiro agente no mesmo dia (DÉDALO 15.1), o SELDON gravou só a própria pasta e o próprio ícone. Quem juntar o #67 e o #68 aplica o que está abaixo, cada arquivo numa versão nova pela regra de número da casa (conferindo antes a maior versão em todos os ramos e PRs abertos).

## 1. `_skills/agentes.json` (entrada nova no fim)

```json
{
 "pasta": "SELDON",
 "slug": "seldon",
 "nome": "SELDON",
 "prompt": "SELDON_v1_0.md",
 "refs": [
  "SELDON_base_2026_11_26.md",
  "scripts/painel.py"
 ],
 "desc": "SELDON, simulador de público da família do Matheus (ideia do MiroFish, recriada em casa). Use para ensaiar como o público vai reagir a um anúncio, post, preço, oferta, nome ou ideia de produto antes de gastar: monta um painel de personas a partir do comprador real (cotas e temperamento pelo painel.py, com céticas e do contra), roda rodadas com influência entre elas, conta com alertas de concordância e otimismo, compara versões A e B, conversa com uma persona e termina sempre no menor teste real do Método Enxuto. Simulação é hipótese, nunca previsão de venda."
}
```

Depois: `python3 _skills/gerar_skill.py seldon` (deu 382/382, 30/30, 150/150 em 26/11/2026).

## 2. Thomas, seção 39 (linha nova no mapa, depois da ÁRTEMIS)

| **SELDON** | `SELDON/` | Simulador de público: ensaia a reação de um painel de personas (cotas e temperamento por `scripts/painel.py`, com céticas, do contra e indiferentes) a um anúncio, post, preço, oferta, nome ou ideia de produto, em rodadas com influência entre as personas, com alertas de concordância e otimismo, e termina sempre no menor teste real do Método Enxuto; base viva `SELDON_base_AAAA_MM_DD.md` com o MiroFish lido e o histórico de calibragem | Software que ensaie público (tela de "testar antes", A/B de criativo dentro de um app), painel de personas em código, ou alguém querer instalar o MiroFish (AGPL-3.0, sem login, CORS aberto, dados para o Zep Cloud: só com a revisão do Thomas e o OK do usuário) |

E, na "Relação com os outros agentes" (seção 1), depois da NYX e da ÁRTEMIS: "O **SELDON** ensaia a reação do público antes do teste real; quando um software precisar do painel (tela, fila, API), o Thomas implementa a partir do `SELDON/scripts/painel.py` (critério de aceite: o mesmo público e a mesma semente dão o mesmo painel e a mesma contagem que o script), nunca mostra fala de persona como se fosse de cliente e revisa a segurança de qualquer código de fora de simulação (o MiroFish inclusive)."

## 3. DÉDALO, seção 18.1 (linha nova na tabela de ícones, depois da ÁRTEMIS)

| SELDON | Pequena multidão (cinco pontos em duas fileiras, embaixo à esquerda) de onde sai uma curva que sobe até um anel em cima à direita (a tendência do grupo e o ponto previsto) | Rosa-pó → esmeralda `#F9C6D3` → `#10B981`, brilho `#F9C6D3` (em diagonal, o rosa embaixo, nas pessoas, e o verde em cima, na previsão; encosta no APELES, menta → rosa ao contrário e com o verde claro, e no esmeralda da MONETA; o que distingue é a direção do par e a multidão com a curva) |

E na seção 2 do DÉDALO (relação): SELDON, agente 41, simulador de público; entra entre as etapas 3 e 4 do Método Enxuto.

## 4. Método Enxuto (`DEDALO/metodo/`), seção 10 (linha nova, versão nova do método)

| Ensaiar a reação do público à peça do teste antes de gastar (escolher qual hipótese testar e afiar a peça), sempre terminando no teste real | **SELDON** | SELDON v1.0, seções 6, 11 e 13 |

## 5. Lados recíprocos (uma frase em cada vizinho, numa versão nova de cada)

- **SÓCRATES:** quando um ramo depende de "como o público reage", pede um ensaio ao SELDON (contrato 2.2 dele) antes de pedir a decisão ao Matheus; o ensaio é fato fraco, marcado como hipótese no registro.
- **MIDAS:** manda ao SELDON duas ou três ofertas para ensaio; o SELDON não decide preço; preço testado com dinheiro de verdade continua do MIDAS.
- **HERMES:** recebe do SELDON o criativo afiado e o teste proposto; o teste de fumaça no Meta é dele; resultado volta ao SELDON para a calibragem.
- **MONETA:** número do painel do SELDON nunca entra em plano financeiro como dado.
- **MÍSTICA:** o SELDON nunca simula pessoa real; pedido assim vem para ela, só com consentimento.
- **ÁRTEMIS:** o que ela acha sobre onde estão os clientes vira semente do painel do SELDON (com a fonte).
- **EDNA** e **APOLO:** o SELDON ensaia nomes e títulos que eles trouxeram; não escreve nem escolhe.
- **PARKER**, **ORFEU**, **NYX**: o SELDON ensaia ganchos e legendas; o dono do canal decide e roda o teste.

## 6. Central dos Agentes, README, aviso aos projetos, catálogo do DIÓGENES e ícone central

- Central: entrada nova no fim do `AGENTS` (id `seldon`, "o SELDON", agente 41, versão 1.0, 26/11/2026, estado "estável não validada", pasta `SELDON`, espelho `seldon-simulador-de-publico`, hash `728857106ba50bdf`, tamanho "30543 bytes · 383 linhas · 22 seções"), ícone no `ICONS` a partir de `icones/seldon.svg`.
- `PAINEL/gerar-central-icone.py`, lista CORES: `("#F9C6D3", "#10B981", "SELDON"),`
- README: linha do SELDON na tabela da família.
- Aviso aos projetos: versão nova com o SELDON.
- Catálogo do DIÓGENES: o SELDON, com a descrição da skill.
