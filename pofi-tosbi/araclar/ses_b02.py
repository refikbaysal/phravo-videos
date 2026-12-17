"""2. bölüm seslendirmesi (ElevenLabs eleven_v3).

Ham kayıt bolum02/ses_ham/, son hali bolum02/ses/ (Pofi ve Tosbi perdesi yükseltilir,
"ikisi"/"hepsi" satırları her ses için ayrı üretilip karıştırılır). Var olanları atlar.
    python3 ses_b02.py
"""
import json, os, subprocess, sys, time, urllib.request
from concurrent.futures import ThreadPoolExecutor

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lines import V

KOK = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'bolum02')
HAM, SES = os.path.join(KOK, 'ses_ham'), os.path.join(KOK, 'ses')
PERDE = 'asetrate=44100*1.19,aresample=44100,atempo=0.92'
IKISI = ('pofi', 'tosbi')
HEPSI = ('pofi', 'tosbi', 'anne', 'dede', 'baba')

L = [
 ("c02_pofi", "pofi", "[excited, shouting] Yağmur bitti! Su birikintisi zamanı!"),
 ("c03_tosbi", "tosbi", "[calm, matter-of-fact] Pofi, çizmelerin ters."),
 ("c03_pofi", "pofi", "[cheerful, cheeky] Böylesi daha hızlı!"),
 ("c05_tosbi", "tosbi", "[deadpan, flat] Teşekkürler Pofi."),
 ("c06_tosbi", "tosbi", "[delighted squeal] Hiiiii!"),
 ("c06_pofi", "pofi", "[amazed, excited] Vaaay! Ben de!"),
 ("c07_ikisi", IKISI, "[rhythmic chant, playful, bouncy] Çamur çamur, şap şap şap! Zıpla zıpla, hop hop hop! Kuyruk sallan, kabuk kay, çamur canavarı, vay vay vay!"),
 ("c08_pofi_1", "pofi", "[confused, calling] Tosbi? Neredesin?"),
 ("c08_tosbi", "tosbi", "[calm] Buradayım."),
 ("c08_pofi_2", "pofi", "[startled yelp] Aaa!"),
 ("c09_ikisi", IKISI, "[growling playfully, monster voice] Rrrrr! Biz çamur canavarıyız!"),
 ("c09_dede", "dede", "[pretend scared, theatrical] Eyvah! Çamur canavarları! Benim minik pandamı yemediniz değil mi?"),
 ("c10_pofi", "pofi", "[laughing] Benim Dede, benim!"),
 ("c10_dede", "dede", "[amused, warm] Ooo, bu canavarın kuyruğu tıpkı Pofi'ninki!"),
 ("c11_anne_1", "anne", "[calling from the door] Pofiii! Tosbiii! Neredesiniz?"),
 ("c11_anne_2", "anne", "[surprised gasp] Aman! Siz kimsiniz?"),
 ("c12_pofi", "pofi", "[proud, excited] Biziz Anne! Çamur canavarları!"),
 ("c13_anne", "anne", "[smiling, firm] Canavarlar da banyo yapar. Hadi bakalım, banyo zamanı!"),
 ("c14_pofi", "pofi", "[cheering] Yaşasın! Köpük!"),
 ("c14_tosbi", "tosbi", "[nervous, stammering] Ba... banyo mu?"),
 ("c15_tosbi", "tosbi", "[muffled, like an answering machine] Tosbi şu an evde değil. Lütfen daha sonra tekrar deneyin."),
 ("c16_pofi", "pofi", "[curious, gentle] Tosbi, neden banyo yapmak istemiyorsun?"),
 ("c16_tosbi", "tosbi", "[stubborn, know-it-all] Kaplumbağaların banyoya ihtiyacı yok. Kabuğum var. Kabuk kendi kendini temizler."),
 ("c17_dede", "dede", "[doubtful, amused] Hııı, öyle mi?"),
 ("c19_pofi", "pofi", "[astonished] Tosbi koşuyor! Tosbi hiç koşmaz ki!"),
 ("c21_pofi", "pofi", "[counting slowly, then puzzled] Bir, iki, üç... dört? Dün üç saksı vardı!"),
 ("c22_tosbi", "tosbi", "[sneezing] Hapşu!"),
 ("c22_pofi", "pofi", "[triumphant] Buldum seni!"),
 ("c24_baba", "baba", "[puzzled] Bu sepet neden yürüyor?"),
 ("c24_tosbi", "tosbi", "[embarrassed, small voice] ...Merhaba amca."),
 ("c25_hepsi", HEPSI, "[laughing heartily] Hahahaha! Hahaha!"),
 ("c26_tosbi", "tosbi", "[sighs, then firm] Peki, banyo yaparım. Ama kepimi çıkarmam!"),
 ("c26_anne", "anne", "[kind, amused] Anlaştık. Kepinin üstüne duş bonesi giyersin."),
 ("c27_anne", "anne", "[gentle, clear] Bir pompa köpük yeter, tamam mı? Ben havlu getireyim."),
 ("c28_tosbi", "tosbi", "[surprised, softening] Sıcakmış... güzelmiş."),
 ("c29_pofi", "pofi", "[scheming, excited whisper] Bir pompa az köpük yapar. Daha çok köpük, daha çok eğlence!"),
 ("c30_tosbi", "tosbi", "[warning] Pofi, Anne bir pompa dedi."),
 ("c30_pofi", "pofi", "[giggling, carried away] Biraz daha! Biraz daha!"),
 ("c31_tosbi", "tosbi", "[slow, worried] Pofi... yine bir şey kabarıyor."),
 ("c34_dede", "dede", "[delighted, laughing] Ooo! Bakın, sakalım bembeyaz oldu!"),
 ("c35_baba_1", "baba", "[slipping, long yell] Uuuuy!"),
 ("c35_baba_2", "baba", "[proud] Tuttum!"),
 ("c36_anne", "anne", "[shouting, shocked] Pofiii!"),
 ("c37_tosbi", "tosbi", "[laughing, delighted] Pofi... bu çok eğlenceli!"),
 ("c38_pofi", "pofi", "[deep silly voice, imitating grandpa] Ooo, benim minik kaplumbağam neden böyle köpüklü?"),
 ("c39_tosbi", "tosbi", "[joyful] Kabuğum hiç bu kadar parlamamıştı!"),
 ("c40_anne", "anne", "[calm, gently teasing] Eğlenmenize sevindim. Ama bu kadar köpük çok fazla, değil mi?"),
 ("c41_pofi", "pofi", "[sheepish, sorry] Evet Anne. Bir pompa yeterdi. Özür dilerim."),
 ("c42_anne_1", "anne", "[warm] O zaman önce hep birlikte yıkanalım, sonra hep birlikte toplayalım."),
 ("c42_pofi", "pofi", "[hopeful] Şarkıyla mı?"),
 ("c42_anne_2", "anne", "[playful] Tabii ki şarkıyla!"),
 ("c49_tosbi", "tosbi", "[puzzled] Pofi? Sen bulut musun?"),
 ("c49_pofi", "pofi", "[muffled, giggling] Ben Pofi bulutu!"),
 ("c50_baba", "baba", "[squinting, joking] Vay, içeride güneş mi doğdu?"),
 ("c51_pofi", "pofi", "[out of breath] Toplamak, dökmekten çok daha uzun sürüyor!"),
 ("c51_anne", "anne", "[laughing softly] Hep öyledir, canım."),
 ("c53_tosbi", "tosbi", "[proud, happy] Banyo aslında çok güzelmiş. Bir dahaki sefere ilk ben girerim!"),
 ("c53_anne", "anne", "[pleased] İşte bunu duymak istiyordum."),
 ("c54_pofi", "pofi", "[solemn promise] Ben de söz veriyorum: bir dahaki sefere sadece bir pompa!"),
 ("c54_dede", "dede", "[knowing, teasing] Bakalım, bakalım..."),
 ("c56_ikisi", IKISI, "[excited shout] Su birikintisi!"),
 ("c57_anne", "anne", "[exasperated but laughing] Ah, hayır! Daha yeni yıkandınız!"),
 ("c57_dede", "dede", "[big laugh] Bir banyo daha geliyor!"),
 ("c59_pofi", "pofi", "[cheerful, to camera] Siz de banyo yapmayı seviyor musunuz? Bir sonraki maceramızda görüşmek üzere!"),
]


