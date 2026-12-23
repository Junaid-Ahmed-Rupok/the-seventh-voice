from mk import *
def facade(m,X,Y,ang,w,floors,ruin,seed,fh=3.5,bay=2.8,th=.5,depth=8,doors=(1,),col=(.62,.55,.45),keep=0):
    r=np.random.default_rng(abs(int(seed))); nb=int(w/bay); H=[]; h=r.uniform(.55,1); R=Matrix.Translation((X,Y,0))@Matrix.Rotation(ang,4,'Z')
    for i in range(nb*3): h=float(np.clip(h+r.normal(0,.14),1-ruin,1.03)); H.append(max(keep,h*floors*fh+r.uniform(0,.6)))
    def b(x,y,z,sx,sy,sz,c=col,mt=0,bev=0,lim=True):
        if lim:
            t=H[min(len(H)-1,max(0,int(x/bay*3)))]
            if z-sz/2>t: return
            if z+sz/2>t: q=t-(z-sz/2); z=z-sz/2+q/2; sz=q
        if sz<.06: return
        B=bmesh.new(); bmesh.ops.create_cube(B,size=1); bmesh.ops.scale(B,vec=(sx,sy,sz),verts=B.verts)
        if bev: bmesh.ops.bevel(B,geom=B.edges[:],offset=bev,segments=1,affect='EDGES')
        if lim and z+sz/2>t-.01:
            for v in B.verts:
                if v.co.z>0: v.co.z+=r.uniform(-.18,.22)
        m.bm(B,c,mt,R@Matrix.Translation((x,y,z)),.05)
    ww,wh,sill=1.2,2.0,.85; tr=(.58,.54,.47)
    for f in range(floors):
        z=f*fh
        for i in range(nb):
            cx=(i+.5)*bay; sd=(bay-ww)/2; door=f==0 and i in doors
            for sg in(-1,1):
                for q in range(3): b(cx+sg*(ww/2+sd/2),0,z+(q+.5)*fh/3,sd,th,fh/3)
            if not door: b(cx,0,z+sill/2,ww,th,sill)
            b(cx,0,z+(sill+wh+fh)/2,ww,th,fh-sill-wh)
            if not door: b(cx,-th/2-.05,z+sill,ww+.3,.18,.11,tr,1)
            b(cx,-th/2-.05,z+sill+wh+.12,ww+.4,.14,.24,tr,1)
            if r.random()<.4 and not door: b(cx,.05,z+sill+wh/2,.06,.06,wh,(.22,.18,.14),2); b(cx,.05,z+sill+wh*.62,ww,.06,.06,(.22,.18,.14),2)
        for i in range(nb*3): b((i+.5)*bay/3,-th/2-.07,z+fh-.06,bay/3,.22,.20,tr,1)
        for i in range(nb):
            if r.random()>ruin*.75: b((i+.5)*bay,depth/2,z+fh-.1,bay,depth,.24,(.45,.42,.38),1)
            if r.random()<.45: b(i*bay+.1,depth*.62,z+fh/2,.22,depth*.7,fh,col)
        for i in range(nb):
            for q in range(2):
                if r.random()>ruin*.45: b((i+.25+q*.5)*bay,depth,z+fh/2,bay/2,.35,fh)
        for y in(depth*.25,depth*.75):
            for x in(0,nb*bay): b(x+(.2 if x==0 else -.2),y,z+fh/2,.4,depth/2,fh)
def rub(m,cx,cy,sx,sy,n,s0,s1,seed,H,col=None):
    r=np.random.default_rng(abs(int(seed)))
    for i in range(n):
        x=cx+r.normal(0,sx/2.6); y=cy+r.normal(0,sy/2.6); e=math.exp(-((x-cx)**2/(sx*.6)**2+(y-cy)**2/(sy*.6)**2)); s=s0+(s1-s0)*r.random()**3; z=H*e*(.65+.4*r.random()); B=bmesh.new(); bmesh.ops.create_cube(B,size=1)
        for v in B.verts: v.co=Vector((v.co.x*(1+r.uniform(-.3,.3)),v.co.y*(1+r.uniform(-.3,.3)),v.co.z*(1+r.uniform(-.3,.3))))
        k=r.integers(4); c=[(.42,.24,.18),(.55,.50,.44),(.40,.37,.34),(.45,.27,.20)][k]; m.bm(B,c,[0,1,1,0][k],Matrix.Translation((x,y,z))@Matrix.Rotation(r.uniform(-.6,.6),4,'X')@Matrix.Rotation(r.uniform(-.6,.6),4,'Y')@Matrix.Rotation(r.uniform(0,6.3),4,'Z')@Matrix.Diagonal((s*r.uniform(.9,2),s*r.uniform(.6,1.2),s*r.uniform(.4,.9),1)),.08)
    # solid mound
    k=14; V=[(cx,cy,H*.92)];F=[]
    for q,(rr,hh) in enumerate(((.35,.75),(.7,.42),(1.05,.13),(1.3,-.15))):
        for i in range(k): a=i/k*6.283; j=1+r.uniform(-.13,.13); V.append((cx+sx*.62*rr*j*math.cos(a),cy+sy*.62*rr*j*math.sin(a),H*hh+r.uniform(-.06,.06)))
    for i in range(k): F.append([0,1+i,1+(i+1)%k])
    for q in range(3):
        for i in range(k): F.append([1+q*k+i,1+(q+1)*k+i,1+(q+1)*k+(i+1)%k,1+q*k+(i+1)%k])
    m.add(V,F,(.34,.29,.25),1,.12)
