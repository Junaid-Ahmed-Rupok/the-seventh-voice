# --- people, battle din, real aircraft, the train (run from build.py) ---
W='field-glass/sounds/ww2/';GW='field-glass/sounds/great-war/';E_='WW2-pro/sonidos/';A='acr/assets/sounds/';N='opengameart-sound-effect-';K75=N+'10/75-cc0-breaking-falling-hit-sfx/sfx_breaking_and_falling/bfh1_';TR='x_Loco-Game/public/audio/';WB='warsim/public/sounds/'
import glob
def cut(f,a,b,lo=None,hi=None,fi=.02,fo=.25):
    x=(rd(f) if isinstance(f,str) else f)[int(a*SR):int(b*SR)].copy();x=flt(x,lo,hi);i,o=int(fi*SR),int(fo*SR);x[:i]*=np.linspace(0,1,i);x[-o:]*=np.linspace(1,0,o)**1.5;return x
def nrm(x,r=.16): return x*r/(np.sqrt(np.mean(x**2))+1e-9)
def trim(x,g=.05):
    e=np.sqrt(np.convolve(x**2,np.ones(441)/441,'same'));k=np.where(e>g*e.max())[0];return x[max(0,k[0]-300):k[-1]+300]
def voice(x,drive=1.7): # a man heard outdoors: chest, a little strain, a wall behind him
    x=trim(flt(x,110,7600));x=sat(x,drive);n=int(.42*SR);y=np.zeros(len(x)+n)
    y[:len(x)]=x
    for d,g in((.047,.20),(.093,.13),(.171,.09),(.31,.05)): i=int(d*SR);y[i:i+len(x)]+=flt(x,200,2600)*g
    return y
def f0(x):
    x=flt(trim(x),70,1200);b=[]
    for i in range(0,len(x)-2048,1024):
        s=x[i:i+2048]*np.hanning(2048);c=np.fft.irfft(np.abs(np.fft.rfft(s,8192))**2)[:1024];k=c[55:600].argmax()+55
        if c[k]>.35*c[0]: b.append(SR/k)
    return float(np.median(b)) if b else 0
def low(l,mx=420): r=[(f0(x),x) for x in l];print('pitch',[int(a) for a,_ in r]);return [x for a,x in r if a<mx]
sc=[rd(A+f'scream{i}.wav') for i in range(1,7)]+[rd(A+f'fear{i}.wav') for i in(2,3,4,5,6,7)]
dth=[rd(f[len(X):]) for f in sorted(glob.glob(X+N+'10/hurt-death*/*/*.mp3'))]+[rd(f[len(X):]) for f in sorted(glob.glob(X+N+'10/death-sounds-0/*/*/*.ogg'))]
takes('scream',[voice(x) for x in sc],64)
takes('death',[voice(x) for x in low(dth)][:16],64)
takes('pain',[voice(rd(f[len(X):])) for f in sorted(glob.glob(X+N+'9/pain-sounds*/*/*.ogg'))]+[voice(rd(A+f'pain{i}.wav')) for i in range(1,10)]+[voice(rd(A+f'moan{i}.wav')) for i in range(1,6)],64)
au_=rd(E_+'auxilio.mp3');takes('agony',[voice(cut(au_,a,b),1.3) for a,b in((.1,2.7),(3.7,5.0),(5.0,6.95),(6.95,8.05),(8.0,8.9))]+[voice(x,1.2) for x in(rd(A+'scream2.wav'),rd(A+'scream5.wav'))],64)
cr_=rd(glob.glob(X+N+'9/crowd*/*.ogg')[0][len(X):]);an_=rd(W+'cheer-1.m4a')
takes('charge',[voice(mix(nrm(rd(E_+'asalto.mp3'),.2),nrm(cut(cr_,3,6.4),.12)),1.4),voice(mix(nrm(cut(an_,1.4,5.6),.18),nrm(cut(cr_,9,13),.09)),1.4),voice(mix(nrm(cut(an_,5.4,9.9),.18),nrm(cut(cr_,16,20),.10)),1.4)],72)
takes('shout',[voice(rd(E_+'soldado.mp3')),voice(cut(rd(E_+'asalto.mp3'),.4,1.3)),voice(cut(rd(E_+'asalto.mp3'),1.2,2.1)),voice(cut(an_,1.55,2.5)),voice(cut(an_,3.25,4.1)),voice(cut(an_,5.0,5.9)),voice(cut(an_,7.2,8.2)),voice(rd(A+'fear1.wav'))],64)
# the noise of the front: two loops that never line up
v26,v24,m18,g32,f6,fr_=[rd(W+n+'.m4a') for n in('volley-26','volley-24','mg-18','gun-32','field-6')]+[rd(E_+'frente.mp3')]
def lay(L,l):
    o=np.zeros(int(L*SR)+SR)
    for x,t,v in l:
        x=nrm(x)*v;i=int(t*SR);k=min(len(x),len(o)-i);y=x[:k].copy();q=int(.35*SR);y[:q]*=np.linspace(0,1,q);y[-q:]*=np.linspace(1,0,q);o[i:i+k]+=y
    return o
