"""Her replik için ElevenLabs konuşmadan yazıya ile kelime zamanlarını çıkarır.
Çıktı: bolumNN/kelimeler.json   kullanım: python3 kelime_zamanlari.py [bolum02]  {dosya: [[kelime, baş, son], ...]}"""
import glob, json, os, subprocess, sys, time
KOK = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', sys.argv[1] if len(sys.argv) > 1 else 'bolum01')
cikti = os.path.join(KOK, 'kelimeler.json')
veri = json.load(open(cikti)) if os.path.exists(cikti) else {}
for yol in sorted(glob.glob(os.path.join(KOK, 'ses', '*.mp3'))):
    ad = os.path.basename(yol)[:-4]
    if ad in veri:
        continue
    for deneme in range(6):
        r = subprocess.run(['curl', '-s', '-X', 'POST', 'https://api.elevenlabs.io/v1/speech-to-text',
                            '-H', 'xi-api-key: proxy-injected', '-F', 'model_id=scribe_v1',
                            '-F', 'language_code=tr', '-F', f'file=@{yol}'], capture_output=True, text=True)
        try:
            d = json.loads(r.stdout)
        except Exception:
            d = {}
        if 'words' in d:
            veri[ad] = [[w['text'], round(w['start'], 3), round(w['end'], 3)]
                        for w in d['words'] if w.get('type') == 'word']
            print(ad, ' '.join(w[0] for w in veri[ad]), flush=True)
            break
        time.sleep(8)
    json.dump(veri, open(cikti, 'w'), ensure_ascii=False, indent=0)
