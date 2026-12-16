# Pofi ve Tosbi – Üretim notları (özet)

## Durum (16 Aralık 2026)
- Kanal **2B çizgi film tarzına** geçti. 1. bölüm 2B olarak yeniden üretilecek.
- 3D'de üretilen her şey arşivde: `kartlar/3d/`, `bolum01/arsiv_3d/`.
- 3D'de bitenler: Sahne 1–2'nin tamamı (e01, c01–c07, e02) ve c09 karesi.
- **Sıradaki adım:** 2B kartlar (Pofi → Tosbi → aile; istemler `kartlar/2b_kart_istemleri.md`), sonra 2B mekanlar (bahçe, fırın), sonra Sahne 1–2'nin 2B çekimleri.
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
- Karakterler ve mekanlar `animasyon/` altında pycairo ile kodla çiziliyor; Kling/Higgsfield/Gemini gerekmiyor.
- `animasyon/karakterler.py`: Pofi ve Tosbi kuklaları (poz sözlüğüyle: ağız, göz, kaş, kollar, baş eğimi, nefes...).
- `animasyon/mekanlar.py`: bahçe arka planı, gölge, kelebek.
- `animasyon/dudak.py`: replik sesinden kare kare ağız açıklığı (RMS) ve genişliği.
- `animasyon/cekim.py`: replikleri yerleştirir, sesi karıştırır, kareleri ffmpeg'e akıtır.
- Çekim betikleri `animasyon/cekimler/cXX.py`; çıktı `bolum01/video2b/cXX.mp4`. Çalıştırma: `python3 animasyon/cekimler/c03.py` (pip: pycairo, numpy).
- İlk deneme: c03 (6,7 sn, 1920x1080, 24 fps).
