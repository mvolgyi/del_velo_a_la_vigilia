"""
Retoques con ComfyUI local para el pack: Z-Image Turbo (Apache 2.0) a denoise bajo sobre arte que ya existe
(costuras de texturas, variación de baldosas) y BiRefNet (MIT) para recortar. Adaptado de
orbis-arcana/dungeondraft/tools/generar_pack.py. Requiere Pillow y numpy (Python de ComfyUI).
"""
import io, os, sys

import numpy as np
from PIL import Image, ImageFilter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import comfy  # noqa: E402

TMP = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "pack", "crudo", ".tmp")


def _zimage(prompt, w, h, seed, latente=None, denoise=1.0):
    wf = {
        "1": {"class_type": "UNETLoader", "inputs": {"unet_name": "z_image_turbo_bf16.safetensors", "weight_dtype": "default"}},
        "2": {"class_type": "CLIPLoader", "inputs": {"clip_name": "qwen_3_4b.safetensors", "type": "lumina2", "device": "default"}},
        "3": {"class_type": "VAELoader", "inputs": {"vae_name": "z_image_ae.safetensors"}},
        "4": {"class_type": "ModelSamplingAuraFlow", "inputs": {"model": ["1", 0], "shift": 3}},
        "5": {"class_type": "CLIPTextEncode", "inputs": {"clip": ["2", 0], "text": prompt}},
        "6": {"class_type": "ConditioningZeroOut", "inputs": {"conditioning": ["5", 0]}},
        "7": {"class_type": "EmptySD3LatentImage", "inputs": {"width": w, "height": h, "batch_size": 1}},
        "8": {"class_type": "KSampler", "inputs": {"model": ["4", 0], "positive": ["5", 0], "negative": ["6", 0],
              "latent_image": latente or ["7", 0], "seed": seed, "steps": 8, "cfg": 1, "sampler_name": "res_multistep",
              "scheduler": "simple", "denoise": denoise}},
        "9": {"class_type": "VAEDecode", "inputs": {"samples": ["8", 0], "vae": ["3", 0]}},
        "10": {"class_type": "SaveImage", "inputs": {"images": ["9", 0], "filename_prefix": "dvv-pack"}},
    }
    if latente is not None:
        del wf["7"]
    return wf


def _subir(img, nombre):
    os.makedirs(TMP, exist_ok=True)
    p = os.path.join(TMP, nombre)
    img.save(p)
    n = comfy.subir(p)
    os.remove(p)
    return n


def img2img(img, prompt, seed, denoise=0.3, mascara=None):
    """Repinta img (opcionalmente solo donde la máscara es blanca, pegado con borde difuminado)."""
    na = _subir(img.convert("RGB"), "in.png")
    wf = _zimage(prompt, img.width, img.height, seed, latente=["32", 0], denoise=denoise)
    wf["30"] = {"class_type": "LoadImage", "inputs": {"image": na}}
    wf["31"] = {"class_type": "VAEEncode", "inputs": {"pixels": ["30", 0], "vae": ["3", 0]}}
    if mascara is not None:
        nb = _subir(Image.merge("RGBA", (*img.convert("RGB").split(), mascara.point(lambda v: 255 - v))), "mask.png")
        wf["33"] = {"class_type": "LoadImage", "inputs": {"image": nb}}
        wf["32"] = {"class_type": "SetLatentNoiseMask", "inputs": {"samples": ["31", 0], "mask": ["33", 1]}}
    else:
        wf["32"] = wf.pop("31")
        wf["32"]["inputs"]["pixels"] = ["30", 0]
    res, _ = comfy.correr(wf, ["10"])
    nuevo = Image.open(io.BytesIO(res["10"])).convert("RGB").resize(img.size, Image.LANCZOS)
    if mascara is None:
        return nuevo
    return Image.composite(nuevo, img.convert("RGB"), mascara.filter(ImageFilter.GaussianBlur(10)))


def tileable(img, prompt, seed, denoise=0.4):
    """Hace tileable una imagen cuadrada: mezcla con su copia corrida media vuelta en un marco junto a los bordes,
    corre media vuelta y repinta la cruz central (y luego los dos cruces de la cruz con el borde) a denoise bajo."""
    n = img.width
    a = np.asarray(img.convert("RGB")).astype(np.float32)
    b = np.roll(a, (n // 2, n // 2), axis=(0, 1))
    d = np.minimum(np.arange(n), n - 1 - np.arange(n)) / (n / 8)
    w1 = np.clip(d, 0, 1); w1 = w1 * w1 * (3 - 2 * w1)
    w = np.outer(w1, w1)[..., None]
    t = Image.fromarray((w * a + (1 - w) * b).clip(0, 255).astype(np.uint8))
    r1 = Image.fromarray(np.roll(np.asarray(t), (n // 2, n // 2), axis=(0, 1)))
    m1 = Image.new("L", img.size, 0)
    banda = n // 4
    m1.paste(255, (n // 2 - banda // 2, 0, n // 2 + banda // 2, n))
    m1.paste(255, (0, n // 2 - banda // 2, n, n // 2 + banda // 2))
    a1 = img2img(r1, prompt, seed + 1, denoise, m1)
    r2 = Image.fromarray(np.roll(np.asarray(a1), (n // 4, n // 4), axis=(0, 1)))
    m2 = Image.new("L", img.size, 0)
    lado = n // 3
    for cx, cy in ((3 * n // 4, n // 4), (n // 4, 3 * n // 4)):
        m2.paste(255, (cx - lado // 2, cy - lado // 2, cx + lado // 2, cy + lado // 2))
    return img2img(r2, prompt, seed + 2, denoise, m2)


def birefnet(img):
    """Máscara (L) de objeto/fondo."""
    n = _subir(img.convert("RGB"), "obj.png")
    wf = {
        "1": {"class_type": "LoadImage", "inputs": {"image": n}},
        "2": {"class_type": "LoadBackgroundRemovalModel", "inputs": {"bg_removal_name": "birefnet.safetensors"}},
        "3": {"class_type": "RemoveBackground", "inputs": {"bg_removal_model": ["2", 0], "image": ["1", 0]}},
        "4": {"class_type": "MaskToImage", "inputs": {"mask": ["3", 0]}},
        "5": {"class_type": "SaveImage", "inputs": {"images": ["4", 0], "filename_prefix": "dvv-mascara"}},
    }
    res, _ = comfy.correr(wf, ["5"])
    return Image.open(io.BytesIO(res["5"])).convert("L")