def tts(cikti, kim, metin):
    if os.path.exists(cikti) and os.path.getsize(cikti) > 2000:
        return 'var'
    body = json.dumps({"text": metin, "model_id": "eleven_v3", "language_code": "tr",
                       "voice_settings": {"stability": 0.5}}).encode()
    for deneme in range(6):
        req = urllib.request.Request(
            f"https://api.elevenlabs.io/v1/text-to-speech/{V[kim]}?output_format=mp3_44100_128",
            data=body, headers={"xi-api-key": "proxy-injected", "Content-Type": "application/json"})
        try:
            open(cikti, 'wb').write(urllib.request.urlopen(req, timeout=180).read())
            return 'ok'
        except urllib.error.HTTPError as e:
            msg = e.read().decode()[:200]
            if e.code == 429:
                time.sleep(6 * (deneme + 1))
                continue
            return f'HATA {e.code} {msg}'
    return 'HATA tekrar'


def isler():
    for ad, kim, metin in L:
        kimler = (kim,) if isinstance(kim, str) else kim
        for k in kimler:
            yield (os.path.join(HAM, f'{ad}__{k}.mp3'), k, metin)


def son_hal(ad, kim):
    kimler = (kim,) if isinstance(kim, str) else kim
    cikti = os.path.join(SES, ad + '.mp3')
    if os.path.exists(cikti):
        return
    girdi, filtre = [], []
    for i, k in enumerate(kimler):
        girdi += ['-i', os.path.join(HAM, f'{ad}__{k}.mp3')]
        f = PERDE + ',' if k in ('pofi', 'tosbi') else ''
        filtre.append(f'[{i}:a]{f}aresample=44100[a{i}]')
    n = len(kimler)
    if n == 1:
        filtre.append('[a0]anull[o]')
    else:
        filtre.append(''.join(f'[a{i}]' for i in range(n)) +
                      f'amix=inputs={n}:normalize=0:duration=longest,volume={1 / n ** 0.5:.2f}[o]')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *girdi, '-filter_complex', ';'.join(filtre),
                    '-map', '[o]', '-b:a', '128k', cikti], check=True)


if __name__ == '__main__':
    os.makedirs(HAM, exist_ok=True)
    os.makedirs(SES, exist_ok=True)
    with ThreadPoolExecutor(2) as ex:
        for (yol, k, _), durum in zip(list(isler()), ex.map(lambda a: tts(*a), list(isler()))):
            if durum != 'var':
                print(os.path.basename(yol), durum, flush=True)
    for ad, kim, _ in L:
        son_hal(ad, kim)
    print('tamam', len(L), 'satır')
