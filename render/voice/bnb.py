import json,gen
from gen import *
G={'ind':['ওই যে! ওই যে!','গুলি করো! গুলি!','আগুন! আগুন!','এগিয়ে চলো!','ডান দিকে! ডান দিকে!','ঘিরে ফেলো!'],'indw':['মা! মা গো!','বাঁচাও! বাঁচাও আমাকে!','জল! একটু জল দাও!','আমার পা! আমার পা!','ভাই, আমাকে ফেলে যেও না!','আমি মরতে চাই না!']}
B=json.load(open('barks.json'))
for g,l in G.items():
    B[g]=[]
    for j,t in enumerate(l):
        for v,sid in enumerate((14,6)):
            k=f'{g}{j}{"ab"[v]}'; wd=g.endswith('w'); a,sr,*_=bn.say(t,sid,1.15 if wd else .9,.8,.8); a=a/abs(a).max()*.7; x=1.18 if wd else 1.12
            fin(a,sr,k,f'asetrate=24000*{x},aresample=24000,atempo={1/x**(.4 if wd else .8):.4f},highpass=f=200,treble=g=4:f=2500,volume=9dB,alimiter=limit=.6,'+(f'vibrato=f=6.5:d=0.22,' if wd else '')+BASE); B[g].append(k)
json.dump(B,open('barks.json','w')); print('barks ok')
