import json,os,re,gen
from fix import *
gen.SAY.clear(); NM.update({'Karl':'kˈɑːɹl',"Karl's":'kˈɑːɹlz',"Shama's":'ʃˈɑːmɑːz','Shama':'ʃˈɑːmɑː','Braun':'bɹˈaʊn','Munich':'mjˈuːnɪk','Baku':'bɑːkˈuː','Heinkels':'hˈaɪnkəlz','Sturmoviks':'ʃtˈʊəmɒvˌɪks','Bavaria':'bəvˈɛəɹiə','Karachi':'kəɹˈɑːʧi','Bangla':'bˈɑːŋlɑː','Ma':'mˈɑː'})
def P(t,lang,A):
    out=''
    for x in re.split(r'\b('+'|'.join(sorted(map(re.escape,NM),key=len,reverse=True))+r')\b',t):
        if x in NM: out=out.rstrip()+' '+NM[x]
        elif re.search('[A-Za-z0-9]',x):
            m=re.match(r'^([.,!?;:]*)\s*(.*?)\s*([.,!?;:]*)\s*$',x,re.S); out+=m[1]+' '+acc2(ph(m[2],lang),A).strip()+('' if ph(m[2],lang).strip()[-1:] in '.,!?' else m[3])
        else: out+=x.strip()
    return out.strip()
for o in json.load(open('lines.json')):
    if os.path.exists(f"out/{o['k']}.mp3"): continue
    o['t']=re.sub(r'\{kills\}\.\s*','',o['t']).replace('“','').replace('”',''); mix,lang,ac,sp=W[o['w']]; best=None
    for s in (sp,sp*.94):
        a,sr=K.create(P(o['t'],lang,ac),voice=V(mix),speed=s,is_phonemes=True); h=asr(a,sr); e=wer(o['t'],h)
        if best is None or e<best[0]: best=(e,a,sr,h)
    fin(best[1],best[2],o['k'],FX[o['w']]); print(o['w'],o['t'],'|',best[3])
