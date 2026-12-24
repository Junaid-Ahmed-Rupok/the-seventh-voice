import cairocffi as C, numpy as np, cv2, io
from PIL import Image
W=2048
def noise(h,w,s,seed,o=4):
    r=np.random.default_rng(seed); a=np.zeros((h,w),np.float32); k=1.
    for i in range(o):
        n=max(2,int(max(h,w)/s*2**i)); a+=k*cv2.resize(r.random((max(2,int(n*h/max(h,w))+1),max(2,int(n*w/max(h,w))+1)),np.float32),(w,h),interpolation=cv2.INTER_CUBIC); k*=.5
    a-=a.min(); return a/a.max()
class Paint:
    def __init__(s,S,z0,yc,seed=1):
        s.S,s.z0,s.yc,s.seed=S,z0,yc,seed; s.im=np.zeros((W,W,3),np.float32); s.hm=np.zeros((W,W),np.float32)
    # regions in pixels and their metre transforms
    def rect(s,r): return dict(top=(0,0,1024,1024),bot=(1024,0,1024,1024),L=(0,1024,2048,512),R=(0,1536,2048,512))[r]
    def tf(s,r):
        k=1024/s.S
        if r=='top': return lambda a,b:((a/s.S+.5)*1024,(b-s.z0)*k)      # x,z
        if r=='bot': return lambda a,b:((-a/s.S+.5)*1024,(b-s.z0)*k)
        K=2048/s.S
        if r=='L': return lambda a,b:((a-s.z0)*K,256-(b-s.yc)*K)          # z,y
        return lambda a,b:(2048-(a-s.z0)*K,256-(b-s.yc)*K)
    def k(s,r): return (1024 if r in('top','bot') else 2048)/s.S
    def draw(s,r,f,h=0):
        x,y,w,hh=s.rect(r); su=C.ImageSurface(C.FORMAT_ARGB32,w,hh); c=C.Context(su); f(c,s.tf(r),s.k(r)); a=np.frombuffer(su.get_data(),np.uint8).reshape(hh,-1,4)[:,:w].astype(np.float32)/255
        al=a[...,3:]; reg=s.im[y:y+hh,x:x+w]; reg[:]=reg*(1-al)+a[...,2::-1]
        if h: s.hm[y:y+hh,x:x+w]+=h*al[...,0]
    def fill(s,r,col): x,y,w,h=s.rect(r); s.im[y:y+h,x:x+w]=col
    def blend(s,r,col,m): x,y,w,h=s.rect(r); m=np.clip(m,0,1)[...,None]; s.im[y:y+h,x:x+w]=s.im[y:y+h,x:x+w]*(1-m)+np.array(col,np.float32)*m
    def coords(s,r):
        x,y,w,h=s.rect(r); X,Y=np.meshgrid(np.arange(w),np.arange(h)); k=s.k(r)
        if r=='top': return (X/1024-.5)*s.S,Y/k+s.z0
        if r=='bot': return -(X/1024-.5)*s.S,Y/k+s.z0
        z=X/k+s.z0 if r=='L' else (2048-X)/k+s.z0; return z,s.yc+(256-Y)/k
    def weather(s,wear=1):
        n=noise(W,W,900,s.seed,5); f=noise(W,W,60,s.seed+1,4); s.im*=(.86+.24*n)[...,None]; s.im*=(.95+.09*f)[...,None]
        st=cv2.GaussianBlur(np.random.default_rng(s.seed).random((W,W)).astype(np.float32),(0,0),1.2); v=cv2.blur(st,(1,61)); v=(v-v.mean())/v.std(); s.im[:1024]*=(1-.035*wear*np.clip(v[:1024],0,3))[...,None]
        h=cv2.blur(st,(81,1)); h=(h-h.mean())/h.std(); s.im[1024:]*=(1-.035*wear*np.clip(h[1024:],0,3))[...,None]
        chip=(noise(W,W,26,s.seed+5,3)>.86)&(noise(W,W,300,s.seed+6,3)>.62); s.im[chip]=s.im[chip]*.4+.6*np.array([.52,.53,.54])
        g=cv2.GaussianBlur(np.clip(-s.hm,0,1),(0,0),2.2); s.im*=(1-.5*np.clip(g*1.6,0,1))[...,None]
    def save(s,q=88):
        h=s.hm; gx=cv2.Sobel(h,cv2.CV_32F,1,0,ksize=3); gy=cv2.Sobel(h,cv2.CV_32F,0,1,ksize=3); n=np.stack([-gx*.5,-gy*.5*-1,np.ones_like(h)],-1); n/=np.linalg.norm(n,axis=-1,keepdims=True); n=cv2.resize(n,(1024,1024),interpolation=cv2.INTER_AREA)
        o=[]
        for a,qq in((np.clip(s.im,0,1),q),(n*.5+.5,82)): b=io.BytesIO(); Image.fromarray((a*255+.5).astype(np.uint8)).save(b,'WEBP',quality=qq,method=5); o.append(b.getvalue())
        return o
