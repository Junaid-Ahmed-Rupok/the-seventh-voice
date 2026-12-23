import numpy as np,cv2,os
from PIL import Image
O='/home/claude/the-seventh-voice/assets/war/'; R=np.random.default_rng(5)
def fb(n,b,seed=0,lo=1,hi=9999,an=(1,1)): # tileable 1/f^b noise 0..1
    r=np.random.default_rng(seed); fx=np.fft.fftfreq(n)*n*an[0]; fy=np.fft.fftfreq(n)*n*an[1]; k=np.sqrt(fx[None]**2+fy[:,None]**2); a=np.where((k>=lo)&(k<=hi),1/np.maximum(k,1)**b,0); x=np.fft.ifft2(a*np.exp(2j*np.pi*r.random((n,n)))).real; x=(x-x.mean())/x.std(); return np.clip(.5+x/5,0,1)
def nrm(h,s): dx=(np.roll(h,-1,1)-np.roll(h,1,1))*s; dy=(np.roll(h,-1,0)-np.roll(h,1,0))*s; n=np.dstack([-dx,dy,np.ones_like(h)]); n/=np.linalg.norm(n,axis=2)[...,None]; return ((n*.5+.5)*255).astype('u1')
def save(a,n,q=84): Image.fromarray(np.clip(a,0,255).astype('u1')).save(O+n+'.webp',quality=q,method=6)
def mix(a,b,t): return np.array(a)[None,None]*(1-t[...,None])+np.array(b)[None,None]*t[...,None]
def stones(n,c,seed,r0,r1): # tileable pebbles height
    r=np.random.default_rng(seed); h=np.zeros((n,n),'f4'); sh=np.zeros((n,n),'f4')
    for _ in range(c):
        s=r.uniform(r0,r1); x,y=r.random(2)*n; k=int(s*1.5)+2; g=np.mgrid[-k:k+1,-k:k+1]; a=r.random()*3.14; e=r.uniform(.6,1); u=(g[1]*np.cos(a)+g[0]*np.sin(a))/s; v=(-g[1]*np.sin(a)+g[0]*np.cos(a))/(s*e); d=np.sqrt(np.maximum(0,1-(np.abs(u)**2.4+np.abs(v)**2.4))); iy=(g[0]+int(y))%n; ix=(g[1]+int(x))%n; m=d*s>h[iy,ix]; h[iy,ix]=np.where(m,d*s,h[iy,ix]); sh[iy,ix]=np.where(m&(d>0),r.uniform(.5,1),sh[iy,ix])
    return h,sh
