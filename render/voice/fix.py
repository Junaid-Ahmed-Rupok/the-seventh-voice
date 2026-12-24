import re,json
import gen
from gen import *
NM={'Junaid':'ʤunˈaɪd','Veith':'fˈaɪt','Emil':'ˈeɪmil','EMIL':'ˈeɪmil','Adolf':'ˈɑːdɒlf','Barisal':'bˈɒɹɪʃˌɑːl','CHRONOS':'kɹˈəʊnɒs','Orlova':'ɔːlˈəʊvə','ORLOVA':'ɔːlˈəʊvə','Hatirjheel':'hˌɑːtɪɹʤˈiːl','Char Alo':'ʧˈɔːɹ ˈɑːləʊ','Dieppe':'diːˈɛp','Reich':'ɹˈaɪk','Dhaka':'dˈɑːkə','Herr':'hˈɛə','VEITH':'fˈaɪt','KONRAD':'kˈɒnɹæd','Konrad':'kˈɒnɹæd','MISHA':'mˈiːʃə'}
def phn(t,lang,A):
    o=''; parts=re.split('('+'|'.join(sorted((r'\b'+re.escape(k)+r'\b' for k in NM),key=len,reverse=True))+')',t)
    for p in parts:
        if p in NM: o=o.rstrip()+' '+NM[p]+('' ) ; 
        elif p.strip():
            q=ph(p.strip(),lang) if re.search('[A-Za-z0-9]',p) else p.strip()
            o+=('' if re.match(r"[,.!?']",p.strip()) or not o else ' ')+acc2(q,A)
    return re.sub(r'\s+([,.!?;:])',r'\1',o).strip()
if __name__=='__main__':
    SAY_=dict(gen.SAY); logs={}
    for l in open('gen.log'):
        p=l.split('|')[0].rsplit(None,1)
        if len(p)==2 and '|' in l: logs[p[0].split()[1]]=float(p[1])
    log=open('fix.log','a'); done={l.split()[0] for l in open('fix.log')} if os.path.exists('fix.log') else set()
    for o in L:
        k,w=o['k'],o['w']; gen.SAY.clear(); t=spoken(o)
        if re.search('[\u0400-\u09ff]',t) or k in done: continue
        name=any(re.search(r'\b'+n+r'\b',t) for n in NM); 
        if not name and logs.get(k,0)<.22: continue
        mix,lang,ac,sp=W[w]; best=None; tt=t.replace('CHRONOS','Kronos')
        for A,s in ((ac,sp),(ac,sp*.92),(None,sp*.96),(None,sp*.88)):
            a,sr=K.create(phn(t,lang,A),voice=V(mix),speed=s,is_phonemes=True); h=asr(a,sr); e=wer(tt,h)
            if best is None or e<best[0]-.05: best=(e,a,sr,h)
            if e<.17: break
        fin(best[1],best[2],k,FX[w]); print(k,w,logs.get(k),'->',round(best[0],2),'|',t[:80],'|',best[3][:90],file=log,flush=True)
    print('DONE',file=log,flush=True)
