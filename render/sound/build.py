"""Cuts and masters the battle sounds from CC0 recordings (see assets/sfx/CREDITS.md). Only the engine body and the dive siren are synthesised."""
import numpy as np,subprocess,os,json,sys
from scipy.signal import butter,sosfilt,resample_poly
X='/home/claude/work/snd/ext/';O='/home/claude/the-seventh-voice/assets/sfx/';SR=44100;R=np.random.default_rng(7);idx={}
def rd(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',X+f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,'f4').astype('f8')
def flt(x,lo=None,hi=None,o=2):
    if lo: x=sosfilt(butter(o,lo,'hp',fs=SR,output='sos'),x)
    if hi: x=sosfilt(butter(o,hi,'lp',fs=SR,output='sos'),x)
    return x
def onset(x):
    e=np.abs(x);p=e.max();i=int(np.argmax(e>p*.12));return x[max(0,i-60):]
def shape(x,d,fade=.35):
    x=onset(x)[:int(d*SR)].copy();n=int(min(d*fade,len(x)/SR*fade)*SR);x[-n:]*=np.linspace(1,0,n)**2;return x
def sat(x,k): x=x/np.abs(x).max();return np.tanh(x*k)/np.tanh(k)
def thump(d,f0,f1,v): t=np.arange(int(d*SR))/SR;f=f1+(f0-f1)*np.exp(-t*14);return v*np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*4.6/d)
def mix(*a): n=max(map(len,a));o=np.zeros(n);[o.__setitem__(slice(0,len(x)),o[:len(x)]+x) for x in a];return o
def out(n,x,br=80,pk=.92):
    x=x/np.abs(x).max()*pk;subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-c:a','libmp3lame','-b:a',f'{br}k',O+n+'.mp3'],input=x.astype('f4').tobytes(),check=True)
def takes(n,l,br=80): idx[n]=len(l);[out(f'{n}{i}',x,br) for i,x in enumerate(l)]
def loop(n,x,d,br=80,xf=.5):
    L=int(d*SR);F=int(xf*SR);x=x[:L+F];b=x[:L].copy();w=np.linspace(0,1,F);b[:F]=x[:F]*np.sqrt(w)+x[L:L+F]*np.sqrt(1-w);b/=np.sqrt(np.mean(b**2))+1e-9;b*=.16;b=np.tanh(b*1.2);P=int(.12*SR);f=np.concatenate([b[-P:],b,b[:P]]);idx[n]=-round(L/SR,5);subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-c:a','libmp3lame','-b:a',f'{br}k',O+n+'0.mp3'],input=f.astype('f4').tobytes(),check=True)
