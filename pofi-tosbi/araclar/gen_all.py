import json, sys, time, urllib.request, os
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lines import V, L
def go(item):
    fn, who, text = item
    out = f"b01/raw/{fn}.mp3"
    if os.path.exists(out): return fn, "skip"
    body = json.dumps({"text": text, "model_id": "eleven_v3", "language_code": "tr", "voice_settings": {"stability": 0.5}}).encode()
    for attempt in range(5):
        req = urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{V[who]}?output_format=mp3_44100_128",
            data=body, headers={"xi-api-key": "dummy", "Content-Type": "application/json"})
        try:
            data = urllib.request.urlopen(req, timeout=180).read()
            open(out, "wb").write(data); return fn, "ok"
        except urllib.error.HTTPError as e:
            msg = e.read().decode()[:200]
            if e.code == 429: time.sleep(5 * (attempt + 1)); continue
            return fn, f"ERR {e.code} {msg}"
    return fn, "ERR retries"
with ThreadPoolExecutor(3) as ex:
    for r in ex.map(go, L): print(*r)
