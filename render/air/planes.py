import sys; from mesh import *; from paint import *
MATS=lambda:[{'name':'skin','pbrMetallicRoughness':{'baseColorTexture':{'index':0},'metallicFactor':.12,'roughnessFactor':.50},'normalTexture':{'index':1}},{'name':'metal','pbrMetallicRoughness':{'baseColorFactor':[.05,.05,.055,1],'metallicFactor':.7,'roughnessFactor':.45}},{'name':'dark','pbrMetallicRoughness':{'baseColorFactor':[.035,.03,.028,1],'metallicFactor':0,'roughnessFactor':.85}},{'name':'rubber','pbrMetallicRoughness':{'baseColorFactor':[.02,.02,.02,1],'metallicFactor':0,'roughnessFactor':.95}},{'name':'bomb','pbrMetallicRoughness':{'baseColorFactor':[.17,.19,.15,1],'metallicFactor':.25,'roughnessFactor':.55}},{'name':'prop','pbrMetallicRoughness':{'baseColorFactor':[.035,.05,.04,1],'metallicFactor':.1,'roughnessFactor':.5}},{'name':'glass','alphaMode':'BLEND','doubleSided':True,'pbrMetallicRoughness':{'baseColorFactor':[.07,.10,.12,.46],'metallicFactor':.25,'roughnessFactor':.05}}]
def canopy(m,sec,zs,r=.017,mm=28,col='dark'):
    V,F=loft(sec,m=mm,n=26,cap=True); m.add('glass',V,F,50)
    S=np.array(sec,float); f=[PchipInterpolator(S[:,0],S[:,k]) for k in range(1,5)]
    def pt(z,a):
        w,t,b,e=[q(z) for q in f]; c,s=np.cos(a),np.sin(a); cy=(t+b)/2; return (w*np.sign(c)*abs(c)**(2/e),cy+(t-cy)*np.sign(s)*abs(s)**(2/e),z)
    for z in zs:
        P=[pt(z,a) for a in np.linspace(-.15,np.pi+.15,15)]
        for a,b in zip(P,P[1:]): m.add(col,*tube(a,b,r,m=5,cap=False))
    for an in (.42,1.1,np.pi-1.1,np.pi-.42):
        P=[pt(z,an) for z in np.linspace(sec[0][0]+.02,sec[-1][0]-.02,12)]
        for a,b in zip(P,P[1:]): m.add(col,*tube(a,b,r*.8,m=5,cap=False))
def crew(m,z,y,s=1):
    m.add('dark',*tear((0,y,z),.30*s,.125*s,12,8)); m.add('dark',*tear((0,y-.30*s,z+.02),.42*s,.24*s,12,8)); m.add('dark',*box((0,y-.02,z+.28*s),(.36*s,.62*s,.07)))
def prop(R,n,z,r=.09,y=0,x=0,cw=.19):
    m=[]
    for i in range(n):
        a=i*2*np.pi/n; st=[]
        for t in np.linspace(.12,1,9):
            w=cw*np.sqrt(max(.02,np.sin(np.pi*(t*.86+.12))))*(1 if t<1 else .4); tw=1.25-.85*t; st.append([(t*R,-w/2*np.cos(tw),-w/2*np.sin(tw)),(t*R,.018*np.sin(tw)*2,-.018),(t*R,w/2*np.cos(tw),w/2*np.sin(tw)),(t*R,-.018*np.sin(tw)*2,.018)])
        V,F=grid(np.array(st)); V,F=caps(V,F,4,9); c,s=np.cos(a),np.sin(a); V=np.stack([V[:,0]*c-V[:,1]*s+x,V[:,0]*s+V[:,1]*c+y,V[:,2]+z],1); m.append((V,fixn(V,F)))
    return m
def lines(P,r,L,rv=1,w=1.2):   # panel lines and rivets
    P.draw(r,lambda c,t,k:[line(c,t,l,w,(.05,.05,.05),.55) for l in L],-1.0)
    if rv: P.draw(r,lambda c,t,k:[line(c,t,[(p[0]+d[0],p[1]+d[1]) for p in l],1.3,(.08,.08,.08),.38,[1.2,4.2]) for l in L for d in((.035,.035),(-.035,-.035))],.45)
