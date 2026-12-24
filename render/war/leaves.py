"""Paints the jungle leaves: palm frond, banana leaf, branch of broad leaves, bamboo and tall grass."""
import cairocffi as C, math, random, numpy as np, cv2
from PIL import Image
S=1024; R=random.Random(5); sf=C.ImageSurface(C.FORMAT_ARGB32,S*2,S*2); c=C.Context(sf)
def leaf(x,y,a,L,w,col,vein=.35,bend=0,tip=.5):
    """one leaf: two halves of different light, a midrib and side veins"""
    c.save(); c.translate(x,y); c.rotate(a); k=R.uniform(.75,1.2); col=[min(1,v*k) for v in col]
    for s,m in((-1,.78),(1,1.12)):
        g=C.LinearGradient(0,0,L,0); g.add_color_stop_rgb(0,*[v*m*.7 for v in col]); g.add_color_stop_rgb(.6,*[min(1,v*m) for v in col]); g.add_color_stop_rgb(1,min(1,col[0]*m*1.5),min(1,col[1]*m*1.05),col[2]*m*.8); c.move_to(0,0); c.curve_to(L*.22,s*w*1.25+bend*.1,L*tip+L*.12,s*w*1.05+bend*.5,L,bend); c.curve_to(L*.6,bend*.45,L*.3,bend*.12,0,0); c.set_source(g); c.fill()
    c.set_line_width(max(1,w*.07)); c.set_source_rgba(col[0]*1.7,min(1,col[1]*1.5),col[2]*1.3,vein); c.move_to(0,0); c.curve_to(L*.3,bend*.12,L*.6,bend*.45,L,bend); c.stroke(); c.restore()
def cell(i,j): c.reset_clip(); c.identity_matrix(); c.rectangle(i*S+4,j*S+4,S-8,S-8); c.clip(); c.translate(i*S,j*S)
G=[(.16,.27,.07),(.20,.31,.09),(.13,.23,.06),(.24,.33,.10)]
# palm frond, stem from the bottom to the top
cell(0,0)
for i in range(74):
    t=i/74; y=S-20-(S-60)*t; L=(420*math.sin(math.pi*min(1,.18+t*.86))**.7+50); 
    for s in(-1,1): leaf(S/2,y+R.uniform(-5,5),(-math.pi/2)+s*(1.12-.75*t+R.uniform(-.07,.07)),L*R.uniform(.86,1.05),R.uniform(9,14),R.choice(G),.3,s*L*.13)
c.set_source_rgb(.30,.34,.13); c.move_to(S/2-9,S); c.line_to(S/2-2,40); c.line_to(S/2+2,40); c.line_to(S/2+9,S); c.fill()
# banana leaf, torn by the wind
cell(1,0); cx=S/2
for i in range(150):
    t=i/150; y=S-60-(S-90)*t; w=215*math.sin(math.pi*min(1,.10+t*.9))**.55
    for s in(-1,1):
        if R.random()<.05: continue
        k=R.uniform(.82,1.12); c.set_source_rgb(.24*k*(1.1 if s>0 else .85),.38*k*(1.1 if s>0 else .85),.10*k); c.move_to(cx,y+9); c.curve_to(cx+s*w*.4,y-16,cx+s*w*.8,y-44,cx+s*w*R.uniform(.93,1.02),y-62); c.line_to(cx+s*w*.96,y-72); c.curve_to(cx+s*w*.7,y-52,cx+s*w*.35,y-24,cx,y-3); c.fill()
        if i%3==0: c.set_source_rgba(.42,.52,.2,.35); c.set_line_width(1.6); c.move_to(cx,y); c.curve_to(cx+s*w*.4,y-20,cx+s*w*.8,y-50,cx+s*w*.95,y-66); c.stroke()
        if R.random()<.10: c.set_source_rgba(.36,.27,.10,.8); c.arc(cx+s*w*.93,y-62,R.uniform(4,13),0,7); c.fill()
c.set_source_rgb(.45,.50,.22); c.move_to(cx-12,S); c.line_to(cx-2,34); c.line_to(cx+2,34); c.line_to(cx+12,S); c.fill()
# a branch of broad leaves
cell(0,1); c.set_source_rgb(.17,.13,.08); c.set_line_width(9)
pts=[]
def br(x,y,a,L,d):
    if d==0 or L<30: return
    X=x+math.cos(a)*L; Y=y+math.sin(a)*L; c.set_source_rgb(.17,.13,.08); c.set_line_width(2+d*2); c.move_to(x,y); c.line_to(X,Y); c.stroke()
    for i in range(5): t=R.random(); pts.append((x+(X-x)*t,y+(Y-y)*t,a+R.choice((-1,1))*R.uniform(.5,1.5)))
    for k in range(3): br(X,Y,a+R.uniform(-.85,.85),L*R.uniform(.62,.86),d-1)
br(S/2,S-10,-math.pi/2,210,5)
R.shuffle(pts)
for i,(x,y,a) in enumerate(pts): k=.55+.6*i/len(pts); q=R.choice(G); leaf(x,y,a,R.uniform(70,125),R.uniform(17,28),[v*k for v in q],.4,R.uniform(-12,12))
# tall grass and bamboo
cell(1,1)
for i in range(150):
    x=S/2+R.gauss(0,1)*120; a=-math.pi/2+R.gauss(0,.24)+(x-S/2)*.0009; L=R.uniform(420,960); k=.6+.6*i/150; q=R.choice(G+[(.36,.34,.14)]); leaf(x,S-2,a,L,R.uniform(7,13),[v*k for v in q],.25,R.uniform(-150,150)*(L/900),.2)
sf.flush(); a=np.ndarray((S*2,S*2,4),np.uint8,sf.get_data()).copy(); al=a[...,3:].astype('f4')/255; rgb=np.where(al>.02,a[...,:3]/np.maximum(al,.02),0).clip(0,255).astype('u1'); m=(al[...,0]>.5).astype('u1')
n=cv2.GaussianBlur(np.random.default_rng(1).normal(0,1,(S*2,S*2)).astype('f4'),(0,0),3)*5; rgb=(rgb*(1+.07*n)[...,None]).clip(0,255).astype('u1')
# spread colour under the edges so that no dark rims show
f=rgb.copy(); k=m.copy()
for _ in range(7):
    b=cv2.blur(f*k[...,None],(9,9)).astype('f4'); w=cv2.blur(k.astype('f4'),(9,9)); g=(b/np.maximum(w,1e-4)[...,None]).clip(0,255).astype('u1'); e=(w>0)&(k==0); f[e]=g[e]; k=(w>0).astype('u1')
o=Image.fromarray(np.dstack([f[...,::-1],(al[...,0]*255).astype('u1')])); o.save('/home/claude/the-seventh-voice/assets/war/leaves.webp',quality=82,exact=True,alpha_quality=85); bg=Image.new('RGB',o.size,(120,125,130)); bg.paste(o,mask=o.split()[3]); bg.resize((900,900)).save('/home/claude/work/r/leaves.png')
