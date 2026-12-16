# Çalışma kuralları

## Öncelik: animasyon
Bu deponun ana işi **hikâyeli 2 boyutlu animasyon**dur. Her şey önce animasyon için yapılır; tüm animasyon dosyaları `animasyon/` altına konur.

## Animasyon işlerinde bağlamı karıştırma
- Bir istekte animasyon geçiyorsa yalnızca `animasyon/` klasörünü ve kullanıcının o mesajda söylediklerini temel al.
- Kök klasördeki Instagram "İngilizce Kalıp" dosyaları (README.md, videos/, covers/, carousel/, captions.json, state.json, carousel_posts.json, post.py, post_carousel.py) ayrı bir projedir. Animasyon işlerinde oradan konu, kitle, niş, format veya fikir **çıkarma**; README'sini bağlam olarak kullanma. Animasyonun konusu İngilizce öğretimi DEĞİLDİR.
- Başka depolardan, eski projelerden veya kullanıcının söylemediği varsayımlardan araştırma kapsamı türetme.
- Kapsamı (hangi kanallar, hangi tür, hangi format: uzun/Shorts vb.) kullanıcı ne dediyse o kadar tut. Belirsizse sor; kendi kafana göre genişletme.

## Araştırma
- Çizgi film/animasyon kanalı araştırmaları yalnızca hikâye anlatan 2D animasyon kanallarını kapsar (dil öğretimi, eğitici explainer, Shorts kanalları kapsam dışı, kullanıcı aksini söylemedikçe).
- Ortak yöntem: `animasyon/arastirma/YONTEM.md`.

## Instagram İngilizce Kalıp serisi: DOKUNMA
- Yukarıda sayılan kök dosyalar çalışan bir sistemdir: zamanlanmış görevler `main` dalını klonlayıp kökte `python3 post.py` çalıştırarak Reels paylaşır; Instagram videoları `main` dalındaki kök adreslerden (`/videos/...`, `/covers/...`) indirir.
- Bu dosyaları taşıma, yeniden adlandırma, silme, düzenleme. Kullanıcı açıkça bu seriyle ilgili bir şey istemedikçe hiçbirine dokunma.
- Animasyon işleri yalnızca `animasyon/` ve `CLAUDE.md` içinde yapılır.
