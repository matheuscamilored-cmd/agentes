"""No do DEDALO: treina a LoRA de um personagem no FLUX 3 Klein base (int8 convrot) numa T4. Mede o tempo e respeita o limite.
Le tudo do disco na ordem (texto, imagem, modelo), para dois treinos caberem na memoria ao mesmo tempo."""
import gc, json, math, os, time
import numpy as np, torch, torch.nn.functional as F
from PIL import Image
import comfy.sd, comfy.utils, comfy.model_management as mm, folder_paths
from comfy.ldm.flux.layers import timestep_embedding
from comfy.quant_ops import QuantizedTensor
ALVOS = {"qkv", "q_proj", "k_proj", "v_proj", "mlp_in", "mlp_out", "attn_out"}


class LinearQ(torch.autograd.Function):
    """linear com o peso int8 parado: na volta so o gradiente da entrada, em fp16 e com o Hadamard aplicado no gradiente (nao no peso)"""
    @staticmethod
    def forward(ctx, x, w):
        ctx.save_for_backward(w)
        return F.linear(x, w)

    @staticmethod
    @torch.autograd.function.once_differentiable
    def backward(ctx, g):
        w, = ctx.saved_tensors
        t, meio = g.dtype, torch.float16 if g.is_cuda else torch.float32
        f = g.flatten(0, -2).float()
        if isinstance(w, QuantizedTensor):
            p = w._params
            f = f * p.scale.reshape(-1).float()
            m = f.abs().amax(1, keepdim=True).clamp_min(1e-30)
            r = (f / m).to(meio) @ (w._qdata.to(meio) / 128)
            if getattr(p, "convrot", False):
                from comfy_kitchen.tensor.int8_utils import _build_hadamard
                n = p.convrot_groupsize
                h = _build_hadamard(n, g.device, torch.float32).to(meio)
                r = (r.reshape(-1, r.shape[-1] // n, n) @ h).reshape(r.shape)
            r = r.float() * (m * 128)
        else:
            m = f.abs().amax(1, keepdim=True).clamp_min(1e-30)
            r = ((f / m).to(meio) @ w.to(meio)).float() * m
        return r.reshape(g.shape[:-1] + (r.shape[-1],)).to(t), None


class Lora(torch.nn.Module):
    def __init__(s, saida, entrada, rank, gen, dev):
        super().__init__()
        d = torch.empty(rank, entrada).uniform_(-1, 1, generator=gen) / math.sqrt(entrada)  # o mesmo comeco do kaiming(a=raiz de 5)
        s.down, s.up = torch.nn.Parameter(d.to(dev)), torch.nn.Parameter(torch.zeros(saida, rank, device=dev))

    def forward(s, x):
        return F.linear(F.linear(x, s.down.to(x.dtype)), s.up.to(x.dtype))


class Treino:
    def __init__(s, dm, rank, semente, atencao):
        s.dm, s.lora, s.atencao, s.livres = dm, torch.nn.ModuleDict(), atencao, 0
        s.dev = next(p for p in dm.parameters()).device; s.dt = torch.bfloat16
        gen = torch.Generator().manual_seed(semente); s.nome = {}
        for n, m in dm.named_modules():
            if n.rsplit(".", 1)[-1] in ALVOS and "image_cond" not in n:
                o, i = m.weight.shape
                k = n.replace(".", "/"); s.lora[k] = Lora(o, i, rank, gen, s.dev); s.nome[id(m)] = k

    def lin(s, m, x):
        w = m.weight if isinstance(m.weight, QuantizedTensor) else m.weight.to(x.dtype)
        y = LinearQ.apply(x, w)
        k = s.nome.get(id(m))
        return y + s.lora[k](x) if k else y

    def bloco(s, b, x, faixas, pe):
        B, N, _ = x.shape
        def ln(z): return F.layer_norm(z, z.shape[-1:], eps=1e-6)
        xm = torch.cat([torch.addcmul(sh, ln(x[:, i:f]), 1 + sc) for i, f, (sh, sc, _) in faixas], 1)
        if b.fused_qkv: q, k, v = s.lin(b.qkv, xm).chunk(3, dim=-1)
        else: q, k, v = s.lin(b.q_proj, xm), s.lin(b.k_proj, xm), s.lin(b.v_proj, xm)
        q, k = b.norm(q.view(B, N, b.num_heads, -1), k.view(B, N, b.num_heads, -1), pe)
        q, k, v = (z.reshape(B, N, b.num_heads, -1).transpose(1, 2).to(s.atencao) for z in (q, k, v))
        a = F.scaled_dot_product_attention(q, k, v).transpose(1, 2).reshape(B, N, -1).to(s.dt)
        g1, g2 = s.lin(b.mlp_in, xm).chunk(2, dim=-1)
        out = s.lin(b.attn_out, a) + s.lin(b.mlp_out, F.silu(g1) * g2)
        return x + torch.cat([out[:, i:f] * g for i, f, (_, _, g) in faixas], 1)

    def roda(s, i, b, *a):
        return s.bloco(b, *a) if i < s.livres else torch.utils.checkpoint.checkpoint(s.bloco, b, *a, use_reentrant=False)

    def passo(s, xt, sigma, texto):
        """a velocidade prevista. O mesmo caminho do modelo, sem as contas no lugar que o treino nao aceita"""
        dm, dev, dt = s.dm, s.dev, s.dt
        with torch.no_grad():
            B, _, H, W = xt.shape
            v0 = dm.time_in(timestep_embedding(torch.zeros(1, device=dev, dtype=dt), 256))
            vt = dm.time_in(timestep_embedding(sigma.reshape(1).to(dev, dt), 256))
            tr = lambda m, v: (lambda o: (o.shift, o.scale, o.gate))(m(v)[0])
            mt, mi = tr(dm.early_stream_modulations["txt"], v0), tr(dm.early_stream_modulations["image"], vt)
            js = tr(dm.single_stream_modulations["image"], vt), tr(dm.single_stream_modulations["txt"], v0)
            txt, img = dm.txt_in(texto), dm.emb_in["image"](xt.flatten(2).transpose(1, 2))
            T, N = txt.shape[1], H * W
            it, ii = dm.text_ids(T, dev), dm.image_ids(H, W, 0, dev)
            pt, pe = dm.rope(it), dm.rope(torch.cat([ii, it]))
            fs, fe = dm.final_layer["image"].adaLN_modulation(vt)[:, None].chunk(2, dim=-1)
        txt.requires_grad_(True); img.requires_grad_(True); c = 0
        for b in dm.txt_mode_blocks: txt = s.roda(c, b, txt, [(0, T, mt)], pt); c += 1
        for b in dm.content_mode_blocks["image"]: img = s.roda(c, b, img, [(0, N, mi)], pe[:, :N]); c += 1
        x = torch.cat([img, txt], 1)
        for b in dm.single_blocks: x = s.roda(c, b, x, [(0, N, js[0]), (N, N + T, js[1])], pe); c += 1
        x = torch.addcmul(fs, F.layer_norm(x[:, :N], x.shape[-1:], eps=1e-6), 1 + fe)
        return s.lin(dm.final_layer["image"].linear, x).transpose(1, 2).reshape(B, dm.in_channels, H, W)

    def salva(s, caminho):
        d = {}
        for k, l in s.lora.items():
            n = "diffusion_model." + k.replace("/", ".")
            d[n + ".lora_down.weight"], d[n + ".lora_up.weight"] = l.down.detach().half().cpu().contiguous(), l.up.detach().half().cpu().contiguous()
        comfy.utils.save_torch_file(d, caminho)


def abre(nome, area):
    i = Image.open(os.path.join(folder_paths.get_input_directory(), nome)).convert("RGB")
    e = math.sqrt(area / (i.width * i.height)); L, A = (max(16, round(z * e / 16) * 16) for z in i.size)
    return torch.from_numpy(np.asarray(i.resize((L, A), Image.LANCZOS)).astype(np.float32) / 255)[None]


def solta():
    mm.unload_all_models(); gc.collect(); mm.soft_empty_cache()


class DedaloTreina:
    @classmethod
    def INPUT_TYPES(c):
        return {"required": {"modelo": ("STRING", {}), "texto": ("STRING", {}), "vae": ("STRING", {}), "receita": ("STRING", {"multiline": True}), "filename_prefix": ("STRING", {})}}
    RETURN_TYPES = (); FUNCTION = "faz"; OUTPUT_NODE = True; CATEGORY = "dedalo"

    def faz(self, modelo, texto, vae, receita, filename_prefix):
        t0 = time.time(); R = json.loads(receita); rel = {"id": filename_prefix, "receita": {k: v for k, v in R.items() if k != "conjunto"}, "imagens": len(R["conjunto"]), "perdas": []}
        fp = folder_paths.get_full_path_or_raise; area = R.get("lado", 512) ** 2; passos = R.get("passos", 500)
        clip = comfy.sd.load_clip([fp("text_encoders", texto)], clip_type=comfy.sd.CLIPType.FLUX3)
        conds = [clip.encode_from_tokens(clip.tokenize(c["legenda"])).detach().cpu().clone() for c in R["conjunto"]]
        del clip; solta()
        v = comfy.sd.VAE(*(lambda r: (r[0], None, None, None, r[1]))(comfy.utils.load_torch_file(fp("vae", vae), return_metadata=True)))
        lats = [v.encode(abre(c["img"], area)).detach().cpu().clone() for c in R["conjunto"]]
        del v; solta(); rel["preparo_s"] = round(time.time() - t0)
        saida = os.path.join(folder_paths.get_output_directory(), filename_prefix)
        with torch.inference_mode(False), torch.enable_grad():
            mm.in_training = True
            try:
                conds, lats = [c.clone() for c in conds], [l.clone() for l in lats]
                mp = comfy.sd.load_diffusion_model(fp("diffusion_models", modelo), model_options={"dtype": torch.bfloat16}, disable_dynamic=True)
                dev = mm.get_torch_device(); base = mp.model; dm = base.diffusion_model.to(dev); dm.requires_grad_(False)
                lats = [base.process_latent_in(l) for l in lats]
                rel["modelo_s"] = round(time.time() - t0) - rel["preparo_s"]
                self.treina(dm, base.model_sampling, conds, lats, R, passos, rel, saida, dev, t0)
            finally:
                mm.in_training = False
        rel["total_s"] = round(time.time() - t0)
        json.dump(rel, open(saida + ".json", "w"), ensure_ascii=False, indent=1)
        dm = mp = base = None; solta()
        return {}

    def treina(self, dm, ms, conds, lats, R, passos, rel, saida, dev, t0):
        sem = R.get("semente", 7); g = torch.Generator().manual_seed(sem); cuda = dev.type == "cuda"
        T = Treino(dm, R.get("rank", 32), sem, torch.bfloat16)
        fim = t0 + 60 * R.get("minutos", 35); taxa = R.get("taxa", 1e-4)
        params = list(T.lora.parameters()); opt = torch.optim.AdamW(params, lr=taxa, weight_decay=1e-4, fused=cuda)
        rel["parametros_mi"] = round(sum(p.numel() for p in params) / 1e6, 1)
        tokens = max(l.shape[-1] * l.shape[-2] + c.shape[1] for l, c in zip(lats, conds)); rel["tokens"] = tokens
        blocos = len(dm.txt_mode_blocks) + len(dm.content_mode_blocks["image"]) + len(dm.single_blocks)

        def um(i=None, sigma=None, volta=True):
            i = torch.randint(len(lats), (1,), generator=g).item() if i is None else i
            x0 = lats[i].to(dev, torch.float32); r = torch.randn(x0.shape, generator=g).to(dev)
            s = torch.tensor(ms.percent_to_sigma(torch.rand(1, generator=g).item()) if sigma is None else sigma, device=dev, dtype=torch.float32)
            v = T.passo(((1 - s) * x0 + s * r).to(T.dt), s, conds[i].to(dev, T.dt))
            p = F.mse_loss(v.float(), r - x0)
            if volta: p.backward()
            return p.item()

        def confere():
            """a mesma conta feita pelo modelo oficial: se der diferente, o treino esta errado"""
            i = 0; x0 = lats[i].to(dev, torch.float32); r = torch.randn(x0.shape, generator=torch.Generator().manual_seed(1)).to(dev); s = torch.tensor(.6, device=dev)
            xt = ((1 - s) * x0 + s * r).to(T.dt); c = conds[i].to(dev, T.dt)
            with torch.no_grad():
                meu = T.passo(xt, s, c).float(); mm.in_training = False; xt, c = xt.to(torch.bfloat16), c.to(torch.bfloat16)
                try: deles = dm(xt.clone(), s.reshape(1).to(xt.dtype), c.clone(), transformer_options={}).float()
                finally: mm.in_training = True
            return (lambda e: round(e, 4) if math.isfinite(e) else 9.0)(((meu - deles).norm() / deles.norm()).item())

        def quanto(n=3):
            if cuda: torch.cuda.synchronize()
            t, k, ruim = time.time(), 0, False
            while k < n:  # solta o gradiente a cada imagem, como no treino: juntar tres estourou a memoria da T4 (31/12/2026)
                try:
                    p = um(k % len(lats), .5); ruim = ruim or not math.isfinite(p) or not all(torch.isfinite(q.grad).all() for q in params if q.grad is not None); k += 1
                except torch.OutOfMemoryError:
                    if not T.livres: raise
                    T.livres = max(0, T.livres - blocos // 6); testes["livres"] = T.livres; t, k = time.time(), 0
                opt.zero_grad(set_to_none=True)
                if cuda and k == 0: gc.collect(); torch.cuda.empty_cache()
            if cuda: torch.cuda.synchronize()
            return 1e9 if ruim else (time.time() - t) / n

        rel["diferenca_do_oficial"] = confere(); print("DEDALO confere", rel["diferenca_do_oficial"], flush=True)
        # a sonda: quantos blocos cabem sem refazer a conta, e qual atencao e mais rapida nesta placa
        testes = {}
        for livres in ([blocos, blocos * 2 // 3, blocos // 3, 0] if cuda else [blocos, 0]):
            try:
                T.livres = livres; um(0, .5); opt.zero_grad(set_to_none=True); testes["livres"] = livres; break
            except torch.OutOfMemoryError:
                opt.zero_grad(set_to_none=True); gc.collect(); torch.cuda.empty_cache()
        else:
            raise RuntimeError("nao coube na placa nem refazendo todos os blocos")
        # medido na T4 em 31/12/2026: atencao em fp16 = 5,1 s por passo, em bf16 = 8,2 s, tudo em fp16 = resposta invalida. Por isso a sonda longa so roda se pedir ("sonda": true)
        T.atencao = torch.float16 if cuda else torch.bfloat16; nome = "fp16" if cuda else "bf16"; testes[nome] = round(quanto(), 3)
        if cuda and (testes["fp16"] > 1e8 or R.get("sonda")):
            T.atencao = torch.bfloat16; testes["bf16"] = round(quanto(), 3)
            if testes["fp16"] < testes["bf16"]: T.atencao = torch.float16
        testes["usou"] = [str(T.dt), str(T.atencao)]
        rel["sonda"] = testes; rel["sonda_s"] = round(time.time() - t0); print("DEDALO sonda", testes, flush=True)

        def avalia():
            """a perda sempre no mesmo ruido, para comparar antes e depois sem sorte"""
            h, ps = torch.Generator().manual_seed(123), []
            with torch.no_grad():
                for i in range(min(6, len(lats))):
                    for sg in (.35, .65, .9):
                        x0 = lats[i].to(dev, torch.float32); r = torch.randn(x0.shape, generator=h).to(dev); s = torch.tensor(sg, device=dev)
                        ps.append(F.mse_loss(T.passo(((1 - s) * x0 + s * r).to(T.dt), s, conds[i].to(dev, T.dt)).float(), r - x0).item())
            return round(sum(ps) / len(ps), 4)
        rel["perda_antes"] = avalia()
        soma, ti, feitos, pontos = [], time.time(), 0, set(R.get("pontos", []))
        aquece = R.get("aquece", 20)
        for k in range(passos):
            for gr in opt.param_groups: gr["lr"] = taxa * min(1, (k + 1) / aquece)
            try:
                p = um()
            except torch.OutOfMemoryError:
                if not T.livres: raise
                opt.zero_grad(set_to_none=True); gc.collect(); torch.cuda.empty_cache(); T.livres = max(0, T.livres - blocos // 6); rel["livres_final"] = T.livres; continue
            if math.isfinite(p):
                torch.nn.utils.clip_grad_norm_(params, 1.0); opt.step(); soma.append(p); feitos += 1
            else:
                rel["passos_ruins"] = rel.get("passos_ruins", 0) + 1
            opt.zero_grad(set_to_none=True)
            if (k + 1) % 25 == 0 or k + 1 == passos:
                rel["perdas"].append([k + 1, round(sum(soma[-25:]) / max(1, len(soma[-25:])), 4)]); print(f"DEDALO passo {k + 1}/{passos} perda {rel['perdas'][-1][1]} {(time.time() - ti) / (k + 1):.2f} s por passo", flush=True)
                comfy.utils.ProgressBar(passos).update_absolute(k + 1)
            if k + 1 in pontos and k + 1 < passos: T.salva(f"{saida}_p{k + 1}.safetensors")
            if time.time() > fim: rel["parou_no_limite"] = True; break
        rel.update(passos_feitos=feitos, treino_s=round(time.time() - ti), s_por_passo=round((time.time() - ti) / max(1, feitos), 3), vram_pico_gb=round(torch.cuda.max_memory_allocated() / 1e9, 1) if cuda else 0)
        rel["perda_depois"] = avalia(); T.salva(saida + ".safetensors")


NODE_CLASS_MAPPINGS = {"DedaloTreina": DedaloTreina}