G='sidekick-sounds/gun/';rf=lambda n,k,i:rd(f'{G}rifle/{n}-{k}-shot{i}.flac');au=lambda n,k,i:rd(f'{G}automatic/{n}-{k}-shot{i}.flac');V='Overbuilt/assets/sfx/'
takes('mosin',[mix(sat(shape(rf('mosin-nagant','near',i),1.5),2.2),thump(.22,150,48,.5)) for i in(1,2,3,4)])
takes('kar',[mix(sat(shape(rf('springfield-1917-3006','near',i),1.6),2.4),thump(.25,140,44,.6)) for i in(1,2)]+[mix(sat(shape(rf('mosin-nagant','near',2),1.6),2.6),thump(.25,130,44,.6))])
takes('riflefar',[flt(shape(rf('mosin-nagant','mid',i),2.2),60,5200) for i in(1,2,3)],64)
takes('mp40',[mix(sat(shape(au('carl-gustav-m45','near',i),.55),2),thump(.1,190,70,.35)) for i in(1,2,3)])
takes('mp40far',[flt(shape(au('carl-gustav-m45','mid',i),.9),80,5000) for i in(1,2,3)],56)
takes('ppsh',[mix(sat(shape(au('ppsh','near',i),.5),2),thump(.1,200,75,.35)) for i in(1,2,3,4)])
takes('ppshfar',[flt(shape(au('ppsh','mid',i),.9),80,5000) for i in(1,2,3,4)],56)
takes('mg42',[mix(sat(shape(rf('sks','near',i),.42),2.8)*.8,sat(shape(rf('springfield-1917-3006','near',1+i%2),.34),2.4)*.6,thump(.09,170,62,.55)) for i in(1,2,3,4)])
takes('mg42far',[flt(shape(rf('sks','mid',i),.8),70,4600) for i in(1,2,3)],56)
takes('air',[mix(sat(shape(rf('mosin-nagant','near',i),.40),3),shape(rd(V+'gun_big.mp3'),.3)*.5,thump(.13,130,46,.8)) for i in(1,2,3)])
c1,c2,a1,a2=[rd(V+n+'.mp3') for n in('cannon1','cannon2','arty1','arty2')]
takes('cannon',[mix(sat(shape(x,2.6),2.4),thump(.7,95,26,.9)) for x in(c1,c2,a2)])
e=[rd(V+n+'.mp3') for n in('expl1','expl2','expl3','blast')]
takes('boom',[mix(sat(shape(x,3.4),2.6),thump(1.0,80,22,1.0),flt(R.normal(0,1,int(2.4*SR)),900,6500)*np.exp(-np.arange(int(2.4*SR))/SR*2.3)*.035) for x in e],88)
q=rd('opengameart-sound-effect-11/muffled-distant-explosion/NenadSimic - Muffled Distant Explosion.wav');w=rd('opengameart-sound-effect-11/explosion-somewhere-far/explosion_somewhere_far.mp3')
takes('boomfar',[flt(shape(x,4.4),25,1500) for x in(q,w,rd(V+'distant.mp3'),a1)],56)
takes('rico',[shape(rd(V+n+'.mp3'),1.0) for n in('ricochet','ping1','ping2')],64);takes('steel',[shape(rd(V+n+'.mp3'),1.6) for n in('clang1','clang2')],64)
takes('bolt',[shape(rd('opengameart-sound-effect-11/gun-reload-lock-or-click-sound/gun_reload_lock_or_click_sound.mp3'),.34)],64);takes('whoosh',[shape(rd(V+'ignite.mp3'),1.6)],64)
loop('tankhi',rd(V+'tank_hi.mp3'),3.2);loop('tanklo',rd(V+'tank_lo.mp3'),3.2);loop('fire',mix(rd(V+'fire.mp3')[:int(4*SR)]*1.0,flt(R.normal(0,1,int(4*SR)),120,1500)*.12),3.0);loop('wind',rd(V+'wind.mp3'),3.4,64);loop('rain',rd('opengameart-sound-effect-11/rain-loopable/Rain OGG/1.ogg'),12,64)
# a big V12: twelve uneven exhaust pulses each turn, heard through the pipes, on top of the recorded propeller
def v12(rpm,blades,gear,d,seed):
    r=np.random.default_rng(seed);n=int((d+1)*SR);x=np.zeros(n+4000);amp=1+r.normal(0,.13,12);jit=r.normal(0,.0004,12);T_=120/rpm;k=0;t=0
    pl=np.arange(900)/SR;P=np.exp(-pl*420)*np.sin(2*np.pi*115*pl)+.55*np.exp(-pl*900)*np.sin(2*np.pi*390*pl)+.25*np.exp(-pl*1600)*np.sin(2*np.pi*1150*pl)
    while t<d+1: 
        i=int((t+jit[k%12])*SR);i=max(i,0)
        if i+900<len(x): x[i:i+900]+=P*amp[k%12]*(1+r.normal(0,.10))
        k+=1;t+=T_/12
    x=x[:n];tt=np.arange(n)/SR;bp=rpm*gear/60*blades;blade=(.72+.28*np.sin(2*np.pi*bp*tt));nz=flt(r.normal(0,1,n),180,3800)*(.5+.5*np.sin(2*np.pi*bp*tt+1))**2*.32;sub=.35*np.sin(2*np.pi*bp*tt)+.2*np.sin(4*np.pi*bp*tt);whine=.05*np.sin(2*np.pi*rpm/60*21*tt+.6*np.sin(2*np.pi*5*tt));x=x/np.std(x);return np.tanh((x*blade*.8+nz+sub+whine)*.8)
pr=rd(V+'prop.mp3');pr=np.tile(pr[int(.05*SR):int(3.95*SR)],3)
def eng(rpm,b,g,s,rate):
    n=int(5*SR);p=np.interp(np.arange(n)*rate,np.arange(len(pr)),pr);p/=np.std(p);y=v12(rpm,b,g,4,s)[:n];return y/np.std(y)*.8+p*.75
loop('v12',eng(2500,3,.594,1,1.25),4.0,96);loop('he',mix(eng(2150,3,.5,2,1.0),eng(2174,3,.5,3,1.01)*.9),4.0,96)
n=int(4*SR);t=np.arange(n)/SR;ph=2*np.pi*np.cumsum(520*(1+.004*np.sin(2*np.pi*6.1*t)+.0025*flt(R.normal(0,1,n),None,30)*8))/SR
loop('siren',(sum(a*np.sin(k*ph+k) for k,a in((1,1),(2,.62),(3,.42),(4,.24),(5,.16),(6,.1)))*(1+.25*np.sin(2*np.pi*31*t)))+flt(R.normal(0,1,n),400,2600)*.35,3.0,80)
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'more.py')).read())
open('/home/claude/the-seventh-voice/js/sfx-list.js','w').write('/* recorded sounds: how many takes of each, or minus the length of a loop. See render/sound */\nwindow.SFX='+json.dumps(idx,separators=(',',':'))+';\n');print(idx)
