import json,re,os,sys,subprocess,difflib
from lib import *; from vits import Bn,Piper; from aud import asr,f0
OUT='out'; os.makedirs(OUT,exist_ok=True); L=json.load(open('lines.json')); bn=Bn()
SAY={'Junaid':'Joonayed','Veith':'Fite','Char Alo':'Chor Aalo','Dhaka':'Dhacka','Hatirjheel':'Hateer jheel','Herr':'Hair','Emil':'Aymeel','EMIL':'Aymeel','Dieppe':'Dee-epp','Reich':'Rike','Misha':'Meesha','MISHA':'Meesha','Barisal':'Borishal','Adolf':'Ahdolf','Konrad':'Conrad','CHRONOS':'Kronos','Orlova':'Orlohva','ORLOVA':'Orlohva'}
W={'n':({'hm_omega':.55,'bm_george':.45},'en-gb',None,.93),'junaid':({'hm_omega':.55,'bm_george':.45},'en-gb',None,.97),'emil':({'am_puck':.6,'am_liam':.4},'en-us','de2',.98),'veith':({'bm_george':.55,'bm_lewis':.45},'en-gb','de3',.88),'hitler':({'am_onyx':.6,'bm_lewis':.4},'en-gb','de',.8),'vera':({'bf_emma':.6,'af_kore':.4},'en-us','ru',.92),'misha':({'af_sky':.6,'bf_lily':.4},'en-us','ru2',.95),'shama':({'hf_alpha':.6,'af_heart':.4},'en-gb',None,.95),'teacher':({'hf_beta':.6,'af_heart':.4},'en-gb',None,.93),'girl':({'hf_alpha':.5,'af_sky':.5},'en-gb',None,1),'karim':({'hm_psi':.7,'bm_lewis':.3},'en-gb',None,.82),'sys':({'bf_alice':.5,'af_nicole':.5},'en-gb',None,.92),
'karl':({'am_michael':.55,'bm_fable':.45},'en-us','de2',.97),'b:Karl':({'am_michael':.55,'bm_fable':.45},'en-us','de2',1.06),'b:Karl, on the radio':({'am_michael':.55,'bm_fable':.45},'en-us','de2',1.08),'b:Junaid':({'hm_omega':.55,'bm_george':.45},'en-gb',None,.97),'b:Young soldier':({'am_puck':.3,'am_echo':.7},'en-us','de2',1.0),'b:Old soldier':({'bm_lewis':.6,'am_onyx':.4},'en-us','de2',.88),
'b:Emil':({'am_puck':.6,'am_liam':.4},'en-us','de2',1.1),'b:Sergeant':({'am_fenrir':.7,'bm_lewis':.3},'en-us','de2',1.1),'sysr':({'hf_alpha':.6,'af_heart':.4},'en-gb',None,.95),'b:Shama':({'hf_alpha':.6,'af_heart':.4},'en-gb',None,1.05),'b:Shama, on the radio':({'hf_alpha':.6,'af_heart':.4},'en-gb',None,1.05),'b:Pilot, on the radio':({'am_liam':.6,'am_eric':.4},'en-us','de2',1.12),'b:Radio':({'am_eric':1},'en-us','de2',1.12),'b:Veith, on the radio':({'bm_george':.55,'bm_lewis':.45},'en-gb','de3',.95)}
def pit(x): return f'asetrate=24000*{x},aresample=24000,atempo={1/x:.4f}'
BASE='highpass=f=70,acompressor=threshold=-20dB:ratio=3:attack=8:release=120:makeup=4dB'
FX={'n':'bass=g=2:f=160,'+BASE,'junaid':BASE,'shama':BASE,'teacher':BASE,'veith':BASE,'emil':BASE,'vera':BASE,'hitler':pit(.93)+',bass=g=3:f=140,'+BASE,'misha':pit(1.17)+','+BASE,'girl':pit(1.12)+','+BASE,'karim':pit(.92)+',highpass=f=300,lowpass=f=3000,vibrato=f=2.2:d=0.06,'+BASE,'sys':'highpass=f=180,chorus=0.7:0.9:18|27:0.4|0.32:0.25|0.4:2|1.3,flanger=delay=2:depth=1:speed=.3,'+BASE,
'b:Emil':pit(1.05)+',highpass=f=160,treble=g=3:f=2600,'+BASE,'b:Sergeant':pit(1.04)+',highpass=f=170,treble=g=4:f=2400,volume=5dB,alimiter=limit=.7,'+BASE}
FX['karl']=FX['b:Karl']=FX['b:Junaid']=FX['b:Young soldier']=FX['b:Old soldier']=BASE
RAD='highpass=f=420,lowpass=f=2700,volume=9dB,alimiter=limit=.6,'+BASE; RAF='highpass=f=300,lowpass=f=3400,volume=6dB,alimiter=limit=.7,'+BASE; FX['b:Radio']=FX['b:Veith, on the radio']=FX['b:Pilot, on the radio']=RAD; FX['sysr']=FX['b:Shama']=FX['b:Shama, on the radio']=FX['b:Karl, on the radio']=RAF
_a=acc
def acc2(p,k):
    if k=='de2':
        p=p.replace('θ','s').replace('ð','z'); p=re.sub(r'd(?=[,.!?]|$)','t',p); return p
    if k=='de3': return p.replace('ð','z')
    if k=='ru2': return p.replace('θ','s').replace('ɹ','r')
    return _a(p,k)
