"""2. bölümün müziklerini, "Köpük Köpük" şarkısını ve efektlerini ElevenLabs ile üretir.
1. bölümden aynen kullanılan müzik ve efektleri kopyalar. Var olan dosyaları atlar.
    python3 muzik_efekt_b02.py
Üretilen müzikleri ses tanımayla kontrol edin (1. bölümde "acele" içine vokal girmişti).
"""
import json, os, shutil, subprocess, concurrent.futures as cf

BURASI = os.path.dirname(os.path.abspath(__file__))
B1 = os.path.join(BURASI, '..', 'bolum01')
KOK = os.path.join(BURASI, '..', 'bolum02')
API = 'https://api.elevenlabs.io/v1'
SOZSUZ = ', purely instrumental, no vocals, no singing, no voice'

MUZIK = {
 'yagmur_sonrasi': (60000, "Bouncy playful children's cartoon music after the rain, ukulele, pizzicato strings, glockenspiel, 110 BPM, sunny and cheerful, loopable" + SOZSUZ),
 'kovalamaca': (40000, "Fast silly chase music for a children's cartoon, xylophone runs, slide whistle, woodblock, tuba bounce, 160 BPM, comedic" + SOZSUZ),
 'banyo': (60000, "Bubbly whimsical bath-time music for a children's cartoon, celesta, marimba, soft plucked strings, 100 BPM, light and funny, loopable" + SOZSUZ),
 'toplama': (30000, "Upbeat cleaning-up montage music for a children's cartoon, ukulele, hand claps, whistling-free, 120 BPM, busy and happy" + SOZSUZ),
}
TASI_MUZIK = ['jenerik', 'dogumgunu', 'kapanis']
TASI_EFEKT = ['kuslar', 'hapsirik', 'alkis', 'gecis', 'aksam_ortam', 'pop', 'fikir', 'tok_tok']

SARKI = {
 'positive_global_styles': ["cheerful Turkish children's song", "ukulele", "glockenspiel", "bubbly pops",
                            "hand claps", "115 BPM", "bright child-like voices with a warm female voice",
                            "simple catchy melody", "clear Turkish pronunciation"],
 'negative_global_styles': ["adult male voice", "rock", "dark", "rap"],
 'sections': [
  {'section_name': 'Nakarat 1', 'positive_local_styles': ['playful', 'voices singing together'],
   'negative_local_styles': [], 'duration_ms': 16000,
   'lines': ["Köpük köpük, pof pof pof!", "Banyo zamanı, hop hop hop!",
             "Kirler gitsin, şıp şıp şıp,", "Tertemiz olduk, pırıl pırıl!"]},
  {'section_name': 'Kıta 1', 'positive_local_styles': ['bouncy', 'storytelling'],
   'negative_local_styles': [], 'duration_ms': 16000,
   'lines': ["Önce eller, ovala ovala,", "Sonra kulaklar, arkası da!",
             "Kuyruk, kabuk, ayak parmakları,", "Köpük köpük, hepsi sırayla!"]},
  {'section_name': 'Nakarat 2', 'positive_local_styles': ['playful', 'voices singing together'],
   'negative_local_styles': [], 'duration_ms': 14000,
   'lines': ["Köpük köpük, pof pof pof!", "Banyo zamanı, hop hop hop!",
             "Kirler gitsin, şıp şıp şıp,", "Tertemiz olduk, pırıl pırıl!"]},
  {'section_name': 'Kıta 2', 'positive_local_styles': ['bouncy', 'gentle'],
   'negative_local_styles': [], 'duration_ms': 16000,
   'lines': ["Bir pompa köpük yeter bize,", "Fazlası taşar, gelir dizimize!",
             "Şırıl şırıl durulayalım,", "Havluya sarılıp ısınalım!"]},
  {'section_name': 'Son nakarat', 'positive_local_styles': ['happy', 'everyone singing', 'big finish'],
   'negative_local_styles': [], 'duration_ms': 16000,
   'lines': ["Köpük köpük, pof pof pof!", "Banyo zamanı, hop hop hop!",
             "Kirler gitsin, şıp şıp şıp,", "Tertemiz olduk, pırıl pırıl!"]},
 ]}

