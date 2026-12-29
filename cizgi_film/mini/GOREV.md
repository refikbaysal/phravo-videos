# Mini film görevi (toplam süren ~5 dakika, saat önemli)
8,5 saniyelik (KARE = 204, 24 fps) SÖZSÜZ, tek esprili dikey çizgi film yap. Tek karakter (en çok iki) kadrajı doldursun: yüzü büyük, duygusu abartılı. Fon tek canlı renk ve karakterle zıt.
Çalışma klasörü `/home/user/phravo-videos/cizgi_film`. Yaz: `mini/FILM.py`, `mini/ses_FILM.py`. Başka dosyaya dokunma, git kullanma, alt ajan açma, başka süreçleri durdurma.
## Sıra
1. Tek seferde oku: `cat ATOLYE.md mini/studyo.py mini/ornek.py mini/ses_ornek.py; sed -n 121,200p atolye.py` (Karakter sınıfı). ses_kit.py gerekirse `grep "^def" ses_kit.py`.
2. İki dosyayı birden yaz. 3. `bash mini/bak.sh FILM 1,25,50,75,100,125,150,175,203` ve çıkan bak.png'ye Read ile gerçekten bak. Düzelt, bir kez daha bak (en fazla 3 bakış, hızlı anlarda ardışık kareler). 4. Sesi dene: `python3 mini/ses_FILM.py /tmp/claude-0/s/634759156093/scratchpad/mini/FILM.wav`.
5. İyi olunca kuyruğa at: `touch /tmp/claude-0/s/634759156093/scratchpad/mini/kuyruk/FILM` ve DUR. Kuyruğa attıktan sonra FILM.py'yi değiştirme. Son mesajın 2 satır: ne oluyor + 120 karaktere kadar bilinen kusur + en iyi kapak karesi (tek sayı).
## Kurallar
- Çizim iki karede bir yapılır (yalnız tek kareler: 1,3,5...). Olayları tek karelere denk getir, 2 kareden kısa olay koyma. Kamera sabit ya da çok yavaş; kesme en fazla bir kez.
- İlk saniyede hareket ya da sorun başlasın. Akış: sorun (0-2 sn), büyüme (2-5 sn), patlama/sürpriz (5-7 sn), yüzde komik tepki (son 1,5 sn).
- Her şey ekranda belli olsun, yazı YOK. Kadrajın üst %12 ve alt %15'ini önemli şeyler için kullanma; sağ-sol taşma yok (kamera ornek.py'deki gibi: genişlik ~1.9 birim, karakter ~1.2).
- Ağır şeyler yok: çimen, kürk, yıldız, cam, hacim, saydam katman yığını, 30'dan çok nesne yok (kare başına süre çok önemli). Az sayıda yarı saydam yerine opak kullan.
- Nesne içine geçme, havada durma, göz/ağız kaybolması olmasın. Parlaklık ani değişmesin, siyah ekran ve kararma yok.
- Gizlenen/gösterilen her nesneyi her karede açıkça ayarla (`show`): kareler karışık sırayla ve farklı süreçlerde çizilir; pose(f) yalnız f'ye bağlı olsun, rastgelelik modül yüklenirken üretilsin.
- Ses: neşeli kısa ritim + her olaya bir efekt + karakter sesi (konus/guldur/ciglik). Son sesler 204. kareden önce sönsün.
- Korkutucu, iğrenç ya da tehlikeli taklit edilecek bir şey olmasın (çocuk izler).
