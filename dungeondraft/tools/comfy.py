"""
Cliente mínimo de ComfyUI (http://127.0.0.1:8188). Solo biblioteca estándar.
Copiado de orbis-arcana/libro/tools/comfy.py.
"""
import json, os, time, uuid, urllib.parse, urllib.request

COMFY = os.environ.get("COMFY_URL", "http://127.0.0.1:8188")


def post(path, data):
    req = urllib.request.Request(COMFY + path, data=json.dumps(data).encode(), headers={"Content-Type": "application/json"})
    return json.load(urllib.request.urlopen(req))


def get(path):
    return urllib.request.urlopen(COMFY + path)


def vivo():
    stats = json.load(urllib.request.urlopen(COMFY + "/system_stats", timeout=10))
    return stats["devices"][0]["vram_free"] / 2**30


def subir(path):
    """Sube una imagen a la carpeta input de ComfyUI y devuelve el nombre con el que quedó."""
    boundary = uuid.uuid4().hex
    name = f"dvv-{uuid.uuid4().hex[:8]}-{os.path.basename(path)}"
    with open(path, "rb") as f:
        data = f.read()
    body = (f"--{boundary}\r\nContent-Disposition: form-data; name=\"image\"; filename=\"{name}\"\r\n"
            f"Content-Type: image/png\r\n\r\n").encode() + data + (
            f"\r\n--{boundary}\r\nContent-Disposition: form-data; name=\"overwrite\"\r\n\r\ntrue\r\n--{boundary}--\r\n").encode()
    req = urllib.request.Request(COMFY + "/upload/image", data=body,
                                 headers={"Content-Type": f"multipart/form-data; boundary={boundary}"})
    return json.load(urllib.request.urlopen(req))["name"]


def correr(wf, nodos, timeout=1800):
    """Encola y devuelve ({nodo: bytes png}, segundos)."""
    pid = post("/prompt", {"prompt": wf})["prompt_id"]
    t0 = time.time()
    while True:
        hist = json.load(get(f"/history/{pid}"))
        if pid in hist:
            st = hist[pid].get("status", {})
            if st.get("status_str") == "error":
                msgs = [m for m in st.get("messages", []) if m[0] == "execution_error"]
                raise RuntimeError(f"ComfyUI falló: {msgs[-1][1].get('exception_message', '')[:400] if msgs else st}")
            outs = hist[pid].get("outputs", {})
            if all(outs.get(n) for n in nodos):
                break
        if time.time() - t0 > timeout:
            raise TimeoutError("ComfyUI no terminó a tiempo")
        time.sleep(0.5)
    res = {}
    for n in nodos:
        img = outs[n]["images"][0]
        q = urllib.parse.urlencode({"filename": img["filename"], "subfolder": img["subfolder"], "type": img["type"]})
        res[n] = get(f"/view?{q}").read()
    return res, round(time.time() - t0, 1)
