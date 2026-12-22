import asyncio,edge_tts,json,os
txt=open('script.txt').read().replace('\n',' ')
async def main():
    c=edge_tts.Communicate(txt,'tr-TR-AhmetNeural',rate='+20%',boundary='WordBoundary',proxy=os.environ.get('HTTPS_PROXY'))
    w=[];f=open('vo.mp3','wb')
    async for ch in c.stream():
        if ch['type']=='audio':f.write(ch['data'])
        elif ch['type']=='WordBoundary':
            s=ch['offset']/1e7;w.append([ch['text'],round(s,3),round(s+ch['duration']/1e7,3)])
    f.close();json.dump(w,open('words.json','w'),ensure_ascii=False)
asyncio.run(main())
