# -*- coding: utf-8 -*-
"""Motor do DEDALO v1.0 (30/12/2026): gera imagem e video na placa gratis do Kaggle, sem tela nenhuma.
Dois ComfyUI ao mesmo tempo (um em cada T4), uma familia de modelo por vez em cada placa, baixa a proxima enquanto
trabalha, apaga a que ja terminou (o disco enche) e desliga sozinho. Resultado e tempos em /kaggle/working."""
import base64, gzip, json, os, shutil, subprocess, sys, threading, time, urllib.error, urllib.request
from pathlib import Path


HF = {}
CO = "Comfy-Org/"
MODELOS = {
    "flux3": [("diffusion_models", "ml-resources/flux-3-image-klein-comfy", "diffusion_models/flux3-image-klein-int8-convrot.safetensors", 5.83),
              ("text_encoders", "ml-resources/flux-3-image-klein-comfy", "text_encoders/qwen3vl_4b_int8_convrot.safetensors", 4.86),
              ("vae", "ml-resources/flux-3-image-klein-comfy", "vae/flux2-vae.safetensors", .34)],
    "krea2": [("diffusion_models", CO + "Krea-2", "diffusion_models/krea2_turbo_int8_convrot.safetensors", 13.49),
              ("text_encoders", CO + "Krea-2", "text_encoders/qwen3vl_4b_fp8_scaled.safetensors", 5.24),
              ("vae", CO + "Krea-2", "vae/qwen_image_vae.safetensors", .25)],
    "zimage": [("diffusion_models", CO + "Z-Image-Turbo", "split_files/diffusion_models/z_image_turbo_int8_convrot.safetensors", 6.2),
               ("text_encoders", CO + "Z-Image-Turbo", "split_files/text_encoders/qwen_3_4b_fp8_mixed.safetensors", 5.63),
               ("vae", CO + "Z-Image-Turbo", "split_files/vae/ae.safetensors", .34)],
    "moss": [("diffusion_models", CO + "MOSS-Image", "diffusion_models/moss_image_sft_int8_convrot.safetensors", 5.41),
             ("text_encoders", CO + "MOSS-Image", "text_encoders/qwen3.5_9b_int8_convrot.safetensors", 9.75),
             ("vae", CO + "MOSS-Image", "vae/flux2-vae_small.safetensors", .25)],
    "ming": [("diffusion_models", CO + "Ming-Image", "diffusion_models/ming_image_0.2_design_int8_convrot.safetensors", 6.18),
             ("text_encoders", CO + "Ming-Image", "text_encoders/ming_image_0.2_ling_mini_2.0_w4a8.safetensors", 12.81),
             ("vae", CO + "Ming-Image", "vae/ming_image_vae_bf16.safetensors", .25)],
    "ampliar": [("diffusion_models", "kandinskylab/Kandinsky-ImageSR-2.0-INT8-ConvRot", "Kandinsky-ImageSR-2.0-INT8-ConvRot.safetensors", 4.0),
                ("vae", CO + "Z-Image-Turbo", "split_files/vae/ae.safetensors", .34)],
    "wan": [("diffusion_models", CO + "Wan-2.2", "split_files/diffusion_models/wan2.2_i2v_high_noise_14B_fp8_scaled.safetensors", 14.3),
            ("diffusion_models", CO + "Wan-2.2", "split_files/diffusion_models/wan2.2_i2v_low_noise_14B_fp8_scaled.safetensors", 14.3),
            ("loras", CO + "Wan-2.2", "split_files/loras/wan2.2_i2v_lightx2v_4steps_lora_v1_high_noise.safetensors", 1.23),
            ("loras", CO + "Wan-2.2", "split_files/loras/wan2.2_i2v_lightx2v_4steps_lora_v1_low_noise.safetensors", 1.23),
            ("text_encoders", CO + "Wan-2.1", "split_files/text_encoders/umt5_xxl_fp8_e4m3fn_scaled.safetensors", 6.74),
            ("vae", CO + "Wan-2.2", "split_files/vae/wan_2.1_vae.safetensors", .25)],
}
NEG_WAN = ("色调艳丽，过曝，静态，细节模糊不清，字幕，风格，作品，画作，画面，静止，整体发灰，最差质量，低质量，JPEG压缩残留，丑陋的，残缺的，多余的手指，"
           "画得不好的手部，画得不好的脸部，畸形的，毁容的，形态畸形的肢体，手指融合，静止不动的画面，杂乱的背景，三条腿，背景人很多，倒着走")


