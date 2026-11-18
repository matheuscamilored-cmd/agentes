#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
MARCO · analisar_mapa.py · v1.0 (18/11/2026)

Mede o que dá para medir num mapa de jogo, para que nenhum número da resposta do MARCO saia "no olho"
(regra 13.12 do DÉDALO). Python puro, sem bibliotecas de fora.

Uso:
  python3 analisar_mapa.py mapa.json                  relatório em texto
  python3 analisar_mapa.py mapa.json --json           relatório em JSON (para o Thomas ou outra ferramenta)
  python3 analisar_mapa.py mapa.json --svg mapa.svg   desenho de prova (rótulo e forma em cada casa, nunca só cor)
  python3 analisar_mapa.py --testar                   confere o próprio script (tem que terminar em "0 falhas")

O JSON pode ter uma ou várias seções: "mapa", "ritmo", "baralho", "trilha", "pulo" e "playtest".
O formato de cada uma está na seção 17 do MARCO_v1_0.md e nos arquivos de exemplos/.

O que o script NÃO diz: se o mapa é divertido. Mapa justo no script ainda é "estável, não validado"
até o teste com gente (seção 15 do MARCO).
"""

import heapq
import itertools
import json
import math
import sys
from collections import defaultdict, deque

VERSAO = "1.0 (18/11/2026)"


class ErroMapa(Exception):
    pass


# ----------------------------------------------------------------------------------------------
# Coordenadas
# ----------------------------------------------------------------------------------------------

def rotulo_coluna(c):
    """0 -> A, 25 -> Z, 26 -> AA."""
    s, c = "", c + 1
    while c > 0:
        c, r = divmod(c - 1, 26)
        s = chr(65 + r) + s
    return s


def nome_casa(no):
    if isinstance(no, tuple):
        c, l = no
        return f"{rotulo_coluna(c)}{l + 1}"
    return str(no)


def oddr_para_axial(c, l):
    # Grade hex "odd-r" (pontas para cima, linhas ímpares empurradas meia casa para a direita).
    # Red Blob Games, "Hexagonal Grids": q = col - (row - (row&1)) / 2, r = row.
    return (c - (l - (l & 1)) // 2, l)


def axial_para_oddr(q, r):
    return (q + (r - (r & 1)) // 2, r)


def distancia_hex(a, b):
    q1, r1 = oddr_para_axial(*a)
    q2, r2 = oddr_para_axial(*b)
    dq, dr = q1 - q2, r1 - r2
    return (abs(dq) + abs(dq + dr) + abs(dr)) // 2


DIR_AXIAL = [(1, 0), (1, -1), (0, -1), (-1, 0), (-1, 1), (0, 1)]
DIR_4 = [(1, 0), (-1, 0), (0, 1), (0, -1)]
DIR_DIAG = [(1, 1), (1, -1), (-1, 1), (-1, -1)]


def fmt(x):
    if isinstance(x, float):
        if math.isinf(x):
            return "sem caminho"
        if abs(x - round(x)) < 1e-9:
            return str(int(round(x)))
        return f"{x:.1f}".replace(".", ",")
    return str(x)


def rotulo(chave):
    t = chave.replace("_", " ")
    for a, b in (("territorio", "território"), (" ate ", " até "), ("inicio", "início")):
        t = t.replace(a, b)
    return t


def pct(x, casas=0):
    s = f"{100 * x:.{casas}f}".replace(".", ",")
    return s + "%"


# ----------------------------------------------------------------------------------------------
# Legenda
# ----------------------------------------------------------------------------------------------

LEGENDA_PADRAO = {
    "#": {"nome": "parede", "bloqueia": True},
    " ": {"nome": "fora do mapa", "bloqueia": True, "fora": True},
    "-": {"nome": "fora do mapa", "bloqueia": True, "fora": True},
    ".": {"nome": "chão", "custo": 1},
    ":": {"nome": "terreno lento", "custo": 2},
    "^": {"nome": "terreno difícil", "custo": 3},
    "~": {"nome": "água (não passa, mas deixa ver)", "bloqueia": True, "bloqueia_visao": False},
    "T": {"nome": "mata (passa, mas esconde)", "custo": 1, "bloqueia_visao": True},
    "R": {"nome": "recurso", "tipo": "recurso"},
    "O": {"nome": "objetivo", "tipo": "objetivo"},
    "c": {"nome": "chave", "tipo": "chave", "chave": "c"},
    "P": {"nome": "porta (abre com a chave c)", "tipo": "porta", "porta": "c"},
}


def resolver_simbolo(simbolo, legenda, onde):
    if simbolo in legenda:
        e = dict(legenda[simbolo])
    elif simbolo.isdigit() and simbolo != "0":
        e = {"nome": f"início do jogador {simbolo}", "tipo": "inicio", "jogador": int(simbolo)}
    else:
        raise ErroMapa(f"o símbolo '{simbolo}' em {onde} não está na legenda")
    e.setdefault("nome", simbolo)
    e.setdefault("custo", 1)
    e.setdefault("bloqueia", False)
    e.setdefault("bloqueia_visao", e["bloqueia"])
    e.setdefault("fora", False)
    if e.get("tipo") == "inicio":
        e.setdefault("jogador", int(simbolo) if simbolo.isdigit() else 1)
    e["simbolo"] = simbolo
    return e


# ----------------------------------------------------------------------------------------------
# Mapa: grade quadrada, grade hex (odd-r) ou grafo (áreas, pontos ligados, fases de jogo digital)
# ----------------------------------------------------------------------------------------------

class Mapa:
    def __init__(self, d):
        self.d = d
        self.nome = d.get("nome", "mapa")
        self.tipo = d.get("tipo", "grade_quadrada")
        self.attr = {}            # nó -> atributos
        self.mov = defaultdict(list)   # nó -> [(vizinho, custo)] (movimento, respeita mão única)
        self.viz = defaultdict(set)    # nó -> vizinhos sem direção (para gargalos e becos)
        self.pos = {}             # nó -> (x, y) para o desenho
        self.dirigido = False
        if self.tipo in ("grade_quadrada", "grade_hex"):
            self._carregar_grade()
        elif self.tipo == "grafo":
            self._carregar_grafo()
        else:
            raise ErroMapa(f"tipo '{self.tipo}' desconhecido (use grade_quadrada, grade_hex ou grafo)")
        self.passaveis = [n for n, a in self.attr.items() if not a["bloqueia"]]
        self.inicios = sorted([n for n in self.passaveis if self.attr[n].get("tipo") == "inicio"],
                              key=lambda n: self.attr[n]["jogador"])
        self.objetivos = [n for n in self.passaveis if self.attr[n].get("tipo") == "objetivo"]
        self.recursos = [n for n in self.passaveis if self.attr[n].get("tipo") == "recurso"]

    # ---- grade ----
    def _carregar_grade(self):
        d = self.d
        legenda = dict(LEGENDA_PADRAO)
        legenda.update(d.get("legenda", {}))
        self.legenda = legenda
        linhas = d.get("linhas")
        if not linhas:
            raise ErroMapa("a grade precisa de 'linhas'")
        if d.get("separado_por_espaco"):
            linhas = [l.split() for l in linhas]
        else:
            linhas = [list(l) for l in linhas]
        self.largura = max(len(l) for l in linhas)
        self.altura = len(linhas)
        for l, linha in enumerate(linhas):
            linha = linha + [" "] * (self.largura - len(linha))
            for c, s in enumerate(linha):
                no = (c, l)
                self.attr[no] = resolver_simbolo(s, legenda, nome_casa(no))
        self.movimento = int(d.get("movimento", 4 if self.tipo == "grade_quadrada" else 6))
        mult_diag = float(d.get("custo_diagonal", 1))
        for no, a in self.attr.items():
            if a["bloqueia"]:
                continue
            for w, diag in self._vizinhos_grade(no):
                aw = self.attr.get(w)
                if aw is None or aw["bloqueia"]:
                    continue
                custo = aw["custo"] * (mult_diag if diag else 1)
                self.mov[no].append((w, custo))
                self.viz[no].add(w)
                self.viz[w].add(no)

    def _vizinhos_grade(self, no):
        c, l = no
        if self.tipo == "grade_hex":
            q, r = oddr_para_axial(c, l)
            for dq, dr in DIR_AXIAL:
                yield axial_para_oddr(q + dq, r + dr), False
            return
        for dc, dl in DIR_4:
            yield (c + dc, l + dl), False
        if self.movimento == 8:
            for dc, dl in DIR_DIAG:
                # sem cortar quina: as duas casas do lado precisam deixar passar
                a1 = self.attr.get((c + dc, l))
                a2 = self.attr.get((c, l + dl))
                if a1 and a2 and not a1["bloqueia"] and not a2["bloqueia"]:
                    yield (c + dc, l + dl), True

    # ---- grafo ----
    def _carregar_grafo(self):
        d = self.d
        self.legenda = {}
        self.dirigido = bool(d.get("dirigido", False))
        nos = d.get("nos", {})
        if isinstance(nos, list):
            nos = {n: {} for n in nos}
        for nome, a in nos.items():
            a = dict(a or {})
            a.setdefault("nome", nome)
            a.setdefault("custo", 1)
            a.setdefault("bloqueia", False)
            a.setdefault("bloqueia_visao", False)
            a.setdefault("fora", False)
            if a.get("tipo") == "inicio":
                a.setdefault("jogador", 1)
            a["simbolo"] = nome
            self.attr[nome] = a
            if "pos" in a:
                self.pos[nome] = tuple(a["pos"])
        for aresta in d.get("arestas", []):
            if isinstance(aresta, dict):
                u, v = aresta["de"], aresta["para"]
                custo = aresta.get("custo", 1)
                mao_unica = aresta.get("mao_unica", self.dirigido)
            else:
                u, v = aresta[0], aresta[1]
                custo = aresta[2] if len(aresta) > 2 else 1
                mao_unica = self.dirigido
            for x in (u, v):
                if x not in self.attr:
                    raise ErroMapa(f"a ligação {u}-{v} cita '{x}', que não está em 'nos'")
            self.mov[u].append((v, custo))
            if not mao_unica:
                self.mov[v].append((u, custo))
            self.viz[u].add(v)
            self.viz[v].add(u)
        for n in self.attr:
            self.viz[n]
            self.mov[n]

    # ------------------------------------------------------------------------------------------
    def dijkstra(self, origem, proibidos=frozenset()):
        dist = {origem: 0}
        ant = {}
        cont = itertools.count()
        fila = [(0, next(cont), origem)]
        while fila:
            dv, _, v = heapq.heappop(fila)
            if dv > dist.get(v, math.inf):
                continue
            for w, custo in self.mov[v]:
                if w in proibidos:
                    continue
                nd = dv + custo
                if nd < dist.get(w, math.inf):
                    dist[w] = nd
                    ant[w] = v
                    heapq.heappush(fila, (nd, next(cont), w))
        return dist, ant

    @staticmethod
    def caminho(ant, origem, destino):
        if destino != origem and destino not in ant:
            return []
        c = [destino]
        while c[-1] != origem:
            c.append(ant[c[-1]])
        return c[::-1]

    def alcancaveis(self, origem, proibidos=frozenset()):
        vistos = {origem}
        fila = deque([origem])
        while fila:
            v = fila.popleft()
            for w, _ in self.mov[v]:
                if w not in vistos and w not in proibidos:
                    vistos.add(w)
                    fila.append(w)
        return vistos

    def componentes(self):
        vistos, comps = set(), []
        for n in self.passaveis:
            if n in vistos:
                continue
            comp, fila = {n}, deque([n])
            vistos.add(n)
            while fila:
                v = fila.popleft()
                for w in self.viz[v]:
                    if w not in vistos:
                        vistos.add(w)
                        comp.add(w)
                        fila.append(w)
            comps.append(comp)
        return comps

    def pontos_de_articulacao(self):
        """Tarjan sem recursão: casas que, se fecharem, partem o mapa em dois (gargalos)."""
        disc, low, pai = {}, {}, {}
        art, pontes = set(), []
        tempo = 0
        for raiz in self.passaveis:
            if raiz in disc:
                continue
            disc[raiz] = low[raiz] = tempo
            tempo += 1
            pai[raiz] = None
            filhos_raiz = 0
            pilha = [(raiz, iter(sorted(self.viz[raiz], key=str)))]
            while pilha:
                v, it = pilha[-1]
                avancou = False
                for w in it:
                    if w not in disc:
                        pai[w] = v
                        disc[w] = low[w] = tempo
                        tempo += 1
                        if v == raiz:
                            filhos_raiz += 1
                        pilha.append((w, iter(sorted(self.viz[w], key=str))))
                        avancou = True
                        break
                    elif w != pai[v]:
                        low[v] = min(low[v], disc[w])
                if not avancou:
                    pilha.pop()
                    if pilha:
                        u = pilha[-1][0]
                        low[u] = min(low[u], low[v])
                        if pai[u] is not None and low[v] >= disc[u]:
                            art.add(u)
                        if low[v] > disc[u]:
                            pontes.append((u, v))
            if filhos_raiz > 1:
                art.add(raiz)
        return art, pontes

    def rotas_independentes(self, s, t, limite=4):
        """Quantos caminhos sem casa em comum (fora a saída e a chegada) ligam s a t. Para em 'limite'."""
        if s == t:
            return limite
        cap = defaultdict(int)
        adj = defaultdict(set)

        def add(a, b, c):
            cap[(a, b)] += c
            adj[a].add(b)
            adj[b].add(a)

        inf = limite + 1
        for v in self.passaveis:
            add((v, 0), (v, 1), inf if v in (s, t) else 1)
            for w, _ in self.mov[v]:
                add((v, 1), (w, 0), 1)
        fonte, sumidouro = (s, 0), (t, 1)
        fluxo = 0
        while fluxo < limite:
            ant = {fonte: None}
            fila = deque([fonte])
            while fila and sumidouro not in ant:
                x = fila.popleft()
                for y in adj[x]:
                    if y not in ant and cap[(x, y)] > 0:
                        ant[y] = x
                        fila.append(y)
            if sumidouro not in ant:
                break
            y = sumidouro
            while ant[y] is not None:
                x = ant[y]
                cap[(x, y)] -= 1
                cap[(y, x)] += 1
                y = x
            fluxo += 1
        return fluxo

    def gargalos_entre(self, s, t, caminho):
        """Casas do caminho que, fechadas, separam s de t (todo caminho passa por elas)."""
        out = []
        for v in caminho[1:-1]:
            if t not in self.alcancaveis(s, proibidos=frozenset([v])):
                out.append(v)
        return out

    # ---- chaves e portas ----
    def resolver_chaves(self, s, t):
        """Dijkstra sobre (casa, chaves na mão). A chave não se gasta (é uma habilidade, como no ciclo de Dormans)."""
        cont = itertools.count()
        ini = (s, frozenset([self.attr[s]["chave"]]) if self.attr[s].get("chave") else frozenset())
        dist = {ini: 0}
        ant = {}
        fila = [(0, next(cont), ini)]
        fim = None
        while fila:
            dv, _, est = heapq.heappop(fila)
            if dv > dist.get(est, math.inf):
                continue
            v, chaves = est
            if v == t:
                fim = est
                break
            for w, custo in self.mov[v]:
                aw = self.attr[w]
                if aw.get("porta") and aw["porta"] not in chaves:
                    continue
                novas = chaves | {aw["chave"]} if aw.get("chave") else chaves
                e2 = (w, frozenset(novas))
                nd = dv + custo
                if nd < dist.get(e2, math.inf):
                    dist[e2] = nd
                    ant[e2] = est
                    heapq.heappush(fila, (nd, next(cont), e2))
        if fim is None:
            return None
        cam = [fim]
        while cam[-1] != ini:
            cam.append(ant[cam[-1]])
        cam = cam[::-1]
        pegou = []
        for a, b in zip(cam, cam[1:]):
            if len(b[1]) > len(a[1]):
                pegou.append(b[0])
        return {"custo": dist[fim], "caminho": [e[0] for e in cam], "chaves_pegas_em": pegou}

    # ---- linha de visão ----
    def linha(self, a, b):
        if self.tipo == "grade_hex":
            n = distancia_hex(a, b)
            if n == 0:
                return [a]
            qa, ra = oddr_para_axial(*a)
            qb, rb = oddr_para_axial(*b)
            # cubo (q, r, s) com um empurrão minúsculo para não cair em cima da aresta
            ca = (qa + 1e-6, ra + 2e-6, -qa - ra - 3e-6)
            cb = (qb + 1e-6, rb + 2e-6, -qb - rb - 3e-6)
            out = []
            for i in range(n + 1):
                t = i / n
                x, y, z = (ca[k] + (cb[k] - ca[k]) * t for k in range(3))
                rx, ry, rz = round(x), round(y), round(z)
                dx, dy, dz = abs(rx - x), abs(ry - y), abs(rz - z)
                if dx > dy and dx > dz:
                    rx = -ry - rz
                elif dy > dz:
                    ry = -rx - rz
                out.append(axial_para_oddr(rx, ry))
            return out
        # grade quadrada: percorre as casas do centro de a ao centro de b (Red Blob, "walk_grid");
        # se a linha passa exatamente na quina, anda na diagonal (quina sozinha não tapa a visão)
        (x0, y0), (x1, y1) = a, b
        dx, dy = x1 - x0, y1 - y0
        nx, ny = abs(dx), abs(dy)
        sx = 1 if dx > 0 else -1
        sy = 1 if dy > 0 else -1
        x, y, ix, iy = x0, y0, 0, 0
        out = [(x, y)]
        while ix < nx or iy < ny:
            esq = (1 + 2 * ix) * ny
            dir_ = (1 + 2 * iy) * nx
            if esq == dir_:
                x += sx
                y += sy
                ix += 1
                iy += 1
            elif esq < dir_:
                x += sx
                ix += 1
            else:
                y += sy
                iy += 1
            out.append((x, y))
        return out

    def ve(self, a, b):
        for v in self.linha(a, b)[1:-1]:
            at = self.attr.get(v)
            if at is None or at["bloqueia_visao"]:
                return False
        return True

    def distancia_reta(self, a, b):
        if self.tipo == "grade_hex":
            return distancia_hex(a, b)
        return max(abs(a[0] - b[0]), abs(a[1] - b[1])) if self.movimento == 8 else abs(a[0] - b[0]) + abs(a[1] - b[1])


# ----------------------------------------------------------------------------------------------
# Análise do mapa
# ----------------------------------------------------------------------------------------------

def analisar_mapa(d):
    m = Mapa(d)
    r = {"nome": m.nome, "tipo": m.tipo}
    if m.tipo != "grafo":
        r["tamanho"] = f"{m.largura} x {m.altura}"
        r["movimento"] = m.movimento
    r["casas_passaveis"] = len(m.passaveis)
    r["inicios"] = {f"jogador {m.attr[s]['jogador']}": nome_casa(s) for s in m.inicios}
    r["objetivos"] = [nome_casa(o) for o in m.objetivos]
    r["recursos"] = [nome_casa(x) for x in m.recursos]
    avisos = []

    jogadores = [m.attr[s]["jogador"] for s in m.inicios]
    if len(set(jogadores)) != len(jogadores):
        avisos.append("há dois inícios com o mesmo número de jogador")

    # conexão
    comps = m.componentes()
    alcance_total = set()
    dist_de = {}
    ant_de = {}
    for s in m.inicios:
        dist_de[s], ant_de[s] = m.dijkstra(s)
        alcance_total |= set(dist_de[s])
    sem_acesso = [n for n in m.passaveis if m.inicios and n not in alcance_total]
    r["conexao"] = {
        "pedacos": len(comps),
        "casas_sem_acesso": len(sem_acesso),
        "exemplo_sem_acesso": [nome_casa(n) for n in sorted(sem_acesso, key=str)[:6]],
    }
    if sem_acesso:
        avisos.append(f"{len(sem_acesso)} casa(s) que ninguém alcança a partir dos inícios")
    for s in m.inicios:
        for o in m.objetivos + m.recursos:
            if o not in dist_de[s]:
                avisos.append(f"jogador {m.attr[s]['jogador']} não chega em {nome_casa(o)}")

    # gargalos e becos
    grande = len(m.passaveis) > 20000
    art, pontes = (set(), []) if grande else m.pontos_de_articulacao()
    r["gargalos"] = {"casas_que_partem_o_mapa": len(art)}
    if m.tipo == "grafo":
        r["gargalos"]["ligacoes_que_partem_o_mapa"] = [f"{nome_casa(u)}-{nome_casa(v)}" for u, v in pontes]
        arestas = sum(len(v) for v in m.viz.values()) // 2
        r["voltas_independentes"] = arestas - len(m.passaveis) + len(comps)
    becos = []
    for n in m.passaveis:
        if len(m.viz[n]) == 1:
            corredor = [n]
            atual, anterior = n, None
            while True:
                prox = [w for w in m.viz[atual] if w != anterior]
                if len(prox) != 1:
                    break
                anterior, atual = atual, prox[0]
                if len(m.viz[atual]) != 2 or m.attr[atual].get("tipo"):
                    break
                corredor.append(atual)
            tem_algo = any(m.attr[x].get("tipo") for x in corredor)
            becos.append({"fundo": nome_casa(n), "comprimento": len(corredor), "tem_algo": tem_algo})
    r["becos"] = {
        "total": len(becos),
        "vazios": sum(1 for b in becos if not b["tem_algo"]),
        "lista": becos[:12],
    }
    if any(not b["tem_algo"] for b in becos):
        avisos.append("beco sem nada no fundo: ponha uma recompensa, um atalho ou feche")

    # jogo de um jogador (fase) ou de vários (mapa de disputa)
    if len(m.inicios) == 1 and m.objetivos:
        s = m.inicios[0]
        dist, ant = dist_de[s], ant_de[s]
        alvo = min(m.objetivos, key=lambda o: dist.get(o, math.inf))
        cam = m.caminho(ant, s, alvo)
        alcancaveis = len(dist)
        rf = {
            "do_inicio_ao_objetivo": fmt(float(dist.get(alvo, math.inf))),
            "objetivo": nome_casa(alvo),
            "casas_no_caminho": len(cam),
            "parte_do_mapa_no_caminho": pct(len(cam) / alcancaveis, 0) if alcancaveis else "0%",
            "caminho": [nome_casa(x) for x in cam],
        }
        if m.objetivos and len(m.objetivos) > 1:
            rf["distancia_a_cada_objetivo"] = {nome_casa(o): fmt(float(dist.get(o, math.inf))) for o in m.objetivos}
        if cam:
            rotas = m.rotas_independentes(s, alvo)
            rf["rotas_independentes"] = rotas if rotas < 4 else "4 ou mais"
            if rotas == 1 and len(m.passaveis) * len(cam) <= 5_000_000:
                rf["gargalos_no_caminho"] = [nome_casa(x) for x in m.gargalos_entre(s, alvo, cam)]
        tempo = d.get("tempo")
        if tempo and cam:
            seg = dist[alvo] * float(tempo.get("unidades_por_casa", 1)) / float(tempo["velocidade"])
            rf["tempo_estimado_s"] = round(seg, 1)
        r["fase"] = rf
    elif len(m.inicios) >= 2:
        r["equilibrio"] = equilibrio(m, dist_de, d)
        for k, v in r["equilibrio"].pop("_avisos").items():
            avisos.append(v)

    # chaves e portas
    tem_portas = any(m.attr[n].get("porta") for n in m.passaveis)
    if tem_portas and m.inicios and m.objetivos:
        cp = []
        for s in m.inicios:
            for o in m.objetivos:
                res = m.resolver_chaves(s, o)
                direto = dist_de[s].get(o, math.inf)
                if res is None:
                    cp.append({"de": f"jogador {m.attr[s]['jogador']}", "ate": nome_casa(o), "da_para_terminar": False})
                    avisos.append(f"jogador {m.attr[s]['jogador']} não termina: chave atrás da própria porta "
                                  f"ou porta sem chave (caminho para {nome_casa(o)})")
                else:
                    cp.append({
                        "de": f"jogador {m.attr[s]['jogador']}", "ate": nome_casa(o), "da_para_terminar": True,
                        "custo_com_chaves": fmt(float(res["custo"])),
                        "custo_com_portas_abertas": fmt(float(direto)),
                        "desvio_pela_chave": fmt(float(res["custo"] - direto)),
                        "chaves_pegas_em": [nome_casa(x) for x in res["chaves_pegas_em"]],
                    })
                    tempo = d.get("tempo")
                    if tempo:
                        cp[-1]["tempo_com_chaves_s"] = round(res["custo"] * float(tempo.get("unidades_por_casa", 1))
                                                             / float(tempo["velocidade"]), 1)
        r["chaves_e_portas"] = cp

    # linha de visão
    vis = d.get("visao")
    if vis and m.tipo != "grafo" and m.inicios:
        alcance = vis.get("alcance") if isinstance(vis, dict) else None
        if len(m.passaveis) > 20000:
            r["visao"] = "mapa grande demais para a linha de visão (mais de 20 mil casas)"
        else:
            rv = {}
            for s in m.inicios:
                vistas = 0
                total = 0
                for n in m.passaveis:
                    if n == s:
                        continue
                    if alcance and m.distancia_reta(s, n) > alcance:
                        continue
                    total += 1
                    if m.ve(s, n):
                        vistas += 1
                outros = [f"jogador {m.attr[o]['jogador']}" for o in m.inicios if o != s and m.ve(s, o)
                          and (not alcance or m.distancia_reta(s, o) <= alcance)]
                objs = [nome_casa(o) for o in m.objetivos if m.ve(s, o)
                        and (not alcance or m.distancia_reta(s, o) <= alcance)]
                rv[f"jogador {m.attr[s]['jogador']}"] = {
                    "casas_que_ve": vistas,
                    "parte_que_ve": pct(vistas / total, 0) if total else "0%",
                    "ve_o_inicio_de": outros,
                    "ve_o_objetivo": objs,
                }
            r["visao"] = rv
            if len(m.inicios) >= 2 and any(v["ve_o_inicio_de"] for v in rv.values()):
                avisos.append("um início vê outro início: risco de ataque logo ao nascer")
            if len(m.inicios) == 1 and m.objetivos and not list(rv.values())[0]["ve_o_objetivo"]:
                avisos.append("do início não se vê o objetivo: dê um ponto de referência alto (marco visual)")

    r["avisos"] = avisos
    return r, m


def equilibrio(m, dist_de, d):
    tol = float(d.get("tolerancia", 0))
    k = int(d.get("recursos_perto", 3))
    avisos = {}
    linhas = {}
    # território: casa de quem chega primeiro; empate fica neutro
    dono = {}
    for n in m.passaveis:
        melhor, quem, empate = math.inf, None, False
        for s in m.inicios:
            dv = dist_de[s].get(n, math.inf)
            if dv < melhor:
                melhor, quem, empate = dv, s, False
            elif dv == melhor and dv < math.inf:
                empate = True
        if quem is None:
            continue
        dono[n] = None if empate else quem
    total = len(dono)
    neutras = sum(1 for v in dono.values() if v is None)
    for s in m.inicios:
        j = f"jogador {m.attr[s]['jogador']}"
        dist = dist_de[s]
        terr = sum(1 for v in dono.values() if v == s)
        rec_terr = sum(1 for x in m.recursos if dono.get(x) == s)
        obj = min((dist.get(o, math.inf) for o in m.objetivos), default=None)
        rec = sorted(dist.get(x, math.inf) for x in m.recursos)[:k]
        outros = [dist.get(o, math.inf) for o in m.inicios if o != s]
        linhas[j] = {
            "territorio": terr,
            "parte_do_territorio": pct(terr / total, 0) if total else "0%",
            "recursos_no_territorio": rec_terr,
            "objetivo_mais_perto": None if obj is None else fmt(float(obj)),
            f"soma_ate_os_{len(rec)}_recursos_mais_perto": fmt(float(sum(rec))) if rec else None,
            "inicio_rival_mais_perto": fmt(float(min(outros))) if outros else None,
        }
    # diferenças
    dif = {}
    chaves = [c for c in next(iter(linhas.values())).keys() if c != "parte_do_territorio"]
    for c in chaves:
        vals = []
        for j in linhas:
            v = linhas[j][c]
            if v is None:
                continue
            vals.append(float(str(v).replace(",", ".")) if v != "sem caminho" else math.inf)
        if not vals:
            continue
        spread = max(vals) - min(vals)
        dif[c] = {"maior_menos_menor": fmt(float(spread)),
                  "situacao": "igual" if spread <= tol else "diferente"}
        if spread > tol:
            avisos[c] = (f"diferença entre jogadores em '{rotulo(c)}': {fmt(float(spread))} "
                         "(declare a assimetria e a compensação, ou acerte o mapa)")
    rotas = {}
    if len(m.passaveis) <= 20000:
        for a, b in itertools.combinations(m.inicios, 2):
            x = m.rotas_independentes(a, b)
            rotas[f"jogador {m.attr[a]['jogador']} x jogador {m.attr[b]['jogador']}"] = x if x < 4 else "4 ou mais"
    return {"por_jogador": linhas, "casas_neutras": neutras, "diferencas": dif,
            "rotas_entre_inicios": rotas, "tolerancia": fmt(tol), "_avisos": avisos}


# ----------------------------------------------------------------------------------------------
# Ritmo (beat chart): picos, descansos, onde entra cada mecânica
# ----------------------------------------------------------------------------------------------

def analisar_ritmo(d):
    batidas = d["batidas"]
    pico = d.get("pico", 4)
    descanso = d.get("descanso", 2)
    janela = d.get("janela", 2)
    intro = d.get("intro_maxima", 2)
    n = len(batidas)
    I = [int(b["intensidade"]) for b in batidas]
    problemas, avisos = [], []
    for i, v in enumerate(I):
        if v >= pico:
            depois = I[i + 1:i + 1 + janela]
            if not depois:
                avisos.append(f"o pico da batida {i + 1} fecha a fase sem um momento de conclusão "
                              "(recompensa, saída, respiro)")
            elif min(depois) > descanso:
                problemas.append(f"pico na batida {i + 1} sem descanso nas {janela} seguintes")
    maior = max(I)
    ultimo_maior = max(i for i, v in enumerate(I) if v == maior)
    if ultimo_maior < (2 * n) // 3:
        problemas.append(f"o maior pico (batida {ultimo_maior + 1}) não está no último terço")
    mecs = {}
    for i, b in enumerate(batidas):
        for mec in ([b["nova"]] if isinstance(b.get("nova"), str) else b.get("nova", []) or []):
            if I[i] > intro:
                problemas.append(f"'{mec}' entra na batida {i + 1} com intensidade {I[i]} (apresente com calma, até {intro})")
            mecs[mec] = {"entra": i + 1, "desenvolve": [], "vira": []}
    for i, b in enumerate(batidas):
        for mec in b.get("usa", []) or []:
            if mec in mecs and i + 1 > mecs[mec]["entra"]:
                (mecs[mec]["vira"] if b.get("virada") else mecs[mec]["desenvolve"]).append(i + 1)
    for mec, x in mecs.items():
        if not x["desenvolve"] and not x["vira"]:
            avisos.append(f"'{mec}' é apresentada e não volta mais")
        elif not x["vira"]:
            avisos.append(f"'{mec}' não tem virada (o 'ten' do kishōtenketsu): use-a de um jeito novo antes de fechar")
    xs = list(range(n))
    mx, my = sum(xs) / n, sum(I) / n
    den = sum((x - mx) ** 2 for x in xs) or 1
    incl = sum((x - mx) * (y - my) for x, y in zip(xs, I)) / den
    tendencia = "sobe" if incl > 0.05 else ("desce" if incl < -0.05 else "estável")
    grafico = []
    for nivel in range(max(5, maior), 0, -1):
        grafico.append(f"{nivel} |" + "".join(" █ " if v >= nivel else "   " for v in I))
    grafico.append("  +" + "---" * n)
    grafico.append("   " + "".join(f"{i + 1:^3}" for i in range(n)))
    return {"batidas": n, "intensidades": I, "maior_pico_na_batida": ultimo_maior + 1,
            "tendencia": tendencia, "inclinacao_por_batida": round(incl, 2),
            "mecanicas": mecs, "problemas": problemas, "avisos": avisos, "grafico": grafico}


# ----------------------------------------------------------------------------------------------
# Baralho: chance de ver a carta a tempo (hipergeométrica) e carta semeada numa pilha
# ----------------------------------------------------------------------------------------------

def hiper_ao_menos(N, K, n, m):
    if n > N or K > N:
        raise ErroMapa("baralho: compras ou cartas do tipo maiores que o baralho")
    total = math.comb(N, n)
    return sum(math.comb(K, k) * math.comb(N - K, n - k) for k in range(m, min(K, n) + 1)) / total


def analisar_baralho(d):
    N = int(d["cartas"])
    out = {"cartas": N, "consultas": [], "semeadas": []}
    for c in d.get("consultas", []):
        K, n, m = int(c["do_tipo"]), int(c["compradas"]), int(c.get("minimo", 1))
        p = hiper_ao_menos(N, K, n, m)
        out["consultas"].append({
            "nome": c.get("nome", ""), "do_tipo": K, "compradas": n, "minimo": m,
            "chance": pct(p, 1), "valor": round(p, 4),
            "primeira_aparece_em_media_na_compra": fmt(round((N + 1) / (K + 1), 1)) if K else None,
        })
    for s in d.get("semeadas", []):
        pilhas = [int(x) for x in s["pilhas"]]
        if sum(pilhas) != N:
            raise ErroMapa(f"baralho: as pilhas somam {sum(pilhas)}, mas o baralho tem {N}")
        i = int(s["na_pilha"]) - 1
        ini = sum(pilhas[:i])
        tam = pilhas[i]
        item = {"nome": s.get("nome", ""), "aparece_entre_as_compras": f"{ini + 1} e {ini + tam}"}
        if "ate_a_compra" in s:
            k = int(s["ate_a_compra"])
            p = min(1.0, max(0.0, (k - ini) / tam))
            item["chance_ate_a_compra"] = {"compra": k, "chance": pct(p, 1)}
        out["semeadas"].append(item)
    return out


# ----------------------------------------------------------------------------------------------
# Trilha de dado (rolar e andar): onde se para mais, quantos turnos dura
# ----------------------------------------------------------------------------------------------

def distribuicao_dado(dado):
    if isinstance(dado, list):
        faces = [int(x) for x in dado]
        dist = defaultdict(float)
        for f in faces:
            dist[f] += 1 / len(faces)
        return dict(dist)
    s = str(dado).lower().replace(" ", "")
    if "d" not in s:
        raise ErroMapa(f"dado '{dado}' não entendido (use '1d6', '2d6' ou a lista de faces)")
    q, lados = s.split("d")
    q = int(q or 1)
    lados = int(lados)
    dist = {0: 1.0}
    for _ in range(q):
        nova = defaultdict(float)
        for soma, p in dist.items():
            for f in range(1, lados + 1):
                nova[soma + f] += p / lados
        dist = dict(nova)
    return dist


def analisar_trilha(d):
    dado = distribuicao_dado(d.get("dado", "1d6"))
    atalhos = {int(k): int(v) for k, v in (d.get("atalhos") or {}).items()}
    avisos = []
    for a, b in atalhos.items():
        if b in atalhos:
            avisos.append(f"o atalho da casa {a} cai na casa {b}, que também é atalho (o script não encadeia)")
    if d.get("circular"):
        n = int(d["casas"])
        T = [defaultdict(float) for _ in range(n)]
        for i in range(n):
            for passo, p in dado.items():
                j = (i + passo) % n
                j = atalhos.get(j, j) % n
                T[i][j] += p
        pi = [1.0 / n] * n
        for _ in range(5000):
            novo = [0.0] * n
            for i in range(n):
                if pi[i]:
                    for j, p in T[i].items():
                        novo[j] += pi[i] * p
            dif = sum(abs(a - b) for a, b in zip(novo, pi))
            pi = novo
            if dif < 1e-12:
                break
        media = 1.0 / n
        ordem = sorted(range(n), key=lambda i: -pi[i])
        return {"casas": n, "circular": True,
                "mais_paradas": [{"casa": i, "frequencia": pct(pi[i], 1), "vezes_a_media": round(pi[i] / media, 2)}
                                 for i in ordem[:5]],
                "menos_paradas": [{"casa": i, "frequencia": pct(pi[i], 1), "vezes_a_media": round(pi[i] / media, 2)}
                                  for i in ordem[-5:][::-1]],
                "avisos": avisos}
    fim = int(d["fim"])
    exato = d.get("exato", "nao")   # "nao" (passou, chegou), "fica" (passou, não anda), "volta" (volta o que sobrou)
    estado = defaultdict(float)
    estado[int(d.get("comeca_em", 0))] = 1.0
    visitas = defaultdict(float)
    termino = []           # P(terminou exatamente no turno t)
    for t in range(1, 5001):
        novo = defaultdict(float)
        acabou = 0.0
        for pos, p in estado.items():
            for passo, q in dado.items():
                j = pos + passo
                if j > fim:
                    if exato == "fica":
                        j = pos
                    elif exato == "volta":
                        j = fim - (j - fim)
                    else:
                        j = fim
                j = atalhos.get(j, j)
                if j >= fim:
                    acabou += p * q
                else:
                    novo[j] += p * q
                    visitas[j] += p * q
        termino.append(acabou)
        estado = novo
        if sum(estado.values()) < 1e-10:
            break
    acum = list(itertools.accumulate(termino))
    esperado = sum(1 - a for a in acum[:-1]) + 1 if acum else 0

    def quantil(qv):
        for i, a in enumerate(acum):
            if a >= qv - 1e-12:
                return i + 1
        return None

    out = {"fim": fim, "circular": False, "turnos_em_media": round(esperado, 1),
           "menor_numero_de_turnos": next(i + 1 for i, x in enumerate(termino) if x > 0),
           "metade_termina_ate_o_turno": quantil(0.5), "9_em_10_terminam_ate_o_turno": quantil(0.9)}
    jog = d.get("jogadores")
    if jog:
        seg = d.get("segundos_por_turno")
        partidas = {}
        for k in jog:
            # a partida acaba quando o primeiro chega: E[min de k corridas] = soma de P(T > t)^k
            rodadas = sum((1 - a) ** k for a in acum[:-1]) + 1
            item = {"rodadas_em_media": round(rodadas, 1)}
            if seg:
                item["minutos_em_media"] = round(rodadas * k * float(seg) / 60, 1)
            partidas[f"{k} jogadores"] = item
        out["partida_ate_o_primeiro_chegar"] = partidas
    casas = range(1, fim)
    nunca = [c for c in casas if visitas.get(c, 0) < 1e-12 and c not in atalhos]
    ordem = sorted((c for c in casas if c not in atalhos), key=lambda c: -visitas.get(c, 0))
    out["mais_paradas"] = [{"casa": c, "vezes_em_media": round(visitas[c], 2)} for c in ordem[:5]]
    if nunca:
        out["casas_onde_ninguem_para"] = nunca
        avisos.append(f"casas onde ninguém para: {', '.join(map(str, nunca))} (não ponha evento nelas)")
    out["avisos"] = avisos
    return out


# ----------------------------------------------------------------------------------------------
# Pulo: até onde o personagem alcança (jogo digital)
# ----------------------------------------------------------------------------------------------

PRESETS_PULO = {
    # gravidade [OFICIAL] create.roblox.com/docs/physics/units; altura e velocidade [SECUNDÁRIA]: conferir no Studio
    "roblox": {"gravidade": 196.2, "altura_pulo": 7.2, "velocidade": 16, "unidade": "stud"},
}


def analisar_pulo(d):
    base = dict(PRESETS_PULO.get(d.get("preset", ""), {}))
    base.update({k: v for k, v in d.items() if k != "preset"})
    g = float(base["gravidade"])
    if "altura_pulo" in base:
        h = float(base["altura_pulo"])
        v0 = math.sqrt(2 * g * h)
    else:
        v0 = float(base["velocidade_pulo"])
        h = v0 * v0 / (2 * g)
    vx = float(base["velocidade"])
    un = base.get("unidade", "unidade")
    faixas = base.get("faixas", {"facil": 0.60, "medio": 0.80, "dificil": 0.95})
    t_ar = 2 * v0 / g
    out = {"unidade": un, "altura_maxima": round(h, 2), "velocidade_inicial_do_pulo": round(v0, 2),
           "tempo_no_ar_s": round(t_ar, 4), "alcance_no_plano": round(vx * t_ar, 2), "vaos": []}
    for vao in base.get("vaos", []):
        dist = float(vao["distancia"])
        dy = float(vao.get("desnivel", 0))
        if dy > h:
            alc, razao, faixa = 0.0, math.inf, "impossível (mais alto que o pulo)"
        else:
            t = (v0 + math.sqrt(v0 * v0 - 2 * g * dy)) / g
            alc = vx * t
            razao = dist / alc if alc else math.inf
            if razao <= faixas["facil"]:
                faixa = "fácil"
            elif razao <= faixas["medio"]:
                faixa = "médio"
            elif razao <= faixas["dificil"]:
                faixa = "difícil"
            elif razao <= 1:
                faixa = "no limite (evite)"
            else:
                faixa = "impossível"
        out["vaos"].append({"nome": vao.get("nome", ""), "distancia": dist, "desnivel": dy,
                            "alcance": round(alc, 2), "uso_do_alcance": pct(razao, 0) if razao != math.inf else "-",
                            "faixa": faixa})
    return out


# ----------------------------------------------------------------------------------------------
# Playtest: vitórias por lugar à mesa, com o intervalo de Wilson
# ----------------------------------------------------------------------------------------------

def wilson(x, n, z=1.96):
    if n == 0:
        return (0.0, 1.0)
    p = x / n
    den = 1 + z * z / n
    centro = (p + z * z / (2 * n)) / den
    margem = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return (max(0.0, centro - margem), min(1.0, centro + margem))


def analisar_playtest(d):
    """Com 'vitorias' e 'partidas': lê o resultado. Só com 'lugares': planeja quantas partidas jogar."""
    vit = d.get("vitorias") or {}
    n = int(d.get("partidas", 0))
    lugares = len(vit) or int(d.get("lugares", 0))
    if not lugares:
        raise ErroMapa("playtest: informe 'vitorias' e 'partidas', ou só 'lugares' para planejar")
    justo = 1 / lugares
    z = float(d.get("z", 1.96))
    out = {"partidas": n, "lugares": lugares, "chance_justa": pct(justo, 1), "por_lugar": {}, "avisos": []}
    if sum(int(v) for v in vit.values()) > n:
        out["avisos"].append("há mais vitórias que partidas (conte empate à parte)")
    for lugar, x in vit.items():
        a, b = wilson(int(x), n, z)
        if b < justo:
            leitura = "ganha menos que o justo (os dados já mostram)"
        elif a > justo:
            leitura = "ganha mais que o justo (os dados já mostram)"
        else:
            leitura = "sem diferença clara ainda"
        out["por_lugar"][lugar] = {"vitorias": int(x), "taxa": pct(int(x) / n, 0) if n else "-",
                                   "intervalo_95": f"{pct(a, 1)} a {pct(b, 1)}", "leitura": leitura}
    margem = float(d.get("margem", 0.10))
    precisa = math.ceil(z * z * justo * (1 - justo) / (margem * margem))
    out["partidas_para_margem"] = {"margem": pct(margem, 0), "partidas": precisa}
    prev = d.get("partidas_previstas") or []
    if prev:
        # quanto o resultado de cada lugar pode variar com essa quantidade de partidas (aproximação normal)
        out["margem_com_partidas_previstas"] = {
            str(k): "±" + str(round(100 * z * math.sqrt(justo * (1 - justo) / int(k)))) + " pontos" for k in prev}
    return out


# ----------------------------------------------------------------------------------------------
# Desenho (SVG): forma e rótulo em cada casa, nunca só cor (XAG 103)
# ----------------------------------------------------------------------------------------------

CORES = {
    "parede": "#3A4250", "fora": None, "chao": "#F4EFE6", "lento": "#E6D3A8", "dificil": "#C9A36B",
    "agua": "#BFE3F5", "mata": "#B9DDBF", "inicio": "#FFFFFF", "recurso": "#FFF3C4",
    "objetivo": "#FFD8D2", "chave": "#E9DDFB", "porta": "#D7CBEF",
}


def _classe(a):
    if a["fora"]:
        return "fora"
    t = a.get("tipo")
    if t in ("inicio", "recurso", "objetivo", "chave", "porta"):
        return t
    if a["bloqueia"]:
        return "agua" if not a["bloqueia_visao"] else "parede"
    if a["bloqueia_visao"]:
        return "mata"
    if a["custo"] >= 3:
        return "dificil"
    if a["custo"] >= 2:
        return "lento"
    return "chao"


def _esc(s):
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def desenhar_svg(m, rel):
    destaque = set()
    gargalos = set()
    if "fase" in rel:
        destaque = set(rel["fase"].get("caminho", []))
        gargalos = set(rel["fase"].get("gargalos_no_caminho", []))
    partes = []
    if m.tipo == "grafo":
        nos = list(m.attr)
        if len(m.pos) == len(nos):
            xs = [p[0] for p in m.pos.values()]
            ys = [p[1] for p in m.pos.values()]
            span = max(max(xs) - min(xs), max(ys) - min(ys)) or 1
            P = {n: (60 + (m.pos[n][0] - min(xs)) / span * 480, 60 + (m.pos[n][1] - min(ys)) / span * 480) for n in nos}
        else:
            P = {n: (300 + 240 * math.cos(2 * math.pi * i / len(nos)), 300 + 240 * math.sin(2 * math.pi * i / len(nos)))
                 for i, n in enumerate(nos)}
        W = H = 600
        partes.append('<defs><marker id="seta" viewBox="0 0 10 10" refX="10" refY="5" markerWidth="7" markerHeight="7" '
                      'orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#555"/></marker></defs>')
        feitos = set()
        for u in nos:
            for v, custo in m.mov[u]:
                ida_e_volta = any(w == u for w, _ in m.mov[v])
                chave = frozenset((u, v)) if ida_e_volta else (u, v)
                if chave in feitos:
                    continue
                feitos.add(chave)
                (x1, y1), (x2, y2) = P[u], P[v]
                if not ida_e_volta:
                    dx, dy = x2 - x1, y2 - y1
                    L = math.hypot(dx, dy) or 1
                    x2, y2 = x2 - dx / L * 22, y2 - dy / L * 22
                seta = '' if ida_e_volta else ' marker-end="url(#seta)"'
                partes.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#555" stroke-width="2"{seta}/>')
                if custo != 1:
                    partes.append(f'<text x="{(x1 + x2) / 2:.1f}" y="{(y1 + y2) / 2 - 4:.1f}" font-size="12" '
                                  f'text-anchor="middle" fill="#222">{fmt(float(custo))}</text>')
        for n in nos:
            x, y = P[n]
            a = m.attr[n]
            cls = _classe(a)
            forma = (f'<rect x="{x - 18:.1f}" y="{y - 18:.1f}" width="36" height="36" rx="4"'
                     if cls in ("objetivo", "porta") else f'<circle cx="{x:.1f}" cy="{y:.1f}" r="18"')
            partes.append(f'{forma} fill="{CORES.get(cls) or "#fff"}" stroke="#222" stroke-width="2"/>')
            partes.append(f'<text x="{x:.1f}" y="{y + 4:.1f}" font-size="11" text-anchor="middle" fill="#111">{_esc(n)}</text>')
        corpo = "\n".join(partes)
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
                f'font-family="sans-serif"><rect width="100%" height="100%" fill="#fff"/>\n{corpo}\n</svg>\n')

    hexa = m.tipo == "grade_hex"
    tam = 36
    marg = 30

    def centro(no):
        c, l = no
        if hexa:
            w = math.sqrt(3) * tam / 2
            return (marg + w + w * 2 * c + (w if l & 1 else 0), marg + tam + l * tam * 1.5)
        return (marg + c * tam + tam / 2, marg + l * tam + tam / 2)

    if hexa:
        W = marg * 2 + math.sqrt(3) * tam / 2 * (2 * m.largura + 1)
        H = marg * 2 + tam * (1.5 * m.altura + 0.5)
    else:
        W = marg * 2 + m.largura * tam
        H = marg * 2 + m.altura * tam
    itens = {}
    for a in m.attr.values():
        if a["fora"]:
            continue
        cls = _classe(a)
        k = (cls, "1-9", "início do jogador") if cls == "inicio" else (cls, a["simbolo"], a["nome"])
        itens[k] = itens.get(k, 0) + 1
    leg_y = H
    H += 22 * len(itens) + (40 if destaque else 16)
    partes.append('<defs><pattern id="hach" width="8" height="8" patternUnits="userSpaceOnUse" '
                  'patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="8" stroke="#fff" '
                  'stroke-opacity="0.35" stroke-width="3"/></pattern></defs>')
    for no, a in sorted(m.attr.items()):
        if a["fora"]:
            continue
        cls = _classe(a)
        x, y = centro(no)
        if hexa:
            pts = " ".join(f"{x + tam * math.cos(math.radians(60 * i - 30)):.1f},"
                           f"{y + tam * math.sin(math.radians(60 * i - 30)):.1f}" for i in range(6))
            forma = f'<polygon points="{pts}"'
        else:
            forma = f'<rect x="{x - tam / 2:.1f}" y="{y - tam / 2:.1f}" width="{tam}" height="{tam}"'
        partes.append(f'{forma} fill="{CORES[cls]}" stroke="#8A8F98" stroke-width="1"/>')
        if cls == "parede":
            partes.append(f'{forma} fill="url(#hach)" stroke="none"/>')
        rot = a["simbolo"] if cls not in ("chao",) else ""
        if rot and rot.strip():
            cor_txt = "#fff" if cls == "parede" else "#111"
            peso = "700" if cls in ("inicio", "objetivo", "recurso", "chave", "porta") else "400"
            if cls == "inicio":
                partes.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{tam * 0.36:.1f}" fill="none" stroke="#111" stroke-width="2"/>')
            if cls == "recurso":
                r_ = tam * 0.36
                partes.append(f'<polygon points="{x:.1f},{y - r_:.1f} {x + r_:.1f},{y:.1f} {x:.1f},{y + r_:.1f} {x - r_:.1f},{y:.1f}" '
                              'fill="none" stroke="#111" stroke-width="2"/>')
            if cls == "objetivo":
                r_ = tam * 0.38
                pts = " ".join(f"{x + (r_ if i % 2 == 0 else r_ * 0.45) * math.cos(math.radians(-90 + 36 * i)):.1f},"
                               f"{y + (r_ if i % 2 == 0 else r_ * 0.45) * math.sin(math.radians(-90 + 36 * i)):.1f}" for i in range(10))
                partes.append(f'<polygon points="{pts}" fill="none" stroke="#111" stroke-width="1.5"/>')
            partes.append(f'<text x="{x:.1f}" y="{y + 5:.1f}" font-size="14" font-weight="{peso}" '
                          f'text-anchor="middle" fill="{cor_txt}">{_esc(rot)}</text>')
        nome = nome_casa(no)
        if nome in gargalos:
            partes.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{tam * 0.46:.1f}" fill="none" stroke="#B42318" '
                          'stroke-width="3" stroke-dasharray="5 3"/>')
            partes.append(f'<text x="{x + tam * 0.32:.1f}" y="{y - tam * 0.2:.1f}" font-size="12" font-weight="700" fill="#B42318">!</text>')
        if hexa:
            partes.append(f'<text x="{x:.1f}" y="{y + tam * 0.62:.1f}" font-size="8" text-anchor="middle" fill="#555">{nome}</text>')
    if destaque:
        cam = rel["fase"]["caminho"]
        mapa_nome = {nome_casa(n): n for n in m.attr}
        pts = " ".join(f"{centro(mapa_nome[c])[0]:.1f},{centro(mapa_nome[c])[1]:.1f}" for c in cam)
        partes.append(f'<polyline points="{pts}" fill="none" stroke="#1D4ED8" stroke-width="3" '
                      'stroke-dasharray="2 6" stroke-linecap="round"/>')
    if not hexa:
        for c in range(m.largura):
            partes.append(f'<text x="{marg + c * tam + tam / 2:.1f}" y="{marg - 10}" font-size="11" '
                          f'text-anchor="middle" fill="#333">{rotulo_coluna(c)}</text>')
        for l in range(m.altura):
            partes.append(f'<text x="{marg - 8}" y="{marg + l * tam + tam / 2 + 4:.1f}" font-size="11" '
                          f'text-anchor="end" fill="#333">{l + 1}</text>')
    y = leg_y + 4
    for (cls, simb, nome), qtd in sorted(itens.items(), key=lambda x: x[0][0]):
        partes.append(f'<rect x="{marg}" y="{y:.1f}" width="18" height="18" fill="{CORES[cls]}" stroke="#8A8F98"/>')
        partes.append(f'<text x="{marg + 26}" y="{y + 14:.1f}" font-size="12" fill="#111">'
                      f'{_esc(simb if simb != "." else "(vazio)")} = {_esc(nome)} ({qtd})</text>')
        y += 22
    if destaque:
        partes.append(f'<text x="{marg}" y="{y + 14:.1f}" font-size="12" fill="#1D4ED8">pontilhado azul = caminho crítico; '
                      f'círculo vermelho tracejado com ! = gargalo</text>')
    corpo = "\n".join(partes)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W:.0f} {H:.0f}" width="{W:.0f}" height="{H:.0f}" '
            f'font-family="sans-serif"><rect width="100%" height="100%" fill="#fff"/>\n{corpo}\n</svg>\n')


# ----------------------------------------------------------------------------------------------
# Relatório em texto
# ----------------------------------------------------------------------------------------------

def texto(rel):
    L = []
    if "mapa" in rel:
        r = rel["mapa"]
        casa, casas = ("lugar", "lugares") if r["tipo"] == "grafo" else ("casa", "casas")
        L.append(f"MAPA · {r['nome']} ({r['tipo']}" + (f", {r['tamanho']}, movimento {r['movimento']}" if "tamanho" in r else "") + ")")
        L.append(f"  {casas} por onde se anda: {r['casas_passaveis']}")
        L.append(f"  inícios: " + (", ".join(f"{k} em {v}" for k, v in r["inicios"].items()) or "nenhum"))
        if r["objetivos"]:
            L.append(f"  objetivos: {', '.join(r['objetivos'])}")
        if r["recursos"]:
            L.append(f"  recursos: {', '.join(r['recursos'])}")
        c = r["conexao"]
        L.append(f"  pedaços separados: {c['pedacos']}; {casas} que ninguém alcança: {c['casas_sem_acesso']}"
                 + (f" (ex.: {', '.join(c['exemplo_sem_acesso'])})" if c["casas_sem_acesso"] else ""))
        g = r["gargalos"]
        L.append(f"  {casas} que, fechados, partem o mapa: {g['casas_que_partem_o_mapa']}" if casa == "lugar" else
                 f"  casas que, fechadas, partem o mapa: {g['casas_que_partem_o_mapa']}")
        if "ligacoes_que_partem_o_mapa" in g:
            L.append(f"  ligações que, cortadas, partem o mapa: {', '.join(g['ligacoes_que_partem_o_mapa']) or 'nenhuma'}")
        if "voltas_independentes" in r:
            L.append(f"  voltas independentes (ligações - lugares + pedaços): {r['voltas_independentes']}")
        b = r["becos"]
        L.append(f"  becos sem saída: {b['total']} ({b['vazios']} sem nada no fundo)")
        if "fase" in r:
            f = r["fase"]
            L.append(f"  FASE: do início ao objetivo {f['objetivo']}: custo {f['do_inicio_ao_objetivo']}, "
                     f"{f['casas_no_caminho']} {casas} ({f['parte_do_mapa_no_caminho']} do que se alcança)")
            if "distancia_a_cada_objetivo" in f:
                L.append("    a cada objetivo: " + ", ".join(f"{k} {v}" for k, v in f["distancia_a_cada_objetivo"].items()))
            if "rotas_independentes" in f:
                L.append(f"    rotas sem {casa} em comum até o objetivo: {f['rotas_independentes']}")
            if f.get("gargalos_no_caminho"):
                L.append(f"    gargalos por onde todo caminho passa: {', '.join(f['gargalos_no_caminho'])}")
            if "tempo_estimado_s" in f:
                L.append(f"    tempo estimado andando sem parar: {fmt(f['tempo_estimado_s'])} s")
        if "equilibrio" in r:
            e = r["equilibrio"]
            L.append(f"  EQUILÍBRIO (tolerância {e['tolerancia']}; casas neutras, de empate: {e['casas_neutras']})")
            for j, v in e["por_jogador"].items():
                L.append("    " + j + ": " + "; ".join(f"{rotulo(k)} {x}" for k, x in v.items() if x is not None))
            for k, v in e["diferencas"].items():
                L.append(f"    {rotulo(k)}: {v['situacao']} (maior - menor = {v['maior_menos_menor']})")
            for k, v in e["rotas_entre_inicios"].items():
                L.append(f"    rotas sem casa em comum, {k}: {v}")
        if "chaves_e_portas" in r:
            L.append("  CHAVES E PORTAS")
            for x in r["chaves_e_portas"]:
                if x["da_para_terminar"]:
                    L.append(f"    {x['de']} até {x['ate']}: dá para terminar; custo {x['custo_com_chaves']} "
                             f"(com as portas abertas seria {x['custo_com_portas_abertas']}; desvio da chave "
                             f"{x['desvio_pela_chave']}); chave pega em {', '.join(x['chaves_pegas_em']) or '-'}"
                             + (f"; tempo andando sem parar {fmt(x['tempo_com_chaves_s'])} s" if "tempo_com_chaves_s" in x else ""))
                else:
                    L.append(f"    {x['de']} até {x['ate']}: NÃO dá para terminar")
        if "visao" in r:
            L.append("  LINHA DE VISÃO (aproximada, de centro a centro; a regra oficial do jogo de mesa é do PALAMEDES)")
            if isinstance(r["visao"], str):
                L.append("    " + r["visao"])
            else:
                for j, v in r["visao"].items():
                    L.append(f"    {j}: vê {v['casas_que_ve']} casas ({v['parte_que_ve']})"
                             + (f"; vê o início de {', '.join(v['ve_o_inicio_de'])}" if v["ve_o_inicio_de"] else "")
                             + (f"; vê o objetivo {', '.join(v['ve_o_objetivo'])}" if v["ve_o_objetivo"] else "; não vê o objetivo"))
        for a in r["avisos"]:
            L.append(f"  ! {a}")
        L.append("")
    if "ritmo" in rel:
        r = rel["ritmo"]
        L.append(f"RITMO · {r['batidas']} batidas; maior pico na batida {r['maior_pico_na_batida']}; tendência {r['tendencia']} "
                 f"({fmt(r['inclinacao_por_batida'])} por batida)")
        L.extend("  " + g for g in r["grafico"])
        for mec, x in r["mecanicas"].items():
            L.append(f"  '{mec}': entra na {x['entra']}; desenvolve em {x['desenvolve'] or '-'}; virada em {x['vira'] or '-'}")
        for p in r["problemas"]:
            L.append(f"  X {p}")
        for a in r["avisos"]:
            L.append(f"  ! {a}")
        L.append("")
    if "baralho" in rel:
        r = rel["baralho"]
        L.append(f"BARALHO · {r['cartas']} cartas")
        for c in r["consultas"]:
            L.append(f"  {c['nome']}: {c['chance']} de ver ao menos {c['minimo']} de {c['do_tipo']} em {c['compradas']} compras"
                     + (f"; a primeira aparece em média na compra {c['primeira_aparece_em_media_na_compra']}"
                        if c["primeira_aparece_em_media_na_compra"] else ""))
        for s in r["semeadas"]:
            L.append(f"  {s['nome']}: aparece entre as compras {s['aparece_entre_as_compras']}"
                     + (f"; até a compra {s['chance_ate_a_compra']['compra']}: {s['chance_ate_a_compra']['chance']}"
                        if "chance_ate_a_compra" in s else ""))
        L.append("")
    if "trilha" in rel:
        r = rel["trilha"]
        if r["circular"]:
            L.append(f"TRILHA CIRCULAR · {r['casas']} casas")
            L.append("  onde mais se para: " + ", ".join(f"casa {x['casa']} ({x['frequencia']}, {fmt(x['vezes_a_media'])}x a média)" for x in r["mais_paradas"]))
            L.append("  onde menos se para: " + ", ".join(f"casa {x['casa']} ({x['frequencia']})" for x in r["menos_paradas"]))
        else:
            L.append(f"TRILHA ATÉ A CASA {r['fim']}")
            L.append(f"  uma pessoa sozinha leva em média {fmt(r['turnos_em_media'])} turnos (no mínimo {r['menor_numero_de_turnos']}; "
                     f"metade termina até o turno {r['metade_termina_ate_o_turno']}; 9 em 10 até o {r['9_em_10_terminam_ate_o_turno']})")
            for k, v in r.get("partida_ate_o_primeiro_chegar", {}).items():
                L.append(f"  partida com {k}: {fmt(v['rodadas_em_media'])} rodadas em média"
                         + (f", uns {fmt(v['minutos_em_media'])} minutos" if "minutos_em_media" in v else ""))
            L.append("  onde mais se para (paradas em média por pessoa, numa corrida até o fim): "
                     + ", ".join(f"casa {x['casa']} ({fmt(x['vezes_em_media'])})" for x in r["mais_paradas"]))
        for a in r["avisos"]:
            L.append(f"  ! {a}")
        L.append("")
    if "pulo" in rel:
        r = rel["pulo"]
        u = r["unidade"]
        u = u + "s" if len(u) > 2 and not u.endswith("s") else u
        L.append(f"PULO · altura máxima {fmt(r['altura_maxima'])} {u}; {r['tempo_no_ar_s']:.2f} s no ar; ".replace(".", ",", 1)
                 + f"alcance no plano {fmt(r['alcance_no_plano'])} {u}")
        for v in r["vaos"]:
            L.append(f"  {v['nome']}: vão de {fmt(v['distancia'])} {u}, desnível {fmt(v['desnivel'])}: alcance {fmt(v['alcance'])} {u}, "
                     f"usa {v['uso_do_alcance']} -> {v['faixa']}")
        L.append("  (faixas fácil até 60%, médio até 80%, difícil até 95% do alcance: ponto de partida, calibrar no teste)")
        L.append("")
    if "playtest" in rel:
        r = rel["playtest"]
        L.append(f"PLAYTEST · {r['partidas']} partidas, {r['lugares']} lugares (justo: {r['chance_justa']} cada)"
                 if r["partidas"] else f"PLANO DE PLAYTEST · {r['lugares']} lugares (justo: {r['chance_justa']} cada)")
        for k, v in r["por_lugar"].items():
            L.append(f"  {k}: {v['vitorias']} vitórias ({v['taxa']}); intervalo de 95%: {v['intervalo_95']} -> {v['leitura']}")
        p = r["partidas_para_margem"]
        L.append(f"  para saber a taxa de cada lugar com margem de {p['margem']}: umas {p['partidas']} partidas")
        for k, v in r.get("margem_com_partidas_previstas", {}).items():
            L.append(f"  com {k} partidas, a taxa de cada lugar fica com uns {v} de folga")
        for a in r["avisos"]:
            L.append(f"  ! {a}")
        L.append("")
    return "\n".join(L).rstrip() + "\n"


def analisar(dados):
    rel = {"versao_do_script": VERSAO}
    m = None
    if "mapa" in dados:
        rel["mapa"], m = analisar_mapa(dados["mapa"])
    if "ritmo" in dados:
        rel["ritmo"] = analisar_ritmo(dados["ritmo"])
    if "baralho" in dados:
        rel["baralho"] = analisar_baralho(dados["baralho"])
    if "trilha" in dados:
        rel["trilha"] = analisar_trilha(dados["trilha"])
    if "pulo" in dados:
        rel["pulo"] = analisar_pulo(dados["pulo"])
    if "playtest" in dados:
        rel["playtest"] = analisar_playtest(dados["playtest"])
    return rel, m


# ----------------------------------------------------------------------------------------------
# Autoteste
# ----------------------------------------------------------------------------------------------

def testar():
    falhas = []
    total = [0]

    def ok(cond, msg):
        total[0] += 1
        if not cond:
            falhas.append(msg)

    # coordenadas
    ok(rotulo_coluna(0) == "A" and rotulo_coluna(25) == "Z" and rotulo_coluna(26) == "AA", "rótulo de coluna")
    for c in range(-3, 4):
        for l in range(-3, 4):
            ok(axial_para_oddr(*oddr_para_axial(c, l)) == (c, l), f"ida e volta odd-r {c},{l}")
    ok(distancia_hex((0, 0), (3, 0)) == 3, "hex: 3 casas na mesma linha")
    ok(distancia_hex((0, 0), (0, 2)) == 2, "hex: duas linhas abaixo")
    ok(distancia_hex((0, 0), (0, 1)) == 1, "hex odd-r: (0,1) fica embaixo à direita de (0,0)")
    ok(distancia_hex((0, 0), (1, 1)) == 2, "hex odd-r: (1,1) já está a 2 de (0,0)")
    ok(distancia_hex((1, 0), (0, 1)) == 1, "hex: vizinha diagonal à esquerda")

    # mapa espelhado: dois jogadores iguais
    esp = {"tipo": "grade_quadrada", "linhas": [
        "1...R",
        ".#.#.",
        "..O..",
        ".#.#.",
        "R...2"]}
    r, m = analisar_mapa(esp)
    e = r["equilibrio"]
    ok(all(v["situacao"] == "igual" for v in e["diferencas"].values()), "mapa espelhado deve dar tudo igual")
    ok(e["por_jogador"]["jogador 1"]["objetivo_mais_perto"] == "4", "distância 1 até O = 4")
    ok(e["rotas_entre_inicios"]["jogador 1 x jogador 2"] == 2, "duas rotas sem casa em comum no espelhado")

    # corredor: um gargalo só
    cor = {"tipo": "grade_quadrada", "linhas": ["1...O"]}
    r, m = analisar_mapa(cor)
    ok(r["fase"]["rotas_independentes"] == 1, "corredor: 1 rota")
    ok(r["gargalos"]["casas_que_partem_o_mapa"] == 3, "corredor de 5: 3 casas que partem o mapa")
    ok(r["fase"]["gargalos_no_caminho"] == ["B1", "C1", "D1"], "corredor: gargalos B1, C1, D1")

    # anel: duas rotas, nenhum gargalo
    anel = {"tipo": "grade_quadrada", "linhas": ["1..", ".#.", "..O"]}
    r, m = analisar_mapa(anel)
    ok(r["fase"]["rotas_independentes"] == 2, "anel: 2 rotas")
    ok(r["gargalos"]["casas_que_partem_o_mapa"] == 0, "anel: nenhum gargalo")
    ok(r["fase"]["do_inicio_ao_objetivo"] == "4", "anel: custo 4")

    # terreno lento muda o caminho
    lento = {"tipo": "grade_quadrada", "linhas": ["1:O", "..."]}
    r, m = analisar_mapa(lento)
    ok(r["fase"]["do_inicio_ao_objetivo"] == "3", "lento: contorna por baixo (custo 3) ou atravessa (2+1=3)")

    # becos
    beco = {"tipo": "grade_quadrada", "linhas": ["#.##", "1..O", "####"]}
    r, m = analisar_mapa(beco)
    ok(r["becos"]["total"] == 3 and r["becos"]["vazios"] == 1, "beco vazio em B1 (início e objetivo contam como algo)")

    # chave e porta
    cp = {"tipo": "grade_quadrada", "linhas": [
        "1.P.O",
        ".####",
        "....c"]}
    r, m = analisar_mapa(cp)
    x = r["chaves_e_portas"][0]
    ok(x["da_para_terminar"] and x["custo_com_portas_abertas"] == "4", "porta aberta: custo 4")
    ok(x["custo_com_chaves"] == "16" and x["desvio_pela_chave"] == "12", "com a chave: 6 até a chave, 6 de volta, 4 até o fim")
    ok(x["chaves_pegas_em"] == ["E3"], "chave pega em E3")
    preso = {"tipo": "grade_quadrada", "linhas": ["1P.cO"]}
    r, m = analisar_mapa(preso)
    ok(r["chaves_e_portas"][0]["da_para_terminar"] is False, "chave atrás da própria porta: não termina")

    # grafo com mão única e voltas
    g = {"tipo": "grafo", "nos": {"A": {"tipo": "inicio"}, "B": {}, "C": {}, "D": {"tipo": "objetivo"}},
         "arestas": [["A", "B"], ["B", "C"], ["C", "A"], {"de": "C", "para": "D", "custo": 2, "mao_unica": True}]}
    r, m = analisar_mapa(g)
    ok(r["voltas_independentes"] == 1, "grafo: 1 volta (A-B-C)")
    ok(r["fase"]["do_inicio_ao_objetivo"] == "3", "grafo: A-C-D custa 1+2")
    ok(r["gargalos"]["ligacoes_que_partem_o_mapa"] == ["C-D"], "grafo: C-D é ponte")
    m2 = Mapa(g)
    ok("A" not in m2.alcancaveis("D"), "mão única: de D não se volta")

    # linha de visão
    vis = {"tipo": "grade_quadrada", "linhas": ["1.#.O"], "visao": True}
    r, m = analisar_mapa(vis)
    ok(r["visao"]["jogador 1"]["ve_o_objetivo"] == [], "parede tapa a visão")
    vis2 = {"tipo": "grade_quadrada", "linhas": ["1.~.O"], "visao": True}
    r, m = analisar_mapa(vis2)
    ok(r["visao"]["jogador 1"]["ve_o_objetivo"] == ["E1"], "água deixa ver")
    m3 = Mapa({"tipo": "grade_quadrada", "linhas": ["....", "....", "...."]})
    ok(m3.linha((0, 0), (3, 2)) == m3.linha((3, 2), (0, 0))[::-1], "linha de visão simétrica")
    ok(m3.linha((0, 0), (2, 2)) == [(0, 0), (1, 1), (2, 2)], "diagonal exata passa pela quina")
    mh = Mapa({"tipo": "grade_hex", "linhas": ["1...O"]})
    ok(len(mh.linha((0, 0), (4, 0))) == 5, "linha hex com 5 casas")

    # hex: vizinhos e distância batem com o Dijkstra
    hx = {"tipo": "grade_hex", "linhas": [".....", ".....", ".....", "....."]}
    mh = Mapa(hx)
    d0, _ = mh.dijkstra((2, 1))
    ok(all(d0[n] == distancia_hex((2, 1), n) for n in mh.passaveis), "hex: Dijkstra = distância hex em campo aberto")
    ok(len(mh.mov[(2, 1)]) == 6, "hex: 6 vizinhos no meio")

    # 8 direções, sem cortar quina
    q8 = {"tipo": "grade_quadrada", "movimento": 8, "linhas": ["1#", "#O"]}
    r, m = analisar_mapa(q8)
    ok(r["fase"]["do_inicio_ao_objetivo"] == "sem caminho", "8 direções não corta quina entre duas paredes")
    q8b = {"tipo": "grade_quadrada", "movimento": 8, "linhas": ["1.", ".O"]}
    r, m = analisar_mapa(q8b)
    ok(r["fase"]["do_inicio_ao_objetivo"] == "1", "8 direções: diagonal livre custa 1")

    # ritmo
    rit = {"batidas": [
        {"intensidade": 1, "nova": "pular"}, {"intensidade": 2, "usa": ["pular"]}, {"intensidade": 4, "usa": ["pular"]},
        {"intensidade": 1}, {"intensidade": 3, "usa": ["pular"], "virada": True}, {"intensidade": 5}, {"intensidade": 1}]}
    rr = analisar_ritmo(rit)
    ok(rr["problemas"] == [] and rr["avisos"] == [], f"ritmo bom sem problemas: {rr['problemas'] + rr['avisos']}")
    ruim = {"batidas": [{"intensidade": 5, "nova": "voar"}, {"intensidade": 4}, {"intensidade": 4}, {"intensidade": 1}]}
    rr = analisar_ritmo(ruim)
    ok(len(rr["problemas"]) == 3, f"ritmo ruim: pico sem descanso, maior pico no começo, mecânica no pico: {rr['problemas']}")

    # baralho
    p = hiper_ao_menos(40, 4, 7, 1)
    ok(abs(p - (1 - math.comb(36, 7) / math.comb(40, 7))) < 1e-12, "hipergeométrica bate com 1 - C(36,7)/C(40,7)")
    ok(abs(hiper_ao_menos(10, 10, 3, 3) - 1) < 1e-12, "baralho todo do tipo: chance 1")
    b = analisar_baralho({"cartas": 30, "semeadas": [{"pilhas": [10, 10, 10], "na_pilha": 3, "ate_a_compra": 25}]})
    ok(b["semeadas"][0]["aparece_entre_as_compras"] == "21 e 30" and b["semeadas"][0]["chance_ate_a_compra"]["chance"] == "50,0%",
       "carta semeada na 3a pilha")

    # trilha
    t1 = analisar_trilha({"fim": 1, "dado": [1]})
    ok(t1["turnos_em_media"] == 1.0, "trilha de 1 casa com dado 1: 1 turno")
    t2 = analisar_trilha({"fim": 10, "dado": [1]})
    ok(t2["turnos_em_media"] == 10.0, "trilha de 10 com dado 1: 10 turnos")
    t3 = analisar_trilha({"fim": 10, "dado": [2]})
    ok(t3.get("casas_onde_ninguem_para") == [1, 3, 5, 7, 9], "dado que só dá 2 nunca para nas ímpares")
    t5 = analisar_trilha({"fim": 20, "dado": "2d6"})
    ok(1 in t5.get("casas_onde_ninguem_para", []), "corrida com 2d6 saindo da casa 0: ninguém para na casa 1")
    tc = analisar_trilha({"circular": True, "casas": 12, "dado": "1d6"})
    ok(all(x["vezes_a_media"] == 1.0 for x in tc["mais_paradas"]), "trilha circular sem atalho: tudo igual")
    tj = analisar_trilha({"circular": True, "casas": 12, "dado": "1d6", "atalhos": {"3": 9}})
    ok(tj["mais_paradas"][0]["casa"] == 9 and tj["menos_paradas"][0]["casa"] == 3, "atalho 3->9: a 9 é a mais parada, a 3 nunca")
    ok(abs(sum(distribuicao_dado("2d6").values()) - 1) < 1e-12 and abs(distribuicao_dado("2d6")[7] - 6 / 36) < 1e-12, "2d6")
    t4 = analisar_trilha({"fim": 6, "dado": [1, 2], "jogadores": [1, 2]})
    ok(t4["partida_ate_o_primeiro_chegar"]["1 jogadores"]["rodadas_em_media"] == t4["turnos_em_media"],
       "partida de 1 jogador = turnos de 1 jogador")
    ok(t4["partida_ate_o_primeiro_chegar"]["2 jogadores"]["rodadas_em_media"] < t4["turnos_em_media"],
       "com 2 jogadores a partida acaba antes")

    # pulo (Roblox)
    pr = analisar_pulo({"preset": "roblox", "vaos": [{"distancia": 4}, {"distancia": 8}, {"distancia": 8, "desnivel": 3},
                                                     {"distancia": 10}, {"distancia": 2, "desnivel": 8}]})
    ok(abs(pr["velocidade_inicial_do_pulo"] - 53.15) < 0.01, "Roblox: velocidade do pulo 53,15")
    ok(abs(pr["tempo_no_ar_s"] - 0.5418) < 0.0001, "Roblox: 0,5418 s no ar")
    ok(abs(pr["alcance_no_plano"] - 8.67) < 0.01, "Roblox: alcance 8,67 studs")
    ok([v["faixa"] for v in pr["vaos"]] == ["fácil", "difícil", "impossível", "impossível", "impossível (mais alto que o pulo)"],
       f"faixas do pulo: {[v['faixa'] for v in pr['vaos']]}")
    jp = analisar_pulo({"gravidade": 196.2, "velocidade_pulo": 50, "velocidade": 16})
    ok(abs(jp["altura_maxima"] - 6.37) < 0.01, "JumpPower 50 dá 6,37 de altura")

    # playtest
    a, b_ = wilson(12, 30)
    ok(abs(a - 0.2459) < 1e-3 and abs(b_ - 0.5768) < 1e-3, "Wilson 12/30")
    p2 = analisar_playtest({"vitorias": {"quem começa": 19, "segundo": 11}, "partidas": 30})
    ok(p2["por_lugar"]["quem começa"]["intervalo_95"] == "45,5% a 78,1%", "19/30 bate com o script do PALAMEDES")
    pt = analisar_playtest({"vitorias": {"1": 12, "2": 9, "3": 6, "4": 3}, "partidas": 30})
    ok(pt["partidas_para_margem"]["partidas"] == 73, "4 lugares, margem 10%: 73 partidas")
    ok(pt["por_lugar"]["4"]["leitura"] == "sem diferença clara ainda", "3/30 contra 25% ainda sem diferença clara")
    pl = analisar_playtest({"lugares": 2, "margem": 0.15, "partidas_previstas": [20]})
    ok(pl["partidas_para_margem"]["partidas"] == 43, "2 lugares, margem 15%: 43 partidas")
    ok(pl["margem_com_partidas_previstas"]["20"] == "±22 pontos", "20 partidas com 2 lugares: ±22 pontos")
    pd = analisar_playtest({"vitorias": {"1": 25, "2": 5}, "partidas": 30})
    ok(pd["por_lugar"]["1"]["leitura"].startswith("ganha mais"), "25 de 30 com 2 lugares: vantagem que os dados já mostram")

    # erros de entrada
    try:
        Mapa({"tipo": "grade_quadrada", "linhas": ["1x"]})
        ok(False, "símbolo fora da legenda deveria dar erro")
    except ErroMapa:
        ok(True, "")

    # desenho
    r, m = analisar_mapa(cp)
    svg = desenhar_svg(m, r)
    ok(svg.startswith("<svg") and "chave" in svg, "SVG com legenda")
    r, m = analisar_mapa(g)
    ok(desenhar_svg(m, r).startswith("<svg"), "SVG de grafo")
    r, m = analisar_mapa(hx)
    ok("polygon" in desenhar_svg(m, r), "SVG hex")

    print(f"{total[0]} conferências, {len(falhas)} falhas")
    for f in falhas:
        print("  FALHOU:", f)
    return 1 if falhas else 0


def main(argv):
    if "--testar" in argv:
        return testar()
    args = [a for a in argv[1:] if not a.startswith("--")]
    if not args:
        print(__doc__)
        return 2
    with open(args[0], encoding="utf-8") as fh:
        dados = json.load(fh)
    try:
        rel, m = analisar(dados)
    except ErroMapa as e:
        print(f"erro: {e}", file=sys.stderr)
        return 2
    if "--svg" in argv:
        i = argv.index("--svg")
        destino = argv[i + 1]
        if m is None:
            print("erro: --svg precisa da seção 'mapa'", file=sys.stderr)
            return 2
        with open(destino, "w", encoding="utf-8") as fh:
            fh.write(desenhar_svg(m, rel["mapa"]))
    if "--json" in argv:
        print(json.dumps(rel, ensure_ascii=False, indent=2))
    else:
        print(texto(rel), end="")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
