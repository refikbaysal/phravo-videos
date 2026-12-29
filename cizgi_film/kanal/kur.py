"""YouTube kiti sayfasini kurar:  python3 kanal/kur.py CIKTI_KLASORU GORSEL_KLASORU"""
import sys, os, json, shutil; O, G = sys.argv[1:3]; D = os.path.dirname(os.path.abspath(__file__))
ILK = 'https://claude.ai/artifact/'+(sys.argv[3] if len(sys.argv) > 3 else '')
ET = '\n\n#çizgifilm #animasyon #'
M = [['Kanal adı', 'Topak Çizgi Film'], ['Kullanıcı adı', '@topakcizgifilm'],
 ['Kanal açıklaması', 'Atlamayı reddeden bir koyun, sarılmak isteyen bir kaktüs, uçan daireye sığmayan bir inek.\n\nTopak, sözsüz ve kısa 3 boyutlu çizgi filmlerin kanalı. Her film yarım dakika sürer, herkes her dilde anlar.\n\nDiziler: Uykusuz Ay, Diken ile Pofuduk, İnek ve Uçan Daire, Sıcacık.\n\nShort 3D cartoons with no words, so everyone can follow along.'],
 ['Anahtar kelimeler', 'çizgi film, kısa çizgi film, 3d çizgi film, animasyon, sözsüz animasyon, komik çizgi film, kısa film, topak, cartoon, 3d animation, no dialogue'],
 ['Oynatma listeleri', 'Uykusuz Ay\nSıcacık\nDiken ile Pofuduk\nİnek ve Uçan Daire\nTek filmler']]
