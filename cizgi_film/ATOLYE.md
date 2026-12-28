# ATÖLYE: yeni filmler için ortak kit

Dosyalar `/home/user/phravo-videos/cizgi_film/` altında. `G=/tmp/claude-0/s/634759156093/scratchpad/gece` (geçici çalışma alanı).
- `atolye.py` 3B kit (Karakter, sahne parçaları, ışık, kamera, zamanlama). **Önce tamamını oku**, yaklaşık 230 satır.
- `gece/ornek.py` çalışan küçük örnek. `ses_kit.py` ses kiti (tamamını oku). Hazır efektler: `ses/*.mp3`.
- Film: `gece/FILM.py`, ses: `gece/ses_FILM.py`. Ortak dosyaları (atolye.py, son.py, ses_kit.py...) DEĞİŞTİRME; eksik bir şey varsa kendi film dosyanda yaz. Gerçek bir kit hatası bulursan raporunda söyle.

## Film dosyası iskeleti
```python
"""AD - tek cümle konu"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from atolye import *
KARE = 600
KESME = (62, 130, 210)            # her planın SON karesi (denetim okur, tek satır)
POZ = [(1, 1.)]                    # kare-pozlama (tek satır); kesmede (62, 1.), (63, .9)
KAPAK = 220                        # afiş olacak en çarpıcı kare
... modeller (bir kez kurulur) ...
def pose(f):                       # f: 1..KARE. Her kare SIFIRDAN tam kurulmalı (kareler karışık sırayla ve 4 ayrı süreçte render edilir!)
    sh = 1+sum(f > c for c in KESME)
if __name__ == '__main__': calistir(pose)
```
Serinin 2. ve 3. bölümleri ilk bölümün modellerini `from kaktus1 import *` benzeri ile alabilir (aynı klasör sys.path'te olur). Alttan çizgili isimler `*` ile gelmez. Kullanılmayan nesneleri gizle ya da hiç kurma: gizli nesne bedava değildir.

## Tuzaklar
- `pose(f)` durumsuz olmalı: görünürlüğü, malzeme değerini, ışığı her karede yeniden ayarla. rng'yi pose içinde kullanma.
- Kamera -Y'den bakar, karakterlerin yüzü -Y'ye dönük. Dikey 9:16 kadraj dar: fov dikey açıdır, yatay görüş ≈ 0.56 katı. İki karakteri yan yana sığdırmak için yakın dur ya da derinlikte diz.
- Yüz raycast ile yüzeye oturur; yüz bölgesinde bedenin önü düz ya da dışbükey olsun. Kaş gözün üstünde yer ister.
- `L`/`R` el hedefleri gövde uzayında, L ekranda solda (x<0). Tutulan nesneyi `K.dunya(p)` ile ele yerleştir.
- Gökyüzü kubbesi ACES'te soluklaşır: canlı, koyuca renk seç. Parlak beyaz yüzeylerde key/güneşi kıs. Dış mekân başlangıcı: `isik(gunes=2.2, key=120, fill=50, rim=220, amb=.6)`; iç mekân/gece: gunes=0, key=350, amb=.3.
- Render maliyeti: kare başına ~11 sn/çekirdek hedef. Kürk ve çimeni az kullan (toplam < 15 bin tel), cam malzeme ve dev SDF çözünürlüğünden kaçın, nokta ışığı en çok 2.
- Türkçe büyük İ noktası fontta yok; zaten filmde yazı KULLANMA.

## Önizleme (hızlı, ucuz)
`bash onizle.sh FILM 1-600:12 $G/FILM/a.png` → 8 sütunlu numaralı föy (varsayılan en 216; ayrıntı için `... 430 3 4`). Sonra Read ile bak. Makine 4 çekirdek ve paylaşımlı: bir seferde en çok ~50 kare, gereksiz tekrar yok; değişen planı `63-130:6` gibi ver. Komutlar 1-2 dakikada bitsin.
Harekete dikkat: seyrek föy hareketi göstermez; hızlı anları (zıplama, çarpma, düşme) ardışık karelerle (`88-104:2`) de kontrol et.

## Son render
Önizleme kusursuz olunca KENDİN kuyruğa atma; raporunu ver. Onaydan sonra yönetmen kuyruğa ekler.
Ses: `gece/ses_FILM.py`; `python3 gece/ses_FILM.py $G/FILM/ses.wav` ile çalıştır, bas/tepe/saniye dökümüne bak.

## Kalite kuralları (izleyici: Shorts/Reels, telefon, 9:16)
1. **Süre 21–28 sn** (504–672 kare, 24 fps), 6–10 plan. Söz ve yazı yok: hikâye tamamen görüntü ve ifadeyle anlaşılır.
2. **İlk 1 saniyede** bir olay ya da soru olsun; yavaş açılış, başlık yazısı, karanlıktan açılma YOK.
3. Tek net istek → engel (giderek büyüyen 2–3 deneme) → beklenmedik ama hazırlanmış dönüş → duygulu/komik kapanış. Son görüntü mümkünse başa bağlansın (döngü).
4. Story Diamond: değer (izleyici ne kazanıyor: kahkaha, sıcaklık), duygu (tanıdık an), merak (açılan soru filmde kapanır), kanıt (iddia gösterilir, anlatılmaz). Hepsi ≥2 olmalı.
5. Yüz büyük: karakter kadrajın en az %35'i. Her planda bir karakter net bir duygu gösterir. Önce göz/bakış, sonra hareket. Hazırlık–hareket–oturma (comelme, ezilme, `yay`), tepki için 8–14 kare bekleme.
6. Karakterler hiç donmaz: nefes (`ez=.02*sn(f*.15)`), göz kırpma (`kirp`), küçük bakışlar.
7. Parlaklık planlar arasında ve içinde DENGELİ. Kullanıcı daha önce ani parlaklık artışından şikâyet etti: patlama/flaş yok, planlar arası ortalama farkı ölçülü.
8. Teknik kusur yok: iç içe geçen nesne, havada kalan ayak, zemine gömülen beden, kadraj dışında kalan yüz, kopuk kol, görünen sahne kenarı, kesmede yer değiştiren nesne.
9. Çocuk dostu, özgün karakterler (bilinen marka/karaktere benzemesin), şiddet/alkol/korku/siyaset/din yok.
10. Renkler canlı ve az: karakter arka plandan net ayrılır.
