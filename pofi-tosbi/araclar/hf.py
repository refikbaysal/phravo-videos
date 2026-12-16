"""Higgsfield yardımcıları: yükleme, görsel düzenleme, görselden video."""
import os, sys, json, time, urllib.request
os.environ.setdefault("HF_KEY", "proxy-injected")
import higgsfield_client as hc
from higgsfield_client.http.client import SyncClient
C = SyncClient()
CACHE = "/tmp/claude-0/s/692782851177/scratchpad/hf_uploads.json"

def up(path):
    cache = json.load(open(CACHE)) if os.path.exists(CACHE) else {}
    key = f"{path}:{os.path.getmtime(path)}"
    if key not in cache:
        cache[key] = C.upload_file(path)
        json.dump(cache, open(CACHE, "w"))
    return cache[key]

def run(slug, args):
    t = time.time()
    r = C.subscribe(slug, arguments=args) if hasattr(C, "subscribe") else hc.subscribe(slug, arguments=args)
    print(f"[{slug}] {time.time()-t:.0f} sn", file=sys.stderr)
    return r

def save(url, out):
    urllib.request.urlretrieve(url, out); return out

def kare(prompt, refs, out, ar="16:9"):
    r = run("kling-image/v4.0/edit", {"prompt": prompt, "image_urls": [up(p) for p in refs], "resolution": "2k", "aspect_ratio": ar})
    return save(r["images"][0]["url"], out), r

def video(img, prompt, out, dur=5):
    r = run("kling-video/v3.0/std/image-to-video", {"image_url": up(img), "prompt": prompt, "duration": dur, "sound": "off"})
    return save(r["video"]["url"], out), r