loop('din',flt(lay(19,[(v26,0,1),(m18,3,.55),(v24,9,1),(f6,1,.6),(cut(cr_,2,12),6,.16),(m18,11,.6),(v26[:int(4*SR)],15.6,1)]),45,7000),18.0,80,.8)
loop('guns',flt(lay(23,[(g32,0,.9),(f6,8,1),(fr_[:int(14*SR)],3,.5),(rd(W+'heavy-9.m4a'),13,1),(rd(W+'field-3.m4a'),1,.8)]),30,3600),22.0,64,.8)
loop('battle',flt(lay(17,[(m18,0,1),(v26,5,1),(rd(W+'mg-5.m4a'),2,.7),(fr_[int(14*SR):int(31*SR)],0,.8),(v24,9.5,1),(rd(W+'mg-5.m4a')[:int(6*SR)],12,.7)]),60,5000),16.0,72,.8)
# more shells, more guns
takes('boom',[mix(sat(shape(x,3.4),2.6),thump(1.0,80,22,1.0),flt(R.normal(0,1,int(2.4*SR)),900,6500)*np.exp(-np.arange(int(2.4*SR))/SR*2.3)*.035) for x in e]+[mix(sat(shape(x,3.2),2.2),thump(.9,84,22,.9)) for x in(rd(WB+'expl_bomb1.mp3'),rd(WB+'expl_bomb3.mp3'),cut(rd(W+'grenade-1.m4a'),1.55,3.5),rd(W+'heavy-8.m4a')[:int(2.8*SR)])],88)
takes('boomfar',[flt(shape(x,4.4),25,1500) for x in(q,w,rd(V+'distant.mp3'),a1)]+[flt(cut(f6,0,3.6),25,1600),flt(cut(f6,4.7,8.6),25,1600),flt(cut(rd(W+'field-3.m4a'),3.4,7.2),25,1600)],56)
takes('cannon',[mix(sat(shape(x,2.6),2.4),thump(.7,95,26,.9)) for x in(c1,c2,a2)]+[mix(sat(shape(x,2.8),2),thump(.6,95,28,.7)) for x in(rd(W+'gun-18.m4a')[:int(3*SR)],rd(W+'gun-36.m4a'))],80)
k98=sat(shape(rd(W+'volley-1.m4a'),1.5),2.2)
takes('kar',[mix(k98,thump(.25,140,44,.5)),mix(sat(shape(rf('springfield-1917-3006','near',1),1.6),2.4),k98*.5,thump(.25,140,44,.5)),mix(sat(shape(rf('springfield-1917-3006','near',2),1.6),2.4),k98*.6,thump(.25,134,44,.5)),mix(sat(shape(rf('mosin-nagant','near',2),1.6),2.6),k98*.6,thump(.25,130,44,.5))])
gs=rd(GW+'gun-4.m4a');takes('incoming',[cut(gs,5.6,7.9,300,None,.5,.03)],64);takes('body',[rd(A+f'hit_body{i}.ogg') for i in(1,2,3)]+[rd(A+f'hit_heavy{i}.ogg') for i in(1,2)],56);takes('wood',[trim(rd(K75+f'wood_hit_0{i}.ogg')) for i in(1,2,3)],56)
takes('crack',[flt(rd(WB+f'whiz{i}.mp3'),500) for i in(1,2,3,4)],72)
takes('glass',[trim(rd(K75+n+'.ogg')) for n in('glass_breaking_01','glass_breaking_03','glass_breaking_05','glass_falling_02')],64)
takes('rubble',[trim(rd(K75+n+'.ogg')) for n in('rock_falling_01','rock_falling_04','rock_falling_06','rock_breaking_01','falling_02','wood_breaking_02')],64)
takes('metal',[trim(rd(K75+n+'.ogg')) for n in('metal_hit_01','metal_hit_03','metal_hit_05')],64)
st=sorted(glob.glob(X+N+'12/42-snow*/*/*/*.flac'));takes('snow',[trim(rd(f[len(X):]),.12)[:int(.5*SR)] for f in st[:6]],56)
tr21=rd(W+'transport-21.m4a');loop('boots',flt(cut(tr21,1.9,8.2,90,7000,.02,.02),90),5.6,64)
# real aircraft: a Messerschmitt Bf 109 E-3 and its Daimler-Benz engine, a Stuka, four-engined bombers
takes('fly109',[sat(x,1.3) for x in(rd(W+'air-9.m4a'),rd(W+'air-10.m4a'),rd(W+'air-11.m4a'),rd(W+'air-54.m4a'))],88)
d14=rd(W+'air-14.m4a');loop('v12',sat(flt(cut(d14,14,22,60,9000,.01,.01)*1.0,60),1.5),7.0,96,.6)
loop('he',flt(cut(rd(WB+'eng_bomber.mp3'),0,5,45,8000,.005,.005),45),4.2,88,.5)
s3=rd(W+'air-3.m4a');loop('stuka',flt(cut(s3,16,27,60,8000,.01,.01),60),10.0,80,.7)
sr=rd(WB+'stuka_siren.mp3');sr=np.concatenate([sr]*4);loop('siren',mix(nrm(sr,.2),nrm(sr[::1]*np.sin(2*np.pi*27*np.arange(len(sr))/SR),.06),nrm(flt(R.normal(0,1,len(sr)),500,3000),.05)),4.8,80,.0001)
# the train
loop('rail',flt(cut(rd(TR+'amb-rail-roar.mp3'),0,12.4,35,6500,.01,.01),35),11.0,72,.8)
loop('steam',cut(rd(TR+'steam-idle.mp3'),0,11.4,80,9000,.01,.01),10.0,64,.8)
takes('clack',[mix(rd(TR+'clack-1.mp3'),thump(.12,110,60,.4)),mix(rd(TR+'clack-2.mp3'),thump(.12,104,58,.4))],72)
takes('chuff',[rd(TR+'chuff.mp3')],72)
takes('whistle',[rd(TR+'horn-kettle.mp3'),flt(rd(N+'12/steam-whistle/steamwhistle_0.wav'),200,7000)],72)
takes('couple',[rd(TR+'couple-soft.mp3'),rd(TR+'amb-slack.mp3')],64);takes('brake',[cut(rd(TR+'brake-squeal.mp3'),2.2,5.4)],64)
loop('station',cut(rd(TR+'amb-depot.mp3'),0,12.4,60,7000,.01,.01),11.0,56,.8)
