# Ortak yöntem (tüm agent'lar)

Bağlam: Hikâyeli 2 boyutlu animasyon üretimine başlıyoruz. Araştırma YALNIZCA hikâye anlatan 2D animasyon (çizgi film) kanallarını kapsar. Dil öğretimi, eğitici anlatım (explainer) ve Shorts kanalları kapsam DIŞIDIR. Amaç: aynı kanal içinde bazı videolar neden çok, bazıları neden az izleniyor — kapak, başlık, konsept/hikâye fikri açısından.

## Araçlar
- yt-dlp kurulu. Video listesi + izlenme:
  yt-dlp --flat-playlist --print "%(id)s|%(view_count)s|%(duration)s|%(title)s" -I 1:150 "https://www.youtube.com/@KANAL/videos"
- Kapak: https://i.ytimg.com/vi/<ID>/hqdefault.jpg  (curl ile indir, Read aracıyla görsel olarak incele)
- Yükleme tarihi gerekiyorsa tek video için: yt-dlp --skip-download --print "%(upload_date)s" URL
- İndirilen dosyaları kendi grup klasörüne koy: /tmp/claude-0/s/619831494872/scratchpad/research/<grup>/
- Ağ hatasında birkaç kez tekrar dene. Bir kanal açılmıyorsa başka uygun kanal seç.

## Analiz
1. Her kanal için 3–4 kanal seç (aktif, en az ~60 video). Kanal adreslerini doğrula.
2. En yeni 14 günün videolarını dışla. Her video için "performans oranı" = izlenme / (listedeki ±10 komşu videonun medyan izlenmesi). Bu kanal büyümesini dengeler.
3. Kanal başına en yüksek oranlı 8–10 ve en düşük oranlı 8–10 videoyu seç; kapaklarını indir ve GERÇEKTEN bak.
4. Her biri için not et: kapakta yüz/karakter ve ifade (abartılı duygu?), yazı var mı/kaç kelime, renk/kontrast, sadelik (öğe sayısı), merak boşluğu, küçük boyutta okunurluk; başlıkta soru/rakam/"you"/olumsuz duygu/merak; konsept tipi (ilişkilenebilir durum, hata, sır, karşılaştırma, liste, hikâye...); süre.
5. Kazanan vs kaybeden farkını kanal içinde karşılaştır, sonra kanallar arası ortak örüntüleri çıkar.

## Çıktı
/tmp/claude-0/s/619831494872/scratchpad/research/<grup>.md dosyasına Türkçe yaz:
- İncelenen kanallar (ad, URL, abone tahmini varsa, video sayısı, medyan izlenme)
- Her kanal: en iyi 5 ve en kötü 5 (başlık, izlenme, oran, kapak notu) tablosu
- Kanal içi bulgular
- Gruptaki ortak örüntüler (kanıtla: "X kanalında en iyi 10'un 8'inde...")
- Hikâyeli 2D animasyon kanalımız için somut çıkarımlar (kapak, başlık, hikâye konsepti)
- Sınırlamalar / emin olunmayan noktalar
Sonuçta kısa bir özet döndür (en önemli 5–7 bulgu, rakamlarla).
