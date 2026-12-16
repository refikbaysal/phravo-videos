"""1. bölümün müziklerini ve ses efektlerini ElevenLabs ile üretir.
Çalıştırma: python3 muzik_efekt.py  (var olan dosyaları atlar)"""
import json, os, sys, subprocess, concurrent.futures as cf

KOK = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'bolum01')
API = 'https://api.elevenlabs.io/v1'

MUZIK = {
 'jenerik': (12000, "Cheerful upbeat children's cartoon theme intro, ukulele, xylophone, glockenspiel, hand claps, bouncy bass, 120 BPM, bright and happy, instrumental, no vocals, clear ending"),
 'bahce': (60000, "Light playful background music for a children's cartoon in a sunny garden, soft ukulele and pizzicato strings, gentle glockenspiel, 105 BPM, calm and warm, instrumental, no vocals, loopable"),
 'firin': (60000, "Cozy bouncy background music for a children's cartoon in a small bakery, accordion, ukulele, light percussion, 110 BPM, warm and curious, instrumental, no vocals, loopable"),
 'acele': (20000, "Fast comedic hurry-up music for a children's cartoon, quick pizzicato, xylophone runs, woodblock, 150 BPM, playful mischief, purely instrumental, no vocals, no singing, no voice"),
 'uzgun': (35000, "Gentle sad music for a children's cartoon, soft piano and celesta, slow 70 BPM, tender, not too dark, instrumental, no vocals"),
 'dede': (45000, "Warm wise gentle music for a children's cartoon, grandfather giving advice, soft acoustic guitar and warm strings, 80 BPM, hopeful, instrumental, no vocals"),
 'dogumgunu': (40000, "Joyful celebration music for a children's cartoon birthday party at sunset, ukulele, glockenspiel, claps, warm strings, 115 BPM, happy and heartwarming, instrumental, no vocals"),
 'kapanis': (15000, "Cheerful children's cartoon ending theme, ukulele, xylophone, claps, 120 BPM, happy goodbye, instrumental, no vocals, clear final ending"),
}

SARKI = {
 'positive_global_styles': ["cheerful Turkish children's song", "ukulele", "xylophone", "hand claps", "110 BPM", "bright child-like voices", "simple catchy melody"],
 'negative_global_styles': ["adult voice", "rock", "dark"],
 'sections': [
  {'section_name': 'Nakarat 1', 'positive_local_styles': ['playful', 'child voices singing together'], 'negative_local_styles': [], 'duration_ms': 14000,
   'lines': ["Kabar kabar hamurcuk, uyu biraz yumurcuk,", "Biz sayarken bir iki üç, sen büyürsün güç güç güç!"]},
  {'section_name': 'Nakarat 2', 'positive_local_styles': ['happy', 'child voices singing together', 'big finish'], 'negative_local_styles': [], 'duration_ms': 16000,
   'lines': ["Kabar kabar hamurcuk, sabret biraz yumurcuk,", "Az kaldı az, bekle biraz, en güzel simit sen olacaksın!"]},
 ]}

EFEKT = {
 'telefon': (3.0, "old rotary telephone ringing, two rings, cartoon style"),
 'tok_tok': (1.2, "two knocks on a hard stone object, tok tok, cartoon"),
 'firin_kapak': (1.8, "heavy iron oven door opening with a creak and a whoosh of hot air"),
 'un_puf': (1.0, "soft puff of flour powder bursting, cartoon"),
 'hapsirik': (1.8, "cute cartoon animal sneeze, achoo, followed by a giggle"),
 'kirt': (1.0, "biting a rock hard biscuit, hard crunch clank, cartoon"),
 'duman': (1.6, "puff of smoke from an oven, cartoon poof"),
 'yogurma': (3.0, "kneading soft dough on a wooden table, squishy patting sounds"),
 'surpriz': (2.5, "party popper pop followed by confetti and a small happy cheer"),
 'kuslar': (12.0, "gentle morning garden ambience with birds chirping softly"),
 'firin_ortam': (12.0, "cozy bakery ambience, wood fire crackling softly in an oven"),
 'aksam_ortam': (12.0, "calm evening garden ambience with crickets"),
 'fikir': (1.0, "magical idea ding, bright chime, cartoon"),
 'pop': (0.5, "small cute pop sound, cartoon bubble pop"),
 'tik_tak': (4.0, "wall clock ticking slowly"),
 'hayal': (2.0, "dreamy magical sparkle shimmer, harp glissando"),
 'womp': (2.0, "sad trombone womp womp, cartoon fail"),
 'kosma': (2.5, "small cartoon footsteps running quickly on stone path"),
 'kum_ters': (1.0, "glass hourglass placed on a wooden table, soft clink"),
 'vay': (1.5, "magical rising sparkle reveal, cartoon wow"),
 'alkis': (3.0, "small family applauding and cheering happily"),
 'tepsi': (1.5, "metal baking tray sliding into a stone oven"),
 'zipla': (0.8, "cartoon boing jump"),
 'gecis': (1.0, "soft whoosh transition, cartoon"),
}


def curl(url, body, cikti):
    r = subprocess.run(['curl', '-s', '-o', cikti, '-w', '%{http_code}', '-X', 'POST', url,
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


isler = []
for ad, (ms, prompt) in MUZIK.items():
    isler.append((ad, f'{API}/music', {'prompt': prompt, 'music_length_ms': ms,
                                       'force_instrumental': True},
                  os.path.join(KOK, 'muzik', ad + '.mp3')))
isler.append(('sarki', f'{API}/music', {'composition_plan': SARKI},
              os.path.join(KOK, 'muzik', 'sarki.mp3')))
for ad, (sn, prompt) in EFEKT.items():
    isler.append((ad, f'{API}/sound-generation', {'text': prompt, 'duration_seconds': sn,
                                                  'prompt_influence': 0.5},
                  os.path.join(KOK, 'efekt', ad + '.mp3')))
with cf.ThreadPoolExecutor(2) as ex:
    for ad, durum in ex.map(lambda a: is_(*a), isler):
        print(ad, durum, flush=True)