n=1024
# steppe earth with dead grass
h=fb(n,1.6,1); d=fb(n,1.,2,8); st,ss=stones(n,900,3,2,9); a=mix((92,70,48),(134,108,76),h)*(.62+.75*d[...,None]); a=np.where((st>0)[...,None],a*.45+np.array([128,118,104])*ss[...,None]*.62,a)
gr=np.zeros((n,n),'f4'); gc=np.zeros((n,n,3),'f4'); r=np.random.default_rng(4); big=cv2.copyMakeBorder(np.zeros((n,n),'u1'),0,0,0,0,0); L=np.zeros((n*3//1,n*3//1,3),'u1'); Hh=np.zeros((n*3,n*3),'u1')
cl=fb(n,1.9,9)
for _ in range(15000):
    x,y=r.random(2)*n
    if cl[int(y),int(x)]<.50+r.normal(0,.05): continue
    a0=r.random()*6.28; l=r.uniform(10,42); q=np.array([x+n,y+n]); p2=q+l*np.array([np.cos(a0),np.sin(a0)]); m=(q+p2)/2+r.normal(0,4,2); c=np.array([168,142,88])*r.uniform(.5,1.1)
    for ox in(-n,0,n):
        for oy in(-n,0,n): cv2.polylines(L,[np.int32([(q+[ox,oy]),(m+[ox,oy]),(p2+[ox,oy])])],False,tuple(float(z) for z in c),1,cv2.LINE_AA); cv2.polylines(Hh,[np.int32([(q+[ox,oy]),(m+[ox,oy]),(p2+[ox,oy])])],False,255,1,cv2.LINE_AA)
L=L[n:2*n,n:2*n]; G=Hh[n:2*n,n:2*n]/255.; a=a*(1-G[...,None])+L*1.0
save(a,'earth'); save(nrm(h*30+d*8+st*.8+G*3.,.55),'earth_n',90)
# snow
h=fb(n,2.1,11,2); d=fb(n,1.1,12,30); a=mix((186,198,216),(238,243,250),np.clip(h*.7+d*.4,0,1)); save(a,'snow'); save(nrm(h*46+d*7,.55),'snow_n',90)
# churned mud/rubble street
h=fb(n,1.4,21); d=fb(n,.9,22,10); st,ss=stones(n,2600,23,3,22); a=mix((78,68,58),(118,106,92),h)*(.6+.8*d[...,None]); cc=np.stack([np.where(ss>.8,122,112),np.where(ss>.8,72,104),np.where(ss>.8,56,94)],2); a=np.where((st>0)[...,None],cc*ss[...,None]*(.6+.6*d[...,None]),a); save(a,'rubble'); save(nrm(h*16+d*6+st*1.0,.55),'rubble_n',90)
# brick
bh,bw=32,86; Y,X=np.mgrid[0:n,0:n]; row=Y//bh; xo=(X+(row%2)*(bw//2))%(n//(n//bw)*1.0) if False else (X*12*bw/n+(row%2)*(bw/2)); col=(xo//bw).astype(int)%12; fx=xo%bw; fy=Y%bh; e=np.minimum(np.minimum(fx,bw-fx),np.minimum(fy,bh-fy)); er=fb(n,1.2,31,6); br=np.clip((e-2.2-er*2.5+1)/2.5,0,1); rv=R.random((40,12)); v=rv[row%32,col]; hv=R.random((40,12))[row%32,col]; d=fb(n,1.,32,10); a=mix((112,52,38),(160,84,60),v)*(.7+.6*d[...,None]); a=np.where((hv>.88)[...,None],a*.55,a); a=a*br[...,None]+(np.array([128,120,108])*(.6+.6*d[...,None]))*(1-br[...,None]); st=fb(n,1.8,33); a*= (.55+.8*st[...,None]); save(a,'brick'); save(nrm(br*7+d*4,.6),'brick_n',90)
# plaster/stone (neutral, multiplied by vertex colour)
h=fb(n,1.7,41); d=fb(n,.9,42,20); cr=np.abs(fb(n,1.5,43)-.5)<.0035; a=mix((168,162,152),(236,230,220),h)*(.75+.45*d[...,None]); a[cr]*=.45; pit=fb(n,.7,44,40)>.78; a[pit]*=.7; save(a,'plaster'); save(nrm(h*8+d*5-cr*4-pit*3,.6),'plaster_n',90)
# wood grain, metal paint, cloth
h=fb(512,1.2,51,1,9999,(1,.06)); d=fb(512,1,52,8); save(mix((120,112,104),(255,248,236),np.clip(h*1.3-.12,0,1))*(.8+.35*d[...,None]),'grain'); 
h=fb(512,1.5,61); d=fb(512,1.,62,12); sc=fb(512,.9,63,20,200,(1,.2)); a=mix((190,186,178),(255,255,255),h)*(.8+.35*d[...,None]); chip=(fb(512,1.3,64,4)>.735); a[chip]=a[chip]*.72; a*=(.88+.24*sc[...,None]); save(a,'paint'); save(nrm(h*3+d*3-chip*2.5,.6),'paint_n',90)
Y,X=np.mgrid[0:256,0:256]; w=np.sin((X+Y)*2*np.pi/8)*.5+np.sin((X-Y)*2*np.pi/16)*.25; d=fb(256,.6,71,8); w2=fb(256,1.8,72,1,12); save(nrm(w*1.0+d*3+w2*14,.6),'cloth_n',90)
# sprites: atlas 4x4 of 256: row0 smoke, row1 fire, row2 dirt, row3 [flash, spark, blood, snow]
S=256; A=np.zeros((S*4,S*4,4),'f4'); y,x=np.mgrid[-1:1:S*1j,-1:1:S*1j]; rr=np.sqrt(x*x+y*y)
def put(r_,c_,rgb,al): A[r_*S:(r_+1)*S,c_*S:(c_+1)*S,:3]=rgb; A[r_*S:(r_+1)*S,c_*S:(c_+1)*S,3]=np.clip(al,0,1)
for k in range(4):
    f=fb(S,2.1,80+k,2); g=fb(S,2.4,90+k,1); f1=fb(S,1.6,70+k,4); hh=np.clip(1.05-rr*1.18+(f-.5)*.9+(g-.5)*.7+(f1-.5)*.28,0,1); al=np.clip(hh*1.35,0,1)**1.5*np.clip((1-rr)*3.2,0,1); gy,gx=np.gradient(cv2.GaussianBlur(hh,(0,0),3)); l=np.clip(.60-(gy*1.0+gx*.7)*-14*1.0,.25,1.15); l=np.clip(.70-y*.16-x*.10+(gy+gx*.6)*13,.34,1.1); put(0,k,(l*225)[...,None],al)
    t=np.clip(1.25-rr*1.6+(f-.5)*2.6,0,1); al=np.clip(t*2.2,0,1)*np.clip((1-rr)*4,0,1); c=np.stack([np.clip(t*3.2,0,1)*255,np.clip(t*2.1-.32,0,1)*225,np.clip(t*1.9-.95,0,1)*170],2); put(1,k,c,al)
    r=np.random.default_rng(k); D=np.zeros((S,S),'f4')
    for _ in range(420): a0=r.uniform(-2.5,-.64); q=r.random()**.6*110; px,py=128+q*np.cos(a0),236+q*np.sin(a0)*1.9; cv2.circle(D,(int(px),int(py)),int(r.uniform(1,7)*(1-q/150)+1),1.,-1,cv2.LINE_AA)
    D=np.maximum(cv2.GaussianBlur(D,(0,0),1.2),cv2.GaussianBlur(D,(0,0),7)*.8); put(2,k,(np.array([78,62,46])[None,None]*(.6+.9*f[...,None])),D*np.clip((1-rr)*6,0,1))
an=np.arctan2(y,x); sp=.32+.38*np.abs(np.cos(an*2.5+.4))**5+.12*np.abs(np.sin(an*7))**3; fl=np.clip((sp-rr)*4,0,1); put(3,0,np.stack([255*np.ones_like(rr),np.clip(170+90*(1-rr*2.2),0,255),np.clip(70+230*(1-rr*3),0,255)],2),fl**.8+np.clip(.35-rr,0,1)*2)
put(3,1,np.array([255,214,150])[None,None]*np.ones((S,S,1)),np.exp(-(rr*4.5)**2)+.25*np.exp(-(rr*2)**2)*np.clip(1-rr,0,1))
f=fb(S,1.2,99,3); put(3,2,np.array([92,8,6])[None,None]*(.5+.8*f[...,None]),np.clip((.75-rr*1.15+(f-.5)*3)*3,0,1)*np.clip((1-rr)*5,0,1)); put(3,3,np.ones((S,S,3))*245,np.clip(1.1-rr*1.3,0,1)**1.6)
Image.fromarray(np.dstack([np.clip(A[...,:3],0,255),A[...,3]*255]).astype('u1')).save(O+'fx.webp',quality=88,method=6)
# skies (equirect upper hemisphere)
def sky(nm,top,hor,cl,sun=None,cov=.5,seed=0,glow=None):
    w,h=2048,512; Y,X=np.mgrid[0:h,0:w]; el=(1-Y/h)*np.pi/2; az=X/w*2*np.pi; k=1/np.tan(np.maximum(el,.035)); px=(np.cos(az)*k*75).astype(int)%1024; py=(np.sin(az)*k*75).astype(int)%1024; f=.62*fb(1024,1.75,100+seed,2)+.38*fb(1024,1.2,120+seed,8); c=f[py,px]; c=cv2.GaussianBlur(c.astype('f4'),(0,0),1.1); d=np.clip((c-(1-cov)*.62-.16)*4.5,0,1)*np.clip(el*9,0,1); t=np.clip(el/1.2,0,1)**.55; a=mix(hor,top,t); sh=np.clip(1.15-(c-.5)*2.6,.35,1.3); a=a*(1-d[...,None]*.92)+np.array(cl)[None,None]*sh[...,None]*d[...,None]*.92
    if sun: 
        sa,se,sc=sun; dd=np.sqrt(np.minimum(np.abs(az-sa),6.283-np.abs(az-sa))**2*np.cos(se)**2+(el-se)**2); a+=np.array(sc)[None,None]*(np.exp(-(dd/.55)**1.3)*.55+np.exp(-(dd/.09)**2)*1.1)[...,None]
    hz=np.exp(-(el/.11))[...,None]; a=a*(1-hz*.75)+np.array(hor)[None,None]*hz*.75; a+=R.normal(0,1.2,a.shape); save(a,'sky_'+nm,86)
sky('dusk',(62,70,96),(222,146,96),(150,112,102),(1.2,.13,(255,150,70)),.62,1); sky('smoke',(108,112,118),(178,164,146),(120,112,106),(2.2,.6,(120,100,74)),.8,2); sky('winter',(120,136,160),(196,206,216),(150,160,174),(.6,.22,(110,100,84)),.72,3); sky('night',(9,13,24),(30,38,56),(20,26,40),None,.6,4)
print({f:os.path.getsize(O+f)//1024 for f in sorted(os.listdir(O))})
