# Pofi ve Tosbi – Üretim notları (özet)

## Durum (16 Aralık 2026)
- Kanal **2B çizgi film tarzına** geçti. 1. bölüm 2B olarak yeniden üretilecek.
- 3D'de üretilen her şey arşivde: `kartlar/3d/`, `bolum01/arsiv_3d/`.
- 3D'de bitenler: Sahne 1–2'nin tamamı (e01, c01–c07, e02) ve c09 karesi.
- **Durum (16 Aralık 2026):** Bölüm 1 kodla 2B olarak tamamlandı: `bolum01/video2b/pofi_ve_tosbi_b01.mp4` (4:57) + `.srt` + kapak + 3 Shorts. YouTube metni `bolum01/youtube.md`.
- **Sıradaki adım:** kullanıcı geri bildirimi; sonra Bölüm 2 senaryosu.
- Araştırma raporu (kapak, başlık, konu, Shorts): https://claude.ai/artifact/NhCK8kL4M71myTmMwJFU5r

## Hazır olan ve aynen kullanılacak sesler (`bolum01/ses/`, `bolum01/sarki/`)
- 40 replik, ElevenLabs `eleven_v3`, `language_code: tr`, stability 0.5.
- **Ses kimlikleri:**

  | Karakter | Ses | Kimlik | Not |
  | --- | --- | --- | --- |
  | Pofi | Ayça | `5RqXmIU9ikjifeWoXHMG` | Pitch: `asetrate=44100*1.19,aresample=44100,atempo=0.92` |
  | Tosbi | Derya | `NNn9dv8zq2kUo7d3JSGG` | Aynı pitch |
  | Anne | Belma | `KbaseEXyT9EE0CQLEfbB` | |
  | Dede | Seyfullah | `mF7tIc9VLrznhGooGjaT` | |
  | Baba | Orhan | `y6X1mFgtBqHFtQwrOezf` | |