EFEKT = {
 'yagmur_dinme': (4.0, "last raindrops falling on leaves, rain slowly stopping"),
 'yagmur': (6.0, "light rain starting, drops pattering on a wooden table"),
 'slap': (1.2, "big cartoon splash, jumping into a muddy puddle, splat"),
 'kayma': (2.0, "sliding fast on slippery wet mud, cartoon whoosh"),
 'camur_topu': (1.0, "squishy mud ball hitting and splatting, cartoon"),
 'fit': (0.8, "quick cartoon retract pop, turtle hiding in its shell"),
 'kosma_hizli': (2.5, "very fast tiny cartoon footsteps running away, comedic"),
 'pompa': (1.5, "soap pump bottle squirt, three quick pumps"),
 'likir': (2.5, "liquid soap glugging out of a bottle, glug glug"),
 'kopuk_kabarma': (4.0, "foam bubbling and rising, growing fizzing bubbles, cartoon"),
 'blop': (0.8, "big soft cartoon bubble pop"),
 'kopuk_dalgasi': (3.0, "soft whooshing wave of thick foam sliding along a floor"),
 'kayip_dusme': (2.0, "cartoon slip and fall with a boing, objects flying"),
 'fon': (4.0, "hair dryer turning on and running"),
 'parilti': (1.5, "magical sparkle shine bling, cartoon"),
 'donma': (1.2, "cartoon freeze frame record scratch"),
 'su_akan': (5.0, "bath tub filling with running water"),
 'kahkaha': (2.5, "cartoon slide whistle going up, comedic"),
}


def curl(url, body, cikti):
    r = subprocess.run(['curl', '-s', '-o', cikti, '-w', '%{http_code}', url,
                        '-H', 'xi-api-key: proxy-injected', '-H', 'Content-Type: application/json',
                        '-d', json.dumps(body), '--max-time', '600'], capture_output=True, text=True)
    return r.stdout


def is_(ad, url, body, cikti):
    if os.path.exists(cikti) and os.path.getsize(cikti) > 5000:
        return ad, 'var'
    kod = curl(url, body, cikti)
    if kod != '200':
        msg = open(cikti, errors='ignore').read()[:200]
        os.remove(cikti)
        return ad, f'HATA {kod} {msg}'
    return ad, 'ok'


if __name__ == '__main__':
    for d in ('muzik', 'efekt'):
        os.makedirs(os.path.join(KOK, d), exist_ok=True)
    for ad in TASI_MUZIK:
        shutil.copy(os.path.join(B1, 'muzik', ad + '.mp3'), os.path.join(KOK, 'muzik', ad + '.mp3'))
    for ad in TASI_EFEKT:
        shutil.copy(os.path.join(B1, 'efekt', ad + '.mp3'), os.path.join(KOK, 'efekt', ad + '.mp3'))
    isler = [('kopuk_sarkisi', f'{API}/music', {'composition_plan': SARKI},
              os.path.join(KOK, 'muzik', 'kopuk_sarkisi.mp3'))]
    for ad, (ms, istem) in MUZIK.items():
        isler.append((ad, f'{API}/music', {'prompt': istem, 'music_length_ms': ms,
                                           'force_instrumental': True},
                      os.path.join(KOK, 'muzik', ad + '.mp3')))
    for ad, (sn, istem) in EFEKT.items():
        isler.append((ad, f'{API}/sound-generation', {'text': istem, 'duration_seconds': sn,
                                                      'prompt_influence': 0.5},
                      os.path.join(KOK, 'efekt', ad + '.mp3')))
    with cf.ThreadPoolExecutor(2) as ex:
        for ad, durum in ex.map(lambda a: is_(*a), isler):
            print(ad, durum, flush=True)
