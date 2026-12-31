# -*- coding: utf-8 -*-
"""Motor do DEDALO v1.4 (31/12/2026): gera imagem e video na placa gratis do Kaggle, sem tela nenhuma.
Dois ComfyUI ao mesmo tempo (um em cada T4), uma familia de modelo por vez em cada placa, baixa a proxima enquanto
trabalha, apaga a que ja terminou (o disco enche) e desliga sozinho. Resultado e tempos em /kaggle/working."""
import base64, gzip, json, os, shutil, subprocess, sys, threading, time, urllib.error, urllib.request
from pathlib import Path


import json
HF = {}
CO = "Comfy-Org/"
MODELOS = {
    "flux3": [("diffusion_models", "ml-resources/flux-3-image-klein-comfy", "diffusion_models/flux3-image-klein-int8-convrot.safetensors", 5.83),
              ("text_encoders", "ml-resources/flux-3-image-klein-comfy", "text_encoders/qwen3vl_4b_int8_convrot.safetensors", 4.86),
              ("vae", "ml-resources/flux-3-image-klein-comfy", "vae/flux2-vae.safetensors", .34)],
    # treino da LoRA de um personagem: o modelo base (nao o destilado); a LoRA pronta vai no "flux3" pelo campo lora
    "treina_flux3": [("diffusion_models", "ml-resources/flux-3-image-klein-comfy", "diffusion_models/flux3-image-klein-base-int8-convrot.safetensors", 5.81),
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
    if p.get("lora"):
        g["l"] = no("LoraLoaderModelOnly", lora_name=p["lora"], strength_model=p.get("forca", 1.0), model=["m", 0])
    pos, neg, lat = ["pos", 0], ["neg", 0], ["lat", 0]
    g["lat"] = no("EmptyFlux2LatentImage", width=L, height=A, batch_size=1)
    g["neg"] = no("ConditioningZeroOut", conditioning=["pos", 0])
    if p.get("refs"):
        g["ref"] = no("ReferenceMultiLatent", positive=pos, negative=neg, vae=["v", 0], resolution="resize", **{"resolution.megapixels": 1})
        for i, r in enumerate(p["refs"]):
            g[f"img{i}"] = no("LoadImage", image=r)
            g["ref"]["inputs"][f"images.image{i}"] = [f"img{i}", 0]
        pos, neg = ["ref", 0], ["ref", 1]
    g["k"] = no("KSampler", seed=S, steps=N, cfg=1, sampler_name="euler", scheduler="simple", denoise=1, model=["l" if p.get("lora") else "m", 0],
                positive=pos, negative=neg, latent_image=lat)
    return fecha(g, p, ["k", 0])


def treina_flux3(p):
    """p["conjunto"] = [{"img": nome, "legenda": texto}]. Campos: passos, lado (512 ou 768), rank, taxa, pontos (salva no meio), minutos (teto)"""
    r = {k: p[k] for k in ("conjunto", "passos", "lado", "rank", "taxa", "semente", "pontos", "minutos", "aquece", "sonda") if k in p}
    return {"s": no("DedaloTreina", modelo=nome("treina_flux3", 0), texto=nome("treina_flux3", 1), vae=nome("treina_flux3", 2),
                    receita=json.dumps(r, ensure_ascii=False), filename_prefix=p["id"])}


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


RECEITAS = {f.__name__: f for f in (flux3, treina_flux3, krea2, zimage, moss, ming, ampliar, wan, wan_t, wan_a, wan_b, rapido, hd)}

NO_TREINO = '"""No do DEDALO: treina a LoRA de um personagem no FLUX 3 Klein base (int8 convrot) numa T4. Mede o tempo e respeita o limite.\nLe tudo do disco na ordem (texto, imagem, modelo), para dois treinos caberem na memoria ao mesmo tempo."""\nimport gc, json, math, os, time\nimport numpy as np, torch, torch.nn.functional as F\nfrom PIL import Image\nimport comfy.sd, comfy.utils, comfy.model_management as mm, folder_paths\nfrom comfy.ldm.flux.layers import timestep_embedding\nfrom comfy.quant_ops import QuantizedTensor\nALVOS = {"qkv", "q_proj", "k_proj", "v_proj", "mlp_in", "mlp_out", "attn_out"}\n\n\nclass LinearQ(torch.autograd.Function):\n    """linear com o peso int8 parado: na volta so o gradiente da entrada, em fp16 e com o Hadamard aplicado no gradiente (nao no peso)"""\n    @staticmethod\n    def forward(ctx, x, w):\n        ctx.save_for_backward(w)\n        return F.linear(x, w)\n\n    @staticmethod\n    @torch.autograd.function.once_differentiable\n    def backward(ctx, g):\n        w, = ctx.saved_tensors\n        t, meio = g.dtype, torch.float16 if g.is_cuda else torch.float32\n        f = g.flatten(0, -2).float()\n        if isinstance(w, QuantizedTensor):\n            p = w._params\n            f = f * p.scale.reshape(-1).float()\n            m = f.abs().amax(1, keepdim=True).clamp_min(1e-30)\n            r = (f / m).to(meio) @ (w._qdata.to(meio) / 128)\n            if getattr(p, "convrot", False):\n                from comfy_kitchen.tensor.int8_utils import _build_hadamard\n                n = p.convrot_groupsize\n                h = _build_hadamard(n, g.device, torch.float32).to(meio)\n                r = (r.reshape(-1, r.shape[-1] // n, n) @ h).reshape(r.shape)\n            r = r.float() * (m * 128)\n        else:\n            m = f.abs().amax(1, keepdim=True).clamp_min(1e-30)\n            r = ((f / m).to(meio) @ w.to(meio)).float() * m\n        return r.reshape(g.shape[:-1] + (r.shape[-1],)).to(t), None\n\n\nclass Lora(torch.nn.Module):\n    def __init__(s, saida, entrada, rank, gen, dev):\n        super().__init__()\n        d = torch.empty(rank, entrada).uniform_(-1, 1, generator=gen) / math.sqrt(entrada)  # o mesmo comeco do kaiming(a=raiz de 5)\n        s.down, s.up = torch.nn.Parameter(d.to(dev)), torch.nn.Parameter(torch.zeros(saida, rank, device=dev))\n\n    def forward(s, x):\n        return F.linear(F.linear(x, s.down.to(x.dtype)), s.up.to(x.dtype))\n\n\nclass Treino:\n    def __init__(s, dm, rank, semente, atencao):\n        s.dm, s.lora, s.atencao, s.livres = dm, torch.nn.ModuleDict(), atencao, 0\n        s.dev = next(p for p in dm.parameters()).device; s.dt = torch.bfloat16\n        gen = torch.Generator().manual_seed(semente); s.nome = {}\n        for n, m in dm.named_modules():\n            if n.rsplit(".", 1)[-1] in ALVOS and "image_cond" not in n:\n                o, i = m.weight.shape\n                k = n.replace(".", "/"); s.lora[k] = Lora(o, i, rank, gen, s.dev); s.nome[id(m)] = k\n\n    def lin(s, m, x):\n        w = m.weight if isinstance(m.weight, QuantizedTensor) else m.weight.to(x.dtype)\n        y = LinearQ.apply(x, w)\n        k = s.nome.get(id(m))\n        return y + s.lora[k](x) if k else y\n\n    def bloco(s, b, x, faixas, pe):\n        B, N, _ = x.shape\n        def ln(z): return F.layer_norm(z, z.shape[-1:], eps=1e-6)\n        xm = torch.cat([torch.addcmul(sh, ln(x[:, i:f]), 1 + sc) for i, f, (sh, sc, _) in faixas], 1)\n        if b.fused_qkv: q, k, v = s.lin(b.qkv, xm).chunk(3, dim=-1)\n        else: q, k, v = s.lin(b.q_proj, xm), s.lin(b.k_proj, xm), s.lin(b.v_proj, xm)\n        q, k = b.norm(q.view(B, N, b.num_heads, -1), k.view(B, N, b.num_heads, -1), pe)\n        q, k, v = (z.reshape(B, N, b.num_heads, -1).transpose(1, 2).to(s.atencao) for z in (q, k, v))\n        a = F.scaled_dot_product_attention(q, k, v).transpose(1, 2).reshape(B, N, -1).to(s.dt)\n        g1, g2 = s.lin(b.mlp_in, xm).chunk(2, dim=-1)\n        out = s.lin(b.attn_out, a) + s.lin(b.mlp_out, F.silu(g1) * g2)\n        return x + torch.cat([out[:, i:f] * g for i, f, (_, _, g) in faixas], 1)\n\n    def roda(s, i, b, *a):\n        return s.bloco(b, *a) if i < s.livres else torch.utils.checkpoint.checkpoint(s.bloco, b, *a, use_reentrant=False)\n\n    def passo(s, xt, sigma, texto):\n        """a velocidade prevista. O mesmo caminho do modelo, sem as contas no lugar que o treino nao aceita"""\n        dm, dev, dt = s.dm, s.dev, s.dt\n        with torch.no_grad():\n            B, _, H, W = xt.shape\n            v0 = dm.time_in(timestep_embedding(torch.zeros(1, device=dev, dtype=dt), 256))\n            vt = dm.time_in(timestep_embedding(sigma.reshape(1).to(dev, dt), 256))\n            tr = lambda m, v: (lambda o: (o.shift, o.scale, o.gate))(m(v)[0])\n            mt, mi = tr(dm.early_stream_modulations["txt"], v0), tr(dm.early_stream_modulations["image"], vt)\n            js = tr(dm.single_stream_modulations["image"], vt), tr(dm.single_stream_modulations["txt"], v0)\n            txt, img = dm.txt_in(texto), dm.emb_in["image"](xt.flatten(2).transpose(1, 2))\n            T, N = txt.shape[1], H * W\n            it, ii = dm.text_ids(T, dev), dm.image_ids(H, W, 0, dev)\n            pt, pe = dm.rope(it), dm.rope(torch.cat([ii, it]))\n            fs, fe = dm.final_layer["image"].adaLN_modulation(vt)[:, None].chunk(2, dim=-1)\n        txt.requires_grad_(True); img.requires_grad_(True); c = 0\n        for b in dm.txt_mode_blocks: txt = s.roda(c, b, txt, [(0, T, mt)], pt); c += 1\n        for b in dm.content_mode_blocks["image"]: img = s.roda(c, b, img, [(0, N, mi)], pe[:, :N]); c += 1\n        x = torch.cat([img, txt], 1)\n        for b in dm.single_blocks: x = s.roda(c, b, x, [(0, N, js[0]), (N, N + T, js[1])], pe); c += 1\n        x = torch.addcmul(fs, F.layer_norm(x[:, :N], x.shape[-1:], eps=1e-6), 1 + fe)\n        return s.lin(dm.final_layer["image"].linear, x).transpose(1, 2).reshape(B, dm.in_channels, H, W)\n\n    def salva(s, caminho):\n        d = {}\n        for k, l in s.lora.items():\n            n = "diffusion_model." + k.replace("/", ".")\n            d[n + ".lora_down.weight"], d[n + ".lora_up.weight"] = l.down.detach().half().cpu().contiguous(), l.up.detach().half().cpu().contiguous()\n        comfy.utils.save_torch_file(d, caminho)\n\n\ndef abre(nome, area):\n    i = Image.open(os.path.join(folder_paths.get_input_directory(), nome)).convert("RGB")\n    e = math.sqrt(area / (i.width * i.height)); L, A = (max(16, round(z * e / 16) * 16) for z in i.size)\n    return torch.from_numpy(np.asarray(i.resize((L, A), Image.LANCZOS)).astype(np.float32) / 255)[None]\n\n\ndef solta():\n    mm.unload_all_models(); gc.collect(); mm.soft_empty_cache()\n\n\nclass DedaloTreina:\n    @classmethod\n    def INPUT_TYPES(c):\n        return {"required": {"modelo": ("STRING", {}), "texto": ("STRING", {}), "vae": ("STRING", {}), "receita": ("STRING", {"multiline": True}), "filename_prefix": ("STRING", {})}}\n    RETURN_TYPES = (); FUNCTION = "faz"; OUTPUT_NODE = True; CATEGORY = "dedalo"\n\n    def faz(self, modelo, texto, vae, receita, filename_prefix):\n        t0 = time.time(); R = json.loads(receita); rel = {"id": filename_prefix, "receita": {k: v for k, v in R.items() if k != "conjunto"}, "imagens": len(R["conjunto"]), "perdas": []}\n        fp = folder_paths.get_full_path_or_raise; area = R.get("lado", 512) ** 2; passos = R.get("passos", 500)\n        clip = comfy.sd.load_clip([fp("text_encoders", texto)], clip_type=comfy.sd.CLIPType.FLUX3)\n        conds = [clip.encode_from_tokens(clip.tokenize(c["legenda"])).detach().cpu().clone() for c in R["conjunto"]]\n        del clip; solta()\n        v = comfy.sd.VAE(*(lambda r: (r[0], None, None, None, r[1]))(comfy.utils.load_torch_file(fp("vae", vae), return_metadata=True)))\n        lats = [v.encode(abre(c["img"], area)).detach().cpu().clone() for c in R["conjunto"]]\n        del v; solta(); rel["preparo_s"] = round(time.time() - t0)\n        saida = os.path.join(folder_paths.get_output_directory(), filename_prefix)\n        with torch.inference_mode(False), torch.enable_grad():\n            mm.in_training = True\n            try:\n                conds, lats = [c.clone() for c in conds], [l.clone() for l in lats]\n                mp = comfy.sd.load_diffusion_model(fp("diffusion_models", modelo), model_options={"dtype": torch.bfloat16}, disable_dynamic=True)\n                dev = mm.get_torch_device(); base = mp.model; dm = base.diffusion_model.to(dev); dm.requires_grad_(False)\n                lats = [base.process_latent_in(l) for l in lats]\n                rel["modelo_s"] = round(time.time() - t0) - rel["preparo_s"]\n                self.treina(dm, base.model_sampling, conds, lats, R, passos, rel, saida, dev, t0)\n            finally:\n                mm.in_training = False\n        rel["total_s"] = round(time.time() - t0)\n        json.dump(rel, open(saida + ".json", "w"), ensure_ascii=False, indent=1)\n        dm = mp = base = None; solta()\n        return {}\n\n    def treina(self, dm, ms, conds, lats, R, passos, rel, saida, dev, t0):\n        sem = R.get("semente", 7); g = torch.Generator().manual_seed(sem); cuda = dev.type == "cuda"\n        T = Treino(dm, R.get("rank", 32), sem, torch.bfloat16)\n        fim = t0 + 60 * R.get("minutos", 35); taxa = R.get("taxa", 1e-4)\n        params = list(T.lora.parameters()); opt = torch.optim.AdamW(params, lr=taxa, weight_decay=1e-4, fused=cuda)\n        rel["parametros_mi"] = round(sum(p.numel() for p in params) / 1e6, 1)\n        tokens = max(l.shape[-1] * l.shape[-2] + c.shape[1] for l, c in zip(lats, conds)); rel["tokens"] = tokens\n        blocos = len(dm.txt_mode_blocks) + len(dm.content_mode_blocks["image"]) + len(dm.single_blocks)\n\n        def um(i=None, sigma=None, volta=True):\n            i = torch.randint(len(lats), (1,), generator=g).item() if i is None else i\n            x0 = lats[i].to(dev, torch.float32); r = torch.randn(x0.shape, generator=g).to(dev)\n            s = torch.tensor(ms.percent_to_sigma(torch.rand(1, generator=g).item()) if sigma is None else sigma, device=dev, dtype=torch.float32)\n            v = T.passo(((1 - s) * x0 + s * r).to(T.dt), s, conds[i].to(dev, T.dt))\n            p = F.mse_loss(v.float(), r - x0)\n            if volta: p.backward()\n            return p.item()\n\n        def confere():\n            """a mesma conta feita pelo modelo oficial: se der diferente, o treino esta errado"""\n            i = 0; x0 = lats[i].to(dev, torch.float32); r = torch.randn(x0.shape, generator=torch.Generator().manual_seed(1)).to(dev); s = torch.tensor(.6, device=dev)\n            xt = ((1 - s) * x0 + s * r).to(T.dt); c = conds[i].to(dev, T.dt)\n            with torch.no_grad():\n                meu = T.passo(xt, s, c).float(); mm.in_training = False; xt, c = xt.to(torch.bfloat16), c.to(torch.bfloat16)\n                try: deles = dm(xt.clone(), s.reshape(1).to(xt.dtype), c.clone(), transformer_options={}).float()\n                finally: mm.in_training = True\n            return (lambda e: round(e, 4) if math.isfinite(e) else 9.0)(((meu - deles).norm() / deles.norm()).item())\n\n        def quanto(n=3):\n            if cuda: torch.cuda.synchronize()\n            t, k, ruim = time.time(), 0, False\n            while k < n:  # solta o gradiente a cada imagem, como no treino: juntar tres estourou a memoria da T4 (31/12/2026)\n                try:\n                    p = um(k % len(lats), .5); ruim = ruim or not math.isfinite(p) or not all(torch.isfinite(q.grad).all() for q in params if q.grad is not None); k += 1\n                except torch.OutOfMemoryError:\n                    if not T.livres: raise\n                    T.livres = max(0, T.livres - blocos // 6); testes["livres"] = T.livres; t, k = time.time(), 0\n                opt.zero_grad(set_to_none=True)\n                if cuda and k == 0: gc.collect(); torch.cuda.empty_cache()\n            if cuda: torch.cuda.synchronize()\n            return 1e9 if ruim else (time.time() - t) / n\n\n        rel["diferenca_do_oficial"] = confere(); print("DEDALO confere", rel["diferenca_do_oficial"], flush=True)\n        # a sonda: quantos blocos cabem sem refazer a conta, e qual atencao e mais rapida nesta placa\n        testes = {}\n        for livres in ([blocos, blocos * 2 // 3, blocos // 3, 0] if cuda else [blocos, 0]):\n            try:\n                T.livres = livres; um(0, .5); opt.zero_grad(set_to_none=True); testes["livres"] = livres; break\n            except torch.OutOfMemoryError:\n                opt.zero_grad(set_to_none=True); gc.collect(); torch.cuda.empty_cache()\n        else:\n            raise RuntimeError("nao coube na placa nem refazendo todos os blocos")\n        # medido na T4 em 31/12/2026: atencao em fp16 = 5,1 s por passo, em bf16 = 8,2 s, tudo em fp16 = resposta invalida. Por isso a sonda longa so roda se pedir ("sonda": true)\n        T.atencao = torch.float16 if cuda else torch.bfloat16; nome = "fp16" if cuda else "bf16"; testes[nome] = round(quanto(), 3)\n        if cuda and (testes["fp16"] > 1e8 or R.get("sonda")):\n            T.atencao = torch.bfloat16; testes["bf16"] = round(quanto(), 3)\n            if testes["fp16"] < testes["bf16"]: T.atencao = torch.float16\n        testes["usou"] = [str(T.dt), str(T.atencao)]\n        rel["sonda"] = testes; rel["sonda_s"] = round(time.time() - t0); print("DEDALO sonda", testes, flush=True)\n\n        def avalia():\n            """a perda sempre no mesmo ruido, para comparar antes e depois sem sorte"""\n            h, ps = torch.Generator().manual_seed(123), []\n            with torch.no_grad():\n                for i in range(min(6, len(lats))):\n                    for sg in (.35, .65, .9):\n                        x0 = lats[i].to(dev, torch.float32); r = torch.randn(x0.shape, generator=h).to(dev); s = torch.tensor(sg, device=dev)\n                        ps.append(F.mse_loss(T.passo(((1 - s) * x0 + s * r).to(T.dt), s, conds[i].to(dev, T.dt)).float(), r - x0).item())\n            return round(sum(ps) / len(ps), 4)\n        rel["perda_antes"] = avalia()\n        soma, ti, feitos, pontos = [], time.time(), 0, set(R.get("pontos", []))\n        aquece = R.get("aquece", 20)\n        for k in range(passos):\n            for gr in opt.param_groups: gr["lr"] = taxa * min(1, (k + 1) / aquece)\n            try:\n                p = um()\n            except torch.OutOfMemoryError:\n                if not T.livres: raise\n                opt.zero_grad(set_to_none=True); gc.collect(); torch.cuda.empty_cache(); T.livres = max(0, T.livres - blocos // 6); rel["livres_final"] = T.livres; continue\n            if math.isfinite(p):\n                torch.nn.utils.clip_grad_norm_(params, 1.0); opt.step(); soma.append(p); feitos += 1\n            else:\n                rel["passos_ruins"] = rel.get("passos_ruins", 0) + 1\n            opt.zero_grad(set_to_none=True)\n            if (k + 1) % 25 == 0 or k + 1 == passos:\n                rel["perdas"].append([k + 1, round(sum(soma[-25:]) / max(1, len(soma[-25:])), 4)]); print(f"DEDALO passo {k + 1}/{passos} perda {rel[\'perdas\'][-1][1]} {(time.time() - ti) / (k + 1):.2f} s por passo", flush=True)\n                comfy.utils.ProgressBar(passos).update_absolute(k + 1)\n            if k + 1 in pontos and k + 1 < passos: T.salva(f"{saida}_p{k + 1}.safetensors")\n            if time.time() > fim: rel["parou_no_limite"] = True; break\n        rel.update(passos_feitos=feitos, treino_s=round(time.time() - ti), s_por_passo=round((time.time() - ti) / max(1, feitos), 3), vram_pico_gb=round(torch.cuda.max_memory_allocated() / 1e9, 1) if cuda else 0)\n        rel["perda_depois"] = avalia(); T.salva(saida + ".safetensors")\n\n\nNODE_CLASS_MAPPINGS = {"DedaloTreina": DedaloTreina}\n'

PACOTE = "H4sIAKKBNmsC/+1a0W7bNhT9FcIve3E8x22Sok8D1gHbw7YPGAqDFq8t1hQpkFQUo+i/71xSUeKmQJvUBhyYb5JMXpL3HF0eHuvzxDsllZy8F8PVhXFeXlSdj3IyFZMadwG/Xs6ucVc5+6mz0fGT/yaNjDV1oZKNRidSvypS0riLxkXnL8hGj3hh8hEdW1Ja5W6fJ1rxcDzOspG0vLpc8EieKtIxzSR60lYu16a7ezN5NOzQvdmk/s3ycvap3XADQxuyeRWLD0JajamREpi8d16stWlEiNoY0etYi5WR1VZouxWui0ZbCuiiREVGhFoqbTcz8ffbP6ZCio3EuGLj5e4ibLW1CIrV1eRzJCkaCmEnar1B2M4Ktx6i11L7qfCuQ+AQpUdQQTuMlPq1nW8NCSX9VlTaV4YCj1Z3GxLRYYAdxtQ2TUvmZvddPAacCuPcNiCwlxg5ChlFF8Tau0ZgcqKXOuBJixvMAFOTmFlLliexotgT2Ry0d07heuWkV4jqLOHaYj08cO0M5yJFTC2mHEc2K6zeyKblVpscstbcHs8xZ24uY9TVbPJlKvbgWt4WwF4TYIvjwfW7cYEusGIAwBNYy4r4+hXAyCH3gZwCQN8Irxth0lNnU3J5Mk+Tesy34HzT+uZsS8tYRdbYhGuSCt0eqspUBGzPPOSQU64ZqVyk0Y3jesAlZI025MNYReResXmS77dnm2+EtCqIlfS0Rvv7EtpopQzdv3ipoAKbDgtfObWbioyMNkgOxvMNdoPEarNLpR5xuconMIdha52AaLEo+rqUy5W7JX4bngJzxrvsiUNzVYDZB+YpFCn7qFQ85aAVj/Od5EffWUgrmeeOfj+Ox3XB43t41KndD70FPwHEzfGA+NfiLc6K2O4SEnn3y6Lo0SY4JMhKbdL7D+6Ncpz7W4k59EC0HSV57N03Zfmw5qRZstaeiT/xJKkxHYRFxm910CtDT1LBJ+IKy6UzPt2CSI+4OYrC6KAHFR+clOvRPeOW+ifiCs6bVs7vMZj1TmrIWhKxKFY1jRqpkg15mZj61weMqTDHNqcCLTgVaI2zGc81RdmRMaBBognAS+aGDCF5G1fzOcMlFTsVV5cLdjWk3eLmDV9Heccgzmfz+fyS+7l7K2VxNedAjbZdfvKWAwVqyEbC7U0myb5vcnP9rvgmxTcpgBXfpPgmJa3FNym+STmcF9+k+CbFNym+SfFNim9SfJPX6JvcXL87sG/yyCEZrZGHNgsOma2VWzJyKZfIH3mylU5fwES6Sw7K5K9GYpGXYIPrQ05CLb2sIhbLy+Qnyss+C/KdofdiS9QKukOb4WUKSBtY30iUhXV6+zMlmEbTDOMYK7VNgaZgUao1UljqRajI0kycB6d7abg4ZiYO5VMa06MeoRtvdaL1DgvnXI4S3OgIilpWLzrVXqwNM67vi0maG9+NLsAUC1S6axheiP/M8Rwgg+24IKbaNBP/4CUALWbZf1vnz6FQ+MjWLttvs9ZuJh9fQL/Vkg2+4ZuokXsF65PAmqFhOH7b+3jtBShXCeXBwS0onzrKDNQLUFYJ5SXxjlK2kkK8n9lKDlR9kPoicU7tUKljpiUfJNEkNGCl2GoW3DgsSRx3+AebxPxjDkJ8U9PGnehrHYnPk5Huj55r3LDxy2lOIR7c4sHQ3CNpGvzrI+fY91iKJ7HxnBXPa4P+YCXonAXQ6wf9+XoogV70UOHhkfadA9UmCpVURSCdpusO/iRmuPQ3/fg/K35FUBloJFq2OTPbHjma7D9Ku0Hc8a/flYvRcbqo/Zb9nEz3I2mfgWpnrX5OB9cDFo+zljanjOjzVcuAaNEthWTP3w4OVFUqhxWFIklOkoMP5h+PGR3/yTp8E6Cc82wtJm5WtTbqlwAeKe/4QwBOZudtyB/m8Xc0EL4+f75Ru84oXCAcU/iburlxzmZqPnwMC4a6/lhyZaBhkSsnj/kBi06RMq8Q7efLnAHtInMKAQ+7xRzSMabl4mo+fDJUPONX+UfBsgWELzuCnTn6J26UDMB+fCgHn798+R+t8s0AXEoAAA=="

T0 = time.time()
ENSAIO = os.environ.get("MOTOR_ENSAIO") == "1"
W = Path(os.environ.get("MOTOR_SAIDA", "/kaggle/working"))
COMFY = Path(os.environ.get("MOTOR_COMFY", "/workspace/ComfyUI"))
COMMIT = "3640a9fa3db75e9cfc47a5f6f80e20f0ed6008ed"  # o mesmo ComfyUI do PC (v0.50.0)
DISCO_GB, RAM_GB = 75, 31
RAM = {"wan": 24, "wan_t": 8, "wan_a": 15, "wan_b": 15, "rapido": 20, "hd": 12, "treina_flux3": 11}  # os dois pesos do Wan nao ficam na memoria ao mesmo tempo
ESTEIRA = {"wan_b"}  # comeca com o primeiro pedido pronto e espera os outros, um por um
DUPLA = {"flux3", "hd", "treina_flux3"}  # cabe nas duas placas ao mesmo tempo: dividem a mesma lista
LIMITE_MIN = {"wan": 40, "wan_a": 30, "wan_b": 30, "rapido": 30, "hd": 25, "ampliar": 12, "treina_flux3": 60}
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
if NO_TREINO: (COMFY / "custom_nodes" / "dedalo_treino.py").write_text(NO_TREINO)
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
    return [x[1:] for x in [p.get(k, "") for k in ("imagem", "cond", "latente", "lora")] + list(p.get("refs", [])) if x.startswith("@")]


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
            n = d + Path(FEITO[d]).suffix; onde = COMFY / ("models/loras" if n.endswith(".safetensors") else "input") / n; onde.parent.mkdir(parents=True, exist_ok=True)
            if not onde.exists(): shutil.copy(FEITO[d], str(onde) + f".{s.i}"); os.replace(str(onde) + f".{s.i}", onde)
            for k in ("imagem", "cond", "latente", "lora"):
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
        novos = sorted(x for x in s.out.rglob("*") if x.is_file() and x not in antes and x.suffix in (".png", ".mp4", ".webm", ".pt", ".safetensors") and x.name.startswith(p["id"]))
        if not novos:
            r["estado"] = "terminou sem arquivo"; return r
        if novos[0].suffix == ".safetensors":  # treino: a LoRA pronta, as do meio do caminho e o relatorio
            (W / "loras").mkdir(exist_ok=True)
            for x in novos:
                d = W / "loras" / x.name; shutil.move(str(x), d); FEITO[x.stem] = str(d)
            rel = s.out / (p["id"] + ".json"); r.update(estado="pronto", arquivo=p["id"] + ".safetensors", treino=json.loads(rel.read_text()) if rel.exists() else {})
            return r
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
                    FEITO.setdefault(p["id"], None); [FEITO.setdefault(f'{p["id"]}_p{x}', None) for x in p.get("pontos", [])]; falhas += not r["estado"].startswith("nao rodou")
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