- **3D üretimde değişen replikler** (yeni hâlleri `ses/` klasöründe):
  - c02_pofi: "Günaydııın… Tosbiii!"
  - pofi_nefes: koşarken nefes nefese kalma
  - c04_tosbi: "Ne sürprizi? Hadi söyle!"
  - c07_pofi: yeniden üretildi (eski kayıt 0,6 sn'ydi, kesikti)
  - e02_pofi: "Hadi Tosbi, hadi! Çabuk ol, geç kalıyoruz!"
- Anahtarın SFX, müzik, ses tasarımı ve konuşmadan yazıya izni yok. Müzik için YouTube Ses Kitaplığı kullanılacak.
- Şarkılar sadece vokal; kurguda arkaya neşeli müzik eklenecek.

## Üretim yöntemi (3D'de oturdu, 2B'de de geçerli)
1. Kullanıcı kareyi Gemini'de, videoyu Kling/Higgsfield web'de üretir: ses kapalı, 720p veya üstü.
2. Gemini istemleri:
   - Kartlar ve bir önceki çekimin karesi referans olarak verilir.
   - Yakın plan için "Bu bir animasyon filminde aynı sahnenin bir sonraki çekimi…" kalıbı kullanılır; diğer karakterin kenarı kadrajda görünür.
   - İstem karakter tarifiyle biter.
3. Kling istemleri:
   - Sıra "First… then…" ile anlatılır; saniye vermek işe yaramıyor.
   - Video süresi replik süresine yakın seçilir.
   - "Only X talks, the other only listens." ifadesi eklenir.
   - İstem "Single continuous shot, no cuts, no zoom, static camera." ile biter.
4. Gelen videoda ben şunları yaparım:
   - Sahne kesmesi kontrolü (`select='gt(scene,0.3)'`) ve kare ızgarası
   - Ağız kırpıntılarıyla 8–10 fps karo, böylece ağzın oynadığı aralıklar ölçülür
   - Seslere `silencedetect` uygulanır
   - Replik `atempo` ve `adelay` ile ağız aralığına yerleştirilir; gerekirse parçalara bölünür
   - Sessiz ağız hareketi ve taşmalar kesilir. Ağız sesten uzun oynuyorsa replik uzatılır.
   - GitHub'a yedeklenir
5. **Kullanıcı geri bildirimlerinden kurallar:**
   - Ses, karakter arkası dönükken başlamaz.
   - Sesten sonra dudak oynamaya devam etmez.
   - Kesik ya da hızlı replik tekrar üretilir.
6. Kling dudak senkronu hayvan yüzlerinde çalışmıyor ("No person detected"). Hedra kapandı.

## Replik süreleri (saniye)
- **Sahne 1–2:**
  - c03: Pofi 2,1 · Tosbi 2,9
  - c04: Pofi 3,8 · Tosbi 1,75
  - c05: Pofi 7,4
  - c06: Tosbi 3,2
  - c07: Pofi 1,05 · Tosbi 4,5
- **Sahne 3:** c09 Baba 9,2 · c10 Tosbi 1,7, Baba 7,7 · c11 Baba 4,9 · c12 ikisi 1,5
- **3D sürümlerde kullanılan yerleşimler** (2B'de yeniden ölçülecek): `bolum01/arsiv_3d/video/*_sesli.mp4`

## Araçlar
- `araclar/tts.py`: tek replik üretir (`python3 tts.py cikti.mp3 <ses_kimligi> "<metin>"`)
- `araclar/gen_all.py`, `araclar/lines.py`: bütün replikler
- `araclar/hf.py`: Higgsfield API. API kredisi 0; web denemesi API'de geçmiyor.

## 2B yöntem: kodla animasyon (16 Aralık 2026)
Her şey pycairo ile kodla çiziliyor; görsel üretim aracı (Kling/Higgsfield/Gemini) gerekmiyor. pip: pycairo, numpy, fonttools; ffmpeg.

| Dosya | Görevi |
| --- | --- |
| `animasyon/cizim.py` | çizim yardımcıları (eğri, kontur + tek basamak gölge) |
| `animasyon/karakterler.py` | Pofi, Tosbi, Baba, Anne, Dede kuklaları (poz sözlüğü, kol IK, yürüme) |
| `animasyon/mekanlar.py` | bahçe (sabah/öğle/akşam, doğum günü süsü), fırın |
| `animasyon/esyalar.py` | simit, kâse, kum saati, saat, telefon, yazı (Baloo 2 font), malzemeler… |
| `animasyon/dudak.py` | replik sesinden kare kare ağız açıklığı |
| `animasyon/sahne.py` | `Cekim` / `Oyuncu`: replik, efekt, kamera, otomatik göz kırpma/nefes/konuşma |
| `animasyon/bolum01.py` | 43 çekimin tamamı (`SIRA`) ve müzik ipuçları (`MUZIK`); `python3 bolum01.py c05` önizleme |
| `animasyon/kurgu.py` | tüm çekimleri çizer, diyalog + efekt + müzik (diyalogda kısılır), -14 LUFS, `.srt` |
| `animasyon/kucuk_resim.py` | kapak 1280x720 |
| `animasyon/shorts.py` | 3 dikey Shorts (konuşana kayan kamera; şarkıda geniş kare + bulanık arka plan) |
| `araclar/muzik_efekt.py` | ElevenLabs müzik (`bolum01/muzik/`) ve efektler (`bolum01/efekt/`) |
| `araclar/kelime_zamanlari.py` | ElevenLabs STT ile kelime zamanları → `bolum01/kelimeler.json` (altyazı, ekrandaki sayılar) |

- Tam bölüm: `cd animasyon && python3 kurgu.py` (4 çekirdekte ~3 dk). Yalnız değişen çekim: `python3 kurgu.py c05`.
- Yazı tipleri (OFL, Türkçe harfli): başlıklar **Luckiest Guy** (harf harf gökkuşağı renk, beyaz iç + koyu dış kenar), altyazı **Grandstander Black**. `animasyon/font/` → `~/.fonts/` (`fc-cache -f`). Fredoka ve Baloo 2'de ş/ğ/İ eksik ya da sönük olduğu için bırakıldı.
- Renkler: `cizim.hex2rgb` tüm renklerin doygunluğunu artırır (`DOYGUNLUK`, `PARLAKLIK`); fırın duvarı turkuaz (turuncu Pofi'yle zıt).
- Altyazı videoya gömülü (libass): konuşana göre renk (Pofi turuncu, Tosbi yeşil, Baba mavi, Dede sarı, Anne pembe), şarkıda sarı + ♪ ♫. Sayma repliği (c29) ekranda sayı olarak göründüğü için altyazısız.
- Çerçeve kontrolü: karakterler `bas`/`cene` konumunu döndürür, `Cekim.kafalar`'da tutulur; kafası ekranın altına düşen çekimleri bulmak için kullanılır.
- Bitiş kartı (`son`, 8 sn): abone ol butonu, tıklayan el imleci, zil.
- ElevenLabs müziği "instrumental" istense de bazen vokal üretebiliyor (ilk `acele` bozuktu): yeni müzikleri STT ile kontrol edin.
- Şarkının 2. dizesi "güç güç güç" yerine 1'den 9'a sayma olarak söylendi; altyazı söylenene göre. İstenirse `muzik_efekt.py` ile yeniden üretilebilir.
- Eski deneme: `animasyon/cekim.py` + `cekimler/c03.py` (yerini `sahne.py` / `bolum01.py` aldı).

## 2. Bölüm: "Her Yer Köpük Oldu!" (16 Aralık 2026)
Senaryo: Claude Docs "Pofi ve Tosbi 2. Bölüm: Her Yer Köpük Oldu!". Çıktı `bolum02/video2b/`.

- Bölüm seçimi `POFI_BOLUM` ortam değişkeniyle (varsayılan `bolum01`): `sahne.BOLUM`, `kurgu.py`, `shorts.py` buna göre `bolumXX/` klasörünü ve `animasyon/bolumXX.py` modülünü kullanır.
  - Tam bölüm: `cd animasyon && POFI_BOLUM=bolum02 python3 kurgu.py`
  - Shorts: `POFI_BOLUM=bolum02 python3 shorts.py`
  - Önizleme: `python3 bolum02.py c09` (tek kare: `python3 bolum02.py c09 2.5`)
  - Kapak: `python3 kucuk_resim_b02.py`
- Sesler: `araclar/ses_b02.py` (64 replik → `bolum02/ses/`), `araclar/muzik_efekt_b02.py` (müzik + efekt → `bolum02/muzik/`, `bolum02/efekt/`), `araclar/kelime_zamanlari.py bolum02`.
- `animasyon/kopuk.py`: köpük tepeleri, şeritler, köpük sakal/şapka, baloncuklar (yalnız dış kontur görünür).
- Yeni poz anahtarları (`karakterler.py`): `camur`, `kopuk_sakal`, `kopuk_sapka`, `cizme`, `kabarik` (Pofi köpük topu), `saklan` (Tosbi kabukta), `delik_goz`, `kabuk_ayak`, `bone`, `parlak`. Tosbi'nin şapkası hiç çıkmaz; bone şapkanın üstüne gelir.
- Mekanlar: `banyo` (+ `banyo_on` küvet ön yüzü; yerdeki çekimlerde `banyo_m(kuvet_on=True)` ile küvet arkada kalır), `koridor`, bahçe `yagmur` ışığı.
- Köpük şarkısı tek parça üretildi (`kopuk_sarkisi`), `SARKI_PARCA` ile c43–c47'ye kesilir (`bolum02/muzik/kopuk_1..5.mp3`), sözler STT zamanlarıyla `SARKI_SOZ`'de. Orta nakaratta "Banyo zamanı" söylenmedi, altyazı söylenene göre.
- `kurgu.py` bölüm modülünden `SIRA`, `MUZIK`, `SATIR_DOSYASI`, `ALTYAZISIZ`, `SARKILAR` okur.
- Tam bölüm 100 MB'ı geçerse GitHub kabul etmez: `bolum02` videosu iki geçişli kodlamayla (`-preset slow -tune animation -b:v 1550k`, ses 160k) 95 MB'a indirildi; görüntü farkı yok.

## 3D Shorts: kodla 3D (Blender bpy) — "Tosbi Saklanıyor" (23 Aralık 2026)
Higgsfield/Kling yerine her şey kodla 3D: `animasyon3d/`.
- Kurulum: `python3.11 -m venv /opt/b3d && /opt/b3d/bin/pip install bpy==4.5.0 numpy`; Eevee için `apt-get install libegl1 libgl1-mesa-dri libegl-mesa0`.
- `animasyon3d/sahne3d.py`: malzemeler (tüy hissi: sheen + kabartma), elipsoitlerden Pofi ve Tosbi kuklaları (pivotlar: kok/govde/bas/kol/bacak/kuyruk, göz kırpma = göz pivotunun z ölçeği, bebek = bakış), saklanmış kabuk, bahçe, ışık, dikey kamera.
- `animasyon3d/saklambac.py`: zaman çizelgesi, poz fonksiyonları, kamera. `kare 12.6,15.5 40` önizleme, `tum` bütün kareler (`shorts3d/saklambac/kareler/`, gitte yok).
- Ayar: Eevee, 8 örnek, ışın izleme kapalı, %67 (720x1280) → ~7 sn/kare; ffmpeg lanczos ile 1080x1920. İki süreç paralel daha yavaş.
- `animasyon3d/kurgu_saklambac.py`: replikler (`araclar/ses_saklambac.py`), efektler/müzik (ElevenLabs), ASS altyazı + başlık, -14 LUFS.
