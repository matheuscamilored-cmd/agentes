#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ÁRTEMIS · cidade.py · v1.0 (26/11/2026)

A célula local: um ramo numa cidade (psicólogos em Atibaia, dentistas em Londrina), da lista de empresas à
primeira mensagem de conserto. Python puro, sem bibliotecas de fora e SEM REDE: o script nunca abre página,
nunca envia mensagem e nunca grava fora do arquivo de saída que você deu.

  osm-consulta  escreve a consulta do OpenStreetMap (Overpass) para um ramo numa cidade. Você (ou o ULISSES)
                cola em https://overpass-turbo.eu, roda e exporta o JSON. Grátis, sem chave.
  osm-ler       lê o JSON exportado e devolve as empresas (nome, ramo, site, se tem telefone e horário, o link
                da ficha no OSM), as sem site primeiro, sem repetir. Os dados são © colaboradores do
                OpenStreetMap (ODbL): a atribuição vai junto.
  site          lê a página salva de uma empresa (HTML) por regra, sem IA: celular, telefone ou WhatsApp no
                topo, agendamento online, formulário, vaga aberta, ano do rodapé, promessa do anúncio no topo,
                domínio estacionado, página só de script. Zero token.
  celula        dá a cada empresa da célula a nota de "perdendo cliente" (0 a 100: chegou 55, escolheu 40,
                achou 5), a faixa de "pode pagar" (A, B, C), separa quem fica de fora ("arrumar o serviço
                primeiro", franquia, fechada) e escreve o problema número um nas palavras do dono, com a prova.
  conserto      confere a primeira mensagem para uma empresa local antes de ela ir ao Matheus: um problema
                só, a prova guardada (link e data), o conserto com prazo, como os dois vão saber que deu certo,
                uma pergunta, a saída fácil, até 90 palavras (a régua da casa; o original deixa 120), sem jargão
                nem personalização falsa, e nenhuma segunda mensagem programada (regra da casa). OK, AVISO ou BARRAR.

Uso:
  python3 ARTEMIS/scripts/cidade.py osm-consulta --ramo psicologo --cidade "Atibaia"
  python3 ARTEMIS/scripts/cidade.py osm-ler export.json --ramo psicologo [--saida empresas.json]
  python3 ARTEMIS/scripts/cidade.py site pagina.html [--url https://...] [--promessa "24 horas"]
  python3 ARTEMIS/scripts/cidade.py celula celula.json [--json]
  python3 ARTEMIS/scripts/cidade.py conserto conserto.json
  python3 ARTEMIS/scripts/cidade.py --testar        (tem que terminar em "0 falha(s)")

De onde veio (crédito): a célula, a nota de "perdendo cliente" por etapa, a faixa de "pode pagar", a regra de
deixar de fora quem tem problema no serviço e a mensagem de um conserto só, com prova e plano de medir, vêm das
skills "find-local-clients" e "pitch-the-fix" da Boring Marketing (licença MIT); a lista grátis pelo
OpenStreetMap e a leitura do site por regra são ideias do HARVEY/Sellbird (AGPL: só a ideia). Nenhum código
foi copiado: este é da casa, em português e com as regras da ÁRTEMIS (uma mensagem, sem segunda sem resposta).
"""

import argparse
import datetime as dt
import json
import re
import sys
from html.parser import HTMLParser
from urllib.parse import urlparse

VERSAO = "1.0 (26/11/2026)"
MAX_PALAVRAS = 90  # o mesmo teto da abertura do farejar.py (inegociável 7 da ÁRTEMIS)
ATRIBUICAO = "Dados © colaboradores do OpenStreetMap, licença ODbL (openstreetmap.org/copyright)."

# Ramo -> filtros do OpenStreetMap. Cada filtro é uma lista de pares chave=valor (ou chave~regex).
RAMOS = {
    "psicologo": [[("healthcare", "psychotherapist")], [("office", "psychologist")], [("healthcare:speciality", "psychology")],
                  [("name", "~[Pp]sic[oó]log")]],
    "dentista": [[("amenity", "dentist")], [("healthcare", "dentist")]],
    "clinica": [[("amenity", "clinic")], [("healthcare", "clinic")]],
    "fisioterapia": [[("healthcare", "physiotherapist")]],
    "nutricionista": [[("healthcare", "nutrition_counselling")], [("name", "~[Nn]utri")]],
    "veterinario": [[("amenity", "veterinary")]],
    "academia": [[("leisure", "fitness_centre")]],
    "salao": [[("shop", "hairdresser")]],
    "barbearia": [[("shop", "hairdresser"), ("name", "~[Bb]arb")]],
    "estetica": [[("shop", "beauty")]],
    "restaurante": [[("amenity", "restaurant")]],
    "padaria": [[("shop", "bakery")]],
    "petshop": [[("shop", "pet")]],
    "oficina": [[("shop", "car_repair")]],
    "advogado": [[("office", "lawyer")]],
    "contador": [[("office", "accountant")]],
    "imobiliaria": [[("office", "estate_agent")]],
    "encanador": [[("craft", "plumber")]],
    "eletricista": [[("craft", "electrician")]],
    "pousada": [[("tourism", "guest_house")], [("tourism", "hotel")]],
    "roupa": [[("shop", "clothes")]],
}

AREA_OK = re.compile(r"^[\wÀ-ÿ' .-]{2,60}$")


# ---------------------------------------------------------------- osm-consulta
def osm_consulta(ramo, cidade, uf=None):
    if ramo not in RAMOS:
        raise ValueError(f"ramo desconhecido: {ramo} (ramos: {', '.join(sorted(RAMOS))})")
    if not AREA_OK.match(cidade or "") or (uf and not re.match(r"^[A-Z]{2}$", uf)):
        raise ValueError("cidade ou UF com caractere estranho")
    linhas = ["[out:json][timeout:60];"]
    if uf:
        linhas.append(f'area["ISO3166-2"="BR-{uf}"]->.uf;')
        linhas.append(f'area["name"="{cidade}"]["boundary"="administrative"]["admin_level"="8"](area.uf)->.a;')
    else:
        linhas.append(f'area["name"="{cidade}"]["boundary"="administrative"]["admin_level"="8"]->.a;')
    linhas.append("(")
    for filtro in RAMOS[ramo]:
        f = "".join(f'["{k}"~"{v[1:]}"]' if v.startswith("~") else f'["{k}"="{v}"]' for k, v in filtro)
        linhas.append(f"  nwr{f}(area.a);")
    linhas.append(");")
    linhas.append("out center tags 300;")
    return "\n".join(linhas)


# ---------------------------------------------------------------- osm-ler
def osm_ler(dados, ramo):
    if not isinstance(dados, dict) or not isinstance(dados.get("elements"), list):
        raise ValueError("não parece um JSON do Overpass (falta 'elements')")
    vistos, out = set(), []
    for e in dados["elements"]:
        t = e.get("tags") or {}
        nome = (t.get("name") or "").strip()
        if not nome or t.get("disused") == "yes" or "disused:shop" in t or t.get("opening_hours") == "closed":
            continue
        chave = re.sub(r"\W+", "", nome.lower())
        if chave in vistos:
            continue
        vistos.add(chave)
        site = t.get("website") or t.get("contact:website") or t.get("url") or ""
        insta = t.get("contact:instagram") or ""
        out.append({
            "nome": nome[:80],
            "ramo": ramo,
            "site": site if url_ok(site) else "",
            "tem_site": bool(url_ok(site)),
            "instagram": insta[:80],
            "tem_telefone": bool(t.get("phone") or t.get("contact:phone") or t.get("contact:whatsapp")),
            "tem_horario": bool(t.get("opening_hours")),
            "ficha_osm": f"https://www.openstreetmap.org/{e.get('type', 'node')}/{int(e.get('id', 0))}",
        })
    out.sort(key=lambda x: (x["tem_site"], x["nome"].lower()))
    return {"ramo": ramo, "fonte": "OpenStreetMap (Overpass)", "atribuicao": ATRIBUICAO, "empresas": out}


def url_ok(u):
    try:
        p = urlparse(str(u or "").strip())
    except ValueError:
        return False
    return p.scheme in ("http", "https") and bool(p.netloc) and " " not in p.netloc


# ---------------------------------------------------------------- site
class Leitor(HTMLParser):
    PULA = ("script", "style", "noscript", "template", "svg")

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.pula = 0
        self.cab = 0
        self.texto = []
        self.tam = 0
        self.viewport = False
        self.tel = None          # posição do primeiro tel:
        self.tel_no_cab = False
        self.zap = None          # posição do primeiro link de WhatsApp
        self.form = False
        self.scripts = 0
        self.links = []
        self.titulo = ""
        self._titulo = False

    def handle_starttag(self, tag, attrs):
        a = {k: (v or "") for k, v in attrs}
        if tag in self.PULA:
            self.pula += 1
            self.scripts += tag == "script"
        elif tag == "header":
            self.cab += 1
        elif tag == "title":
            self._titulo = True
        elif tag == "meta" and a.get("name", "").lower() == "viewport":
            self.viewport = True
        elif tag == "form":
            self.form = True
        elif tag == "a":
            h = a.get("href", "").strip().lower()
            self.links.append(h)
            if h.startswith("tel:") and self.tel is None:
                self.tel, self.tel_no_cab = self.tam, self.cab > 0
            if ("wa.me/" in h or "api.whatsapp.com" in h or "whatsapp.com/send" in h) and self.zap is None:
                self.zap = self.tam

    def handle_endtag(self, tag):
        if tag in self.PULA and self.pula:
            self.pula -= 1
        elif tag == "header" and self.cab:
            self.cab -= 1
        elif tag == "title":
            self._titulo = False

    def handle_data(self, d):
        if self._titulo:
            self.titulo += d.strip()
        if self.pula:
            return
        d = re.sub(r"\s+", " ", d).strip()
        if d:
            self.texto.append(d)
            self.tam += len(d) + 1


TOPO = 600
AGENDA = re.compile(r"agend(e|ar|amento) (online|agora|sua|seu|pelo site)|marque (sua|seu|j[áa])|reserve (j[áa]|agora|online)|"
                    r"calendly\.com|doctoralia|simplesagenda|agendor|trinks\.com|booksy|zenklub", re.I)
VAGA = re.compile(r"trabalhe conosco|estamos contratando|vagas? (abertas?|dispon[ií]ve(l|is))|venha trabalhar|faça parte do (nosso )?time", re.I)
ESTACIONADO = re.compile(r"dom[ií]nio (est[áa] )?[àa] venda|este dom[ií]nio|compre este dom[ií]nio|domain (is )?for sale|parked", re.I)
FONE = re.compile(r"\(?\b\d{2}\)?\s?9?\d{4}[-\s.]?\d{4}\b")


def ler_site(html_texto, url=None, promessas=()):
    lt = Leitor()
    lt.feed(html_texto or "")
    texto = " ".join(lt.texto)
    topo = texto[:TOPO]
    anos = [int(x) for x in re.findall(r"(?:©|&copy;|copyright)\s*(?:\d{4}\s*[-–]\s*)?((?:19|20)\d{2})", html_texto or "", re.I)]
    r = {
        "titulo": lt.titulo[:80],
        "https": (urlparse(url).scheme == "https") if url else None,
        "celular": lt.viewport,
        "telefone_topo": "sim" if (lt.tel is not None and (lt.tel_no_cab or lt.tel <= TOPO)) else
                         ("texto" if FONE.search(topo) else "nao"),
        "whatsapp": lt.zap is not None,
        "whatsapp_topo": lt.zap is not None and lt.zap <= TOPO,
        "agendamento_online": bool(AGENDA.search(texto) or any(AGENDA.search(h) for h in lt.links)),
        "formulario": lt.form,
        "vaga_aberta": bool(VAGA.search(texto)),
        "ano_rodape": max(anos) if anos else None,
        "estacionado": bool(ESTACIONADO.search(texto)),
        "so_script": len(texto) < 200 and lt.scripts >= 3,
        "instagram": any("instagram.com/" in h for h in lt.links),
        "promessas_fora_do_topo": [p for p in promessas if p.lower() in texto.lower() and p.lower() not in topo.lower()],
        "promessas_ausentes": [p for p in promessas if p.lower() not in texto.lower()],
    }
    sinais = []
    if r["estacionado"]:
        sinais.append(("chegou", "o site é um domínio estacionado"))
    if r["so_script"]:
        sinais.append(("conferir", "a página só monta com script: olhar no celular (ULISSES)"))
    if not r["celular"]:
        sinais.append(("chegou", "sem versão de celular (meta viewport)"))
    if r["telefone_topo"] == "nao" and not r["whatsapp_topo"]:
        sinais.append(("chegou", "nem telefone nem WhatsApp no começo da página"))
    elif r["telefone_topo"] == "texto" and not r["whatsapp_topo"]:
        sinais.append(("chegou", "o telefone está no topo, mas não dá para tocar"))
    if r["promessas_fora_do_topo"] or r["promessas_ausentes"]:
        sinais.append(("chegou", "a promessa do anúncio não está no começo da página"))
    if not r["agendamento_online"] and r["whatsapp"]:
        sinais.append(("gambiarra", "agenda só pelo WhatsApp, sem agendamento online"))
    if r["vaga_aberta"]:
        sinais.append(("momento", "vaga aberta no site (está crescendo)"))
    if r["ano_rodape"] and r["ano_rodape"] <= dt.date.today().year - 3:
        sinais.append(("conferir", f"rodapé de {r['ano_rodape']}: site possivelmente parado"))
    r["sinais"] = [{"tipo": t, "o_que": o} for t, o in sinais]
    return r


# ---------------------------------------------------------------- celula
FRASES = {
    "R1_fora": "O site está fora do ar (visto em {data}). Quem clica no Google cai num erro.",
    "R1_sem": "Não achei site: quem procura no Google só vê a ficha, sem um lugar para entender o que você faz.",
    "R1_celular": "O site não tem versão de celular: no telefone, a pessoa precisa dar zoom para ler.",
    "R2_nao": "No celular, o telefone e o WhatsApp não aparecem na primeira tela. A pessoa precisa procurar para falar com você.",
    "R2_texto": "O telefone está no topo, mas não dá para tocar nele no celular.",
    "R3_promessa": "O anúncio promete \"{promessa}\", e a página que ele abre não diz isso no começo.",
    "R3_home": "O anúncio leva para a página inicial, não para a página do serviço que ele vende.",
    "C3_ritmo": "Nenhuma avaliação nova no Google desde {desde}. As três mais avaliadas da cidade receberam {lideres_90d} nesse tempo.",
    "C4_resposta": "{sem} das últimas 10 avaliações estão sem resposta{ruim}.",
    "C1_nota": "A nota no Google ({nota}) está abaixo das mais procuradas da cidade ({lideres_nota}).",
    "C2_volume": "São {n} avaliações; as mais procuradas da cidade têm perto de {lideres_n}.",
    "F1_ia": "Perguntei a duas IAs qual o melhor {ramo} em {cidade}: citaram {lideres} e não você.",
}
SINAIS_PAGAR = ("volume_avaliacoes", "anuncio_rodando", "mais_de_uma_unidade", "equipe_visivel",
                "contratando", "cinco_anos", "plano_ou_parcelamento")
DINHEIRO = re.compile(r"(perd\w+|deixa\w* de ganhar|preju[ií]zo)[^.]{0,40}R\$|R\$\s*[\d.,]+\s*(por|ao|/)\s*m[eê]s", re.I)


def _mediana(v):
    v = sorted(v)
    if not v:
        return 0
    m = len(v) // 2
    return v[m] if len(v) % 2 else (v[m - 1] + v[m]) / 2


def celula(dados):
    emp = dados.get("empresas") if isinstance(dados, dict) else None
    if not isinstance(emp, list) or not emp:
        raise ValueError("a célula precisa de 'empresas' (lista)")
    validas = [e for e in emp if isinstance(e, dict) and e.get("nome")]
    lideres = sorted([e for e in validas if not e.get("rede_nacional")], key=lambda e: -(e.get("avaliacoes") or 0))[:3]
    base = {
        "nota": _mediana([e.get("nota") or 0 for e in lideres]),
        "avaliacoes": _mediana([e.get("avaliacoes") or 0 for e in lideres]),
        "ultimos_90d": _mediana([e.get("avaliacoes_90d") or 0 for e in lideres]),
        "nomes": [e["nome"] for e in lideres],
    }
    ranque, fora, c_tier, achados = [], [], [], []
    for e in validas:
        nome = e["nome"]
        if e.get("fechada"):
            fora.append({"nome": nome, "motivo": "fechada ou telefone desligado"}); continue
        if e.get("franquia"):
            fora.append({"nome": nome, "motivo": "franquia: a unidade raramente mexe no próprio site ou anúncio"}); continue
        if e.get("reclamacao_do_servico") and (e.get("nota") or 5) < base["nota"] - 0.5:
            fora.append({"nome": nome, "motivo": "arrumar o serviço primeiro (avaliações recentes reclamam do trabalho)"}); continue
        pts, linhas = 0, []
        s = e.get("site") or {}
        st = s.get("status")
        if st == "fora":
            pts += 25; linhas.append(("R", 25, "R1_fora"))
        elif st == "sem":
            pts += 20; linhas.append(("R", 20, "R1_sem"))
        elif st == "ok" and s.get("celular") is False:
            pts += 12; linhas.append(("R", 12, "R1_celular"))
        if st == "ok":
            if s.get("telefone_topo") == "nao":
                pts += 20; linhas.append(("R", 20, "R2_nao"))
            elif s.get("telefone_topo") == "texto":
                pts += 10; linhas.append(("R", 10, "R2_texto"))
            if e.get("anuncio_promessa") and s.get("promessa_ausente"):
                pts += 10; linhas.append(("R", 10, "R3_promessa"))
            elif e.get("anuncio_promessa") and s.get("anuncio_na_home"):
                pts += 5; linhas.append(("R", 5, "R3_home"))
        nota_e, n_e = e.get("nota"), e.get("avaliacoes")
        if nota_e is not None and base["nota"]:
            gap = round(base["nota"] - nota_e, 2)  # 4,8 - 4,7 dá 0,0999... sem o round
            if gap >= 0.3:
                pts += 10; linhas.append(("C", 10, "C1_nota"))
            elif gap >= 0.1:
                pts += 5; linhas.append(("C", 5, "C1_nota"))
        if n_e is not None and base["avaliacoes"]:
            if n_e < base["avaliacoes"] / 4:
                pts += 10; linhas.append(("C", 10, "C2_volume"))
            elif n_e < base["avaliacoes"] / 2:
                pts += 5; linhas.append(("C", 5, "C2_volume"))
        if e.get("sem_avaliacao_60d"):
            pts += 10; linhas.append(("C", 10, "C3_ritmo"))
        elif e.get("avaliacoes_90d") is not None and base["ultimos_90d"] and e["avaliacoes_90d"] < base["ultimos_90d"] / 3:
            pts += 5; linhas.append(("C", 5, "C3_ritmo"))
        sr = e.get("sem_resposta_ult10")
        if sr is not None:
            if sr >= 6 or e.get("ruim_sem_resposta"):
                pts += 10; linhas.append(("C", 10, "C4_resposta"))
            elif sr >= 3:
                pts += 5; linhas.append(("C", 5, "C4_resposta"))
        if e.get("ia_citada") is False and len(base["nomes"]) >= 2:
            pts += 5; linhas.append(("F", 5, "F1_ia"))
        sinais = [x for x in (e.get("pode_pagar") or []) if x in SINAIS_PAGAR]
        if n_e is not None and base["avaliacoes"] and n_e >= base["avaliacoes"] / 2 and "volume_avaliacoes" not in sinais:
            sinais.append("volume_avaliacoes")
        tier = "A" if len(sinais) >= 4 else "B" if len(sinais) >= 2 else "C"
        ordem = {"R": 0, "C": 1, "F": 2}
        prob = sorted(linhas, key=lambda x: (ordem[x[0]], -x[1]))[0][2] if linhas else None
        ev = e.get("evidencia") or {}
        if prob and not (url_ok(ev.get("url")) and ev.get("data")):
            achados.append(("BARRAR", nome, "o problema não tem prova que outra pessoa confira (link e data)"))
        frase = ""
        if prob:
            frase = FRASES[prob].format(
                data=ev.get("data", "?"), promessa=e.get("anuncio_promessa", ""), desde=e.get("ultima_avaliacao", "?"),
                lideres_90d=int(base["ultimos_90d"]), sem=sr if sr is not None else "?",
                ruim=", inclusive uma de 1 ou 2 estrelas" if e.get("ruim_sem_resposta") else "",
                nota=nota_e, lideres_nota=base["nota"], n=n_e, lideres_n=int(base["avaliacoes"]),
                ramo=dados.get("ramo", "?"), cidade=dados.get("cidade", "?"), lideres=", ".join(base["nomes"][:2]))
        item = {"nome": nome, "pode_pagar": tier, "perdendo_cliente": pts, "problema": frase,
                "prova": {"url": ev.get("url", ""), "data": ev.get("data", ""), "o_que_olhar": ev.get("o_que_olhar", "")},
                "sinais_pode_pagar": sinais,
                "nunca_comprou_marketing": bool(e.get("nunca_comprou_marketing")),
                "ja_tem_fornecedor": bool(e.get("ja_tem_fornecedor"))}
        if DINHEIRO.search(json.dumps(e, ensure_ascii=False)):
            achados.append(("BARRAR", nome, "valor em dinheiro inventado: a lista não vê o faturamento de ninguém"))
        (c_tier if tier == "C" else ranque).append(item)
    ranque.sort(key=lambda x: ({"A": 0, "B": 1}[x["pode_pagar"]], -x["perdendo_cliente"]))
    n = len(validas)
    if n < 15:
        achados.append(("AVISO", "célula", f"só {n} empresas: a régua das mais procuradas vale pouco (o ideal é de 40 a 120)"))
    if n > 150:
        achados.append(("AVISO", "célula", f"{n} empresas: divida a cidade (bairro, região) para dar conta de olhar à mão"))
    comum = {}
    for it in ranque + c_tier:
        if it["problema"]:
            k = it["problema"].split(".")[0][:50]
            comum[k] = comum.get(k, 0) + 1
    return {"ramo": dados.get("ramo"), "cidade": dados.get("cidade"), "base_lideres": base,
            "lista": ranque, "de_fora": fora, "faixa_c": c_tier,
            "problema_mais_comum": max(comum.items(), key=lambda x: x[1]) if comum else None,
            "achados": [{"nivel": a, "onde": b, "msg": c} for a, b, c in achados]}


# ---------------------------------------------------------------- conserto
JARGAO = re.compile(r"\b(intelig[êe]ncia artificial|IA|AI|marketing digital|automa[çc][ãa]o|funil|growth|"
                    r"alavanc\w+|potencializ\w+|solu[çc][õo]es inovadoras|transforma[çc][ãa]o digital|ROI|SEO|tr[áa]fego pago|engajamento)\b")
FALSO = re.compile(r"\b(sou (seu |sua )?client[ea]|passei (a[ií]|na frente|em frente)|me indicaram|fui indicad[oa]|"
                   r"a gente se conhece|lembra de mim)\b|^\s*(re|fwd?|enc)\s*:", re.I | re.M)
PRAZO = re.compile(r"\b(hoje|amanh[ãa]|esta semana|essa semana|em \d+ dias?|at[ée] (sexta|segunda|ter[çc]a|quarta|quinta|s[áa]bado))\b", re.I)
PROVA = re.compile(r"\b(antes e depois|contamos|contar|medimos|medir|compar\w+|liga[çc][õo]es|mensagens|agendamentos|"
                   r"avalia[çc][õo]es)\b.{0,60}\b(semanas?|dias?|m[êe]s)\b", re.I)
SAIDA = re.compile(r"(responda|responde|é só (dizer|responder)|basta (dizer|responder))[^.]{0,30}n[ãa]o|"
                   r"n[ãa]o (escrevo|mando|envio) (de novo|mais)|se n[ãa]o fizer sentido", re.I)


def palavras(t):
    return len(re.findall(r"\b[\wÀ-ÿ]+\b", t or ""))


def conserto(d):
    ach = []
    msg = (d or {}).get("mensagem") or ""
    assunto = (d or {}).get("assunto") or ""
    ev = (d or {}).get("prova") or {}
    if not msg:
        return [{"nivel": "BARRAR", "onde": "mensagem", "msg": "falta a mensagem"}]
    if not (url_ok(ev.get("url")) and ev.get("data")):
        ach.append(("BARRAR", "prova", "o problema não tem prova guardada (link e data) que outra pessoa confira"))
    n = palavras(msg)
    if n > MAX_PALAVRAS:
        ach.append(("BARRAR", "mensagem", f"{n} palavras: até {MAX_PALAVRAS}"))
    if msg.count("?") != 1:
        ach.append(("AVISO", "mensagem", f"{msg.count('?')} perguntas: uma só, fácil de responder"))
    if JARGAO.search(msg) or JARGAO.search(assunto):
        ach.append(("BARRAR", "mensagem", "jargão (IA, marketing digital, automação...): o dono não responde isso"))
    if FALSO.search(msg) or FALSO.search(assunto):
        ach.append(("BARRAR", "mensagem", "personalização falsa (cliente, indicação, 'Re:'): nunca"))
    if not PRAZO.search(msg):
        ach.append(("AVISO", "mensagem", "o conserto não diz o prazo (esta semana, em 5 dias...)"))
    if not PROVA.search(msg):
        ach.append(("AVISO", "mensagem", "falta como os dois vão saber que deu certo (o que contar, por quanto tempo)"))
    if not SAIDA.search(msg):
        ach.append(("BARRAR", "mensagem", "falta a saída fácil ('se não fizer sentido, é só responder não que eu não escrevo de novo')"))
    if re.search(r"https?://|www\.", msg):
        ach.append(("AVISO", "mensagem", "link na primeira mensagem: ofereça mandar o print em vez do link"))
    if assunto and not (2 <= palavras(assunto) <= 6):
        ach.append(("AVISO", "assunto", "assunto de 2 a 6 palavras, com a coisa dele nas palavras dele"))
    if DINHEIRO.search(msg):
        ach.append(("BARRAR", "mensagem", "valor que ele perde inventado: a conta é com os números dele, na conversa"))
    if d.get("acompanhamentos"):
        ach.append(("BARRAR", "acompanhamentos", "segunda mensagem sem resposta: regra da casa (inegociável 7), nenhuma"))
    problemas = len(re.findall(r"\b(também|al[ée]m disso|e mais|outro problema|outra coisa)\b", msg, re.I))
    if problemas >= 2:
        ach.append(("AVISO", "mensagem", "parece mais de um problema: um só"))
    for rot, rx in (("CPF", r"\b\d{3}\.?\d{3}\.?\d{3}-?\d{2}\b"),):
        if re.search(rx, msg):
            ach.append(("BARRAR", "mensagem", f"{rot} na mensagem"))
    return [{"nivel": a, "onde": b, "msg": c} for a, b, c in ach]


def veredito(ach):
    niveis = {a["nivel"] for a in ach}
    return "BARRAR" if "BARRAR" in niveis else "AVISO" if "AVISO" in niveis else "OK"


# ---------------------------------------------------------------- testes
def _celula_exemplo():
    return {"ramo": "psicólogo", "cidade": "Cidade Exemplo", "empresas": [
        {"nome": "Líder Um", "nota": 4.9, "avaliacoes": 300, "avaliacoes_90d": 30, "site": {"status": "ok", "celular": True, "telefone_topo": "sim"}},
        {"nome": "Líder Dois", "nota": 4.8, "avaliacoes": 250, "avaliacoes_90d": 24, "site": {"status": "ok", "celular": True, "telefone_topo": "sim"}},
        {"nome": "Líder Três", "nota": 4.8, "avaliacoes": 200, "avaliacoes_90d": 21, "site": {"status": "ok", "celular": True, "telefone_topo": "sim"}},
        {"nome": "Consultório Exemplo", "nota": 4.7, "avaliacoes": 120, "avaliacoes_90d": 5, "anuncio_promessa": "atendimento em 24 horas",
         "site": {"status": "ok", "celular": True, "telefone_topo": "nao", "promessa_ausente": True}, "sem_resposta_ult10": 7, "ia_citada": False,
         "pode_pagar": ["anuncio_rodando", "cinco_anos", "contratando", "equipe_visivel"],
         "evidencia": {"url": "https://consultorio.example.com", "data": "2026-11-26", "o_que_olhar": "a primeira tela no celular"}},
        {"nome": "Sem Site Exemplo", "nota": 4.9, "avaliacoes": 15, "sem_avaliacao_60d": True, "site": {"status": "sem"},
         "evidencia": {"url": "https://www.openstreetmap.org/node/1", "data": "2026-11-26", "o_que_olhar": "ficha sem site"}},
        {"nome": "Serviço Ruim Exemplo", "nota": 3.9, "avaliacoes": 80, "reclamacao_do_servico": True, "site": {"status": "ok"}},
        {"nome": "Franquia Exemplo", "franquia": True},
    ]}


def _conserto_exemplo():
    return {"empresa": "Consultório Exemplo", "assunto": "seu anúncio de 24 horas",
            "prova": {"url": "https://consultorio.example.com", "data": "2026-11-26"},
            "mensagem": ("Oi, Ana. Abri o seu anúncio no celular, como um paciente faria. Ele promete \"atendimento em 24 horas\", "
                         "mas a página não mostra o WhatsApp nem a promessa na primeira tela, e quem está aflito volta e chama o "
                         "próximo. Faço sites para consultórios e consigo pôr os dois no topo esta semana; contamos as mensagens "
                         "da página duas semanas antes e depois. Quer que eu te mande o print? Se não fizer sentido, "
                         "é só responder não que eu não escrevo de novo.")}


def testar():
    falhas = 0

    def caso(nome, cond):
        nonlocal falhas
        print(("ok    " if cond else "FALHA ") + nome)
        if not cond:
            falhas += 1

    q = osm_consulta("psicologo", "Atibaia", "SP")
    caso("consulta OSM tem a área, os filtros e o limite", 'area["name"="Atibaia"]' in q and "BR-SP" in q and 'healthcare"="psychotherapist' in q and "out center tags 300" in q)
    caso("consulta recusa cidade com aspas", _erro(lambda: osm_consulta("psicologo", 'A"];out;')))
    caso("consulta recusa ramo desconhecido", _erro(lambda: osm_consulta("astronauta", "Atibaia")))
    osm = {"elements": [
        {"type": "node", "id": 1, "tags": {"name": "Psicóloga Exemplo", "healthcare": "psychotherapist", "phone": "+55 11 4000-0000"}},
        {"type": "way", "id": 2, "tags": {"name": "Clínica Exemplo", "website": "https://clinica.example.com", "opening_hours": "Mo-Fr 08:00-18:00"}},
        {"type": "node", "id": 3, "tags": {"name": "Psicóloga Exemplo", "healthcare": "psychotherapist"}},
        {"type": "node", "id": 4, "tags": {"healthcare": "psychotherapist"}},
        {"type": "node", "id": 5, "tags": {"name": "Fechada Exemplo", "disused:shop": "yes"}},
        {"type": "node", "id": 6, "tags": {"name": "Site Ruim", "website": "javascript:alert(1)"}}]}
    r = osm_ler(osm, "psicologo")
    nomes = [e["nome"] for e in r["empresas"]]
    caso("osm-ler tira repetido, sem nome e fechada", nomes.count("Psicóloga Exemplo") == 1 and "Fechada Exemplo" not in nomes and len(nomes) == 3)
    caso("osm-ler põe as sem site primeiro", r["empresas"][-1]["nome"] == "Clínica Exemplo")
    caso("osm-ler não leva o número de telefone, só se tem", all("phone" not in e and "telefone" not in e for e in r["empresas"]) and r["empresas"][0]["tem_telefone"] in (True, False))
    caso("osm-ler recusa link javascript", all(not e["site"].startswith("javascript") for e in r["empresas"]))
    caso("osm-ler leva a atribuição do OSM", "ODbL" in r["atribuicao"])
    caso("osm-ler recusa JSON que não é do Overpass", _erro(lambda: osm_ler({"x": 1}, "psicologo")))

    pag = ("<html><head><title>Consultório</title></head><body><header><nav>Início Sobre</nav></header>"
           "<h1>Atendimento humanizado</h1><p>" + "Texto longo sobre a clínica. " * 40 + "</p>"
           "<p>Atendimento em 24 horas</p><a href='https://wa.me/5511999999999'>WhatsApp</a>"
           "<p>Trabalhe conosco</p><footer>© 2019 Consultório</footer></body></html>")
    s = ler_site(pag, "http://consultorio.example.com", ["24 horas"])
    caso("site: sem versão de celular", s["celular"] is False and any("celular" in x["o_que"] for x in s["sinais"]))
    caso("site: sem telefone nem WhatsApp no topo", s["telefone_topo"] == "nao" and not s["whatsapp_topo"])
    caso("site: agenda só pelo WhatsApp vira gambiarra", any(x["tipo"] == "gambiarra" for x in s["sinais"]))
    caso("site: vaga aberta vira momento", any(x["tipo"] == "momento" for x in s["sinais"]))
    caso("site: promessa fora do topo", s["promessas_fora_do_topo"] == ["24 horas"])
    caso("site: rodapé velho e sem https", s["ano_rodape"] == 2019 and s["https"] is False)
    bom = ("<html><head><meta name='viewport' content='width=device-width'></head><body><header>"
           "<a href='tel:+551140000000'>Ligue</a></header><p>Agende online pelo Doctoralia</p></body></html>")
    b = ler_site(bom, "https://bom.example.com")
    caso("site bom: celular, telefone no topo, agenda online", b["celular"] and b["telefone_topo"] == "sim" and b["agendamento_online"] and b["https"])
    caso("site: domínio estacionado", any("estacionado" in x["o_que"] for x in ler_site("<p>Este domínio está à venda</p>")["sinais"]))
    caso("site: texto do script não conta", ler_site("<script>var agende_online = 1; // trabalhe conosco</script><p>oi</p>")["vaga_aberta"] is False)

    c = celula(_celula_exemplo())
    lista = {x["nome"]: x for x in c["lista"] + c["faixa_c"]}
    ex = lista.get("Consultório Exemplo")
    caso("célula: nota do exemplo (R2 20 + R3 10 + C1 5 + C2 5 + C3 5 + C4 10 + F1 5 = 60)", ex and ex["perdendo_cliente"] == 60)
    caso("célula: faixa A com 4 sinais (120 avaliações é menos da metade dos líderes: o volume não conta)", ex and ex["pode_pagar"] == "A" and "volume_avaliacoes" not in ex["sinais_pode_pagar"])
    caso("célula: o problema é o mais perto do telefone, nas palavras do dono", ex and ex["problema"].startswith("No celular, o telefone e o WhatsApp"))
    caso("célula: sem site e sem sinal de pagar vai para a faixa C", lista.get("Sem Site Exemplo", {}).get("pode_pagar") == "C")
    fora = {x["nome"] for x in c["de_fora"]}
    caso("célula: serviço ruim e franquia ficam de fora", {"Serviço Ruim Exemplo", "Franquia Exemplo"} <= fora)
    caso("célula: base das três mais avaliadas", c["base_lideres"]["nomes"] == ["Líder Um", "Líder Dois", "Líder Três"])
    caso("célula pequena avisa", any(a["nivel"] == "AVISO" for a in c["achados"]))
    x = _celula_exemplo()
    x["empresas"][3]["evidencia"] = {}
    caso("célula: problema sem prova barra", veredito(celula(x)["achados"]) == "BARRAR")
    x = _celula_exemplo()
    x["empresas"][3]["nota_interna"] = "perde uns R$ 5.000 por mês"
    caso("célula: dinheiro inventado barra", veredito(celula(x)["achados"]) == "BARRAR")

    caso("conserto do exemplo passa", veredito(conserto(_conserto_exemplo())) == "OK")

    def com(alt):
        d = _conserto_exemplo()
        alt(d)
        return veredito(conserto(d))
    caso("conserto sem prova barra", com(lambda d: d.update(prova={})) == "BARRAR")
    caso("conserto com mais de 90 palavras barra", com(lambda d: d.update(mensagem=d["mensagem"] + " palavra" * 15)) == "BARRAR")
    caso("conserto com 'IA' barra", com(lambda d: d.update(mensagem=d["mensagem"].replace("Faço sites", "Uso IA e faço sites"))) == "BARRAR")
    caso("conserto com 'SEO' e 'tráfego pago' barra", com(lambda d: d.update(mensagem=d["mensagem"].replace("Faço sites", "Faço SEO e tráfego pago"))) == "BARRAR")
    caso("conserto com 'sou cliente' barra", com(lambda d: d.update(mensagem="Sou cliente seu. " + d["mensagem"])) == "BARRAR")
    caso("conserto com 'Re:' no assunto barra", com(lambda d: d.update(assunto="Re: seu anúncio")) == "BARRAR")
    caso("conserto sem saída fácil barra", com(lambda d: d.update(mensagem=d["mensagem"].split(" Se não fizer")[0])) == "BARRAR")
    caso("conserto com segunda mensagem programada barra", com(lambda d: d.update(acompanhamentos=[{"dia": 3}])) == "BARRAR")
    caso("conserto sem prazo avisa", com(lambda d: d.update(mensagem=d["mensagem"].replace("esta semana", "logo"))) == "AVISO")
    caso("conserto com link avisa", com(lambda d: d.update(mensagem=d["mensagem"].replace("o print?", "o print em https://x.example.com?"))) == "AVISO")
    caso("conserto com dinheiro inventado barra", com(lambda d: d.update(mensagem=d["mensagem"] + " Você perde uns R$ 3.000 por mês.")) == "BARRAR")
    print(f"\n{falhas} falha(s)")
    return falhas


def _erro(f):
    try:
        f()
    except ValueError:
        return True
    return False


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if argv[:1] == ["--testar"]:
        return 1 if testar() else 0
    p = argparse.ArgumentParser(prog="cidade.py", description="ÁRTEMIS · a célula local · v" + VERSAO)
    sub = p.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("osm-consulta"); a.add_argument("--ramo", required=True); a.add_argument("--cidade", required=True); a.add_argument("--uf")
    b = sub.add_parser("osm-ler"); b.add_argument("arquivo"); b.add_argument("--ramo", required=True); b.add_argument("--saida")
    s = sub.add_parser("site"); s.add_argument("arquivos", nargs="+"); s.add_argument("--url"); s.add_argument("--promessa", action="append", default=[])
    c = sub.add_parser("celula"); c.add_argument("arquivo"); c.add_argument("--json", action="store_true")
    k = sub.add_parser("conserto"); k.add_argument("arquivo")
    o = p.parse_args(argv)
    try:
        if o.cmd == "osm-consulta":
            print(osm_consulta(o.ramo, o.cidade, o.uf))
            print("\n# Cole em https://overpass-turbo.eu, rode e use Exportar > Dados > JSON. " + ATRIBUICAO, file=sys.stderr)
            return 0
        if o.cmd == "site":
            for f in o.arquivos:
                with open(f, encoding="utf-8", errors="replace") as fh:
                    if fh.seek(0, 2) > 5 * 1024 * 1024:
                        raise ValueError(f"{f}: maior que 5 MB")
                    fh.seek(0)
                    print(json.dumps({"arquivo": f, **ler_site(fh.read(), o.url, o.promessa)}, ensure_ascii=False, indent=2))
            return 0
        with open(o.arquivo, encoding="utf-8") as fh:
            dados = json.load(fh)
        if o.cmd == "osm-ler":
            r = osm_ler(dados, o.ramo)
            t = json.dumps(r, ensure_ascii=False, indent=2)
            if o.saida:
                with open(o.saida, "x", encoding="utf-8") as fh:
                    fh.write(t)
                print(f"{len(r['empresas'])} empresas em {o.saida} ({sum(not e['tem_site'] for e in r['empresas'])} sem site). {ATRIBUICAO}")
            else:
                print(t)
            return 0
        if o.cmd == "celula":
            r = celula(dados)
            if o.json:
                print(json.dumps(r, ensure_ascii=False, indent=2))
            else:
                b_ = r["base_lideres"]
                print(f"Célula: {r['ramo']} em {r['cidade']} · base das 3 mais avaliadas: nota {b_['nota']}, {b_['avaliacoes']} avaliações, {b_['ultimos_90d']} nos últimos 90 dias")
                for i, x in enumerate(r["lista"], 1):
                    print(f"{i:2}. {x['nome']} · faixa {x['pode_pagar']} · {x['perdendo_cliente']} · {x['problema']} · prova: {x['prova']['url']} ({x['prova']['data']})")
                for x in r["de_fora"]:
                    print(f"  de fora: {x['nome']}: {x['motivo']}")
                if r["faixa_c"]:
                    print(f"  faixa C (sem sinal de que pode pagar): {len(r['faixa_c'])}")
                for x in r["achados"]:
                    print(f"{x['nivel']:6} {x['onde']}: {x['msg']}")
                print(f"\nVeredito: {veredito(r['achados'])}")
            return {"OK": 0, "AVISO": 1, "BARRAR": 2}[veredito(r["achados"])]
        if o.cmd == "conserto":
            ach = conserto(dados)
            for x in ach:
                print(f"{x['nivel']:6} {x['onde']}: {x['msg']}")
            v = veredito(ach)
            print(f"\nVeredito: {v}")
            return {"OK": 0, "AVISO": 1, "BARRAR": 2}[v]
    except (OSError, ValueError, json.JSONDecodeError) as e:
        print(f"erro: {e}", file=sys.stderr)
        return 3


if __name__ == "__main__":
    sys.exit(main())
