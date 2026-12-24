import numpy as np, re, subprocess, soundfile as sf, functools
from kokoro_onnx import Kokoro
K=Kokoro('kokoro.onnx','voices.bin')
def V(mix):
    o=0
    for k,w in mix.items(): o=o+K.get_voice_style(k)*w
    return o.astype(np.float32)
def ph(t,lang='en-us'): return K.tokenizer.phonemize(t,lang)
def acc(p,kind):
    if kind=='de':   # German speaker of English
        for a,b in [('w','v'),('θ','s'),('ð','z'),('ʌ','a'),('æ','ɛ'),('ʤ','ʧ')]: p=p.replace(a,b)
        p=re.sub(r'd(?=[ ,.!?]|$)','t',p); p=re.sub(r'z(?=[ ,.!?]|$)','s',p)
    if kind=='de1':  # light
        for a,b in [('w','v'),('ð','z')]: p=p.replace(a,b)
    if kind=='ru':
        for a,b in [('w','v'),('θ','s'),('ð','z'),('ɪ','i'),('ɹ','r'),('ŋ','n')]: p=p.replace(a,b)
    return p
def kok(t,mix,lang='en-us',ac=None,speed=1.0):
    p=acc(ph(t,lang),ac); a,sr=K.create(p,voice=V(mix),speed=speed,is_phonemes=True); return a,sr