def hx(h): return tuple(int(h[i:i+2],16)/255 for i in(0,2,4))
def poly(c,t,pts,col,a=1):
    c.new_path(); [c.line_to(*t(*p)) for p in pts]; c.close_path(); c.set_source_rgba(*col,a); c.fill()
def line(c,t,pts,w,col,a=1,dash=None):
    c.new_path(); [c.line_to(*t(*p)) for p in pts]; c.set_line_width(w); c.set_dash(dash or []); c.set_source_rgba(*col,a); c.stroke(); c.set_dash([])
def cross(c,x,y,s,black=1,thin=0,rot=0):   # plain national cross
    c.save(); c.translate(x,y); c.rotate(rot); L=s/2; w=s*.125; 
    if black: c.set_source_rgb(.05,.05,.055); [ (c.rectangle(-L,-w,2*L,2*w),c.rectangle(-w,-L,2*w,2*L),c.fill()) ]
    c.set_source_rgb(.88,.88,.86); g=s*.07
    for q in range(4):
        c.save(); c.rotate(q*np.pi/2); c.new_path(); [c.line_to(*p) for p in((w,w),(L,w),(L,w+g),(w+g,w+g),(w+g,L),(w,L))]; c.close_path(); c.fill(); c.restore()
    c.restore()
def star(c,x,y,r,rot=0):
    for rr,col in((r*1.14,(.9,.88,.84)),(r,(.70,.07,.06))):
        c.new_path(); [c.line_to(x+np.sin(rot+i*np.pi/5)*(rr if i%2==0 else rr*.40),y-np.cos(rot+i*np.pi/5)*(rr if i%2==0 else rr*.40)) for i in range(10)]; c.close_path(); c.set_source_rgb(*col); c.fill()
def text(c,t,x,y,s,col,edge=None,al='c'):
    c.select_font_face('DejaVu Sans',C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD); c.set_font_size(s); e=c.text_extents(t); c.move_to(x-e[2]/2-e[0],y-e[3]/2-e[1])
    if edge: c.text_path(t); c.set_line_width(s*.09); c.set_source_rgb(*edge); c.stroke_preserve(); c.set_source_rgb(*col); c.fill()
    else: c.set_source_rgb(*col); c.show_text(t)
def lily(c,x,y,r):   # shapla, the water lily of Bangladesh: Shama's emblem
    for i in range(9):
        a=(i-4)*.36; c.save(); c.translate(x,y); c.rotate(a); c.scale(.17,1); c.arc(0,-r*.55,r*.55,0,6.3); c.restore(); c.set_source_rgb(*((.96,.94,.92) if i%2==0 else (.93,.72,.74))); c.fill_preserve(); c.set_line_width(max(1,r*.03)); c.set_source_rgb(.25,.2,.22); c.stroke()
    c.save(); c.translate(x,y+r*.05); c.scale(1,.35); c.arc(0,0,r*.5,0,6.3); c.restore(); c.set_source_rgb(.16,.36,.2); c.fill()