def no(t, **e):
    return {"class_type": t, "inputs": e}


def nome(r, i):
    return MODELOS[r][i][2].rsplit("/", 1)[-1]


def carrega(r, tipo):
    return {"m": no("UNETLoader", unet_name=nome(r, 0), weight_dtype="default"),
            "c": no("CLIPLoader", clip_name=nome(r, 1), type=tipo, device="default"),
            "v": no("VAELoader", vae_name=nome(r, 2))}


def fecha(g, p, amostra):
    g["d"] = no("VAEDecode", samples=amostra, vae=["v", 0])
    g["s"] = no("SaveImage", filename_prefix=p["id"], images=["d", 0])
    return g


def base(p, passos):
    return p.get("larg", 832), p.get("alt", 1472), p.get("semente", 7), p.get("passos", passos)


def flux3(p):
    L, A, S, N = base(p, 16)
    g = carrega("flux3", "flux3")
    g["pos"] = no("CLIPTextEncode", text=p["texto"], clip=["c", 0])
    pos, neg, lat = ["pos", 0], ["neg", 0], ["lat", 0]
    g["lat"] = no("EmptyFlux2LatentImage", width=L, height=A, batch_size=1)
    g["neg"] = no("ConditioningZeroOut", conditioning=["pos", 0])
    if p.get("refs"):
        g["ref"] = no("ReferenceMultiLatent", positive=pos, negative=neg, vae=["v", 0], resolution="resize", **{"resolution.megapixels": 1})
        for i, r in enumerate(p["refs"]):
            g[f"img{i}"] = no("LoadImage", image=r)
            g["ref"]["inputs"][f"images.image{i}"] = [f"img{i}", 0]
        pos, neg = ["ref", 0], ["ref", 1]
    g["k"] = no("KSampler", seed=S, steps=N, cfg=1, sampler_name="euler", scheduler="simple", denoise=1, model=["m", 0],
                positive=pos, negative=neg, latent_image=lat)
    return fecha(g, p, ["k", 0])


def krea2(p):
    L, A, S, N = base(p, 8)
    g = carrega("krea2", "krea2")
    g["pos"] = no("CLIPTextEncode", text=p["texto"], clip=["c", 0])
    g["neg"] = no("ConditioningZeroOut", conditioning=["pos", 0])
    g["lat"] = no("EmptyLatentImage", width=L, height=A, batch_size=1)
    g["k"] = no("KSampler", seed=S, steps=N, cfg=1, sampler_name="euler", scheduler="simple", denoise=1, model=["m", 0],
                positive=["pos", 0], negative=["neg", 0], latent_image=["lat", 0])
    return fecha(g, p, ["k", 0])


def zimage(p):
    L, A, S, N = base(p, 8)
    g = carrega("zimage", "lumina2")
    g["pos"] = no("CLIPTextEncode", text=p["texto"], clip=["c", 0])
    g["neg"] = no("ConditioningZeroOut", conditioning=["pos", 0])
    g["lat"] = no("EmptySD3LatentImage", width=L, height=A, batch_size=1)
    g["ms"] = no("ModelSamplingAuraFlow", shift=3, sampling="flow", model=["m", 0])
    g["k"] = no("KSampler", seed=S, steps=N, cfg=1, sampler_name="res_multistep", scheduler="simple", denoise=1, model=["ms", 0],
                positive=["pos", 0], negative=["neg", 0], latent_image=["lat", 0])
    return fecha(g, p, ["k", 0])


