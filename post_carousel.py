#!/usr/bin/env python3
"""Bir kaydırmalı gönderiyi (carousel) Instagram'a paylaşır.
Kullanım: python3 post_carousel.py 01
Erişim anahtarı kodda YOK: ağ vekili graph.facebook.com isteklerine kendisi ekler.
Paylaşımlar carousel_posts.json dosyasına kaydedilir (Reels kaydı state.json'a dokunmaz).
"""
import glob, json, os, subprocess, sys, time, urllib.parse
from datetime import datetime, timezone, timedelta

IG_USER = "17841480300895781"
API = "https://graph.facebook.com/v21.0"
RAW = "https://raw.githubusercontent.com/refikbaysal/phravo-videos/main"
TR = timezone(timedelta(hours=3))

def call(method, path, params):
    cmd, url = ["curl", "-sS", "--max-time", "120", "-X", method], f"{API}/{path}"
    if method == "POST":
        for k, v in params.items():
            cmd += ["--data-urlencode", f"{k}={v}"]
    else:
        url += "?" + urllib.parse.urlencode(params)
    data = json.loads(subprocess.run(cmd + [url], capture_output=True, text=True).stdout or "{}")
    if "error" in data:
        raise RuntimeError(f"{path}: {data['error'].get('message')}")
    return data

def wait_ready(cid, label):
    for _ in range(60):
        st = call("GET", cid, {"fields": "status_code,status"})
        if st.get("status_code") == "FINISHED":
            return
        if st.get("status_code") in ("ERROR", "EXPIRED"):
            raise RuntimeError(f"{label} işlenemedi: {st}")
        time.sleep(5)
    raise RuntimeError(f"{label} zaman aşımı")

def main():
    num = sys.argv[1]
    folder = f"carousel/{num}"
    slides = sorted(glob.glob(f"{folder}/*.jpg") + glob.glob(f"{folder}/*.mp4"))   # görsel ve video karışık olabilir
    if not 2 <= len(slides) <= 20:
        raise RuntimeError(f"{folder}: 2–20 arası slayt olmalı, {len(slides)} bulundu")
    caption = open(f"{folder}/caption.txt").read().strip()
    # çift paylaşım koruması: aynı açıklamalı gönderi Instagram'da zaten varsa paylaşma
    recent = call("GET", f"{IG_USER}/media", {"fields": "caption,permalink", "limit": "100"})["data"]
    for m in recent:
        if (m.get("caption") or "").strip() == caption:
            print(f"ATLANDI: bu kaydırmalı gönderi zaten paylaşılmış · {m.get('permalink')}")
            return
    children = []
    for p in slides:
        c = call("POST", f"{IG_USER}/media", {
            **({"media_type": "VIDEO", "video_url": f"{RAW}/{p}"} if p.endswith(".mp4") else {"image_url": f"{RAW}/{p}"}),
            "is_carousel_item": "true"})
        wait_ready(c["id"], os.path.basename(p))
        children.append(c["id"])
    parent = call("POST", f"{IG_USER}/media", {"media_type": "CAROUSEL", "children": ",".join(children),
                                                "caption": caption})
    wait_ready(parent["id"], "carousel")
    mid = call("POST", f"{IG_USER}/media_publish", {"creation_id": parent["id"]})["id"]
    link = call("GET", mid, {"fields": "permalink"}).get("permalink", "")
    log = json.load(open("carousel_posts.json")) if os.path.exists("carousel_posts.json") else []
    log.append({"carousel": num, "slides": len(slides), "media_id": mid, "permalink": link,
                "posted_at_tr": datetime.now(TR).strftime("%Y-%m-%d %H:%M")})
    json.dump(log, open("carousel_posts.json", "w"), ensure_ascii=False, indent=2)
    print(f"PAYLAŞILDI: kaydırmalı gönderi {num} ({len(slides)} slayt) · {link}")

if __name__ == "__main__":
    main()
