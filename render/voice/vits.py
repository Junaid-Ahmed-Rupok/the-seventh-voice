import onnxruntime as ort,numpy as np,json,glob,re,unicodedata
from lib import K
from phonemizer.backend import EspeakBackend
B={}
def ph(t,l):
    if l not in B: B[l]=EspeakBackend(l,preserve_punctuation=True,with_stress=True,language_switch='remove-flags')
    return B[l].phonemize([t],strip=True)[0]
class Piper:
    def __init__(s,d):
        f=glob.glob(d+'/*.onnx')[0]; s.c=json.load(open(f+'.json')); s.o=ort.InferenceSession(f); s.l=s.c['espeak']['voice']; s.sr=s.c['audio']['sample_rate']; s.m=s.c['phoneme_id_map']
    def say(s,t,ls=1.0,noise=.667,nw=.8,sid=None):
        p=unicodedata.normalize('NFD',ph(t,s.l)); ids=[1,0]
        for c in p:
            if c in s.m: ids+=s.m[c]+[0]
        ids+=[2]; f={'input':np.array([ids],np.int64),'input_lengths':np.array([len(ids)],np.int64),'scales':np.array([noise,ls,nw],np.float32)}
        return s.o.run(None,f)[0].squeeze(),s.sr
class Bn:
    def __init__(s):
        d='x_bn/vits-mimic3-bn-multi_low/'; s.o=ort.InferenceSession(d+'bn-multi_low.onnx'); s.m={}
        for l in open(d+'tokens.txt',encoding='utf8'):
            a=l.rstrip('\n').rsplit(' ',1); s.m[a[0]]=int(a[1])
    def say(s,t,sid,ls=1.0,noise=.333,nw=.333):
        p=ph(t.replace('।','.'),'bn'); b=s.m['_']; ids=[s.m['^'],b]; miss=set()
        for w in re.split(r'\s+',p):
            for c in unicodedata.normalize('NFD',w) if 0 else w:
                if c in s.m: ids+=[s.m[c],b]
                else: miss.add(c)
            ids+=[s.m['#'],b]
        ids+=[s.m['$'],b]; n=[i.name for i in s.o.get_inputs()]
        f={n[0]:np.array([ids],np.int64),n[1]:np.array([len(ids)],np.int64),n[2]:np.array([noise,ls,nw],np.float32)}
        if len(n)>3: f[n[3]]=np.array([sid],np.int64)
        return s.o.run(None,f)[0].squeeze(),22050,p,miss