def moss(p):
    L, A, S, N = base(p, 25)
    g = carrega("moss", "moss_image")
    g["pos"] = no("CLIPTextEncode", text=p["texto"], clip=["c", 0])
    g["neg"] = no("CLIPTextEncode", text="nsfw, worst quality, bad anatomy, watermark, jpeg artifact", clip=["c", 0])
    g["lat"] = no("EmptyFlux2LatentImage", width=L, height=A, batch_size=1)
    g["k"] = no("KSampler", seed=S, steps=N, cfg=2.5, sampler_name="er_sde", scheduler="simple", denoise=1, model=["m", 0],
                positive=["pos", 0], negative=["neg", 0], latent_image=["lat", 0])
    return fecha(g, p, ["k", 0])


def ming(p):
    L, A, S, N = base(p, 12)
    g = carrega("ming", "qwen_image")
    g["pos"] = no("CLIPTextEncode", text=p["texto"], clip=["c", 0])
    g["lat"] = no("EmptyLatentImage", width=L, height=A, batch_size=1)
    g["ms"] = no("ModelSamplingFlux", max_shift=1.15, base_shift=.5, width=L, height=A, model=["m", 0])
    g["sig"] = no("BasicScheduler", scheduler="simple", steps=N, denoise=1, model=["ms", 0])
    g["sam"] = no("KSamplerSelect", sampler_name="euler")
    g["ru"] = no("RandomNoise", noise_seed=S)
    g["gui"] = no("BasicGuider", model=["ms", 0], conditioning=["pos", 0])
    g["k"] = no("SamplerCustomAdvanced", noise=["ru", 0], guider=["gui", 0], sampler=["sam", 0], sigmas=["sig", 0], latent_image=["lat", 0])
    return fecha(g, p, ["k", 0])


def ampliar(p):
    """Kandinsky ImageSR 2.0 (MIT): aumenta a imagem e refaz o detalhe, por pedacos de 1024 para caber na T4"""
    e = float(p.get("escala", 2))
    g = {"i": no("LoadImage", image=p["imagem"]), "m": no("UNETLoader", unet_name=nome("ampliar", 0), weight_dtype="default"),
         "v": no("VAELoader", vae_name=nome("ampliar", 1)),
         "sig": no("KandinskyImageSRScheduler", scale=e, creativity=p.get("criatividade", 2)),
         "g": no("ImageScaleBy", upscale_method="bicubic", scale_by=e, image=["i", 0]),
         "t": no("SplitImageToTileList", tile_width=1024, tile_height=1024, overlap=192, image=["g", 0]),
         "tam": no("GetImageSize", image=["g", 0]), "vz": no("ConditioningEmpty"),
         "sam": no("KSamplerSelect", sampler_name="euler"), "lat": no("VAEEncode", pixels=["t", 0], vae=["v", 0]),
         "gui": no("BasicGuider", model=["m", 0], conditioning=["vz", 0]), "ru": no("DisableNoise"),
         "k": no("SamplerCustomAdvanced", noise=["ru", 0], guider=["gui", 0], sampler=["sam", 0], sigmas=["sig", 0], latent_image=["lat", 0]),
         "d": no("VAEDecode", samples=["k", 0], vae=["v", 0]),
         "j": no("ImageMergeTileList", final_width=["tam", 0], final_height=["tam", 1], overlap=192, image_list=["d", 0]),
         "cor": no("ColorTransfer", method="wavelet", source_stats="per_frame", strength=1, image_target=["j", 0], image_ref=["i", 0]),
         "s": no("SaveImage", filename_prefix=p["id"], images=["cor", 0])}
    return g


