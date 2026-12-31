"""junta motor_base + receitas + pedidos (json) + fotos de referencia num motor.py so. uso: montar.py pedidos.json saida/ [ref=foto.jpg ...]"""
import sys, json, gzip, base64, pathlib
aqui = pathlib.Path(__file__).parent
P = json.loads(pathlib.Path(sys.argv[1]).read_text())
P["refs"] = {a.split("=")[0]: base64.b64encode(pathlib.Path(a.split("=", 1)[1]).read_bytes()).decode() for a in sys.argv[3:]}
ids = [p["id"] for p in P["pedidos"]]; assert len(set(ids)) == len(ids), "id repetido"
rec = (aqui / "receitas.py").read_text().split('"""', 2)[2]
pac = base64.b64encode(gzip.compress(json.dumps(P, ensure_ascii=False).encode())).decode()
tem = any(p["receita"].startswith("treina") for p in P["pedidos"]); rec += "\nNO_TREINO = " + (repr((aqui / "dedalo_treino.py").read_text()) if tem else "None") + "\n"
s = (aqui / "motor_base.py").read_text().replace("#RECEITAS#", rec).replace("#PACOTE#", pac)
o = pathlib.Path(sys.argv[2]); o.mkdir(parents=True, exist_ok=True)
(o / "motor.py").write_text(s); compile(s, "motor.py", "exec")
(o / "kernel-metadata.json").write_text(json.dumps({"id": "matheuscamilored/dedalo-motor", "title": "dedalo-motor", "code_file": "motor.py", "language": "python",
    "kernel_type": "script", "is_private": True, "enable_gpu": True, "enable_tpu": False, "enable_internet": True, "dataset_sources": P.get("conjuntos", []), "competition_sources": [],
    "kernel_sources": [], "model_sources": []}, indent=1))
print(len(ids), "pedidos,", round(len(s) / 1024), "KB")
