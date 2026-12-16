# Pofi ve Tosbi

YouTube çocuk kanalı için 3D çizgi film serisinin üretim dosyaları.

- Üretim dosyası (senaryo, sahne listesi, istemler): https://claude.ai/artifact/U8u99xE3mPfPbnLw68R77R

## Klasörler

- `kartlar/`: karakter kartları. Her karede ve videoda ana referans `pofi_on.jpg` ve `tosbi_on.jpg`.
- `bolum01/ses/`: 1. bölümün replikleri, çekim numarasıyla adlandırılmış (`c03_pofi.mp3` gibi). Pofi ve Tosbi'nin perdesi yükseltilmiş haliyle.
- `bolum01/sarki/`: "Kabar kabar hamurcuk" şarkısı, müziksiz.
- `bolum01/kare/`: Gemini'de üretilen başlangıç kareleri.
- `bolum01/video/`: Kling videoları ve ses yerleştirilmiş halleri.
- `araclar/`: ses üretimi ve Higgsfield API betikleri.

## Karakter kuralları

| | Pofi | Tosbi |
| --- | --- | --- |
| Tür, yaş | Kızıl panda, 5 | Kaplumbağa, 6 |
| Görünüş | Parlak turuncu tüy, kocaman yuvarlak gözler, sarı tulum, göğüste yeşil yaprak | Lacivert şapka (tepesinde gri düğme), ince bronz çerçeveli yuvarlak gözlük |
| Kişilik | Meraklı, aceleci, iyi kalpli. "Hadi deneyelim!" | Temkinli, düşünceli, utangaç. Gözlüğünü düzeltir |

Aile: Dede (gri ağız çevresi, örgü yelek, baston), Baba (fırıncı önlüğü), Anne (lila hırka).

## Sesler (ElevenLabs, model eleven_v3)

| Karakter | Ses | voice_id | Not |
| --- | --- | --- | --- |
| Pofi | Ayça | 5RqXmIU9ikjifeWoXHMG | Perde yükseltme: `asetrate=44100*1.19,aresample=44100,atempo=0.92` |
| Tosbi | Derya | NNn9dv8zq2kUo7d3JSGG | Aynı perde yükseltme |
| Anne | Belma | KbaseEXyT9EE0CQLEfbB | |
| Dede | Seyfullah Kartal | mF7tIc9VLrznhGooGjaT | Ortak kütüphane sesi |
| Baba | Orhan | y6X1mFgtBqHFtQwrOezf | Ortak kütüphane sesi |

## Üretim yöntemi

1. Gemini: kartları ve mekan görselini yükle, kareyi üret. İstemin sonuna "Pofi kesinlikle pofi_on kartındaki gibi olsun" ekle.
2. Kling (Higgsfield web): kareden 5 saniyelik video; istem sonuna `Single continuous shot, no cuts, no zoom, static camera.` Konuşmalı çekimlerde kimin kaç saniye konuştuğunu yaz.
3. Kling'in sesi atılır, ElevenLabs replikleri ağız hareketine göre yerleştirilir.

## Tarz değişikliği (16 Aralık 2026)
- Kanal 3D Pixar tarzından **2B çizgi film tarzına** geçti (düz canlı renkler, temiz kalın konturlar, hafif gölge).
- 1. bölüm de 2B olarak yeniden üretilecek. Mevcut 3D videolar `bolum01/video/` altında arşiv olarak duruyor.
- Bütün seslendirmeler ve şarkılar 2B'de de aynen kullanılıyor.
- İlk adım: Pofi, Tosbi ve aile kartlarını Gemini'de 3D kartlardan 2B'ye dönüştürmek.