def wan(p):
    """Wan 2.2 14B de foto para video, 4 passos (Apache 2.0). 16 quadros por segundo."""
    L, A, S, _ = base(p, 4)
    q = int(p.get("segundos", 5) * 16) // 4 * 4 + 1
    g = {"i": no("LoadImage", image=p["imagem"]),
         "c": no("CLIPLoader", clip_name=nome("wan", 4), type="wan", device="default"), "v": no("VAELoader", vae_name=nome("wan", 5)),
         "pos": no("CLIPTextEncode", text=p["texto"], clip=["c", 0]), "neg": no("CLIPTextEncode", text=NEG_WAN, clip=["c", 0]),
         "w": no("WanImageToVideo", width=L, height=A, length=q, batch_size=1, positive=["pos", 0], negative=["neg", 0], vae=["v", 0], start_image=["i", 0])}
    for k, i, j in (("a", 0, 2), ("b", 1, 3)):
        g["m" + k] = no("UNETLoader", unet_name=nome("wan", i), weight_dtype="default")
        g["l" + k] = no("LoraLoaderModelOnly", lora_name=nome("wan", j), strength_model=1.0, model=["m" + k, 0])
        g["s" + k] = no("ModelSamplingSD3", shift=5.0, model=["l" + k, 0])
    com = dict(steps=4, cfg=1, sampler_name="euler", scheduler="simple", positive=["w", 0], negative=["w", 1])
    g["k1"] = no("KSamplerAdvanced", add_noise="enable", noise_seed=S, start_at_step=0, end_at_step=2, return_with_leftover_noise="enable",
                 model=["sa", 0], latent_image=["w", 2], **com)
    g["k2"] = no("KSamplerAdvanced", add_noise="disable", noise_seed=0, start_at_step=2, end_at_step=4, return_with_leftover_noise="disable",
                 model=["sb", 0], latent_image=["k1", 0], **com)
    g["d"] = no("VAEDecodeTiled", samples=["k2", 0], vae=["v", 0], tile_size=512, overlap=64, temporal_size=64, temporal_overlap=8)
    g["vid"] = no("CreateVideo", images=["d", 0], fps=16)
    g["s"] = no("SaveVideo", video=["vid", 0], filename_prefix=p["id"], format="mp4", codec="h264")
    return g


RECEITAS = {f.__name__: f for f in (flux3, krea2, zimage, moss, ming, ampliar, wan)}

PACOTE = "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"

T0 = time.time()
ENSAIO = os.environ.get("MOTOR_ENSAIO") == "1"
W = Path(os.environ.get("MOTOR_SAIDA", "/kaggle/working"))
COMFY = Path(os.environ.get("MOTOR_COMFY", "/workspace/ComfyUI"))
COMMIT = "3640a9fa3db75e9cfc47a5f6f80e20f0ed6008ed"  # o mesmo ComfyUI do PC (v0.50.0)
DISCO_GB, RAM_GB = 75, 31
RAM = {"wan": 24}  # os dois pesos do Wan nao ficam na memoria ao mesmo tempo
LIMITE_MIN = {"wan": 50, "ampliar": 12}
os.environ.update(HF_XET_HIGH_PERFORMANCE="1", PIP_ROOT_USER_ACTION="ignore", PYTHONUNBUFFERED="1", HF_HUB_DISABLE_TELEMETRY="1")
P = json.loads(gzip.decompress(base64.b64decode(PACOTE)))
PEDIDOS, HORAS = P["pedidos"], P.get("horas", 2)
RESUMO = {"rodada": P.get("rodada"), "inicio_utc": time.strftime("%Y-%m-%d %H:%M:%S", time.gmtime()), "avisos": [], "baixados": {}, "pedidos": {}}
TRAVA = threading.RLock()


def log(m):
    print(f"[{(time.time() - T0) / 60:5.1f} min] {m}", flush=True)


def sh(cmd, timeout=None):
    r = subprocess.run(cmd, shell=True, executable="/bin/bash", stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, timeout=timeout)
    return r.returncode, r.stdout or ""


def salvar():
    with TRAVA:
        RESUMO["minutos"] = round((time.time() - T0) / 60, 1)
        (W / "resumo.json").write_text(json.dumps(RESUMO, ensure_ascii=False, indent=1))


def sair(m):
    RESUMO["avisos"].append(m); log(m); salvar(); sys.exit(1)


W.mkdir(parents=True, exist_ok=True); (W / "imagens").mkdir(exist_ok=True)
placas = [x.strip() for x in sh("nvidia-smi --query-gpu=name --format=csv,noheader")[1].splitlines() if "Tesla" in x or "NVIDIA" in x]
if ENSAIO:
    placas = ["ensaio"] * int(os.environ.get("MOTOR_PLACAS", "1"))
