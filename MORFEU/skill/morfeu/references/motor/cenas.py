"""lista de cenas prontas (id, arquivo, texto do movimento) -> rodada completa: video em esteira nas duas placas + Full HD.
uso: cenas.py lista.json rodada.json [nome-da-rodada]   depois: montar.py rodada.json saida/
lista: [{"id": "monstro1", "arquivo": "monstro1.png", "movimento": "...", "segundos": 5, "sementes": [31, 58]}]"""
import sys, json, pathlib
from receitas import esteira
FIM = " The drawing style, the outlines and the colors stay exactly the same during the whole shot. Fluid, natural animation."


def rodada(lista, nome, conjunto="matheuscamilored/dedalo-motor-entradas"):
    lista = lista.get("pedidos", lista.get("cenas")) if isinstance(lista, dict) else lista
    grupos, hd = [], []
    for c in lista:
        texto = (c.get("movimento") or c.get("texto") or "").strip(); foto = pathlib.PurePosixPath(c["arquivo"].replace("\\", "/")).name
        assert texto and foto, "cena sem texto ou sem arquivo: " + str(c.get("id"))
        for n, s in enumerate(c.get("sementes", [31]), 1):
            i = c["id"] if len(c.get("sementes", [31])) == 1 else f"{c['id']}{n}"
            grupos.append(esteira(i, foto, texto + FIM, s, reserva=True, larg=c.get("larg", 544), alt=c.get("alt", 960), segundos=c.get("segundos", 5)))
            hd.append(dict(id="hd_" + i, receita="hd", imagem="@" + i))
    ped = [p for r in ("wan_t", "wan_a", "wan_b", "wan") for g in grupos for p in g if p["receita"] == r] + hd
    minutos = 12 * (len(hd) + 1) + 2 * len(hd) + 8  # medido na T4
    return {"rodada": nome, "horas": round(min(8.5, minutos * 1.7 / 60), 1), "conjuntos": [conjunto], "pedidos": ped}, minutos


if __name__ == "__main__":
    r, m = rodada(json.loads(pathlib.Path(sys.argv[1]).read_text()), sys.argv[3] if len(sys.argv) > 3 else "cenas")
    pathlib.Path(sys.argv[2]).write_text(json.dumps(r, ensure_ascii=False, indent=1))
    print(len(r["pedidos"]), "pedidos, previsao de", m, "min; enviar com -t", int(r["horas"] * 3600 + 900))
