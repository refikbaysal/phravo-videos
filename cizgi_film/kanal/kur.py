"""Topak ana sayfasi: 20 saniye ve ustundeki butun filmler; video, kapak, baslik, aciklama ve kanal kurulumu tek yerde.
python3 kanal/kur.py CIKTI     (CIKTI/f/AD.mp4 once kodla.py ile hazirlanir; tam kalite sayfalari CIKTI_gece, CIKTI_sicacik, CIKTI_ilk olur, videolari zaten yayinda)"""
import sys, os, re, json, shutil, subprocess; O = sys.argv[1]; D = os.path.dirname(os.path.abspath(__file__)); from PIL import Image
EN_KISA = 20     # saniye: bundan kisa film sayfaya girmez
# dizi: ad, tanitim, zemin rengi, etiket, filmler
# film: id, baslik, Ingilizce baslik, aciklama, Ingilizce aciklama, etiket (bos: dizininki), yukleme gunu
DIZI = [
 ('Uykusuz Ay', 'Ay uyumak ister, koyunların başka planları vardır.', '#3b2a9c', 'uykusuzay', [
  ('koyun1', 'Bu Koyun Neden Atlamıyor?', 'Why Won’t This Sheep Jump?', 'Ay uyuyabilmek için koyun sayar. Ama minik koyun Topak çitin önünde durur ve atlamaz. Ne zıplatmak ne de yalvarmak işe yarar.', 'The Moon counts sheep to fall asleep, but one little sheep refuses to jump.', '', 1),
  ('koyun2', 'Ay Horlarsa Ne Olur?', 'What If the Moon Snores?', 'Ay sonunda uyur. Bu kez de horultusu koyunları çayırdan savurur. Sürü bu gürültüyü güzel bir şeye çevirebilecek mi?', 'The Moon finally sleeps, and its snoring blows the sheep across the meadow.', '', 1),
  ('koyun3', 'Güneş Geldi, Ay Uyanmıyor!', 'The Moon Won’t Wake Up!', 'Aceleci minik Güneş gökyüzüne çıkacak, ama Ay hâlâ uyuyor. İkisi ilk kez karşılaşır. Peki gökyüzünde ikisine de yer var mı?', 'A tiny Sun is in a hurry to rise, but the Moon is still fast asleep.', '', 1),
  ('koyun4', 'Koyunun Yünü Sökülüyor!', 'This Sheep Is Unravelling!', 'Topak çitten atlarken yünü çiviye takılır ve koştukça kazak gibi sökülür. Yapraktan kürk dener, karahindibadan kürk dener. Üşüyen Topak için sürünün bir fikri vardır.', 'A sheep snags its wool on a nail and unravels like a sweater. Luckily, it has good friends.', '', 2)]),
 ('Sıcacık', 'Bir kardan adam, minik bir kuş ve gittikçe kalabalıklaşan dostları.', '#0f5a8a', 'sıcacık', [
  ('sicacik', 'Kardan Adam Eriyecek mi?', 'Will the Snowman Melt?', 'Karlı bir gecede kardan adamın burnuna donmak üzere olan minik bir kuş konar. Onu ısıtacak tek şey ateştir, ama kardan adam da kardandır.', 'A freezing little bird lands on a snowman’s nose. Only fire can warm it up.', '', 3),
  ('sicacik2', 'Ayı Ateşe Oturdu!', 'The Bear Sat on the Fire!', 'Üşüyen dev bir ayı, yanan tek ateşin üstüne oturuverir. Herkesi yeniden ısıtmak kardan adama kalır. Kurduğu ev ise yürümeye başlar!', 'A giant shivering bear sits on the only fire, so the snowman builds everyone a home.', '', 4),
  ('sicacik3', 'Kardan Adamın Burnunu Kim Çaldı?', 'Who Stole the Snowman’s Nose?', 'Kardan adamın havuç burnu çalınır. Bütün takım hırsızın peşine düşer ve iz, karın altındaki karanlık bir yuvaya çıkar.', 'Someone steals the snowman’s carrot nose, and the trail leads under the snow.', '', 5),
  ('sicacik4', 'Bu Ayak Kimin?', 'Whose Foot Is This?', 'Gökten kocaman bir ayak iner. Dev kızgın değildir, yalnızca tek çorabı vardır ve parmakları donmuştur. Ona yardım etmek küçüklere kalır.', 'A giant foot comes down from the sky. Its toes are freezing, and the little ones have an idea.', '', 6),
  ('sicacik5', 'Ay’da Kimi Buldular?', 'Who Did They Find on the Moon?', 'Devin hapşırığıyla Ay’a savrulan dostlar, ışığı sönmüş yalnız bir robot bulur. Onu ne vurmak ne de çekiştirmek çalıştırır. Geriye tek bir yol kalır.', 'Blown all the way to the Moon, the friends find a lonely robot whose light has gone out.', '', 7),
  ('sicacik6', 'Bahar Gelince Kardan Adam Ne Yapar?', 'What Does a Snowman Do in Spring?', 'Karın içinden bir çiçek çıkar ve bahar gelir. Herkes sevinirken kardan adam erimeye başlar. Dostları onu serinletmek için her yolu dener, yardım ise Ay’dan gelir.', 'Spring arrives and the snowman starts to melt. Help comes from the Moon.', '', 8)]),
 ('Diken ile Pofuduk', 'Sarılmak isteyen bir kaktüs ve dikenlerden korkmayan bir bulut.', '#b93612', 'kaktüs', [
  ('kaktus1', 'Kaktüse Kim Sarılır?', 'Who Would Hug a Cactus?', 'Diken herkese sarılmak ister, ama herkes ondan kaçar. Derken gökten yumuşacık biri iner.', 'A cactus just wants a hug, and everyone runs away. Then someone soft floats down.', '', 9),
  ('kaktus2', 'Bulut Neden Küçüldü?', 'Why Did the Cloud Shrink?', 'Pofuduk, güneşte kavrulan dostuna gölge olurken avuç içi kadar kalır. Şimdi onu kurtarma sırası Diken’dedir.', 'A kind cloud shades its friend from the sun until it is almost gone. Now the cactus must save it.', '', 10),
  ('kaktus3', 'Rüzgâr Arkadaşını Kaçırdı!', 'The Wind Took His Best Friend!', 'Fırtına Pofuduk’u alıp götürür. Kökleri toprakta olan bir kaktüs, dostunun peşinden ne kadar uzağa gidebilir?', 'A storm carries the cloud away. How far can a cactus with roots go after a friend?', '', 11)]),
 ('İnek ve Uçan Daire', 'Telaşlı bir uzaylı, dünyanın en sakin ineğini kaçırmaya çalışır.', '#127a5a', 'uzaylı', [
  ('inek1', 'Bu İnek Çok Ağır!', 'This Cow Is Too Heavy!', 'Minik bir uzaylı, dünyanın en sakin ineğini kaçırmaya gelir. Işın iner, inek kalkmaz. Uzaylı pes etmez, inek de istifini bozmaz.', 'A tiny alien tries to beam up the calmest cow on Earth. She does not move an inch.', '', 12),
  ('inek2', 'Uçan Dairenin Yakıtı Bitti!', 'The UFO Ran Out of Fuel!', 'Uzaylı bu kez inek kılığına girer ve kement getirir. Tam o sırada yakıtı biter. Çözüm ineğin midesindedir.', 'The alien returns in a cow costume and runs out of fuel. The cow has just the thing.', '', 13),
  ('inek3', 'İnek Uçan Daire Sürüyor!', 'A Cow Is Driving the UFO!', 'Bu kez direksiyonda inek var, kaçırılan da uzaylı. Gökyüzünde gezerken karşılarına ehliyet soran biri çıkar.', 'This time the cow is driving and the alien is the passenger. Then someone asks for a license.', '', 14)]),
 ('Tek filmler', 'Her biri kendi başına bir hikâye.', '#8a2f5c', '', [
  ('piyon', 'Minik Piyon Tacı Alabilecek mi?', 'Can the Tiny Pawn Win the Crown?', 'En küçük taş, tahtanın öbür ucundaki dev tacı ister. Atlardan ve kalelerden kaçarken karşı takımdan kendi boyunda birine rastlar.', 'The smallest piece on the board wants the giant crown and meets someone just its size.', 'satranç', 15),
  ('hapsu', 'Balığın İçinden Nasıl Çıkacak?', 'How Do You Escape a Giant Fish?', 'Astronot kedi, kocaman dişli bir balığın içinde mahsur kalır. Elindeki tüyle dışarı çıkmanın bir yolunu arar. Asıl sürpriz ise dışarıda bekler.', 'An astronaut cat is stuck inside a giant fish, with nothing but a feather.', 'kedi', 16),
  ('son_isik', 'Ay’ın Işığı Söndü!', 'The Moon Went Dark!', 'Küçük robotun tek işi Ay’ın ışığını hiç söndürmemektir. Bir gece ampul patlar ve yedeği yoktur. Ama göğsünde bir ışık daha vardır.', 'A little robot keeps the Moon shining. One night the bulb breaks, and there is no spare.', 'robot', 17),
  ('kahvalti', 'Yumurta Tavadan Kaçıyor!', 'The Egg Is Running Away!', 'Kartonunda uyanan yumurta, aşçı kedinin tavayı ısıttığını görür ve tezgâh boyunca kaçmaya başlar. Yakalandığında ise kabuğu çatlar.', 'An egg wakes up, sees the frying pan and runs for its life.', 'kedi', 18),
  ('tek_corap', 'Çorabın Teki Nereye Gitti?', 'Where Did the Other Sock Go?', 'Birbirinden ayrılmayan bir çift çorap çamaşır makinesine atlar. Yıkama bitince geriye yalnızca biri kalır. Kayıp çoraplar nereye gider?', 'Two inseparable socks jump into the washing machine. Only one comes out.', 'çorap', 19)])]