def go():
    reset(); ms=[mat('wall',.9),mat('stone',.92),mat('wood',.85),mat('metal',.6,.5)]; m=M(); pi=math.pi
    # street runs along +Y from 0 to 150, 15 m wide
    facade(m,-7.5,2,pi/2,39,4,.45,1,doors=(3,9),col=(.60,.53,.43)); facade(m,-7.5,50,pi/2,36,5,.6,2,doors=(1,6,10),col=(.52,.49,.44)); facade(m,-7.5,95,pi/2,45,4,.55,3,doors=(4,11),col=(.62,.50,.38))
    facade(m,7.5,34,-pi/2,34,5,.55,4,doors=(2,8),col=(.55,.50,.42)); facade(m,7.5,84,-pi/2,42,4,.62,5,doors=(3,7,12),col=(.60,.56,.48)); facade(m,7.5,140,-pi/2,48,5,.5,6,doors=(5,),col=(.54,.47,.40))
    facade(m,-22,152,0,45,5,.5,7,doors=(7,8),col=(.60,.54,.46),keep=8); facade(m,14,-9,pi,30,4,.5,8,doors=(),col=(.55,.5,.43))
    for a in((-5.6,18,5,7,60,1.5),(5.8,30,5,8,60,1.7),(-5.4,47,7,6,80,2.2),(5.9,59,5,8,60,1.6),(-5.8,72,5,7,55,1.5),(4.9,90,7,7,85,2.3),(-5.7,101,5,8,60,1.6),(5.8,116,5,9,60,1.6),(-3,146,16,6,130,2.0),(1.2,66,5,3,45,.95),(-1.5,36,4,3,40,.85),(1,110,5,3,45,.95),(-2.2,88,4,3,35,.8)):
        rub(m,*a[:4],a[4],.10,.75,int(a[0]*10+a[1]),a[5])
    T=(.22,.13,.10); cx,cy=2.6,46; m.box((cx,cy,.72),(2.3,9,.38),T,3,.03); m.box((cx,cy,2.95),(2.3,9,.12),T,3,.02); [m.box((cx+s*1.1,cy+y,1.9),(.1,.13,2.1),T,3,0) for s in(-1,1) for y in np.linspace(-4.4,4.4,9)]; [m.box((cx+s*1.12,cy,1.22),(.05,9,.85),(.30,.12,.09),3,0) for s in(-1,1)]; [m.box((cx,cy+y,1.2),(2.3,.06,.9),(.30,.12,.09),3,0) for y in(-4.5,4.5)]
    r=random.Random(4)
    for i in range(60): x=r.choice([-1,1])*r.uniform(3,6.6); m.box((x,r.uniform(6,145),r.uniform(.4,1.5)),(.18,.22,r.uniform(1.4,4.2)),(.12,.10,.09),2,.01,(r.uniform(.5,1.5),r.uniform(-.7,.7),r.uniform(0,6)))
    for y in(12,42,78,108,134): x=-6.4; m.cyl((x,y,0),(x,y,5.6),.07,(.12,.12,.12),3,8); m.cyl((x,y,5.6),(x+1.1,y,6.0),.05,(.12,.12,.12),3,6); m.cyl((x+1.1,y,5.75),(x+1.1,y,6.0),.17,(.12,.12,.12),3,10,.05)
    m.V=[v for v in m.V]; o=obj(m,'street',ms,aod=2.6,ground=0,sharp=.5,aon=22); export('street')
if __name__=='__main__': go()
