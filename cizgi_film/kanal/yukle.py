"""Filmleri YouTube'a yukler: yayin saatine kadar gizli, cocuklara ozel, kapakli, Ingilizce cevirili.
python3 kanal/yukle.py kanal             -> hangi kanala bagli, son videolar
python3 kanal/yukle.py ID [ID ...]|hepsi -> yukler (kanal/yuklenen.json'da olani atlar)
Izin dosyasi depoda DEGIL: YT_IZIN ile verilen gecici dosya. Istemci anahtarini ag vekili ekler."""
import sys, os, json, time, requests, datetime as dt
D = os.path.dirname(os.path.abspath(__file__)); K = os.path.dirname(D); I = os.environ.get('YT_IZIN', '/tmp/claude-0/s/634759156093/scratchpad/yt/token.json')
A = 'https://youtube.googleapis.com/'; L = json.load(open(D+'/yukleme.json')); Y = D+'/yuklenen.json'; oku = lambda: json.load(open(Y)) if os.path.exists(Y) else {}
def jeton():
    j = json.load(open(I))
    if time.time() > j['alindi']+j['expires_in']-300:
        r = requests.post('https://accounts.google.com/o/oauth2/token', data=dict(grant_type='refresh_token', refresh_token=j['refresh_token']), timeout=30); r.raise_for_status(); j.update(r.json(), alindi=time.time()); json.dump(j, open(I, 'w'))
    return {'Authorization': 'Bearer '+j['access_token']}
def iste(m, yol, **k):
    for n in range(4):
        r = requests.request(m, A+yol, headers={**jeton(), **k.pop('headers', {})}, timeout=120, **k)
        if r.status_code < 500: break
        time.sleep(2**n)
    if not r.ok: raise SystemExit(f'HATA {r.status_code} {yol.split("?")[0]}: {r.json().get("error", {}).get("message")} {[e.get("reason") for e in r.json().get("error", {}).get("errors", [])]}')
    return r.json() if r.content else {}
def kanal():
    c = iste('GET', 'youtube/v3/channels?part=snippet,statistics,status,contentDetails&mine=true').get('items', []); assert len(c) == 1, f'{len(c)} kanal'; c = c[0]
    v = iste('GET', f"youtube/v3/playlistItems?part=snippet&maxResults=50&playlistId={c['contentDetails']['relatedPlaylists']['uploads']}").get('items', []) if int(c['statistics'].get('videoCount', 0)) or oku() else []
    return c, [x['snippet']['title'] for x in v]
def yukle(f):
    p = f"{K}/{f['dosya']}"; n = os.path.getsize(p); g = dt.datetime.fromisoformat(f['yayin']+':00+03:00'); assert g > dt.datetime.now(dt.timezone.utc)+dt.timedelta(minutes=20), 'yayin saati gecmis'
    b = dict(snippet=dict(title=f['baslik'], description=f['aciklama'], tags=f['etiketler'], categoryId='1', defaultLanguage='tr'), localizations=dict(en=dict(title=f['baslik_en'], description=f['aciklama_en'])),
             status=dict(privacyStatus='private', publishAt=g.isoformat(), selfDeclaredMadeForKids=True, containsSyntheticMedia=False, embeddable=True, license='youtube'))
    r = requests.post(A+'upload/youtube/v3/videos?uploadType=resumable&part=snippet,status,localizations', headers={**jeton(), 'X-Upload-Content-Type': 'video/mp4', 'X-Upload-Content-Length': str(n)}, json=b, timeout=60)
    if not r.ok: raise SystemExit(f'HATA {r.status_code}: {r.json()["error"]["message"]} {[e.get("reason") for e in r.json()["error"].get("errors", [])]}')
    u, bas = r.headers['Location'], 0
    for d in range(6):
        with open(p, 'rb') as h:
            h.seek(bas)
            try: r = requests.put(u, data=h, headers={**jeton(), 'Content-Length': str(n-bas), 'Content-Range': f'bytes {bas}-{n-1}/{n}'}, timeout=600)
            except requests.RequestException as e: r = None
        if r is not None and r.ok and r.status_code in (200, 201): break
        if r is not None and 400 <= r.status_code < 500: raise SystemExit(f'HATA {r.status_code}: {r.text[:300]}')
        time.sleep(3*2**d); s = requests.put(u, headers={**jeton(), 'Content-Range': f'bytes */{n}'}, timeout=60, allow_redirects=False)      # kaldigi yerden
        if s.status_code in (200, 201): r = s; break
        bas = int(s.headers['Range'].split('-')[1])+1 if 'Range' in s.headers else 0
    else: raise SystemExit('HATA yukleme tamamlanmadi: '+f['id'])
    v = r.json()['id']; o = oku(); o[f['id']] = dict(video=v, yayin=f['yayin'], kapak=False); json.dump(o, open(Y, 'w'), ensure_ascii=False, indent=1); return v