def spoken(o):
    t=o['t'].split('\n(')[0]; t=' '.join(s for s in re.split(r'(?<=[.!?])\s+',t) if '{kills}' not in s)
    if 'আমি দূরের' in t: t='The song has always ended the same way. I am a man from far away. I do not say my name.'
    t=t.replace('>','').replace('“','').replace('”','').replace('…','...').strip()
    if o['w']=='sys' or t.isupper(): t=re.sub(r'\b[A-Z]{3,}\b',lambda m:m.group().capitalize() if m.group() not in SAY else m.group(),t)
    for a,b in SAY.items(): t=re.sub(r'\b'+a+r'\b',b,t)
    return t
nm=lambda s:re.sub(r'[^a-z0-9 ]','',s.lower()).split()
def wer(a,b):
    a,b=nm(a),nm(b); return 1-difflib.SequenceMatcher(None,a,b).ratio()
def fin(a,sr,k,fx):
    sf.write(f'/tmp/{k}.wav',a,sr); subprocess.run(['ffmpeg','-y','-v','error','-i',f'/tmp/{k}.wav','-af',f'aresample=24000,silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,{fx},loudnorm=I=-17:TP=-2:LRA=9,aresample=24000,apad=pad_dur=0.06','-ac','1','-c:a','libmp3lame','-b:a','48k',f'{OUT}/{k}.mp3'],check=True); os.remove(f'/tmp/{k}.wav')
if __name__=='__main__':
    log=open('gen.log','a')
    for i,o in enumerate(L):
        k,w=o['k'],o['w']
        if os.path.exists(f'{OUT}/{k}.mp3'): continue
        t=spoken(o); mix,lang,ac,sp=W[w]; e=0; h=''
        if re.search('[\u0980-\u09ff]',t):
            sid=14 if w=='karim' else 6; a,sr,_,_=bn.say(t,sid,1.2 if w=='karim' else 1.1)
        elif re.search('[\u0400-\u04ff]',t):
            a,sr=K.create(K.tokenizer.phonemize(t,'ru') if 0 else 'nʲˈemtsi?',voice=V(mix),speed=.9,is_phonemes=True)
        else:
            best=None
            for A,s in ((ac,sp),(ac,sp*.94),(None,sp)):
                a,sr=K.create(acc2(ph(t,lang),A),voice=V(mix),speed=s,is_phonemes=True); h=asr(a,sr); e=wer(t,h)
                if best is None or e<best[0]-.04: best=(e,a,sr,h,A)
                if e<.2 or len(nm(t))<4: break
            e,a,sr,h,A=best
        fin(a,sr,k,FX[w]); print(i,k,w,round(e,2),'|',t[:70],'|',h[:70],file=log,flush=True)
    G={'ger':['Achtung!','Feuer!','Deckung!','Granate!','Panzer! Panzer!','Sie kommen!','Nachladen!','Rechts! Rechts!','Weiter! Weiter!'],'gerw':['Sanitäter! Sanitäter!','Hilfe! Hilfe!','Mama! Mama!','Mein Bein! Mein Bein!','Ich will nach Hause!','Ich sehe nichts!','Bitte nicht! Bitte!'],'sov':['Ура! Ура!','Вперёд! Вперёд!','За Родину!','Граната!','Огонь! Огонь!','Танки, вперёд!','Ложись!'],'sovw':['Санитар! Санитар!','Мама! Мамочка!','Помогите! Помогите!','Больно! Больно!','Не хочу умирать!','Ноги! Мои ноги!','Братцы! Не бросайте!']}
    P={'ger':[Piper('vits-piper-de_DE-thorsten-medium'),Piper('vits-piper-de_DE-karlsson-low')],'sov':[Piper('vits-piper-ru_RU-denis-medium'),Piper('vits-piper-ru_RU-dmitri-medium')]}
    B={}
    for g,l in G.items():
        B[g]=[]
        for j,t in enumerate(l):
            for v,p in enumerate(P[g[:3]]):
                k=f'{g}{j}{"ab"[v]}'; wd=g.endswith('w'); a,sr=p.say(t,1.12 if wd else .92,.9 if wd else .75,.9); a=a/abs(a).max()*.7
                x=1.16 if wd else 1.1; fin(a,sr,k,f'asetrate=24000*{x},aresample=24000,atempo={1/x**(.4 if wd else .8):.4f},highpass=f=200,treble=g=4:f=2500,volume=9dB,alimiter=limit=.6,'+(f'vibrato=f=6.5:d=0.22,' if wd else '')+BASE); B[g].append(k)
    json.dump(B,open('barks.json','w')); print('DONE',file=log,flush=True)