V = [('koyun1', 'Bu Koyun Neden Atlamıyor?', 'Why Won’t This Sheep Jump?', 'Uykusuz Ay, 1. bölüm\nAy uyuyabilmek için koyun sayar. Ama bir koyun çitin önünde durur ve atlamaz.', 'uykusuzay', 'gece'),
 ('koyun2', 'Ay Horlarsa Ne Olur?', 'What If the Moon Snores?', 'Uykusuz Ay, 2. bölüm\nAy sonunda uyudu. Bu kez de horultusu koyunları çayırdan savuruyor.', 'uykusuzay', 'gece'),
 ('koyun3', 'Güneş Geldi, Ay Uyanmıyor!', 'The Moon Won’t Wake Up!', 'Uykusuz Ay, 3. bölüm\nAceleci minik Güneş gökyüzüne çıkacak, ama Ay hâlâ uyuyor. İkisi ilk kez karşılaşıyor.', 'uykusuzay', 'gece'),
 ('sicacik', 'Kardan Adam Eriyecek mi?', 'Will the Snowman Melt?', 'Sıcacık, 1. bölüm\nKarlı bir gecede kardan adamın burnuna donmak üzere olan minik bir kuş konar. Onu ısıtacak tek şey ateştir, ama kardan adam da kardandır.', 'sıcacık', 'seri'),
 ('sicacik2', 'Ayı Ateşe Oturdu!', 'The Bear Sat on the Fire!', 'Sıcacık, 2. bölüm\nÜşüyen dev bir ayı, yanan tek ateşin üstüne oturuverir. Herkesi yeniden ısıtmak kardan adama kalır.', 'sıcacık', 'seri'),
 ('sicacik3', 'Kardan Adamın Burnunu Kim Çaldı?', 'Who Stole the Snowman’s Nose?', 'Sıcacık, 3. bölüm\nKardan adamın havuç burnu çalınır. Bütün takım hırsızın peşine düşer.', 'sıcacık', 'seri'),
 ('sicacik4', 'Bu Ayak Kimin?', 'Whose Foot Is This?', 'Sıcacık, 4. bölüm\nGökten kocaman bir ayak iner. Dev kızgın değildir, yalnızca parmakları donmuştur.', 'sıcacık', 'seri'),
 ('sicacik5', 'Ay’da Kimi Buldular?', 'Who Did They Find on the Moon?', 'Sıcacık, 5. bölüm\nAy’a savrulan dostlar, ışığı sönmüş yalnız bir robot bulur. Onu ne vurmak ne de çekiştirmek çalıştırır.', 'sıcacık', 'seri'),
 ('kaktus1', 'Kaktüse Kim Sarılır?', 'Who Would Hug a Cactus?', 'Diken ile Pofuduk, 1. bölüm\nDiken herkese sarılmak ister, herkes ondan kaçar. Biri hariç.', 'kaktüs', 'gece'),
 ('kaktus2', 'Bulut Neden Küçüldü?', 'Why Did the Cloud Shrink?', 'Diken ile Pofuduk, 2. bölüm\nPofuduk dostuna gölge olurken avuç içi kadar kalır. Sıra Diken’dedir.', 'kaktüs', 'gece'),
 ('kaktus3', 'Rüzgâr Arkadaşını Kaçırdı!', 'The Wind Took His Best Friend!', 'Diken ile Pofuduk, 3. bölüm\nFırtına Pofuduk’u alıp götürür. Köklü bir kaktüs ne kadar uzağa gidebilir?', 'kaktüs', 'gece'),
 ('inek1', 'Bu İnek Çok Ağır!', 'This Cow Is Too Heavy!', 'İnek ve Uçan Daire, 1. bölüm\nIşın iner, inek kalkmaz. Uzaylı pes etmez, inek de istifini bozmaz.', 'uzaylı', 'gece'),
 ('inek2', 'Uçan Dairenin Yakıtı Bitti!', 'The UFO Ran Out of Fuel!', 'İnek ve Uçan Daire, 2. bölüm\nUzaylı bu kez kılık değiştirir ve kement getirir. Çözüm ineğin midesindedir.', 'uzaylı', 'gece'),
 ('inek3', 'İnek Uçan Daire Sürüyor!', 'A Cow Is Driving the UFO!', 'İnek ve Uçan Daire, 3. bölüm\nBu kez direksiyonda inek var, kaçırılan da uzaylı. Yolda ehliyet soran biri çıkar.', 'uzaylı', 'gece'),
 ('piyon', 'Minik Piyon Tacı Alabilecek mi?', 'Can the Tiny Pawn Win the Crown?', 'En küçük taş, tahtanın öbür ucundaki dev tacı ister. Yolda karşı takımdan kendi boyunda birine rastlar.', 'satranç', 'gece'),
 ('yem', 'Kedi Uzayda Ne Yakaladı?', 'What Did the Space Cat Catch?', 'Astronot kedi oltasına yıldız takıp bekler. Bir şey oltaya gelir, ama kim kimi avlıyor?', 'kedi', 'ilk'),
 ('hapsu', 'Balığın İçinden Nasıl Çıkacak?', 'How Do You Escape a Giant Fish?', 'Kocaman dişli bir balığın içinde kalan kedi, elindeki tüyle dışarı çıkmanın bir yolunu arar.', 'kedi', 'ilk'),
 ('son_isik', 'Ay’ın Işığı Söndü!', 'The Moon Went Dark!', 'Küçük robotun tek işi Ay’ın ışığını hiç söndürmemektir. Bir gece ampul patlar ve yedeği yoktur.', 'robot', 'ilk'),
 ('kahvalti', 'Yumurta Tavadan Kaçıyor!', 'The Egg Is Running Away!', 'Kartonunda uyanan yumurta, aşçı kedinin tavayı ısıttığını görür ve tezgâh boyunca kaçmaya başlar.', 'kedi', 'ilk'),
 ('tek_corap', 'Çorabın Teki Nereye Gitti?', 'Where Did the Other Sock Go?', 'Birbirinden ayrılmayan bir çift çorap çamaşır makinesine atlar. Yıkama bitince geriye yalnızca biri kalır.', 'çorap', 'ilk')]
g = lambda i: '1. gün' if i < 3 else ('2-6. gün, her gün bir bölüm' if i < 8 else '7-9. gün, her gün bir bölüm' if i < 11 else '10-12. gün, her gün bir bölüm' if i < 14 else '13-18. gün, her gün bir film')
J = [dict(id=a, t=t, en=en, a=m+ET+e, s=s, g=g(i)) for i, (a, t, en, m, e, s) in enumerate(V)]; assert all(len(x['t']) <= 50 for x in J) and len(J) == 20
assert len(M[2][1]) < 1000
h = open(D+'/sayfa.html').read(); js = lambda x: json.dumps(x, ensure_ascii=False).replace('</', '<\\/')
h = h.replace('/*METIN*/[]', js(M)).replace('/*VIDEO*/[]', js(J)).replace("/*ILK*/''", js(ILK))
os.makedirs(O+'/kapak', exist_ok=True); os.makedirs(O+'/gorsel', exist_ok=True); open(O+'/index.html', 'w').write(h)
for n in ('afis.jpg', 'profil.jpg'): shutil.copy(f'{G}/{n}', f'{O}/gorsel/{n}')
eksik = []
for x in J:
    p = f"{D}/../kapak/{x['id']}_dikey.jpg"
    if os.path.exists(p): shutil.copy(p, f"{O}/kapak/{x['id']}.jpg")
    else: eksik.append(x['id'])
print('eksik kapak:', eksik)