def kapak(i, v): iste('POST', f'upload/youtube/v3/thumbnails/set?videoId={v}', headers={'Content-Type': 'image/jpeg'}, data=open(f"{K}/kapak/{i}_dikey.jpg", 'rb').read())
def kapaklar(ids, sure=1500):
    """Shorts kapagi ancak video ISLENDIKTEN sonra tutar; gonderir ve dikey kapagin (shortsAspectRatio) olustugunu dogrular."""
    son, kalan, gonderildi = time.time()+sure, set(ids), {}
    while kalan and time.time() < son:
        o = oku(); E = {o[i]['video']: i for i in kalan}
        for x in iste('GET', 'youtube/v3/videos?part=snippet,processingDetails&id='+','.join(E))['items']:
            i = E[x['id']]
            if x['processingDetails']['processingStatus'] != 'succeeded': continue
            if i in gonderildi and 'shortsAspectRatio' in x['snippet']['thumbnails']: o = oku(); o[i]['kapak'] = True; json.dump(o, open(Y, 'w'), ensure_ascii=False, indent=1); kalan.discard(i); print('kapak tamam', i, flush=True)
            elif time.time()-gonderildi.get(i, 0) > 120:
                try: kapak(i, x['id']); gonderildi[i] = time.time()
                except SystemExit as e: print(e, '| kapagi bekleyen:', sorted(kalan)); return      # gunluk kapak siniri: sonra yeniden calistir
        if kalan: time.sleep(12)
    if kalan: print('KAPAK EKSIK', sorted(kalan))
def durum(ids):
    for x in iste('GET', 'youtube/v3/videos?part=snippet,status,processingDetails,fileDetails&id='+','.join(ids))['items']: s = x['status']; print(x['id'], x['snippet']['title'], '|', s['privacyStatus'], s.get('publishAt'), 'cocuk:', s.get('selfDeclaredMadeForKids'), s['uploadStatus'], x.get('processingDetails', {}).get('processingStatus'), s.get('rejectionReason') or s.get('failureReason') or '')
if __name__ == '__main__':
    a = sys.argv[1:]; c, eski = kanal(); print('KANAL:', c['snippet']['title'], c['snippet'].get('customUrl'), '| video', c['statistics'].get('videoCount'), '| uzun yukleme', c['status'].get('longUploadsStatus'), '|', eski[:25])
    if a == ['kanal']: sys.exit()
    sec = [f for f in L if a == ['hepsi'] or f['id'] in a]
    for f in sec:
        if f['id'] in oku(): continue
        assert not any(f['baslik'].lower() in e.lower() for e in eski), 'kanalda ayni film var: '+f['baslik']
        try: v = yukle(f); print('yuklendi', f['id'], v, f['yayin'], flush=True)
        except SystemExit as e: print(e, flush=True); break      # gunluk sinir vb.: yuklenenlerin kapagi yine de konsun
    kapaklar([f['id'] for f in sec if f['id'] in oku() and not oku()[f['id']]['kapak']])
    durum([x['video'] for x in oku().values()])