log(f"placas: {placas}"); RESUMO["placas"] = placas
if not placas or (not ENSAIO and "P100" in placas[0]):
    sair("O Kaggle nao deu a placa T4")

# ------------------------------------------------ modelos: baixa na ordem das familias, com teto de disco
FAMILIAS = []
for p in PEDIDOS:
    if p["receita"] not in FAMILIAS:
        FAMILIAS.append(p["receita"])
BAIXADA, TERMINADA, FALHOU = set(), set(), {}


def arq(m):
    return COMFY / "models" / m[0] / m[2].rsplit("/", 1)[-1]


def no_disco():
    vistos = {arq(m): m[3] for f in FAMILIAS for m in MODELOS[f] if arq(m).exists()}
    return sum(vistos.values())


def baixa_arquivo(m):
    d = arq(m)
    if d.exists() and (ENSAIO or d.stat().st_size > m[3] * .9e9):
        return
    d.parent.mkdir(parents=True, exist_ok=True)
    from huggingface_hub import hf_hub_download
    t = time.time()
    for vez in range(1, 5):
        try:
            p = hf_hub_download(m[1], m[2], local_dir=str(COMFY.parent / ".baixando"))
            shutil.move(p, d); RESUMO["baixados"][d.name] = [round(d.stat().st_size / 1e9, 2), round(time.time() - t)]
            log(f"  baixado {d.name} ({d.stat().st_size / 1e9:.1f} GB em {time.time() - t:.0f} s)")
            return
        except Exception as e:
            log(f"  {d.name}: tentativa {vez} falhou ({str(e)[:200]})"); time.sleep(15 * vez)
    raise RuntimeError("nao baixou " + d.name)


def baixador():
    for f in FAMILIAS:
        gb = sum(m[3] for m in MODELOS[f] if not arq(m).exists())
        while no_disco() + gb > DISCO_GB:
            time.sleep(3)
        try:
            erros = []
            def um(m):
                try: baixa_arquivo(m)
                except Exception as e: erros.append(str(e))
            ts = [threading.Thread(target=um, args=(m,)) for m in MODELOS[f]]
            [t.start() for t in ts]; [t.join() for t in ts]
            if erros: raise RuntimeError("; ".join(erros))
            BAIXADA.add(f); log(f"familia {f} pronta para usar")
        except Exception as e:
            FALHOU[f] = str(e); log(f"familia {f} ficou de fora: {e}")


def apagar(f):
    """apaga do disco o que nenhuma familia ainda vai usar"""
    if ENSAIO:
        return
    usa = {arq(m) for g in FAMILIAS if g not in TERMINADA and g not in FALHOU for m in MODELOS[g]}
    for m in MODELOS[f]:
        if arq(m) not in usa and arq(m).exists():
            arq(m).unlink()


# ------------------------------------------------ ComfyUI na versao testada, com o PyTorch do Kaggle
if not ENSAIO:
    COMFY.parent.mkdir(parents=True, exist_ok=True)
    c, o = sh(f"git clone -q https://github.com/Comfy-Org/ComfyUI {COMFY} && git -C {COMFY} checkout -q -B motor {COMMIT}", 900)
    if c:
        sair("ComfyUI nao baixou: " + o[-400:])
    threading.Thread(target=baixador, daemon=True).start()
    from importlib.metadata import version
    fixos = []
    for x in ("torch", "torchvision", "torchaudio"):
        try: fixos.append(f"{x}=={version(x)}\n")
        except Exception: pass
    Path("/tmp/travar.txt").write_text("".join(fixos))
    c, o = sh(f"pip install -q --disable-pip-version-check -r {COMFY}/requirements.txt -c /tmp/travar.txt 'huggingface_hub[hf_xet]'", 1500)
    (W / "pip.log").write_text(o)
    if c:
        RESUMO["avisos"].append("pip reclamou: " + o[-600:])
    log("ComfyUI instalado; torch " + version("torch"))
else:
    threading.Thread(target=baixador, daemon=True).start()
for n, b in (P.get("refs") or {}).items():
    (COMFY / "input" / n).write_bytes(base64.b64decode(b))