METIN = [['Kanal adı', 'Topak Çizgi Film'], ['Kullanıcı adı', '@topakcizgifilm'],
 ['Kanal açıklaması', 'Atlamayı reddeden bir koyun, sarılmak isteyen bir kaktüs, uçan daireye sığmayan bir inek ve bahara yakalanan bir kardan adam.\n\nTopak, sözsüz ve kısa 3 boyutlu çizgi filmlerin kanalı. Hiçbir film bir dakikayı geçmez, herkes her dilde anlar.\n\nDiziler: Uykusuz Ay, Sıcacık, Diken ile Pofuduk, İnek ve Uçan Daire.\n\nShort 3D cartoons with no words, so everyone can follow along.'],
 ['Anahtar kelimeler', 'çizgi film, kısa çizgi film, 3d çizgi film, animasyon, sözsüz animasyon, komik çizgi film, kısa film, topak, cartoon, 3d animation, no dialogue'],
 ['Oynatma listeleri', '\n'.join(d[0] for d in DIZI)]]
KIT = 'WZFXfCuDJUWSxZiCvV4MUf'
# tam kalite sayfalari: klasor, baslik, artifact, arama metni, filmler; film -> (izlenen dosya, indirilen dosya)
f_ = lambda i: (f'f/{i}.mp4',)*2; ii = lambda i: (f'izle/{i}.mp4', f'indir/{i}.mp4')
TAM = [('gece', 'Gece çizgi filmleri', 'APgPfMkRZH1HdLTn8hJmq6', {i: f_(i) for i in 'koyun1 koyun2 koyun3 koyun4 kaktus1 kaktus2 kaktus3 inek1 inek2 inek3 piyon'.split()}),
       ('sicacik', 'Sıcacık çizgi filmi', 'BdgoJA43idxAiYx4dvFcEm', {**{i: ii(i) for i in 'sicacik sicacik2 sicacik3 sicacik4 sicacik5'.split()}, 'sicacik6': ('izle/sicacik6.mp4',)*2}),
       ('ilk', 'İlk çizgi filmler', 'GnooxYX2ChaWuhpAeaDcPh', {i: ii(i) for i in 'hapsu son_isik kahvalti tek_corap'.split()})]
