# -*- coding: utf-8 -*-
"""Motor do DEDALO v1.3 (31/12/2026): gera imagem e video na placa gratis do Kaggle, sem tela nenhuma.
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
    # o mesmo Wan em esteira: o texto, os 2 primeiros passos numa placa e os 2 ultimos na outra
    "wan_t": [], "wan_a": [], "wan_b": [],
    # video em Full HD e movimento liso: FILM dobra os quadros, RelayVSR dobra o tamanho (Apache 2.0, 1 passo)
    "hd": [("diffusion_models", CO + "RelayVSR", "diffusion_models/relayvsr_x2_lightx2v_int8_convrot.safetensors", 5.16),
           ("vae", CO + "RelayVSR", "vae/relayvsr_flash_vae_x2_fp32.safetensors", .13),
           ("frame_interpolation", CO + "frame_interpolation", "frame_interpolation/film_net_fp16.safetensors", .07)],
    # Wan 2.2 5B em 4 passos com os LoRAs LongLive-Plug da NVIDIA (Apache 2.0): 704x1280, 24 quadros por segundo
    "rapido": [("diffusion_models", CO + "Wan_2.2_ComfyUI_Repackaged", "split_files/diffusion_models/wan2.2_ti2v_5B_fp16.safetensors", 10.0),
               ("text_encoders", CO + "Wan-2.1", "split_files/text_encoders/umt5_xxl_fp8_e4m3fn_scaled.safetensors", 6.74),
               ("vae", CO + "Wan_2.2_ComfyUI_Repackaged", "split_files/vae/wan2.2_vae.safetensors", 1.41),
               ("loras", "Efficient-Large-Model/LongLive-Plug-Wan2.2-TI2V-5B-few-step", "adapter_model.safetensors", 1.29, "longlive_few_step.safetensors"),
               ("loras", "Efficient-Large-Model/LongLive-Plug-Wan2.2-TI2V-5B-cfg", "adapter_model.safetensors", .64, "longlive_cfg.safetensors")],
}
NEG_WAN = ("色调艳丽，过曝，静态，细节模糊不清，字幕，风格，作品，画作，画面，静止，整体发灰，最差质量，低质量，JPEG压缩残留，丑陋的，残缺的，多余的手指，"
           "画得不好的手部，画得不好的脸部，畸形的，毁容的，形态畸形的肢体，手指融合，静止不动的画面，杂乱的背景，三条腿，背景人很多，倒着走")


def no(t, **e):
    return {"class_type": t, "inputs": e}


MODELOS["wan_t"] = MODELOS["wan"][4:]
MODELOS["wan_a"] = [MODELOS["wan"][0], MODELOS["wan"][2]]
MODELOS["wan_b"] = [MODELOS["wan"][1], MODELOS["wan"][3], MODELOS["wan"][5]]


def nome_de(m):
    return m[4] if len(m) > 4 else m[2].rsplit("/", 1)[-1]


def nome(r, i):
    return nome_de(MODELOS[r][i])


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


def quadros_wan(p):
    return int(p.get("segundos", 5) * 16) // 4 * 4 + 1


def _wan_entrada(p):
    L, A, _, _ = base(p, 4)
    return {"i": no("LoadImage", image=p["imagem"]),
            "c": no("CLIPLoader", clip_name=nome("wan", 4), type="wan", device="default"), "v": no("VAELoader", vae_name=nome("wan", 5)),
            "pos": no("CLIPTextEncode", text=p["texto"], clip=["c", 0]), "neg": no("CLIPTextEncode", text=NEG_WAN, clip=["c", 0]),
            "w": no("WanImageToVideo", width=L, height=A, length=quadros_wan(p), batch_size=1, positive=["pos", 0], negative=["neg", 0], vae=["v", 0], start_image=["i", 0])}


def _wan_passos(g, k, modelo, lora, S, de, ate, w, lat):
    g["m" + k] = no("UNETLoader", unet_name=nome("wan", modelo), weight_dtype="default")
    g["l" + k] = no("LoraLoaderModelOnly", lora_name=nome("wan", lora), strength_model=1.0, model=["m" + k, 0])
    g["s" + k] = no("ModelSamplingSD3", shift=5.0, model=["l" + k, 0])
    comeco = de == 0
    g["k" + k] = no("KSamplerAdvanced", add_noise="enable" if comeco else "disable", noise_seed=S if comeco else 0, steps=4, cfg=1, sampler_name="euler", scheduler="simple",
                    start_at_step=de, end_at_step=ate, return_with_leftover_noise="enable" if comeco else "disable",
                    model=["s" + k, 0], positive=[w, 0], negative=[w, 1], latent_image=lat)


def _wan_saida(g, p):
    g["d"] = no("VAEDecodeTiled", samples=["kb", 0], vae=["v", 0], tile_size=512, overlap=64, temporal_size=64, temporal_overlap=8)
    g["vid"] = no("CreateVideo", images=["d", 0], fps=16)
    g["s"] = salva_video(p)
    return g


def wan(p):
    """Wan 2.2 14B de foto para video, 4 passos (Apache 2.0). 16 quadros por segundo. Uma placa so."""
    g = _wan_entrada(p)
    _wan_passos(g, "a", 0, 2, p.get("semente", 7), 0, 2, "w", ["w", 2])
    _wan_passos(g, "b", 1, 3, 0, 2, 4, "w", ["ka", 0])
    return _wan_saida(g, p)


def wan_t(p):
    g = _wan_entrada(p)
    g["s"] = no("DedaloGuarda", filename_prefix=p["id"], positive=["w", 0], negative=["w", 1], latent=["w", 2])
    return g


def wan_a(p):
    g = {"w": no("DedaloAbre", arquivo=p["cond"])}
    _wan_passos(g, "a", 0, 2, p.get("semente", 7), 0, 2, "w", ["w", 2])
    g["s"] = no("DedaloGuarda", filename_prefix=p["id"], latent=["ka", 0])
    return g


def wan_b(p):
    g = {"w": no("DedaloAbre", arquivo=p["cond"]), "x": no("DedaloAbre", arquivo=p["latente"]), "v": no("VAELoader", vae_name=nome("wan", 5))}
    _wan_passos(g, "b", 1, 3, 0, 2, 4, "w", ["x", 2])
    return _wan_saida(g, p)


def esteira(id, imagem, texto, semente=7, reserva=False, **k):
    """os 3 pedidos de um video em esteira (o pronto se chama id_b); com reserva, o pedido `id` refaz numa placa so se a esteira falhar"""
    r = [dict(id=id + "_t", receita="wan_t", imagem=imagem, texto=texto, **k), dict(id=id + "_a", receita="wan_a", cond="@" + id + "_t", semente=semente),
         dict(id=id + "_b", receita="wan_b", cond="@" + id + "_t", latente="@" + id + "_a")]
    return r + ([dict(id=id, receita="wan", imagem=imagem, texto=texto, semente=semente, reserva_de=id + "_b", **k)] if reserva else [])


NO_DEDALO = '''import os, torch, folder_paths
class DedaloGuarda:
    @classmethod
    def INPUT_TYPES(c):
        return {"required": {"filename_prefix": ("STRING", {"default": "x"})}, "optional": {"positive": ("CONDITIONING",), "negative": ("CONDITIONING",), "latent": ("LATENT",)}}
    RETURN_TYPES = (); FUNCTION = "faz"; OUTPUT_NODE = True; CATEGORY = "dedalo"
    def faz(self, filename_prefix, positive=None, negative=None, latent=None):
        def cpu(x):
            if torch.is_tensor(x): return x.detach().cpu().clone()
            if isinstance(x, dict): return {k: cpu(v) for k, v in x.items()}
            if isinstance(x, (list, tuple)): return [cpu(v) for v in x]
            return x
        torch.save(cpu({"p": positive, "n": negative, "l": latent}), os.path.join(folder_paths.get_output_directory(), filename_prefix + ".pt"))
        return {}
class DedaloAbre:
    @classmethod
    def INPUT_TYPES(c):
        return {"required": {"arquivo": ("STRING", {"default": "x.pt"})}}
    RETURN_TYPES = ("CONDITIONING", "CONDITIONING", "LATENT"); FUNCTION = "faz"; CATEGORY = "dedalo"
    def faz(self, arquivo):
        d = torch.load(os.path.join(folder_paths.get_input_directory(), os.path.basename(arquivo)), map_location="cpu", weights_only=True)
        return (d["p"], d["n"], d["l"])
NODE_CLASS_MAPPINGS = {"DedaloGuarda": DedaloGuarda, "DedaloAbre": DedaloAbre}
'''


def salva_video(p):
    return no("SaveVideo", video=["vid", 0], filename_prefix=p["id"], format="mp4",
              **{"format.codec": "h264", "format.codec.encoding": "re-encode", "format.codec.encoding.crf": p.get("crf", 17)}, codec="h264")


def rapido(p):
    L, A, S, _ = base(p, 4)
    q = int(p.get("segundos", 5) * 24) // 4 * 4 + 1
    g = {"i": no("LoadImage", image=p["imagem"]), "m": no("UNETLoader", unet_name=nome("rapido", 0), weight_dtype="default"),
         "c": no("CLIPLoader", clip_name=nome("rapido", 1), type="wan", device="default"), "v": no("VAELoader", vae_name=nome("rapido", 2)),
         "l1": no("LoraLoaderModelOnly", lora_name=nome("rapido", 3), strength_model=1.0, model=["m", 0]),
         "l2": no("LoraLoaderModelOnly", lora_name=nome("rapido", 4), strength_model=.5, model=["l1", 0]),
         "ms": no("ModelSamplingSD3", shift=5.0, model=["l2", 0]),
         "pos": no("CLIPTextEncode", text=p["texto"], clip=["c", 0]), "neg": no("ConditioningZeroOut", conditioning=["pos", 0]),
         "lat": no("Wan22ImageToVideoLatent", width=L, height=A, length=q, batch_size=1, vae=["v", 0], start_image=["i", 0]),
         "sig": no("ManualSigmas", sigmas="1.0, 0.9375, 0.8333, 0.625, 0.0"), "sam": no("KSamplerSelect", sampler_name="lcm"),
         "k": no("SamplerCustom", model=["ms", 0], add_noise=True, noise_seed=S, cfg=1.0, positive=["pos", 0], negative=["neg", 0],
                 sampler=["sam", 0], sigmas=["sig", 0], latent_image=["lat", 0]),
         "d": no("VAEDecodeTiled", samples=["k", 0], vae=["v", 0], tile_size=512, overlap=64, temporal_size=64, temporal_overlap=8),
         "vid": no("CreateVideo", images=["d", 0], fps=24)}
    g["s"] = salva_video(p)
    return g


def hd(p):
    """video pronto -> o dobro de quadros e o dobro do tamanho. p["fps"] = quadros por segundo na saida"""
    g = {"a": no("LoadVideo", file=p["imagem"]), "q": no("GetVideoComponents", video=["a", 0]),
         "fm": no("FrameInterpolationModelLoader", model_name=nome("hd", 2)),
         "f": no("FrameInterpolate", interp_model=["fm", 0], images=["q", 0], multiplier=2),
         "m": no("UNETLoader", unet_name=nome("hd", 0), weight_dtype="default"), "v": no("VAELoader", vae_name=nome("hd", 1)),
         "r": no("RelayVSRConditioning", model=["m", 0], images=["f", 0]),
         "k": no("KSampler", seed=p.get("semente", 42), steps=1, cfg=1, sampler_name="euler", scheduler="simple", denoise=1, model=["m", 0],
                 positive=["r", 0], negative=["r", 0], latent_image=["r", 1]),
         "d": no("VSRDecode", vae=["v", 0], samples=["k", 0], images=["f", 0], detail=p.get("detalhe", 1.0)),
         "vid": no("CreateVideo", images=["d", 0], fps=p.get("fps", 32))}
    g["s"] = salva_video(p)
    return g


RECEITAS = {f.__name__: f for f in (flux3, krea2, zimage, moss, ming, ampliar, wan, wan_t, wan_a, wan_b, rapido, hd)}

PACOTE = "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"

T0 = time.time()
ENSAIO = os.environ.get("MOTOR_ENSAIO") == "1"
W = Path(os.environ.get("MOTOR_SAIDA", "/kaggle/working"))
COMFY = Path(os.environ.get("MOTOR_COMFY", "/workspace/ComfyUI"))
COMMIT = "3640a9fa3db75e9cfc47a5f6f80e20f0ed6008ed"  # o mesmo ComfyUI do PC (v0.50.0)
DISCO_GB, RAM_GB = 75, 31
RAM = {"wan": 24, "wan_t": 8, "wan_a": 15, "wan_b": 15, "rapido": 20, "hd": 12}  # os dois pesos do Wan nao ficam na memoria ao mesmo tempo
ESTEIRA = {"wan_b"}  # comeca com o primeiro pedido pronto e espera os outros, um por um
DUPLA = {"flux3", "hd"}  # cabe nas duas placas ao mesmo tempo: dividem a mesma lista
LIMITE_MIN = {"wan": 40, "wan_a": 30, "wan_b": 30, "rapido": 30, "hd": 25, "ampliar": 12}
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
    return COMFY / "models" / m[0] / nome_de(m)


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
            p = hf_hub_download(m[1], m[2], local_dir=str(COMFY.parent / ".baixando" / m[1].replace("/", "_")))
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
(COMFY / "custom_nodes" / "dedalo_nos.py").write_text(NO_DEDALO)
MEIO = COMFY.parent / "meio"; MEIO.mkdir(exist_ok=True)  # condicionamento e latente entre as etapas do video, nao sai na entrega
for n, b in (P.get("refs") or {}).items():
    (COMFY / "input" / n).write_bytes(base64.b64decode(b))
for x in Path("/kaggle/input").rglob("*"):  # conjunto privado com fotos e videos de entrada
    if x.is_file() and x.suffix.lower() in (".png", ".jpg", ".jpeg", ".webp", ".mp4"):
        shutil.copyfile(x, COMFY / "input" / x.name); log("entrada: " + x.name)
salvar()


# ------------------------------------------------ um trabalhador por placa
def pede(url, corpo=None, timeout=60):
    d = json.dumps(corpo).encode() if corpo is not None else None
    with urllib.request.urlopen(urllib.request.Request(url, data=d, headers={"Content-Type": "application/json"}), timeout=timeout) as r:
        return json.loads(r.read() or b"{}")


COMECOU = set()
FEITO, RODANDO = {}, {}  # id -> caminho do arquivo pronto (ou None se falhou); placa -> familia
FIM_SESSAO = T0 + HORAS * 3600


def ram(f):
    return RAM.get(f, sum(m[3] for m in MODELOS[f][:2]))


def precisa(p):
    return [x[1:] for x in [p.get(k, "") for k in ("imagem", "cond", "latente")] + list(p.get("refs", [])) if x.startswith("@")]


def proximo(f):
    """o proximo pedido da familia que ninguem pegou ainda"""
    with TRAVA:
        for p in PEDIDOS:
            if p["receita"] == f and p["id"] not in COMECOU:
                COMECOU.add(p["id"]); return p


def escolhe(placa):
    """a proxima familia que ja baixou, tem o que precisa pronto e cabe na memoria; None = acabou; '' = espera"""
    with TRAVA:
        faltam = [f for f in FAMILIAS if f not in TERMINADA and (f not in RODANDO.values() or (f in DUPLA and any(p["receita"] == f and p["id"] not in COMECOU for p in PEDIDOS)))]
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
            fora += [p["reserva_de"] for p in PEDIDOS if p["receita"] == f and p.get("reserva_de")]
            if any(d not in FEITO for d in (precisa(next(p for p in PEDIDOS if p["receita"] == f)) if f in ESTEIRA else fora)):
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
        if FEITO.get(p.get("reserva_de")):
            FEITO[p["id"]] = FEITO[p["reserva_de"]]; return {"estado": "nao precisou"}
        for d in precisa(p):
            while d not in FEITO and time.time() < FIM_SESSAO - 60:
                time.sleep(2)
            if not FEITO.get(d):
                return {"estado": f"nao rodou: dependia de {d}"}
            n = d + Path(FEITO[d]).suffix; shutil.copy(FEITO[d], COMFY / "input" / n)
            for k in ("imagem", "cond", "latente"):
                if p.get(k) == "@" + d: p[k] = n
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
        novos = sorted(x for x in s.out.rglob("*") if x.is_file() and x not in antes and x.suffix in (".png", ".mp4", ".webm", ".pt") and x.name.startswith(p["id"]))
        if not novos:
            r["estado"] = "terminou sem arquivo"; return r
        d = (MEIO if novos[0].suffix == ".pt" else W / "imagens") / (p["id"] + novos[0].suffix); shutil.move(str(novos[0]), d); FEITO[p["id"]] = str(d)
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
            while (p := proximo(f)):
                if falhas >= 2 or time.time() > FIM_SESSAO - 60:
                    r = {"estado": "pulado"}
                else:
                    try:
                        if s.proc.poll() is not None: s.liga()
                        r = s.um(p)
                    except Exception as e:
                        r = {"estado": "erro do motor", "erro": repr(e)[:500]}
                if r["estado"] not in ("pronto", "nao precisou"):
                    FEITO.setdefault(p["id"], None); falhas += not r["estado"].startswith("nao rodou")
                r["receita"] = f; RESUMO["pedidos"][p["id"]] = r; salvar()
                log(f"  placa {s.i} {p['id']}: {r['estado']} em {r.get('segundos', 0)} s (pico {r.get('vram_pico_mb', 0)} MB) {str(r.get('erro', ''))[:300]}")
            s.desliga()
            with TRAVA:
                RODANDO.pop(s.i, None)
                if f not in RODANDO.values():
                    TERMINADA.add(f); apagar(f)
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
log(f"FIM: {sum(r['estado'] in ('pronto', 'nao precisou') for r in RESUMO['pedidos'].values())} de {len(PEDIDOS)} prontos")
sys.stdout.flush(); os._exit(0)
