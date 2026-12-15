import json, sys, urllib.request
fn, vid, text = sys.argv[1], sys.argv[2], sys.argv[3]
body = json.dumps({"text": text, "model_id": "eleven_v3", "language_code": "tr",
                   "voice_settings": {"stability": 0.5}}).encode()
req = urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{vid}?output_format=mp3_44100_128",
    data=body, headers={"xi-api-key": "dummy", "Content-Type": "application/json"})
try:
    r = urllib.request.urlopen(req, timeout=180)
except urllib.error.HTTPError as e:
    print(fn, e.code, e.read().decode()[:400]); sys.exit(1)
open(fn, "wb").write(r.read()); print("ok", fn)