TAMB = dict(koyun4=29991179, sicacik6=30905756, hapsu=29699131, kahvalti=29828230)      # sayfadaki surumu depodakinden kucuk olanlar (dosya siniri 32 MiB)
tamb = lambda i: TAMB.get(i) or os.path.getsize(yol(i))
yol = lambda i: next(p for p in (f'{D}/../gece/{i}.mp4', f'{D}/../{i}.mp4') if os.path.exists(p))
sure = lambda p: float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p], capture_output=True, text=True).stdout)
ALTYAZI = {'koyun3', 'kaktus2', 'kaktus3'}      # kapak yazisi altta: oynat simgesi yukari
def ara(t): return t.replace('"', '&quot;')
def yaz(O, bas, arama, J, ana):
    js = lambda x: json.dumps(x, ensure_ascii=False).replace('</', '<\\/'); h = open(D+'/sayfa.html').read(); sil = 'DIZI' if ana else 'ANA'
    h = re.sub(rf'<!--{sil}-->.*?<!--/{sil}-->', '', h, flags=re.S); h = re.sub(r'<!--/?(ANA|DIZI)-->', '', h).replace('<!--BASLIK-->', bas).replace('<!--ARAMA-->', ara(arama))
    h = h.replace('/*METIN*/[]', js(METIN if ana else [])).replace('/*DIZI*/[]', js(J)).replace('/*ANA*/true', 'true' if ana else 'false'); assert '<!--' not in h and '/*' not in h.split('<script>')[1]; open(O+'/index.html', 'w').write(h)