salvar()


# ------------------------------------------------ um trabalhador por placa
def pede(url, corpo=None, timeout=60):
    d = json.dumps(corpo).encode() if corpo is not None else None
    with urllib.request.urlopen(urllib.request.Request(url, data=d, headers={"Content-Type": "application/json"}), timeout=timeout) as r:
        return json.loads(r.read() or b"{}")


FEITO, RODANDO = {}, {}  # id -> caminho do arquivo pronto (ou None se falhou); placa -> familia
FIM_SESSAO = T0 + HORAS * 3600


def ram(f):
    return RAM.get(f, sum(m[3] for m in MODELOS[f][:2]))


def precisa(p):
    return [x[1:] for x in [p.get("imagem", "")] + list(p.get("refs", [])) if x.startswith("@")]


def escolhe(placa):
    """a proxima familia que ja baixou, tem o que precisa pronto e cabe na memoria; None = acabou; '' = espera"""
    with TRAVA:
        faltam = [f for f in FAMILIAS if f not in TERMINADA and f not in RODANDO.values()]
        for f in list(faltam):
            if f in FALHOU:
                for p in PEDIDOS:
                    if p["receita"] == f:
                        FEITO[p["id"]] = None; RESUMO["pedidos"][p["id"]] = {"estado": "nao baixou o modelo"}
                TERMINADA.add(f); faltam.remove(f)
        if not faltam:
            return None
        for f in faltam:
            if f not in BAIXADA:
                continue
            fora = [d for p in PEDIDOS if p["receita"] == f for d in precisa(p) if not any(q["id"] == d and q["receita"] == f for q in PEDIDOS)]
            if any(d not in FEITO for d in fora):
                continue
            if RODANDO and sum(ram(x) for x in RODANDO.values()) + ram(f) > RAM_GB:
                continue
            RODANDO[placa] = f
            return f
        return ""


