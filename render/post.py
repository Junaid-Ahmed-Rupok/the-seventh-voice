import cv2,numpy as np,sys,os
from PIL import Image
O='../out/'; D='/home/claude/the-seventh-voice/assets/'
GR=dict(dhaka=(1.12,1.05),office=(1.15,.92),train=(1.12,1.0),ruins_day=(1.05,.86),ruins_snow=(1.0,.75),cellar=(1.12,.92),bunker=(1.15,.92),volga=(1.02,.98),archive=(1.15,.85),steppe=(1.05,.8),dugout=(1.1,.95),barisal=(1.08,1.02),museum=(1.35,.9),dhaka_dark=(1.5,.8),wolf_yard=(1.25,.9),wolf_hall=(1.12,.92),wolf_room=(1.25,.9),wolf_shadow=(1.15,.9))
for n in sys.argv[1:]:
    im=cv2.imread(O+n+'.png').astype('f4')/255; z=np.load(O+n+'_z.npy'); z=np.where(z>1e6,1e6,z); h,w=im.shape[:2]
    g,s=GR[n]; im=np.clip(im*g,0,None); im=im/(1+np.maximum(im-.8,0)*.6); l=(im@np.array([.11,.59,.3],'f4'))[...,None]; im=l+(im-l)*s
    if n=='dhaka':
        r=max(3,int(w*.0042)); k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1)).astype('f4'); k/=k.sum(); m=(z>14).astype('f4'); lin=np.clip(im,0,1)**2.2; num=cv2.filter2D(lin*m[...,None],-1,k); den=cv2.filter2D(m,-1,k)[...,None]; bl=np.clip(num/np.maximum(den,1e-3)*1.5,0,1)**(1/2.2); mm=cv2.GaussianBlur(m,(0,0),.8)[...,None]; im=np.nan_to_num(np.clip(im,0,1)*(1-mm)+bl*mm)
    # halation around lights, mild split tone
    hot=np.maximum(im-.72,0); gl=cv2.GaussianBlur(cv2.resize(hot,(w//4,h//4)),(0,0),7); gl=cv2.resize(gl,(w,h)); im=im+gl*np.array([.5,.7,1.1],'f4'); im=im+(1-l)**3*np.array([.012,.007,.002],'f4')
    # unsharp
    im=im+.35*(im-cv2.GaussianBlur(im,(0,0),1.1)); im=np.clip(im,0,1)
    Image.fromarray((im[...,::-1]*255+.5).astype('u1')).save(D+f'scenes/{n}.webp',quality=86,method=6)
    zn=np.percentile(z,1.5); d=np.clip(zn/z,0,1)**.8; d=cv2.dilate(d.astype('f4'),np.ones((5,5))); d=cv2.resize(d,(800,450),interpolation=cv2.INTER_AREA); d=cv2.GaussianBlur(d,(0,0),2.2)
    Image.fromarray((d*255).astype('u1')).convert('RGB').save(D+f'scenes/{n}_d.webp',quality=88,method=6)
print({f:os.path.getsize(D+'scenes/'+f)//1024 for f in sorted(os.listdir(D+'scenes'))})