def gorsel(i, O):
    k = f'{D}/../kapak/{i}_dikey.jpg'; im = Image.open(k); assert im.size == (1080, 1920), i; shutil.copy(k, f'{O}/kapak/{i}.jpg'); im.convert('RGB').resize((450, 800), Image.LANCZOS).save(f'{O}/afis/{i}.jpg', quality=84)
def film(d, n, x):
    ad, m, z, et, fs = d; i, t, en, a, ea, e, gun = x; s = sure(yol(i)); assert s >= EN_KISA, (i, s); assert len(t) <= 50 and len(en) <= 60 and a and ea
    bas = f'{ad}, {n}. bölüm' if et else 'Kısa film'; return dict(id=i, t=t, en=en, a=f'{bas}\n{a}\n\nSözsüz 3 boyutlu çizgi film. Yenileri için kanala abone ol.\n\n{ea}\n\n#çizgifilm #animasyon #{e or et}', sn=round(s), g=gun, u=int(i in ALTYAZI))
def kur():
    B = {i: (u, k[1]) for _, _, u, F in TAM for i, k in F.items()}; assert sorted(B) == sorted(x[0] for d in DIZI for x in d[4]); [os.makedirs(f'{O}/{k}', exist_ok=True) for k in ('kapak', 'afis', 'gorsel', 'f')]; J = []
    for d in DIZI:
        L = [film(d, n, x) for n, x in enumerate(d[4], 1)]
        for x in L: i = x['id']; v = f'{O}/f/{i}.mp4'; assert abs(sure(v)-sure(yol(i))) < .1, i; gorsel(i, O); x.update(v=f'f/{i}.mp4', d=f'f/{i}.mp4', b=os.path.getsize(v), q=f'https://claude.ai/artifact/{B[i][0]}#{i}', qb=tamb(i))
        J.append(dict(ad=d[0], m=d[1], z=d[2], f=L))
    assert len(METIN[2][1]) < 1000; [shutil.copy(f'{D}/{n}', f'{O}/gorsel/{n}') for n in ('afis.jpg', 'profil.jpg', 'kucuk.jpg')]
    yaz(O, 'Topak YouTube kiti', 'Sözsüz 3B kısa çizgi filmlerin hepsini tek yerde toplayan sayfa. Her film kapağıyla durur, tıklanınca oynar; başlığı, açıklaması ve İngilizce adı kopyalanır, videosu ve kapağı indirilir, yüklenenler işaretlenir. Altta YouTube kanalını kurma adımları ve kanal metinleri vardır. Çizgi film galerisi, YouTube kanal kiti, Shorts kapakları.', J, True)
    N = sum(len(d['f']) for d in J); print(N, 'film', sum(f['sn'] for d in J for f in d['f']), 'sn; klasor', round(sum(os.path.getsize(os.path.join(r, x)) for r, _, y in os.walk(O) for x in y)/1e6, 1), 'MB')
def tam():
    for kl, bas, u, F in TAM:
        P = f'{O}_{kl}'; [os.makedirs(f'{P}/{k}', exist_ok=True) for k in ('kapak', 'afis')]; J = []
        for d in DIZI:
            L = [film(d, n, x) for n, x in enumerate(d[4], 1) if x[0] in F]; [gorsel(x['id'], P) for x in L]; [x.update(v=F[x['id']][0], d=F[x['id']][1], b=tamb(x['id'])) for x in L]
            if L: J.append(dict(ad=d[0] if d[3] or kl == 'ilk' else 'Tek film', m=d[1] if d[3] or kl == 'ilk' else 'Kendi başına bir hikâye.', z=d[2], f=L))
        yaz(P, bas, 'Sözsüz 3B kısa çizgi filmlerin yüksek kalitede izlenip indirildiği sayfa. Her film tasarlanmış kapağıyla durur; tıklanınca oynar, videosu ve kapağı indirilir, başlığı ve açıklaması kopyalanır. Filmler dizilere göre renkli bölümlere ayrılır, hepsi sırayla da izlenir. Çizgi film galerisi, animasyon dizileri, Shorts videoları.', J, False); print(kl, sum(len(d['f']) for d in J), 'film')
if __name__ == '__main__': tam(); kur()
