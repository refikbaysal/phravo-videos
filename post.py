#!/usr/bin/env python3
"""Sıradaki Phravo Reels'ini Instagram'a paylaşır ve state.json'u günceller.

Erişim anahtarı kodda YOK: ortamın ağ vekili graph.facebook.com isteklerine kendisi ekler.
Kullanım:  python3 post.py            (sıradaki bölüm)
           python3 post.py --dry-run  (paylaşmadan kontrol)
"""
import json, subprocess, sys, time, urllib.parse
from datetime import datetime, timezone, timedelta

IG_USER = "17841480300895781"
API = "https://graph.facebook.com/v21.0"
PAGES = "https://raw.githubusercontent.com/refikbaysal/phravo-videos/main"
TR = timezone(timedelta(hours=3))

def call(method, path, params=None):
    url = f"{API}/{path}"
    cmd = ["curl", "-sS", "--max-time", "120", "-X", method]
    if params:
        for k, v in params.items():
            cmd += ["--data-urlencode", f"{k}={v}"] if method == "POST" else []
        if method == "GET":
            url += "?" + urllib.parse.urlencode(params)
    out = subprocess.run(cmd + [url], capture_output=True, text=True).stdout
    data = json.loads(out or "{}")
    if "error" in data:
        raise RuntimeError(f"{path}: {data['error'].get('message')}")
    return data

def local_ok(rel):
    # Instagram dosyayı kendi sunucularından indirir; burada depodaki dosyanın varlığını kontrol ederiz.
    import os
    return os.path.isfile(rel) and os.path.getsize(rel) > 0

def first_line(text):
    """Açıklamanın ilk satırını tırnak, emoji ve boşluk farklarından arındırır (elle paylaşımlarda bunlar değişebiliyor)."""
    line = (text or "").strip().split("\n")[0].lower()
    return " ".join("".join(ch if ch.isalnum() else " " for ch in line).split())

def posted_on_instagram(caps):
    """Instagram'daki gönderilerden hangi bölümlerin paylaşıldığını ve bugün Reels paylaşılıp paylaşılmadığını bulur.
    (Kaydın tek doğru kaynağı Instagram'ın kendisi; GitHub'a yazmaya gerek yok.)"""
    data = call("GET", f"{IG_USER}/media", {"fields": "id,media_type,caption,timestamp,permalink", "limit": "100"})["data"]
    done, today_reel = set(), None
    today = datetime.now(TR).date()
    for m in data:
        if m.get("media_type") != "VIDEO":   # kaydırmalı gönderiler aynı soruyla başlar; Reels sayılmaz
            continue
        cap = first_line(m.get("caption"))
        for k, ep in caps.items():
            if cap.startswith(first_line(ep["caption"])):
                done.add(int(k))
                ts = datetime.strptime(m["timestamp"], "%Y-%m-%dT%H:%M:%S%z").astimezone(TR)
                if ts.date() == today:
                    today_reel = (int(k), m.get("permalink"))
    return done, today_reel

def main():
    dry = "--dry-run" in sys.argv
    state = json.load(open("state.json"))
    caps = json.load(open("captions.json"))
    done, today_reel = posted_on_instagram(caps)
    if today_reel:
        print(f"ATLANDI: bugün zaten bir bölüm paylaşılmış (bölüm {today_reel[0]}: {today_reel[1]}).")
        return 0
    remaining = sorted(int(k) for k in caps if int(k) not in done)
    if not remaining:
        print("BİTTİ: paylaşılacak bölüm kalmadı.")
        return 0
    n = remaining[0]
    ep = caps[str(n)]
    video = f"{PAGES}/" + ep.get("video", f"videos/ingilizce_kalip_{n:02d}_{ep['slug']}.mp4")
    cover = f"{PAGES}/covers/kapak_{n:02d}_{ep['slug']}.jpg"
    for u in (video, cover):
        rel = u[len(PAGES) + 1:]
        if not local_ok(rel):
            raise RuntimeError(f"Dosya depoda yok: {rel}")
    if dry:
        print(f"KURU ÇALIŞTIRMA: bölüm {n} ({ep['pattern']}) hazır.\n{video}\n{cover}")
        return 0

    c = call("POST", f"{IG_USER}/media", {
        "media_type": "REELS", "video_url": video, "cover_url": cover,
        "caption": ep["caption"], "share_to_feed": "true"})
    cid = c["id"]
    for _ in range(60):                      # en fazla ~10 dk işlenmesini bekle
        st = call("GET", cid, {"fields": "status_code,status"})
        if st.get("status_code") == "FINISHED":
            break
        if st.get("status_code") in ("ERROR", "EXPIRED"):
            raise RuntimeError(f"Instagram videoyu işleyemedi: {st}")
        time.sleep(10)
    else:
        raise RuntimeError("Video işleme zaman aşımına uğradı.")
    pub = call("POST", f"{IG_USER}/media_publish", {"creation_id": cid})
    mid = pub["id"]
    link = call("GET", mid, {"fields": "permalink"}).get("permalink", "")

    now = datetime.now(TR).strftime("%Y-%m-%d %H:%M")
    state["posted"].append({"episode": n, "pattern": ep["pattern"], "media_id": mid,
                            "permalink": link, "posted_at_tr": now})
    state["next"] = n + 1
    json.dump(state, open("state.json", "w"), ensure_ascii=False, indent=2)
    print(f"PAYLAŞILDI: bölüm {n} ({ep['pattern']}) · {now} · {link}")
    print(f"Sabit yorum için cevap: {ep['answer']}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