class Trabalhador(threading.Thread):
    def __init__(s, i):
        super().__init__(); s.i, s.url, s.proc = i, f"http://127.0.0.1:{18188 + i}", None
        s.out = COMFY.parent / f"saida{i}"; (s.out / "user").mkdir(parents=True, exist_ok=True); s.pico = 0

    def liga(s):
        s.desliga()
        s.log = open(W / f"comfy{s.i}.log", "a")
        s.proc = subprocess.Popen([sys.executable, "main.py", "--listen", "127.0.0.1", "--port", str(18188 + s.i), "--disable-auto-launch", "--disable-api-nodes",
                                   "--preview-method", "none", "--output-directory", str(s.out), "--temp-directory", str(s.out), "--user-directory", str(s.out / "user")] + (["--cpu"] if ENSAIO else []),
                                  cwd=COMFY, env=dict(os.environ, CUDA_VISIBLE_DEVICES=str(s.i)), stdout=s.log, stderr=subprocess.STDOUT)
        for _ in range(150):
            try:
                pede(s.url + "/system_stats", timeout=5); return True
            except Exception:
                if s.proc.poll() is not None:
                    return False
                time.sleep(2)
        return False

    def desliga(s):
        if s.proc and s.proc.poll() is None:
            s.proc.terminate()
            try: s.proc.wait(20)
            except Exception: s.proc.kill()

    def um(s, p):
        p = dict(p)
        for d in precisa(p):
            if not FEITO.get(d):
                return {"estado": f"nao rodou: dependia de {d}"}
            n = d + Path(FEITO[d]).suffix; shutil.copy(FEITO[d], COMFY / "input" / n)
            p["imagem"] = n if p.get("imagem") == "@" + d else p.get("imagem", "")
            p["refs"] = [n if r == "@" + d else r for r in p.get("refs", [])]
        g = RECEITAS[p["receita"]](p)
        t = time.time(); s.pico = 0
        antes = {x for x in s.out.rglob("*") if x.is_file()}
        try:
            pid = pede(s.url + "/prompt", {"prompt": g})["prompt_id"]
        except urllib.error.HTTPError as e:
            return {"estado": "recusado", "erro": e.read().decode()[:1500]}
        h, fim = None, min(t + 60 * LIMITE_MIN.get(p["receita"], 15), FIM_SESSAO)
        while time.time() < fim:
            time.sleep(1.5)
            try:
                h = pede(s.url + f"/history/{pid}").get(pid)
            except Exception:
                h = None
            if h or s.proc.poll() is not None:
                break
        r = {"segundos": round(time.time() - t, 1), "placa": s.i, "vram_pico_mb": s.pico}
        if not h:
            r["estado"] = "o ComfyUI caiu" if s.proc.poll() is not None else "passou do limite"; s.desliga(); return r
        st = h.get("status", {})
        if st.get("status_str") != "success":
            e = [m[1] for m in st.get("messages", []) if m and m[0] == "execution_error"]
            r.update(estado="erro", erro=[f"{x.get('node_type')}: {str(x.get('exception_message'))[:500]}" for x in e]); return r
        novos = sorted(x for x in s.out.rglob("*") if x.is_file() and x not in antes and x.suffix in (".png", ".mp4", ".webm") and x.name.startswith(p["id"]))
        if not novos:
            r["estado"] = "terminou sem arquivo"; return r
        d = W / "imagens" / (p["id"] + novos[0].suffix); shutil.move(str(novos[0]), d); FEITO[p["id"]] = str(d)
        r.update(estado="pronto", arquivo=d.name)
        return r

    def run(s):
        while time.time() < FIM_SESSAO:
            f = escolhe(s.i)
            if f is None:
                break
            if f == "":
                time.sleep(4); continue
            log(f"placa {s.i}: {f}"); falhas = 0
            if not s.liga():
                log(f"placa {s.i}: o ComfyUI nao ligou"); falhas = 9
            for p in [x for x in PEDIDOS if x["receita"] == f]:
                if falhas >= 2 or time.time() > FIM_SESSAO - 60:
                    r = {"estado": "pulado"}
                else:
                    try:
                        if s.proc.poll() is not None: s.liga()
                        r = s.um(p)
                    except Exception as e:
                        r = {"estado": "erro do motor", "erro": repr(e)[:500]}
                if r["estado"] != "pronto":
                    FEITO.setdefault(p["id"], None); falhas += not r["estado"].startswith("nao rodou")
                r["receita"] = f; RESUMO["pedidos"][p["id"]] = r; salvar()
                log(f"  placa {s.i} {p['id']}: {r['estado']} em {r.get('segundos', 0)} s (pico {r.get('vram_pico_mb', 0)} MB) {str(r.get('erro', ''))[:300]}")
            s.desliga()
            with TRAVA:
                TERMINADA.add(f); RODANDO.pop(s.i, None); apagar(f)
        s.desliga()


equipe = [Trabalhador(i) for i in range(len(placas))]


def medidor():
    while True:
        time.sleep(3)
        for i, l in enumerate(sh("nvidia-smi --query-gpu=memory.used --format=csv,noheader,nounits")[1].splitlines()):
            if i < len(equipe) and l.strip().isdigit():
                equipe[i].pico = max(equipe[i].pico, int(l))
        try:
            livre = int([x for x in open("/proc/meminfo") if x.startswith("MemAvailable")][0].split()[1]) / 1e6
            RESUMO["ram_livre_minima_gb"] = round(min(RESUMO.get("ram_livre_minima_gb", 999), livre), 1)
        except Exception:
            pass


threading.Thread(target=medidor, daemon=True).start()
[t.start() for t in equipe]; [t.join() for t in equipe]
for i in range(len(placas)):  # guarda so o fim dos registros
    l = W / f"comfy{i}.log"
    if l.exists():
        l.write_text(l.read_text(errors="ignore")[-60000:])
for p in PEDIDOS:
    RESUMO["pedidos"].setdefault(p["id"], {"estado": "acabou o tempo"})
salvar()
log(f"FIM: {sum(r['estado'] == 'pronto' for r in RESUMO['pedidos'].values())} de {len(PEDIDOS)} prontos")
sys.stdout.flush(); os._exit(0)