def wing_lines(st,ribs,sp=(.25,.62)):
    S=np.array(st,float); o=[]
    f=lambda x:[np.interp(x,S[:,0],S[:,k]) for k in(1,2)]
    for x in ribs:
        z,c=f(x); o+=[[(x,z+.02),(x,z+c)],[(-x,z+.02),(-x,z+c)]]
    for q in sp:
        l=[(x,f(x)[0]+f(x)[1]*q) for x in S[:,0]]; o+=[l,[(-a,b) for a,b in l]]
    a=.52*S[-1,0]; l=[(x,f(x)[0]+f(x)[1]*.76) for x in np.linspace(a,S[-1,0],5)]; o+=[l,[(-p,b) for p,b in l]]
    return o
def splinter(P,cols,regs=('top',),seed=3,s=2.1):
    r=np.random.default_rng(seed)
    for g in regs:
        def f(c,t,k):
            S=P.S; z=P.z0-1
            while z<P.z0+S+2:
                pts=[]; up=[]; x=-S/2-1; j=0
                while x<S/2+1.5: pts.append((x,z+(s*.62 if j%2 else 0)+r.uniform(-.25,.25)*s)); up.append((x,z+s*.92+(s*.5 if (j//1)%2 else -.1)+r.uniform(-.25,.25)*s)); x+=r.uniform(.8,1.5)*s; j+=1
                poly(c,t,pts+up[::-1],cols); z+=s*1.95
        P.draw(g,f)
def soot(P,r,z,y,L,h,a=.6):
    Z,Y=P.coords(r); d=(Z-z)/L; P.blend(r,(.04,.035,.03),a*np.exp(-((Y-y-(-.10)*d)/(h*(1+d*1.4)))**2)*np.clip(d*8,0,1)*np.exp(-d*2.0)*(d>0)*(.7+.5*noise(*Z.shape,300,3)))
def finish(name,m,P,cg,nodes=()):
    im=P.save(); k=1024/P.S; K=2048/P.S; e=1.5
    def uv(v,g):
        if v is None:
            n=g; return np.where(np.abs(n[:,1])>.60,np.where(n[:,1]>0,0,1),np.where(n[:,0]<0,2,3))
        x,y,z=v; r=['top','bot','L','R'][g]; a,b=P.tf(r)(x,z) if g<2 else P.tf(r)(z,y); ox,oy,w,h=P.rect(r); return ((ox+np.clip(a,e,w-e))/W,(oy+np.clip(b,e,h-e))/W)
    def pr(m): 
        o=[]
        for mat,l in m.p.items(): A=bake(l,uv if mat=='skin' else None); o.append((mat,A[0]-np.array(cg,np.float32),*A[1:]))
        return o
    nd=[('body',(0,0,0),pr(m))]+[(n,tuple(np.array(pv)-cg),pr(q)) for n,pv,q in nodes]
    glb(f'{name}.glb',nd,MATS(),im); import os; print(name,os.path.getsize(name+'.glb')//1024,'KB',sum(len(x[4]) for _,_,p in nd for x in p)//3,'tris')
def mk(l,mat): q=M(); [q.add(mat,*a) for a in l]; return q
def spin(z,L,r,y=0,x=0):
    q=M(); V,F=loft([[z-L,.01,y+.01,y-.01,2],[z-L*.8,r*.45,y+r*.45,y-r*.45,2],[z-L*.4,r*.82,y+r*.82,y-r*.82,2],[z,r,y+r,y-r,2]],m=24,n=12); V[:,0]+=x; q.add('skin',V,F); return q
YEL=hx('c9a227')
def luft(P,body,band,st,cz,code,num=None,fc=None,win=False,lil=None,cs=1.15,wc=None):
    G70,G71,G65=hx('2b332c'),hx('404a35'),hx('7f939c')
    A,B=(hx('41464a'),hx('5b6264')) if num else (G70,G71)
    P.fill('top',B); splinter(P,A,seed=P.seed+2); P.fill('bot',G65)
    for r in 'LR':
        P.fill(r,G65); Z,Y=P.coords(r); lo,hi=body; n=noise(*Z.shape,420,P.seed+7,4); d=(Y-lo)/(hi-lo); P.blend(r,B,np.clip((d-.62+(n-.5)*.5)*9,0,1)); bl=(noise(*Z.shape,190,P.seed+9,3)-.60)*9*np.clip((d-.12)*3,0,1); P.blend(r,A,np.clip(bl,0,.8)); P.blend(r,A,np.clip((d-.86)*20,0,1)*(noise(*Z.shape,700,P.seed+4,2)>.5))
    if win: # washable winter white
        for r in('top','L','R'): Z,Y=P.coords(r); n=noise(*Z.shape,260,P.seed+30,5); P.blend(r,(.78,.79,.79),np.clip((n-.36)*5,0,.93)*(1 if r=='top' else np.clip((Y-body[0]-.25)*4,0,1)))
    z0,z1=band
    for r in 'LR': P.draw(r,lambda c,t,k:poly(c,t,[(z0,-4),(z1,-4),(z1,4),(z0,4)],YEL))
    for r in('top','bot'): P.draw(r,lambda c,t,k:poly(c,t,[(-.75,z0),(.75,z0),(.75,z1),(-.75,z1)],YEL))
    sp=st[-1][0]; P.draw('bot',lambda c,t,k:[poly(c,t,[(s*sp*.86,0),(s*sp*1.2,0),(s*sp*1.2,20),(s*sp*.86,20)],YEL) for s in(1,-1)])
    xw,zw=wc
    for r in('top','bot'): P.draw(r,lambda c,t,k:[cross(c,*t(s*xw,zw),cs*k*1.25) for s in(1,-1)])
    for r in 'LR':
        def f(c,t,k):
            yc=(body[0]+body[1])/2-.02; cross(c,*t(cz,yc),cs*.72*k)
            if num: text(c,num,*t(cz-1.0,yc),.62*k,YEL,(.06,.06,.06)); 
            else:
                a,b=code[:2],code[2:]; s=(-1 if r=='L' else 1)
                text(c,a if r=='L' else a,*t(cz+(-1 if r=='L' else 1)*cs*.95,yc),.62*cs*k,(.06,.06,.065)); text(c,b,*t(cz+(1 if r=='L' else -1)*cs*.98,yc),.62*cs*k,(.06,.06,.065))
            if lil: lily(c,*t(*lil),.34*k)
        P.draw(r,f)
def bf109(name,num,lil=None,seed=11,win=False):
    m=M(); cg=np.array([0,0,2.9]); st=[[.30,2.15,2.12,-.42,.145],[4.55,2.76,1.08,.06,.115]]
    m.add('skin',*loft([[.60,.345,.345,-.40,2.0],[1.0,.41,.41,-.52,2.15],[1.6,.435,.46,-.60,2.3],[2.3,.44,.51,-.60,2.3],[2.9,.435,.56,-.56,2.2],[3.9,.42,.60,-.51,2.1],[4.8,.36,.54,-.42,2],[6,.25,.42,-.28,2],[7.4,.13,.32,-.10,2],[8.4,.045,.27,0,2],[8.62,.02,.24,.05,2]],m=36))
    for p in wing(st): m.add('skin',*p)
    for p in wing([[.05,7.36,1.02,.52,.09],[1.36,7.66,.62,.52,.08]],tip=.14,camber=0): m.add('skin',*p)
    for p in wing([[.15,7.35,1.35,0,.09],[1.22,7.92,.92,0,.08]],vert=True,tip=.17): m.add('skin',*p)
    for s in(1,-1):
        m.add('skin',*[(lambda V,F:(V+[s*1.62,0,0],F))(*loft([[2.75,.42,-.28,-.40,5],[2.95,.44,-.26,-.50,5],[3.45,.44,-.26,-.47,5],[3.85,.42,-.28,-.36,5]],m=20,n=10))][0]); m.add('dark',*box((s*1.62,-.40,2.80),(.80,.12,.06)))
        for i in range(6): m.add('metal',*tube((s*.42,-.03,1.12+i*.185),(s*.51,-.06,1.22+i*.185),.036,.03,8))
        m.add('metal',*tube((s*.11,.47,1.55),(s*.11,.44,1.0),.022)); m.add('dark',*tube((s*.11,.455,1.30),(s*.11,.40,.80),.045))
        m.add('metal',*tube((s*2.2,-.28,2.55),(s*2.2,-.28,1.75),.026)); m.add('rubber',*tube((s*1.12,-.47,2.9),(s*1.12,-.50,2.9),.30,m=20))
    m.add('skin',*loft([[.95,.20,-.42,-.60,3],[1.2,.24,-.42,-.70,3],[1.75,.22,-.42,-.68,3],[2.1,.12,-.45,-.60,3]],m=20,n=10)); m.add('dark',*box((0,-.60,.98),(.34,.13,.05)))
    m.add('skin',*(lambda V,F:(V+[-.50,0,0],F))(*loft([[1.62,.12,.17,-.07,2],[1.8,.13,.18,-.08,2],[2.15,.06,.12,-.04,2]],m=16,n=8))); m.add('dark',*tube((-.50,.05,1.60),(-.50,.05,1.66),.105,m=16))
    m.add('rubber',*tube((-.05,-.23,7.05),(.05,-.23,7.05),.13,m=16)); m.add('metal',*tube((0,-.02,6.9),(0,-.22,7.05),.03)); m.add('metal',*tube((0,.92,4.35),(0,1.22,4.45),.014,.006)); m.add('metal',*tube((0,1.2,4.45),(0,1.36,8.1),.0035,m=4))
    canopy(m,[[2.72,.22,.56,.40,4],[3.05,.30,.90,.35,4.5],[3.5,.31,.95,.35,4.5],[3.95,.30,.92,.35,4],[4.45,.20,.62,.38,3]],[3.05,3.5,3.93]); crew(m,3.62,.70)
    P=Paint(10.6,-.35,.45,seed); luft(P,(-.58,.55),(5.75,6.15),st,5.05,None,num,win=win,lil=lil,cs=1.0,wc=(3.35,3.05))
    for r in 'LR':
        P.draw(r,lambda c,t,k:poly(c,t,[(-1,-2),(1.02,-2),(1.02,-.18),(-1,-.18)],YEL)); P.draw(r,lambda c,t,k:poly(c,t,[(8.0,.2),(9,.2),(9,2),(8.25,2)],YEL)); lines(P,r,[[(z,-.65),(z,.65)] for z in(.98,1.62,2.35,2.92,4.5,5.2,5.75,6.15,6.75,7.35)]+[[(1.0,.14),(2.35,.16)],[(1.0,-.24),(2.35,-.22)],[(2.35,.05),(7.3,.12)],[(7.95,.2),(8.22,1.45)]]); soot(P,r,1.3,-.06,3.6,.13)
    P.draw('bot',lambda c,t,k:poly(c,t,[(-.6,-1),(.6,-1),(.6,1.7),(-.6,1.7)],YEL))
    wl=wing_lines(st,(.9,1.6,2.5,3.4,4.2)); [lines(P,r,wl+[[(-.45,z),(.45,z)] for z in(.98,1.62,2.35,5.2,6.15,7.35)]+[[(0,.6),(0,2.7)]]) for r in('top','bot')]; P.weather()
    sn=spin(.62,.72,.345); pr=mk(prop(1.5,3,.32),'prop'); pr.p.update(sn.p); finish(name,m,P,cg,[('prop',(0,0,.32),pr)])
def ju87():
    m=M(); cg=np.array([0,-.1,3.6]); st=[[.35,2.55,3.15,-.48,.165],[2.25,2.62,2.98,-.86,.16],[6.45,3.42,1.55,-.22,.12]]
    m.add('skin',*loft([[.60,.40,.42,-.55,2],[1.0,.47,.50,-.86,2.5],[1.7,.51,.56,-.92,2.6],[2.6,.52,.62,-.78,2.4],[3.6,.52,.66,-.66,2.3],[5.4,.48,.64,-.58,2.2],[7.2,.35,.50,-.38,2.1],[9.2,.18,.40,-.10,2],[10.7,.06,.36,.08,2],[11,.03,.32,.12,2]],m=36)); m.add('dark',*box((0,-.66,.86),(.66,.36,.10)))
    for p in wing(st,tip=.42): m.add('skin',*p)
    for p in wing([[.6,5.66,.42,-.62,.12],[2.25,5.58,.42,-1.00,.12],[6.5,4.95,.26,-.32,.12]],tip=.05): m.add('skin',*p)
    for p in wing([[.08,9.35,1.55,.42,.09],[2.42,9.55,1.22,.42,.08]],tip=.10,camber=0): m.add('skin',*p)
    for p in wing([[.2,9.2,1.85,0,.09],[1.72,9.85,1.25,0,.08]],vert=True,tip=.14): m.add('skin',*p)
    for s in(1,-1):
        m.add('metal',*tube((s*.12,-.02,10.0),(s*1.35,.40,10.05),.028)); x=s*2.2
        m.add('skin',*(lambda V,F:(V+[x,0,0],F))(*loft([[2.75,.10,-.85,-1.5,2],[3.0,.17,-.85,-1.75,2],[3.5,.16,-.85,-1.75,2],[3.8,.08,-.9,-1.5,2]],m=18,n=8)))
        m.add('skin',*(lambda V,F:(V+[x,0,0],F))(*loft([[2.45,.03,-1.72,-1.80,2],[2.7,.17,-1.48,-2.05,2.3],[3.1,.22,-1.42,-2.18,2.4],[3.6,.18,-1.48,-2.02,2.2],[4.15,.03,-1.70,-1.78,2]],m=22,n=14))); m.add('rubber',*tube((x-.10,-2.02,3.08),(x+.10,-2.02,3.08),.33,m=22))
        for q in prop(.36,2,2.62,x=x,y=-1.18,cw=.09): m.add('dark',*q)
        for i in range(6): m.add('metal',*tube((s*.50,-.08,1.15+i*.21),(s*.59,-.12,1.27+i*.21),.042,.034,8))
        m.add('metal',*tube((s*2.75,-.78,2.8),(s*2.75,-.78,2.2),.028))
    m.add('rubber',*tube((-.06,-.30,9.9),(.06,-.30,9.9),.17,m=16)); m.add('metal',*tube((0,0,9.8),(0,-.3,9.9),.035))
    canopy(m,[[2.75,.26,.64,.45,4],[3.2,.37,1.16,.40,4],[3.9,.39,1.27,.40,4],[5.3,.38,1.22,.40,4],[6.2,.30,.98,.42,3.5],[6.7,.18,.66,.45,3]],[3.2,3.75,4.3,4.85,5.4,5.95]); crew(m,3.75,.98); crew(m,5.35,.94); m.add('metal',*tube((0,1.0,6.0),(0,1.18,6.95),.02)); m.add('metal',*tube((0,1.25,4.6),(0,1.62,4.75),.018,.007))
    P=Paint(14.6,-.35,-.05,21); luft(P,(-.75,.6),(8.75,9.2),st,7.15,'S7JB',cs=1.15,wc=(4.75,4.15))
    for r in 'LR':
        P.draw(r,lambda c,t,k:poly(c,t,[(-1,-2),(1.05,-2),(1.05,-.45),(-1,-.45)],YEL)); P.draw(r,lambda c,t,k:poly(c,t,[(10.35,.2),(12,.2),(12,3),(10.55,3)],YEL)); lines(P,r,[[(z,-.95),(z,.75)] for z in(1.0,1.75,2.7,3.6,5.4,6.6,7.4,8.1,8.75,9.2)]+[[(1.0,.2),(2.7,.22)],[(1.0,-.4),(2.7,-.36)],[(2.7,.28),(9.2,.3)]]); soot(P,r,1.4,-.12,4.4,.17,.7)
    wl=wing_lines(st,(1.0,1.7,2.25,3.2,4.1,5.0,5.8),(.2,.5)); [lines(P,r,wl+[[(-.5,z),(.5,z)] for z in(1.0,1.75,2.7,7.4,8.55)]) for r in('top','bot')]; P.weather(1.2)
    pr=mk(prop(1.72,3,.30,cw=.25),'prop'); pr.p.update(spin(.62,.66,.36).p)
    def bomb(c,L,r):
        q=M(); q.add('bomb',*tear(c,L,r)); [q.add('bomb',*box((c[0]+(L*0),c[1],c[2]+L*.42),s)) for s in((r*2.1,.02,L*.22),(.02,r*2.1,L*.22))]; q.add('bomb',*tube((c[0],c[1],c[2]+L*.40),(c[0],c[1],c[2]+L*.52),r*.95,m=16,cap=False)); return q
    nd=[('prop',(0,0,.30),pr),('bomb',(0,-1.12,3.5),bomb((0,-1.12,3.5),2.0,.235))]+[(f'b{i}',(x,-.98,3.6),bomb((x,-.98,3.6),1.1,.10)) for i,x in enumerate((-3.6,-3.15,3.15,3.6))]
    br=M(); [br.add('metal',*box((s*4.2,-.86-.05*i,3.75+.12*i),(2.5,.035,.10))) for s in(1,-1) for i in range(3)]; nd.append(('brake',(0,-.8,3.75),br)); finish('ju87',m,P,cg,nd)
def he111():
    m=M(); cg=np.array([0,-.1,5.3]); st=[[.7,3.55,4.75,-.38,.17],[2.7,3.62,4.35,-.30,.17],[10.5,5.75,1.75,.52,.11]]
    fu=[[.0,.12,-.02,-.28,2],[.35,.48,.30,-.62,2],[1.0,.70,.62,-.86,2.1],[1.9,.80,.86,-.98,2.2],[2.7,.83,.98,-1.02,2.2],[5,.83,1.0,-1.02,2.2],[8,.72,.88,-.78,2.1],[11,.48,.70,-.32,2],[14,.22,.58,.12,2],[15.9,.05,.50,.34,2]]
    a=[f for f in fu if f[0]<=2.7]; b=[f for f in fu if f[0]>=2.7]; m.add('skin',*loft(b,m=40)); canopy(m,a,[.35,.75,1.2,1.7,2.2,2.68],.02,34); m.add('dark',*box((-.3,-.15,2.0),(.45,.9,.4))); crew(m,2.1,.30,1.1); m.add('dark',*box((.25,-.45,1.2),(.4,.35,1.2)))
    m.add('metal',*tube((.12,-.1,.1),(.14,-.12,-.55),.024))
    for p in wing(st,tip=.75): m.add('skin',*p)
    for p in wing([[.15,12.75,2.45,.62,.10],[3.35,13.35,1.45,.62,.08]],tip=.42,camber=0): m.add('skin',*p)
    for p in wing([[.4,12.2,3.1,0,.09],[2.25,13.55,1.75,0,.08]],vert=True,tip=.38): m.add('skin',*p)
    nodes=[]
    for s,n in((1,'propR'),(-1,'prop')):
        x=s*2.72; m.add('skin',*(lambda V,F:(V+[x,0,0],F))(*loft([[1.75,.42,.06,-.80,2],[2.2,.54,.20,-.98,2.3],[3.2,.56,.24,-1.02,2.4],[5,.50,.16,-.85,2.2],[7.2,.20,-.05,-.45,2],[8,.04,-.15,-.3,2]],m=28)));  m.add('dark',*box((x,-.80,1.84),(.62,.26,.10)))
        for q in(-1,1):
            for i in range(6): m.add('metal',*tube((x+q*.53,-.18,2.35+i*.22),(x+q*.64,-.22,2.48+i*.22),.045,.036,8))
        q=mk(prop(1.75,3,1.42,y=-.36,x=x,cw=.26),'prop'); q.p.update(spin(1.77,.72,.40,y=-.36,x=x).p); nodes.append((n,(x,-.36,1.42),q))
    m.add('skin',*loft([[3.4,.10,-.95,-1.08,2.4],[3.9,.38,-.9,-1.48,2.6],[5.5,.40,-.9,-1.56,2.6],[7.2,.36,-.7,-1.42,2.5],[8.6,.12,-.6,-.85,2.2]],m=24,n=16)); m.add('metal',*tube((0,-1.3,8.0),(0,-1.45,8.7),.02))
    canopy(m,[[6.0,.30,.95,.70,3],[6.4,.42,1.38,.65,3],[7.2,.40,1.34,.6,3],[7.9,.22,.95,.6,3]],[6.4,6.9,7.4]); crew(m,6.75,1.08,.9); m.add('metal',*tube((0,1.24,7.2),(0,1.42,8.1),.02)); m.add('metal',*tube((0,1.0,4.2),(0,1.6,4.4),.02,.008))
    P=Paint(23.6,-.6,.55,31); luft(P,(-1.0,.9),(12.25,12.75),st,9.35,'S7HE',cs=1.55,wc=(7.2,6.3))
    for r in 'LR': lines(P,r,[[(z,-1.6),(z,1.05)] for z in(2.75,4,5.4,7,8.3,9,10.8,12.25,12.75)]+[[(2.7,.35),(12.6,.42)],[(2.7,-.4),(11.6,-.05)],[(14.7,.6),(15.0,2.6)]]); P.draw(r,lambda c,t,k:[(c.set_source_rgb(.07,.08,.09),c.rectangle(t(z,.42)[0]-.16*k,t(z,.42)[1],.32*k,.24*k),c.fill()) for z in(4.6,5.6,8.6)]); soot(P,r,3.0,-.22,4,.16,.5)
    wl=wing_lines(st,(1.4,2.7,3.9,5.2,6.6,8,9.4),(.18,.5)); [lines(P,r,wl+[[(-.8,z),(.8,z)] for z in(4,5.4,8.3,10.8,12.2)]) for r in('top','bot')]
    for r in('top','bot'): Z=P.coords(r); [P.blend(r,(.04,.035,.03),.55*np.exp(-((Z[0]-s*2.72-q*.62)/.22)**2)*np.clip((Z[1]-3.2)*2,0,1)*np.exp(-np.clip(Z[1]-3.2,0,None)*.42)) for s in(1,-1) for q in(1,-1)]
    P.weather(1.1); finish('he111',m,P,cg,nodes)
def sov(P,body,st,cz,wc,num,rs,win=False):
    A,B,U=hx('3d4630'),hx('1d211c'),hx('8ba0ab')
    for r in('top','L','R'):
        P.fill(r,A); Z,Y=P.coords(r); n=noise(*Z.shape,1100 if r!='top' else 620,P.seed+3,3); P.blend(r,B,np.clip((n-.53)*28,0,1))
        if r!='top': P.blend(r,U,np.clip((body[0]+.22-Y+(noise(*Z.shape,300,5)-.5)*.15)*18,0,1))
    P.fill('bot',U)
    P.draw('bot',lambda c,t,k:[star(c,*t(s*wc[0],wc[1]),rs*k) for s in(1,-1)])
    for r in 'LR': P.draw(r,lambda c,t,k:(star(c,*t(cz,(body[0]+body[1])/2),rs*.62*k),text(c,num,*t(cz-1.25,(body[0]+body[1])/2),.66*k,(.88,.87,.84))))
def yak():
    m=M(); cg=np.array([0,0,2.8]); st=[[.30,2.02,2.42,-.42,.145],[4.45,2.62,1.18,.08,.11]]
    m.add('skin',*loft([[.55,.33,.33,-.36,2],[.95,.40,.41,-.52,2.1],[1.8,.43,.47,-.60,2.2],[2.8,.43,.54,-.62,2.2],[3.8,.41,.62,-.58,2.1],[5,.33,.56,-.42,2],[6.6,.17,.40,-.14,2],[7.8,.05,.30,.02,2],[8.1,.02,.27,.08,2]],m=34))
    for p in wing(st,tip=.5): m.add('skin',*p)
    for p in wing([[.06,6.95,1.05,.34,.09],[1.45,7.25,.66,.34,.08]],tip=.22,camber=0): m.add('skin',*p)
    for p in wing([[.15,6.85,1.35,0,.09],[1.15,7.35,.85,0,.08]],vert=True,tip=.25): m.add('skin',*p)
    m.add('skin',*loft([[3.1,.24,-.5,-.62,3],[3.4,.30,-.5,-.86,3],[4.2,.28,-.45,-.80,3],[4.9,.12,-.4,-.52,3]],m=20,n=10)); m.add('dark',*box((0,-.72,3.22),(.46,.20,.08))); m.add('skin',*loft([[.72,.16,-.36,-.54,2.5],[1.2,.18,-.4,-.68,2.5],[1.8,.1,-.5,-.62,2.5]],m=18,n=8))
    for s in(1,-1): [m.add('metal',*tube((s*.41,.02,1.05+i*.19),(s*.50,-.01,1.15+i*.19),.034,.028,8)) for i in range(6)]
    canopy(m,[[2.75,.22,.58,.40,3],[3.15,.31,.94,.36,3],[3.7,.32,.97,.36,3],[4.2,.28,.86,.4,3],[4.7,.18,.62,.42,3]],[3.15,3.75,4.2]); crew(m,3.5,.72)
    P=Paint(10.6,-.35,.4,41); sov(P,(-.6,.58),st,5.4,(3.3,3.2),'18',.62)
    for r in 'LR': lines(P,r,[[(z,-.65),(z,.65)] for z in(.95,1.8,2.7,4.8)]+[[(.95,.1),(2.7,.12)]],0); soot(P,r,1.2,0,3,.12)
    wl=wing_lines(st,(1.2,2.4,3.6)); [lines(P,r,wl,0) for r in('top','bot')]; P.weather(); pr=mk(prop(1.5,3,.30),'prop'); pr.p.update(spin(.57,.62,.33).p); finish('yak',m,P,cg,[('prop',(0,0,.30),pr)])
def il2():
    m=M(); cg=np.array([0,0,3.7]); st=[[.4,2.55,3.05,-.52,.17],[2.4,2.62,2.85,-.52,.17],[6.75,3.55,1.55,.02,.115]]
    m.add('skin',*loft([[.60,.38,.38,-.42,2],[1.0,.47,.50,-.58,2.2],[2,.53,.60,-.70,2.4],[3.4,.54,.64,-.72,2.4],[5.4,.48,.62,-.62,2.2],[7.6,.32,.48,-.32,2],[9.8,.13,.36,-.02,2],[11.2,.04,.32,.12,2]],m=36))
    for p in wing(st,tip=.5): m.add('skin',*p)
    for p in wing([[.1,9.5,1.45,.36,.09],[2.2,9.85,.98,.36,.08]],tip=.25,camber=0): m.add('skin',*p)
    for p in wing([[.2,9.35,1.75,0,.09],[1.5,10.05,1.05,0,.08]],vert=True,tip=.25): m.add('skin',*p)
    for s in(1,-1):
        m.add('skin',*(lambda V,F:(V+[s*2.35,0,0],F))(*loft([[2.1,.08,-.55,-.75,2],[2.5,.28,-.35,-1.02,2.3],[3.6,.30,-.35,-1.06,2.3],[4.9,.12,-.5,-.75,2]],m=20,n=12))); m.add('rubber',*tube((s*2.25,-1.02,3.1),(s*2.45,-1.02,3.1),.34,m=20)); [m.add('metal',*tube((s*x,-.40,2.9),(s*x,-.40,1.95),.03)) for x in(3.0,3.3)]
        [m.add('metal',*tube((s*.50,.05,1.2+i*.2),(s*.60,.02,1.32+i*.2),.04,.032,8)) for i in range(6)]
    canopy(m,[[2.95,.24,.66,.45,3.5],[3.4,.36,1.10,.42,3.5],[4.4,.38,1.18,.42,3.5],[5.4,.36,1.08,.42,3.5],[6.1,.22,.70,.45,3]],[3.4,3.9,4.5,5.2]); crew(m,3.8,.86); crew(m,5.3,.80); m.add('metal',*tube((0,.95,5.6),(0,1.15,6.6),.022))
    P=Paint(15.2,-.35,.4,51); sov(P,(-.7,.62),st,7.5,(4.9,4.3),'7',.8)
    for r in 'LR': lines(P,r,[[(z,-.75),(z,.7)] for z in(1,2,3.3,5.6,7)]+[[(1,.1),(5.6,.15)]]); soot(P,r,1.4,0,4,.16)
    wl=wing_lines(st,(1.4,2.4,3.6,4.8,6)); [lines(P,r,wl) for r in('top','bot')]; P.weather(1.2); pr=mk(prop(1.7,3,.32,cw=.24),'prop'); pr.p.update(spin(.62,.6,.36).p); finish('il2',m,P,cg,[('prop',(0,0,.32),pr)])
if __name__=='__main__':
    bf109('bf109','7'); bf109('bf109s','4',lil=(1.95,-.02),seed=17); ju87(); he111(); yak(); il2()
