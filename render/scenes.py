from sc import *
from sc import _add
S={}
def scene(f): S[f.__name__]=f; return f
def window(x,y,z,w,h,fm,nx=2,nz=3,ax='x',t=.07):
    for i in range(nx+1):
        p=(x-w/2+w*i/nx,y,z) if ax=='x' else (x,y-w/2+w*i/nx,z); box(p,(t if i in(0,nx) else t*.5,t,h) if ax=='x' else (t,t if i in(0,nx) else t*.5,h),fm)
    for j in range(nz+1): box((x,y,z-h/2+h*j/nz),(w,t,t if j in(0,nz) else t*.5) if ax=='x' else (t,w,t if j in(0,nz) else t*.5),fm)
def lab(dark=False):
    s=start(world=(.010,.016,.032),exp=.85 if not dark else 2.9); dk=mat((.05,.055,.065),.5,.0,4,.3,.1); con=mat((.22,.23,.25),.75,0,1.3,.35,.35,25,.006)
    box((0,0,-.05),(9,9,.1),mat((.07,.075,.085),.25,0,2,.3,.05,wet=.1 if not dark else .22)); box((-4.4,0,1.6),(.2,9,3.4),con); box((4.4,0,1.6),(.2,9,3.4),con); box((0,0,3.3),(9,9,.2),con)
    # window wall and city
    fm=mat((.03,.032,.036),.35,.7); 
    for x in(-4,-2,0,2,4): box((x,3.6,1.6),(.08,.14,3.3),fm)
    for z in(.35,2.95): box((0,3.6,z),(9,.14,.1),fm)
    box((0,3.6,.15),(9,.2,.35),con); g=mat((1,1,1),.0); b=g.node_tree.nodes['Principled BSDF']
    r=random.Random(3); bm=mat((.03,.036,.048),.8); area((0,20,30),(0,60,0),30,9000,(.45,.6,1)); 
    for i in range(90):
        x=r.uniform(-95,95); y=r.uniform(48,150); h=r.uniform(14,40)*(.7+y/200); w=r.uniform(6,13); box((x,y,h/2-22),(w,w,h),bm,bev=0)
        if not dark:
            for k in range(int(h*w/3.4)):
                c=r.choice([(1,.62,.28),(1,.75,.45),(.55,.75,1),(1,.5,.2)]); box((x+r.uniform(-.45,.45)*w,y-w/2-.03,r.uniform(-20,h-22.5)),(r.uniform(.30,.62),.04,r.uniform(.34,.55)),EM[c],bev=0)
    # desk
    wd=wood((.13,.075,.045),.35,gloss=.2); box((0,.4,.74),(3.2,1.0,.05),wd); 
    for x in(-1.5,1.5): box((x,.4,.36),(.06,.9,.72),fm)
    scr=[]; 
    for i,(x,a,c) in enumerate(((-1.05,.38,(.08,.55,.9)),(0,0,(.9,.45,.14)),(1.05,-.38,(.12,.7,.6)))):
        ca,sa=math.cos(a),math.sin(a); y=.72-abs(x)*.16; box((x,y,1.18),(.96,.035,.56),dk,(0,0,a)); box((x,y+.05,.9),(.06,.05,.32),fm); box((x,y+.03,.775),(.3,.2,.015),fm,(0,0,a))
        px=lambda u,v:(x+u*ca+.0195*sa,y+u*sa-.0195*ca,1.18+v)
        if dark: box(px(0,0),(.92,.001,.52),mat((.01,.011,.014),.12),(0,0,a),0); continue
        box(px(0,0),(.92,.001,.52),mat(tuple(np.array(c)*.035+.004),emit=1.2),(0,0,a),0); e=mat(c,emit=3.2); q=random.Random(i)
        if i==0:
            for k in range(13): w=q.uniform(.15,.7); box((px(-.42+w/2,.2-k*.034)[0]+.001*sa,px(-.42+w/2,.2-k*.034)[1]-.001*ca,1.18+.2-k*.034),(w,.001,.008),e,(0,0,a),0)
        if i==1:
            P=[px(-.42+.84*t,.11*math.sin(9*t)*math.exp(-1.2*t)+.15*(t>.72)*(t-.72)*3) for t in np.linspace(0,1,80)]; tube(P,.003,mat((1,.55,.2),emit=5)); 
            for k in range(5): box(px(0,-.2+k*.1),(.86,.0012,.0014),mat(c,emit=.6),(0,0,a),0)
        if i==2:
            nd=[(q.uniform(-.4,.4),q.uniform(-.2,.2)) for _ in range(22)]
            for n_ in nd: p=px(*n_); ball((p[0]-.001,p[1]-.002,p[2]),q.uniform(.006,.014),e)
            for _ in range(34): a_,b_=q.sample(nd,2); tube([px(*a_),px(*b_)],.0009,mat(c,emit=1.4))
    # things on the desk
    box((.05,.18,.775),(.46,.15,.018),dk); 
    for i in range(5):
        for j in range(15): box((-.155+j*.0295,.125+i*.027,.788),(.024,.021,.008),mat((.10,.105,.115),.5) if (i+j)%7 else fm,bev=.002)
    book((-.75,.12,.778),(.3,.21,.012),mat((.16,.07,.04),.6),.12); paper((-.75,.12,.7855),(.28,.19),.12)
    gltf('DiffuseTransmissionTeacup',(.62,.15,.765),H=.075,rot=.8)
    cyl((1.28,.2,.78),.07,.02,fm); tube([(1.28,.2,.78),(1.28,.2,1.08),(1.2,.14,1.16)],.007,fm); cyl((1.16,.11,1.18),.03,.12,mat((.25,.25,.27),.3,.9),(1.1,0,.7)); 
    gltf('ChronographWatch',(.36,.13,.768),H=.045,rot=.5)
    # CHRONOS ring
    st=mat((.32,.34,.37),.28,1,6,.3,.15); c=np.array([-2.75,2.0,1.45])
    for r_,t_ in((1.05,.06),(.88,.022),(1.2,.02)): tube([(c[0]+r_*math.cos(a)*.86,c[1]+r_*math.cos(a)*.5,c[2]+r_*math.sin(a)) for a in np.linspace(0,6.28318,90,endpoint=False)],t_,st,True)
    for a in np.linspace(0,6.28,24,endpoint=False): box((c[0]+1.05*math.cos(a)*.86,c[1]+1.05*math.cos(a)*.5,c[2]+1.05*math.sin(a)),(.14,.14,.09),dk,(0,-a,.52),.01)
    if not dark: tube([(c[0]+.96*math.cos(a)*.86,c[1]+.96*math.cos(a)*.5,c[2]+.96*math.sin(a)) for a in np.linspace(0,6.28318,90,endpoint=False)],.012,mat((.35,.65,1),emit=14),True)
    box((c[0],c[1],.18),(1.4,.9,.36),dk)
    for k in range(7): tube([(c[0]+.4+k*.05,c[1]-.4,.3),(c[0]+.9+k*.1,c[1]-.9-k*.06,.03),(2,-1.5+k*.12,.03)],.015,mat((.02,.02,.022),.5))
    if dark: area((2.5,5,5),(0,.5,.8),2.5,260,(.4,.55,.85)); 
    else: area((0,1.2,3.1),(0,.4,.7),1.4,14,(1,.7,.45)); area((-3.5,-2,2.6),(0,.6,1),1.5,10,(.4,.6,1)); pt((1.5,3,2.2),12,(.4,.6,1),.3)
    cam((.55,-1.75,1.5),(-.35,1.2,1.12),29,2.2,3.2)
EM={}
def ems():
    EM.clear()
    for c in[(1,.62,.28),(1,.75,.45),(.55,.75,1),(1,.5,.2)]: EM[c]=mat(c,emit=2.6)
@scene
def dhaka():
    _s=globals()['start']
    def st(*a,**k): r=_s(*a,**k); ems(); return r
    globals()['start']=st; lab(); globals()['start']=_s
@scene
def dhaka_dark(): lab(True); 
@scene
def office():
    start(world=(.012,.012,.014),exp=.75); wl=wood((.12,.055,.028),.38,1.5,'Z',.3); pl=mat((.30,.27,.21),.85,0,1.2,.25,.15); mar=mat((.20,.17,.14),.12,0,1.6,.6,.03,20,.001,.3)
    box((0,0,-.05),(12,16,.1),mar); 
    for i in range(-5,6): box((i*1.1,0,.001),(.012,16,.004),mat((.05,.04,.03),.5),bev=0)
    for i in range(-7,8): box((0,i*1.1,.001),(12,.012,.004),mat((.05,.04,.03),.5),bev=0)
    for sx in(-1,1):
        box((sx*5,0,3),(.2,16,6),pl)
        for y in range(-6,8,2): box((sx*4.86,y,1.35),(.12,1.7,2.5),wl); box((sx*4.79,y,1.35),(.06,1.35,2.1),wl); box((sx*4.7,y+1,3),(.4,.34,6),mat((.33,.28,.21),.35,0,1.4,.5,.05))
    box((0,7.5,3),(12,.2,6),pl); 
    for x in(-2.6,2.6):
        box((x,7.36,2.6),(1.5,.02,4.2),mat((.55,.68,.95),emit=2.6),bev=0); window(x,7.3,2.6,1.5,4.2,wl,2,5); cu=fabric((.13,.018,.018),300,.8,.6)
        for sg in(-1,1):
            V=[];F=[]
            for i in range(40):
                for j in range(12): V.append((x+sg*(.78+.55*i/39),7.12+.06*math.sin(i*1.3+j*.06),5.1-4.9*j/11))
            for i in range(39):
                for j in range(11): F.append([i*12+j,(i+1)*12+j,(i+1)*12+j+1,i*12+j+1])
            mkmesh('cur',np.array(V),F,cu)
    # desk
    box((0,3.2,.76),(2.7,1.25,.07),wl,bev=.015); box((-.95,3.2,.37),(.6,1.1,.72),wl); box((.95,3.2,.37),(.6,1.1,.72),wl); box((0,2.68,.42),(1.4,.05,.62),wl); box((0,3.15,.797),(1.2,.7,.006),mat((.03,.07,.045),.6))
    br=mat((.45,.30,.10),.25,1,10,.3,.05); cyl((.95,3.45,.81),.09,.03,br); tube([(.95,3.45,.8),(.95,3.45,1.2)],.01,br); gm=mat((.02,.16,.07),.15); o=lathe((.95,3.45,1.16),[(.05,.09),(.10,.075),(.15,.02),(.155,0)],gm); pt((.95,3.45,1.16),26,(1,.62,.28),.03); ball((.95,3.45,1.17),.03,mat((1,.7,.4),emit=20))
    for i,(x,y,a) in enumerate(((-.2,3.0,.1),(.15,3.15,-.2),(-.6,3.3,.3),(.42,2.95,.05))): paper((x,y,.802+i*.0015),rot=a)
    ph=mat((.012,.012,.013),.2); box((-.95,3.35,.84),(.2,.24,.08),ph,bev=.02); cyl((-.95,3.27,.90),.05,.02,br,(.6,0,0)); tube([(-1.08,3.38,.93),(-1.02,3.38,.96),(-.88,3.38,.96),(-.82,3.38,.93)],.016,ph)
    ch=wood((.10,.045,.022),.35,2,'Z',.3); ld=mat((.05,.02,.014),.4,0,8,.4,.3,40,.003); box((-.55,1.55,.47),(.52,.5,.09),ld,(0,0,.3),.03); box((-.62,1.32,.86),(.5,.07,.5),ld,(-.12,0,.3),.03); [box((-.55+a*.22*math.cos(.3)-b*.22*math.sin(.3),1.55+a*.22*math.sin(.3)+b*.22*math.cos(.3),.22),(.045,.045,.44),ch,(0,0,.3)) for a in(-1,1) for b in(-1,1)]
    for x in(-1.6,1.6): box((x,7.0,.5),(.01,.01,.01),wl)
    figure((.15,4.35,0),-.1,coat=(.035,.035,.04),head='hat',seed=3,skirt=False,scarf=(.4,.38,.34),sub=1); figure((-3.6,5.2,0),.7,coat=(.045,.048,.042),head='helmet',seed=5,sub=1)
    # wall map
    box((-4.68,3.3,2.7),(.03,2.3,1.6),mat((.42,.36,.24),.8,0,1.3,.4,.05,col2=(.22,.27,.24))); 
    area((-2.6,6.6,4),(0,2.5,.6),1.4,190,(.5,.66,1)); area((2.6,6.6,4),(.3,2.5,.6),1.4,190,(.5,.66,1)); area((0,-4,4.5),(0,3,1),3,22,(1,.75,.5))
    cam((-.75,-1.35,1.5),(.18,4,1.33),30,4.9,4)
@scene
def train():
    start(world=(.02,.02,.025),exp=.45); sky((.10,.12,.20),(.62,.30,.17),.75); wd=wood((.15,.07,.032),.35,2,'Z',.35); lt=mat((.075,.028,.018),.42,0,7,.4,.35,30,.004); br=mat((.4,.27,.1),.3,1)
    box((0,0,-.05),(3,2.4,.1),wood((.07,.04,.025),.6)); box((0,1.2,.42),(2.9,.1,.86),wd); box((0,1.2,2.25),(2.9,.1,.5),wd)
    for x in(-1.2,1.2): box((x,1.2,1.4),(.75,.1,1.3),wd)
    window(0,1.17,1.42,1.62,1.2,wd,1,1,t=.07); box((0,1.17,1.72),(1.6,.03,.03),br); box((0,.98,.80),(.62,.3,.03),wd); tube([(0,1.1,.8),(0,1.02,.45)],.015,br)
    for sx in(-1,1):
        box((sx*1.42,0,1.2),(.1,2.4,2.5),wd); box((sx*1.02,.1,.42),(.62,2.0,.18),lt,bev=.05); box((sx*1.3,.1,.95),(.14,2.0,.95),lt,(0,sx*.12,0),.05)
        for y in(-.55,.1,.75): 
            for z in(.72,1.02): ball((sx*1.225,y,z),.012,br)
        tube([(sx*1.3,-1,1.86),(sx*1.0,-1,1.86),(sx*1.0,1.1,1.86),(sx*1.3,1.1,1.86)],.011,br); box((sx*1.15,.3,1.93),(.32,.55,.17),mat((.10,.055,.03),.5),bev=.03)
    gltf('Lantern',(9,9,-9),H=.1); gltf('DiffuseTransmissionTeacup',(-.17,.95,.818),H=.07); paper((.12,.95,.819),(.16,.21),.25); book((.12,.93,.823),(.12,.09,.012),mat((.05,.03,.025),.6),.4)
    gd=mat((.12,.085,.045),.95,0,.35,.5,.6,3,.06); hf=lambda X,Y:-1.6+.35*fbm(X,Y,.05,5,3)+.05*fbm(X,Y,1.1,3,2)
    terrain(-90,90,3,190,200,hf,gd); r=random.Random(5); dm=mat((.03,.026,.022),.9); fire=mat((1,.30,.05),emit=26)
    for i in range(16):
        x=r.uniform(-20,26); y=r.uniform(38,64); w=r.uniform(3,5); z=-1.6; box((x,y,z+.9),(w,w*.8,1.8),dm,bev=0)
        for q in range(4): box((x-w/2+w*q/3,y,z+2.4),(.18,.18,r.uniform(.6,2.4)),dm,(r.uniform(-.3,.3),r.uniform(-.3,.3),0),0)
        box((x+.4*w,y,z+2.4),(.7,.7,4.4),dm,bev=0)
        if i%3!=1: flame((x,y-w*.55,z+.9),w*1.1,r.uniform(3,5.5),26,i); pt((x,y-3.4,z+2.4),900,(1,.35,.08),1)
    for i in range(11): x=-30+i*7; box((x,11,1.1),(.13,.13,6),dm,bev=0); box((x,11,3.7),(1.2,.09,.09),dm,bev=0)
    for k in(-.5,.5): tube([(-40+t*.5,11+k*0,3.75-.35*math.sin(math.pi*((t*.5-10)%7)/7)+0*k) for t in range(160)],.012,dm)
    figure((1.02,-.0,-.42),1.5,coat=(.045,.047,.042),head='hood',seed=2,skirt=False,scarf=(.06,.06,.055),sub=1)
    pt((0,-.6,2.1),9,(1,.68,.38),.08); area((0,2.2,1.8),(0,-.4,.8),1.2,20,(.95,.55,.38))
    cam((-.42,-1.28,1.36),(.1,1.2,1.27),27,2.0,5)
def ruins(snow=0,night=False):
    if not night: start(world=(.3,.3,.3),exp=1.45); sky((.23,.24,.25),(.62,.50,.36),.95); sun((math.radians(63),0,math.radians(-128)),2.4,(1,.80,.56),.03)
    else: start(world=(.02,.03,.05),exp=1.3); sky((.012,.018,.035),(.06,.075,.11),1.); area((14,42,34),(0,12,0),4,26000,(.75,.88,1)); 
    B=[brick((.26,.095,.06),plaster=(.40,.35,.27),amt=.50,snow=snow),brick((.22,.09,.065),plaster=(.30,.29,.27),amt=.46,snow=snow),brick((.27,.12,.08),plaster=(.42,.33,.22),amt=.53,snow=snow)]; tr=mat((.33,.30,.25),.9,0,2,.5,.4); 
    if snow: snowify(tr,snow)
    facade(-6.2,3,math.pi/2,24,5,B[0],tr,ruin=.55,seed=2); facade(6.2,29,-math.pi/2,26,5,B[1],tr,ruin=.6,seed=5); facade(-9,37,0,20,5,B[2],tr,ruin=.72,seed=8)
    hf=lambda X,Y:.10*fbm(X,Y,.7,5,4)+.9*np.clip((np.abs(X)-3.0)/3,0,1)**1.5+(.05*fbm(X,Y,3,3,1))-.28*np.exp(-((X-1.2)**2+(Y-9)**2)/2.2)
    g=mat((.16,.135,.11) if not snow else (.62,.67,.74),.75 if not snow else .8,0,1.2,.5,.8,9,.05,.6 if not snow else .15,wet=.35 if not snow else 0); terrain(-10,10,-3,42,240,hf,g,420)
    rm=[mat((.24,.21,.18),.95,0,3,.4,.6),brick((.27,.10,.06),sc=.5),mat((.17,.155,.145),.95,0,3,.4,.6),mat((.3,.26,.2),.95)]
    if snow: [snowify(m,snow) for m in rm]
    rubble(0,17,13,40,5200,rm,.03,.34,hf); rubble(-4.6,10,5,12,2200,rm,.06,.75,hf,1.5,2); rubble(4.8,14,5,14,2200,rm,.06,.8,hf,1.7,3); rubble(0,35,12,6,1200,rm,.1,1.0,hf,2.4,4)
    ch=mat((.03,.025,.022),.85,0,5,.5,.6); r=random.Random(4)
    for i in range(26): x=r.choice([-1,1])*r.uniform(2.4,5.4); y=r.uniform(6,32); L_=r.uniform(1.2,4); box((x,y,.9+r.random()*.7),(.16,.2,L_),ch,(r.uniform(.5,1.5),r.uniform(-.7,.7),r.random()*3),.01)
    ir=mat((.06,.045,.04),.6,.7,8,.5,.4); 
    P=[(-2.7,14,0),(-2.7,14,5.2),(-2.6,13.9,5.6),(-1.9,13.6,5.8)]; tube(P,.07,ir); cyl((-1.75,13.55,5.7),.16,.18,ir,r2=.05)
    # burnt tram
    tm=mat((.12,.05,.035),.7,.4,3,.6,.5); 
    if snow: snowify(tm,snow)
    c=(2.1,19); box((c[0],c[1],.75),(2.2,8,.35),tm); box((c[0],c[1],2.9),(2.2,8,.12),tm); 
    for y in np.linspace(-3.9,3.9,9):
        for sx in(-1.05,1.05): box((c[0]+sx,c[1]+y,1.85),(.09,.12,2.1),tm)
    for sx in(-1.08,1.08): box((c[0]+sx,c[1],1.25),(.05,8,.8),tm)
    for y in(-4,4): box((c[0],c[1]+y,1.25),(2.2,.06,.9),tm)
    return hf
@scene
def ruins_day():
    hf=ruins(); figure((-.5,7.0,.0),math.pi+.12,coat=(.085,.085,.07),head='helmet',seed=1,sub=1); cam((.55,.4,1.45),(-.25,14,2.15),25,7,5)
@scene
def ruins_snow():
    hf=ruins(.75,True); figure((-.6,8.0,.05),math.pi+.1,coat=(.10,.095,.08),head='hood',seed=1,sub=1); figure((.35,9.2,.0),math.pi-.1,coat=(.055,.06,.05),head='helmet',seed=4,sub=1); cam((.55,.4,1.45),(-.25,14,2.15),25,7.6,5)
def vault(L=9,w=5,h=2.7,m=None,wet=0):
    V=[];F=[];n=28;k=int(L*4)
    for j in range(k+1):
        for i in range(n+1): a=math.pi*i/n; V.append((-w/2*math.cos(a),-3+L*j/k,1.15+(h-1.15)*math.sin(a)))
    for j in range(k):
        for i in range(n): F.append([j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i])
    mkmesh('v',np.array(V),F,m); box((-w/2-.1,-3+L/2,.55),(.2,L,1.3),m,bev=0); box((w/2+.1,-3+L/2,.55),(.2,L,1.3),m,bev=0); box((0,-3+L,1.4),(w+.4,.2,3),m,bev=0); box((0,-3,1.4),(w+.4,.2,3),m,bev=0)
def candle(l,h=.1,e=5):
    cyl((l[0],l[1],l[2]+h/2),.02,h,mat((.6,.5,.33),.5)); ball((l[0],l[1],l[2]+h+.022),.007,mat((1,.55,.18),emit=160),(1,1,2.4)); pt((l[0],l[1],l[2]+h+.04),e,(1,.52,.2),.012)
def crate(l,s,m,rot=0):
    for i in range(5):
        for sy in(-1,1): z=l[2]+s[2]*(i+.5)/5; c,n=math.cos(rot),math.sin(rot); y=sy*s[1]/2; box((l[0]-y*n,l[1]+y*c,z),(s[0],.018,s[2]/5-.006),m,(0,0,rot),.003)
        for sx in(-1,1): x=sx*s[0]/2; box((l[0]+x*c,l[1]+x*n,z),(.018,s[1],s[2]/5-.006),m,(0,0,rot),.003)
    box((l[0],l[1],l[2]+s[2]),(s[0]+.02,s[1]+.02,.02),m,(0,0,rot),.003)
@scene
def cellar():
    start(world=(.012,.012,.016),exp=1.75); b=brick((.24,.10,.065),(.22,.2,.18),.9); vault(9,5.2,2.7,b); fl=mat((.10,.085,.07),.8,0,2,.5,.6,14,.02,wet=.3); box((0,1.5,-.05),(6,10,.1),fl); w=wood((.17,.11,.06),.75,2,'X')
    ir=mat((.045,.04,.038),.55,.8,8,.5,.35); cyl((1.45,3.6,.5),.3,.75,ir); cyl((1.45,3.6,.9),.33,.04,ir); tube([(1.45,3.6,.9),(1.45,3.6,2.1),(1.45,4.6,2.35),(1.45,6,2.35)],.07,ir); 
    for sx in(-1,1): 
        for sy in(-1,1): box((1.45+sx*.2,3.6+sy*.2,.07),(.03,.03,.16),ir)
    box((1.36,3.3,.5),(.2,.02,.22),mat((1,.33,.06),emit=5),(0,0,.28),0); pt((1.2,3.05,.5),20,(1,.36,.1),.08); cyl((1.45,3.6,1.0),.13,.16,ir)
    crate((-1.15,2.2,0),(.8,.55,.5),w,.15); candle((-1.05,2.15,.52),.11,6); gltf('DiffuseTransmissionTeacup',(-1.3,2.1,.52),H=.07); paper((-.98,2.33,.522),(.15,.2),.4,mat((.6,.54,.4),.9))
    crate((1.9,1.4,0),(.6,.9,.6),w,-.1); crate((-2.1,4.2,0),(.7,.7,.7),w,.3); crate((-2.0,4.3,.72),(.5,.5,.4),w,.6)
    # upright piano, half ruined
    pn=wood((.055,.025,.014),.3,2,'X',.5); box((-.45,5.35,.6),(1.5,.55,1.2),pn,(0,.02,0)); box((-.45,4.98,.72),(1.45,.34,.06),pn); 
    for i in range(34): box((-1.1+i*.039,4.94,.762),(.036,.17,.02),mat((.6,.55,.42),.35),bev=.002)
    for i in range(33):
        if i%7 not in(2,6): box((-1.08+i*.039,4.98,.778),(.02,.10,.02),mat((.01,.01,.01),.3),bev=.002)
    for sx in(-1.08,.18): box((sx,4.9,.35),(.08,.08,.7),pn)
    bl=fabric((.13,.115,.10),260,.95,.4,var=.4); hf=lambda X,Y:.08+.05*fbm(X,Y,5,4,2)+.13*np.exp(-((X-2)**2+(Y-3.)**2)/.12); 
    terrain(1.75,2.5,2.1,3.0,60,lambda X,Y:.22+.04*fbm(X,Y,9,3,2),bl)
    figure((-.15,3.55,0),2.7,'female',(.10,.075,.055),'hood',6,.97,scarf=(.16,.05,.04),sub=1); figure((-.72,3.75,0),2.9,'female',(.075,.08,.085),'hood',9,.66,scarf=(.09,.09,.1),sub=1)
    rubble(-2.2,1.2,1.2,2.5,160,[b,mat((.2,.18,.15),.95)],.04,.3,None,.3); 
    gltf('Lantern',(9,9,-9),H=.1); area((-2.6,-2.2,2.3),(0,3,.8),.8,14,(.45,.6,1)); pt((.4,5.4,1.9),3,(1,.45,.18),.1)
    cam((.35,-1.75,1.42),(-.2,3.8,1.0),27,5.1,3.5)
@scene
def bunker():
    start(world=(.008,.008,.010),exp=1.15); lg=wood((.13,.085,.05),.8,1.4,'X'); pl=wood((.15,.10,.06),.8,1.4,'Y'); e=mat((.09,.065,.045),.95,0,2,.5,.8,8,.06)
    box((0,1.5,-.05),(6.4,9,.1),e)
    for i in range(12): cyl((0,-2.6+i*.0+0,.11+i*.23),.115,6.4,lg,(0,1.5708,0)) if False else cyl((0,5.2,.11+i*.23),.115,6.4,lg,(0,1.5708,0)); cyl((-3,1.5,.11+i*.23),.115,9,pl,(1.5708,0,0)); cyl((3,1.5,.11+i*.23),.115,9,pl,(1.5708,0,0))
    for i in range(34): cyl((0,-2.8+i*.25,2.75),.12,6.6,lg,(0,1.5708,0))
    for x in(-1.7,1.7): cyl((x,2.9,1.35),.11,2.7,lg)
    # table and map
    box((0,2.2,.8),(2.7,1.6,.05),pl); 
    for sx in(-1.2,1.2):
        for sy in(-.65,.65): box((sx,2.2+sy,.39),(.09,.09,.78),pl)
    mp=mat((.50,.43,.30),.85,0,2.6,.3,.08,30,.001,.25,col2=(.36,.36,.26)); terrain(-1.2,1.2,1.5,2.9,90,lambda X,Y:.829+.0018*fbm(X,Y,3.2,3,1)+.02*np.clip(np.abs(X)-1.12,0,1),mp); bl=mat((.10,.20,.32),.8); rd=mat((.42,.04,.03),.6); bk=mat((.03,.03,.035),.6)
    rv=lambda t:(.72-.35*t+.16*math.sin(5*t)+.10*math.sin(11*t),1.55+1.3*t,.8345); tube([rv(t) for t in np.linspace(0,1,90)],.009,bl); rv2=lambda t:(-.75+.55*t+.12*math.sin(6*t),1.55+1.3*t,.8345); tube([rv2(t) for t in np.linspace(0,1,70)],.006,bl)
    r=random.Random(2)
    for i in range(26): x=r.uniform(-1.1,1.1); tube([(x+.05*math.sin(k*.6+i),1.52+k*.068,.8335) for k in range(20)],.0008,mat((.2,.15,.1),.9))
    for x,y in((.47,2.2),(.44,2.28),(.52,2.12),(.38,2.36)): box((x,y,.841),(.05,.035,.014),bk,(0,0,r.random()),.002)
    for x,y in((-.15,2.72),(-.35,2.68),(-.52,2.6),(.35,1.68),(.18,1.62)): box((x,y,.841),(.05,.035,.014),mat((.33,.25,.08),.6),(0,0,r.random()),.002)
    for x,y in((-.2,2.83),(-.42,2.80),(.75,2.55),(.8,2.3),(.72,1.95),(.4,1.57)): box((x,y,.841),(.05,.035,.014),rd,(0,0,r.random()),.002)
    for p,q in(((-.3,2.80),(-.12,2.2)),((.35,1.60),(-.02,2.1))): tube([(p[0]+(q[0]-p[0])*t+.09*math.sin(3.14*t),p[1]+(q[1]-p[1])*t,.836) for t in np.linspace(0,1,14)],.004,rd)
    ir=mat((.05,.05,.045),.5,.7); o=lathe((0,2.2,1.72),[(.035,.12),(.06,.10),(.2,.0),(.205,-.01)],ir); tube([(0,2.2,1.84),(0,2.2,2.7)],.006,bk); ball((0,2.2,1.74),.035,mat((1,.72,.42),emit=45)); pt((0,2.2,1.70),42,(1,.66,.34),.035)
    # blackboard
    box((-1.15,4.95,1.55),(1.7,.04,1.15),mat((.018,.026,.022),.7,0,3,.4,.05),(-.05,0,0)); [box((-1.15,4.95,z),(1.8,.06,.06),pl) for z in(.95,2.14)]; ck=mat((.55,.55,.5),.95); q=random.Random(8); nd=[(-1.75+q.random()*1.2,1.15+q.random()*.8) for _ in range(9)]
    for a_ in nd: tube([(a_[0]+.05*math.cos(t),4.905,a_[1]+.04*math.sin(t)) for t in np.linspace(0,6.3,20)],.003,ck)
    for _ in range(12): a_,b_=q.sample(nd,2); tube([(a_[0]+(b_[0]-a_[0])*.12,4.905,a_[1]+(b_[1]-a_[1])*.12),(b_[0]-(b_[0]-a_[0])*.12,4.905,b_[1]-(b_[1]-a_[1])*.12)],.0022,ck)
    ph=mat((.06,.055,.045),.6,.3); box((-1.02,1.72,.92),(.22,.28,.18),ph); tube([(-1.1,1.72,1.03),(-.95,1.72,1.03)],.02,mat((.01,.01,.01),.3)); paper((1.0,1.75,.835),rot=.3); paper((-.95,2.55,.835),rot=-.25); gltf('DiffuseTransmissionTeacup',(1.08,2.35,.828),H=.07); candle((-1.2,2.35,.826),.07,1.5)
    figure((.75,3.75,0),.15,coat=(.05,.052,.047),head='side',seed=3,sub=1,skirt=False); figure((2.2,3.3,0),1.1,coat=(.055,.06,.05),head='helmet',seed=5,sub=1)
    area((-2.4,-1.5,2.4),(0,2,1),.9,9,(.45,.6,1)); area((1.2,-1.7,1.9),(.5,3.7,1.4),.9,16,(1,.68,.4))
    cam((-.25,-.42,1.72),(.05,3.0,1.0),26,2.7,4)
@scene
def volga():
    start(world=(.02,.02,.03),exp=.25); sky((.010,.012,.022),(.40,.10,.028),.8); w=mat((.008,.009,.011),.06,0,1,.2,.0,spec=.6); t=w.node_tree; L=t.links.new; b=t.nodes['Principled BSDF']; g=N(t,'ShaderNodeNewGeometry'); mp=N(t,'ShaderNodeMapping'); mp.inputs['Scale'].default_value=(.8,2.2,1); L(g.outputs['Position'],mp.inputs[0]); n=N(t,'ShaderNodeTexNoise',_Scale=1.3,_Detail=7.); L(mp.outputs[0],n.inputs['Vector']); bp=N(t,'ShaderNodeBump',_Strength=.5,_Distance=.12); L(n.outputs['Fac'],bp.inputs['Height']); L(bp.outputs[0],b.inputs['Normal']); box((0,60,-.55),(260,220,.1),w,bev=0)
    r=random.Random(6); dm=mat((.014,.012,.011),.95); fire=0; win=mat((1,.30,.05),emit=5)
    terrain(-120,120,88,130,160,lambda X,Y:-1+np.clip((Y-90)/7,0,1)*6+.5*fbm(X,Y,.2,4,2),dm,40)
    for i in range(74):
        x=-85+i*2.3+r.uniform(-1,1); y=r.uniform(97,118); h=r.uniform(5,17); ww=r.uniform(3,7); box((x,y,5+h/2),(ww,4,h),dm,bev=0)
        for q in range(5): box((x-ww/2+ww*q/4,y,5+h+r.uniform(0,1.4)),(ww/5,4,r.uniform(.5,3)),dm,bev=0)
        if r.random()<.55:
            for q in range(int(ww*h/6)): box((x+r.uniform(-.42,.42)*ww,y-2.03,5+r.uniform(.5,h-1)),(.55,.05,.95),win,bev=0)
        if r.random()<.5: flame((x+r.uniform(-1,1),y-2.6,5+r.uniform(0,h*.8)),r.uniform(4,9),r.uniform(6,15),20,i); 
    for x in(-52,-20,8,33,60): pt((x,95,9),16000,(1,.30,.06),3)
    for i in range(5): x=-40+i*18; cyl((x,104,17),1.1,30,dm,r2=.8)
    bk=mat((.07,.055,.045),.8,0,1.5,.5,.8,6,.06,wet=.3); hf=lambda X,Y:-.75+.95*np.clip((5.5-Y)/4,0,1.4)+.10*fbm(X,Y,.9,5,7); terrain(-14,14,-3,9,260,hf,bk,140); rubble(0,3.2,20,5,900,[bk,dm],.03,.3,hf)
    wd=wood((.06,.045,.035),.7,1.3,'Y'); 
    for i in range(9): box((-2.9+i*.17,8,-.33+.02*math.sin(i*3)),(.15,7,.05),wd)
    for y in(6,8,10.5): 
        for x in(-3.05,-1.45): cyl((x,y,-.4),.07,1.5,wd)
    # overturned boat
    V=[];F=[]
    for j in range(25):
        t_=j/24; ww=.75*math.sin(math.pi*min(1,.12+t_*.88))**.6; 
        for i in range(13): a=math.pi*i/12; V.append((3.0+ww*math.cos(a)*.9+t_*.5,3.0+t_*4.2,-.02+.55*math.sin(a)*(.5+.5*math.sin(math.pi*(.1+.85*t_)))))
    for j in range(24):
        for i in range(12): F.append([j*13+i,j*13+i+1,(j+1)*13+i+1,(j+1)*13+i])
    mkmesh('boat',np.array(V),F,wd); figure((-.15,4.6,-.3),math.pi+.05,coat=(.05,.05,.045),head='side',seed=3,sub=1); figure((.95,5.1,-.42),math.pi-.2,coat=(.045,.05,.04),head='helmet',seed=5,sub=1)
    area((-4,-2,3),(0,5,.8),1.5,40,(.4,.5,.8)); cam((.4,-1.1,1.55),(0,30,3.1),26,6,5)
@scene
def archive():
    start(world=(.006,.007,.009),exp=.7); fl=mat((.09,.085,.075),.2,0,1.2,.35,.05,wet=.1); box((0,14,-.05),(9,40,.1),fl); cb=mat((.075,.085,.07),.42,.35,3,.3,.1); fr=mat((.04,.045,.04),.4,.5); tag=mat((.52,.46,.33),.9); br=mat((.35,.26,.12),.35,1); con=mat((.16,.155,.14),.85,0,1.2,.35,.3)
    box((0,14,3.9),(9,40,.2),con); box((-4.4,14,2),(.2,40,4),con); box((4.4,14,2),(.2,40,4),con); box((0,34,2),(9,.2,4),con)
    # instanced cabinet
    bpy.ops.object.select_all(action='DESELECT'); a=set(bpy.data.objects); box((0,0,1.35),(.62,1.0,2.7),cb)
    for j in range(9):
        for k in range(2): y=-.25+k*.5; z=.18+j*.292; box((.315,y,z),(.02,.47,.27),fr,bev=.006); box((.33,y,z+.05),(.006,.15,.05),tag,bev=0); tube([(.33,y-.05,z-.05),(.355,y-.05,z-.055),(.355,y+.05,z-.055),(.33,y+.05,z-.05)],.006,br)
    col=bpy.data.collections.new('cab')
    for o in set(bpy.data.objects)-a: bpy.context.collection.objects.unlink(o); col.objects.link(o)
    for i in range(30):
        for sx in(-1,1): e=bpy.data.objects.new('i',None); e.instance_type='COLLECTION'; e.instance_collection=col; bpy.context.collection.objects.link(e); e.location=(sx*2.35,2.2+i*1.02,0); e.rotation_euler=(0,0,0 if sx<0 else math.pi)
    ir=mat((.05,.055,.05),.4,.6)
    for y in range(4,33,5): lathe((0,y,3.05),[(.04,.14),(.07,.12),(.27,.0),(.275,-.01)],ir); tube([(0,y,3.18),(0,y,3.9)],.008,ir); ball((0,y,3.08),.05,mat((1,.82,.55),emit=30)); pt((0,y,3.0),85 if y>5 else 60,(1,.76,.47),.06)
    wd=wood((.13,.07,.04),.4,2,'X',.2); box((.15,1.75,.76),(1.7,.8,.05),wd); 
    for sx in(-.62,.92): box((sx,1.75,.37),(.06,.7,.74),wd)
    for i in range(40): paper((-.35,1.78,.79+i*.0022),rot=random.uniform(-.03,.03),lines=i==39)
    paper((.18,1.68,.788),(.25,.36),.06); r=random.Random(1)
    for k in range(26): box((.55+.008*r.uniform(-1,1),1.62+k*.012,.83),(.19,.0015,.085),tag,(-.25,0,0),0)
    box((.55,1.77,.795),(.22,.36,.03),wd); cyl((.95,1.9,.79),.07,.02,br); tube([(.95,1.9,.79),(.95,1.9,1.12)],.008,br); lathe((.95,1.9,1.1),[(.04,.08),(.09,.06),(.13,.0)],mat((.02,.13,.06),.15)); pt((.95,1.88,1.09),14,(1,.66,.32),.025); ball((.95,1.9,1.12),.022,mat((1,.7,.4),emit=20))
    figure((-.55,11,0),math.pi+.1,coat=(.04,.04,.045),head='hat',seed=2,sub=1,skirt=False)
    cam((.02,-.35,1.62),(.02,9,1.28),26,3.0,3.2)
@scene
def steppe():
    start(world=(.2,.22,.26),exp=.0); sky((.30,.34,.40),(.55,.56,.57),.8); sun((math.radians(78),0,math.radians(20)),.9,(1,.88,.72),.1); sn=mat((.68,.73,.80),.7,0,.6,.12,.5,6,.03,.1); hf=lambda X,Y:.22*fbm(X*.6,Y,.35,5,3)+.028*np.sin(X*1.2+5*Y+2*fbm(X,Y,.6,2,1)); terrain(-45,45,-3,120,420,hf,sn,620)
    dm=mat((.05,.045,.04),.8,0,3,.4,.5); snowify(dm,.8)
    for i,(x,y,s,c,hd) in enumerate(((-.7,6.8,1,(.075,.075,.065),'hood'),(.3,8.4,.98,(.06,.065,.055),'helmet'),(-.5,11,1,(.08,.075,.07),'hood'),(.35,14,1,(.06,.06,.055),'helmet'))): figure((x,y,float(hf(np.array(x),np.array(y)))-.08),math.pi+.1*(-1)**i,coat=c,head=hd,seed=i+1,ht=s,sub=1,scarf=(.12,.1,.08))
    src=[collect(o) for o in [o for o in bpy.data.objects if o.name.startswith('fig')]]
    r=random.Random(3); front=((-.7,6.8,.1),(.3,8.4,-.1),(-.5,11,.1),(.35,14,-.1))
    for (x,y,a),(cc,z) in zip(front,src): inst(cc,(x,y,z[2]),math.pi+a)
    for i in range(48): y=17+i*1.9+r.random(); x=1.6*math.sin(y*.16)+r.uniform(-.8,.7); cc,z=src[i%4]; inst(cc,(x,y,z[2]+float(hf(np.array(x),np.array(y)))-float(hf(np.array(front[i%4][0]),np.array(front[i%4][1])))),math.pi+r.uniform(-.2,.2))
    for i in range(9): y=4+i*9; box((3.2,y,1.4),(.12,.12,4),dm,(r.uniform(-.08,.08),r.uniform(-.12,.12),0)); box((3.2,y,3.1),(.9,.07,.07),dm)
    # dead truck
    c=(-4.4,13.5,float(hf(np.array(-4.4),np.array(13.5)))-.75); box((c[0],c[1],c[2]+.95),(1.9,4.6,.7),dm,(0,.04,.3),.1); box((c[0]-.45,c[1]+1.3,c[2]+1.65),(1.8,1.4,.95),dm,(0,.04,.3),.12)
    for i in range(6): tube([(c[0]+.95*math.cos(a)+.35-.0,c[1]-1.6+i*.42,c[2]+1.3+.95*math.sin(a)) for a in np.linspace(0,3.14,14)],.03,dm)
    cam((.1,-.3,1.5),(-.15,14,1.35),30,7,5)
@scene
def dugout():
    start(world=(.004,.005,.007),exp=.5); lg=wood((.11,.08,.055),.85,1.4,'X'); ly=wood((.11,.08,.055),.85,1.4,'Y'); snowify(lg,.25); e=mat((.10,.08,.065),.95,0,2,.5,.8,8,.06); snowify(e,.35)
    box((0,1,-.05),(4,6,.1),e)
    for i in range(11): cyl((0,2.7,.1+i*.21),.105,4,lg,(0,1.5708,0)); cyl((-1.9,1,.1+i*.21),.105,6,ly,(1.5708,0,0)); cyl((1.9,1,.1+i*.21),.105,6,ly,(1.5708,0,0))
    for i in range(26): cyl((0,-2+i*.21,2.3),.105,4,lg,(0,1.5708,0))
    box((0,1.75,.76),(2.3,.8,.05),lg); [box((x,1.75,.37),(.08,.7,.74),lg) for x in(-1.05,1.05)]
    gm=mat((.07,.08,.07),.45,.5,6,.35,.15); bk=mat((.012,.012,.013),.35); br=mat((.45,.34,.15),.3,1); wt=mat((.65,.6,.45),emit=.0)
    def dial(x,y,z,r,g=None): cyl((x,y,z),r,.02,bk,(1.5708,0,0)); cyl((x,y-.011,z),r*.86,.004,g or mat((1,.55,.2),emit=.55),(1.5708,0,0)); [box((x+r*.7*math.cos(q),y-.0145,z+r*.7*math.sin(q)),(.0025,.001,r*.16),bk,(0,1.57-q,0),0) for q in np.linspace(.3,2.84,13)]; box((x+r*.2,y-.015,z+r*.25),(.003,.002,r*1.0),bk,(0,-.7,0),0)
    for x,w in((-.42,.78),(.42,.72)):
        box((x,1.95,1.09),(w,.36,.6),gm,bev=.012); [ball((x+a*(w/2-.03),1.767,1.09+b*.27),.008,br) for a in(-1,1) for b in(-1,1)]
    dial(-.6,1.765,1.22,.085); dial(-.28,1.765,1.22,.06); dial(.42,1.765,1.2,.10,mat((1,.6,.25),emit=.5))
    for x,z,r in((-.68,.98,.035),(-.5,.98,.035),(-.32,.98,.045),(-.14,.98,.028),(.22,.95,.045),(.42,.95,.055),(.62,.95,.045)): cyl((x,1.755,z),r,.04,bk,(1.5708,0,0),24); box((x,1.733,z+r*.6),(.004,.002,r*.6),mat((.6,.6,.55),.6),bev=0)
    for i in range(6): cyl((.14+i*.045,1.765,1.32),.009,.02,br,(1.5708,0,0)); 
    ball((.66,1.765,1.32),.016,mat((1,.05,.02),emit=40)); pt((.66,1.68,1.32),1.2,(1,.08,.03),.02)
    # microphone
    cyl((.05,1.42,.8),.075,.025,bk); tube([(.05,1.42,.8),(.05,1.42,1.0)],.009,br); cyl((.05,1.42,1.08),.05,.045,br,(1.5708,0,0)); cyl((.05,1.394,1.08),.043,.006,mat((.05,.05,.05),.5,.9,400,.8,1,900,.002),(1.5708,0,0)); tube([(.05+.066*math.cos(a),1.42,1.08+.066*math.sin(a)) for a in np.linspace(0,6.28,40)],.004,br,True)
    tube([(.05,1.46,.8),(.2,1.55,.79),(.4,1.6,.79),(.45,1.77,.85)],.006,bk); paper((-.33,1.5,.787),rot=.12); paper((-.42,1.56,.789),rot=-.22); paper((.42,1.5,.787),(.15,.2),-.3); gltf('ChronographWatch',(.27,1.42,.787),H=.05,rot=-.5); candle((-.78,1.5,.785),.09,7); candle((.86,1.55,.785),.05,2.5)
    tube([(-.95+.09*math.cos(a),1.62,.86+.09*math.sin(a)) for a in np.linspace(-.2,3.3,20)],.007,bk); [cyl((-.95+sx*.09,1.62,.84),.035,.03,bk,(0,1.57,0)) for sx in(-1,1)]
    area((-1.4,-1.2,1.9),(0,1.8,.9),.6,10,(.45,.62,1)); cam((.12,-.10,1.33),(-.0,1.9,1.02),29,1.62,2.8)
@scene
def barisal():
    start(world=(.2,.2,.2),exp=.1); sky((.20,.28,.42),(1.0,.62,.36),.85); sun((math.radians(80),0,math.radians(150)),2.2,(1,.62,.32),.03)
    w=mat((.05,.055,.04),.08,0,1,.2,0); t=w.node_tree; L=t.links.new; b=t.nodes['Principled BSDF']; g=N(t,'ShaderNodeNewGeometry'); mp=N(t,'ShaderNodeMapping'); mp.inputs['Scale'].default_value=(.7,2.4,1); L(g.outputs['Position'],mp.inputs[0]); n=N(t,'ShaderNodeTexNoise',_Scale=1.1,_Detail=6.); L(mp.outputs[0],n.inputs['Vector']); bp=N(t,'ShaderNodeBump',_Strength=.25,_Distance=.06); L(n.outputs['Fac'],bp.inputs['Height']); L(bp.outputs[0],b.inputs['Normal']); box((0,70,-.35),(260,150,.1),w,bev=0)
    md=mat((.14,.10,.06),.7,0,1.4,.45,.6,10,.03,wet=.3); hf=lambda X,Y:-.6+.9*np.clip((5.2-Y)/3.5,0,1)+.05*fbm(X,Y,1.2,5,3); terrain(-14,14,-4,9,200,hf,md,120); gr=mat((.05,.10,.025),.9,0,.5,.5,.4); terrain(-140,140,95,125,120,lambda X,Y:-.6+.8*np.clip((Y-97)/5,0,1)+.1*fbm(X,Y,.3,3,1),gr,20)
    lf=mat((.045,.10,.022),.55,0,3,.4,.1); tk=mat((.13,.105,.08),.9,0,5,.4,.7); r=random.Random(9)
    def palm(x,y,z,h,lean):
        tp=(x+lean*h*.25,y,z+h); tube([(x+lean*h*.25*t_**2,y,z+h*t_) for t_ in np.linspace(0,1,12)],.11,tk); V=[];F=[]
        for i in range(17):
            a=r.random()*6.28; el=r.uniform(-.1,1.0); Lf=r.uniform(2.0,2.8); P=[np.array([tp[0]+Lf*t_*math.cos(a)*math.cos(el*.6),tp[1]+Lf*t_*math.sin(a)*math.cos(el*.6),tp[2]+Lf*(math.sin(el)*t_-1.25*t_*t_)]) for t_ in np.linspace(0,1,24)]
            sd=np.array([-math.sin(a),math.cos(a),0])
            for k in range(1,23):
                for sg in(-1,1): l_=.62*math.sin(math.pi*k/24)**.6; q=P[k]; d=P[k+1]-P[k]; e_=q+sg*sd*l_+d*2.2-np.array([0,0,l_*.55]); m_=(q+e_)/2+d*.35; V+=[q,q+d*.45,e_,m_]; i0=len(V)-4; F.append([i0,i0+1,i0+2])
        mkmesh('palm',np.array(V),F,lf,sm=False)
    for x,y,h,l_ in((-5.4,4.6,7.5,.5),(-6.6,3.4,6,-.3),(6.6,4.4,8,-.7),(7.6,3.2,6.4,.3)): palm(x,y,.1,h,l_)
    for i in range(20): palm(-95+i*9.7+r.uniform(-3,3),r.uniform(99,104),0,r.uniform(9,14),r.uniform(-.4,.4))
    bl=[]
    for k in range(6):
        bm_=bmesh.new(); bmesh.ops.create_icosphere(bm_,subdivisions=5,radius=1); q=np.array([v.co for v in bm_.verts]); d=1+.28*fbm(q[:,0]*2+q[:,2]*3,q[:,1]*2+q[:,2],2.2,5,k)+.10*np.random.default_rng(k).random(len(q))
        for v,f_ in zip(bm_.verts,d): v.co=v.co*f_
        o=_add(bm_,(0,0,-60),(0,0,0),lf); bl.append(o)
    for i in range(230):
        o=r.choice(bl).copy(); bpy.context.collection.objects.link(o); s_=r.uniform(1.2,3.4); o.location=(r.uniform(-105,105),r.uniform(97.5,108),r.uniform(.3,2.6)); o.scale=(s_*1.2,s_,s_*r.uniform(.8,1.3)); o.rotation_euler=(0,0,r.random()*6)
    bd=wood((.05,.03,.02),.5,1.3,'X'); V=[];F=[]
    for j in range(41):
        t_=j/40; x=-1+6.4*t_; w_=.62*math.sin(math.pi*min(.985,max(.015,t_)))**.75; up=1.1*(abs(t_-.5)*2)**3.2
        for i in range(13): a=math.pi*i/12; V.append((x,11.5-w_*math.cos(a),-.2+up+.34-.44*math.sin(a)*(1-.4*(abs(t_-.5)*2)**2)))
    for j in range(40):
        for i in range(12): F.append([j*13+i,j*13+i+1,(j+1)*13+i+1,(j+1)*13+i])
    o=mkmesh('naw',np.array(V),F,bd); s_=o.modifiers.new('s','SOLIDIFY'); s_.thickness=.05; V=[];F=[]; mm=wood((.20,.14,.07),.9,3,'X')
    for j in range(16):
        for i in range(15): a=math.pi*i/14; V.append((1.1+2.2*j/15,11.5-.62*math.cos(a),.18+.85*math.sin(a)))
    for j in range(15):
        for i in range(14): F.append([j*15+i,j*15+i+1,(j+1)*15+i+1,(j+1)*15+i])
    mkmesh('hood',np.array(V),F,mm)
    # tea stall bench with radio
    bm=wood((.16,.10,.055),.75,2,'X'); box((.35,2.2,.86),(1.9,.55,.05),bm); [box((x,2.2+sy,.55),(.07,.07,.62),bm) for x in(-.5,1.2) for sy in(-.2,.2)]
    rc=wood((.17,.065,.025),.28,2.4,'X',.7); box((.45,2.25,1.07),(.5,.24,.36),rc,bev=.035); box((.36,2.125,1.08),(.25,.012,.24),fabric((.32,.24,.13),260,.9)); [box((.26+i*.05,2.117,1.08),(.012,.012,.24),rc) for i in range(5)]; cyl((.6,2.125,1.13),.055,.012,mat((1,.68,.3),emit=2.2),(1.5708,0,0)); [cyl((.6+sx*.045,2.12,.985),.02,.03,mat((.05,.03,.02),.3),(1.5708,0,0)) for sx in(-1,1)]; tube([(.65,2.35,1.24),(.9,2.5,2.4),(1.4,2.7,3.6)],.0025,mat((.1,.08,.06),.5,.8))
    [cyl((-.2+i*.13,2.12,.925),.032,.085,mat((.5,.36,.2),.15),v=24) for i in range(3)]
    figure((-.95,2.75,-.02),2.35,'male',(.42,.36,.26),'short',12,.70,skirt=True,skirtlen=.16,arm=30,scarf=(.42,.36,.26),sub=1,boots=False)
    cam((.15,-.35,1.35),(-.05,7,1.18),27,2.7,4)
@scene
def museum():
    start(world=(.004,.005,.007),exp=.4); fl=mat((.05,.05,.052),.14,0,1.5,.2,.02); wl=mat((.055,.058,.063),.85,0,1.4,.2,.08); box((0,4,-.05),(10,14,.1),fl); box((0,6,2),(10,.2,4),wl); box((-4.2,3,2),(.2,8,4),wl); box((4.2,3,2),(.2,8,4),wl); box((0,3,4),(10,10,.1),wl)
    fr=wood((.05,.028,.016),.35,2,'X',.4); x0,z0=.95,1.72; W,H=1.0,1.28; im=bpy.data.images.load('/home/claude/work/r/portrait.png'); m,t,b=nt('ph'); it=N(t,'ShaderNodeTexImage'); it.image=im; t.links.new(it.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=.5
    me=bpy.data.meshes.new('p'); me.from_pydata([(x0-W/2,5.86,z0-H/2),(x0+W/2,5.86,z0-H/2),(x0+W/2,5.86,z0+H/2),(x0-W/2,5.86,z0+H/2)],[],[(0,1,2,3)]); u=me.uv_layers.new(); u.data.foreach_set('uv',[0,0,1,0,1,1,0,1]); o=bpy.data.objects.new('p',me); bpy.context.collection.objects.link(o); me.materials.append(m)
    for sx in(-1,1): box((x0+sx*(W/2+.05),5.84,z0),(.1,.07,H+.2),fr); box((x0,5.84,z0+sx*(H/2+.05)),(W+.2,.07,.1),fr)
    paper((x0+.88,5.88,1.5),(.26,.34),0,mat((.6,.58,.52),.9),False); box((x0+.88,5.885,1.5),(.26,.008,.18),mat((.62,.6,.55),.9)); [box((x0+.88-.03*(i%2),5.879,1.56-i*.02),(.2-.05*(i%3),.002,.005),mat((.03,.03,.03),.9),bev=0) for i in range(7)]
    bk=mat((.03,.031,.034),.4,.3)
    def case(x,y): 
        box((x,y,.46),(.75,.75,.92),bk); g,t,b=nt('gl'); b.inputs['Transmission Weight'].default_value=1; b.inputs['Roughness'].default_value=0; b.inputs['IOR'].default_value=1.1; b.inputs['Base Color'].default_value=(.95,.98,1,1); o=box((x,y,1.2),(.72,.72,.55),g,bev=0); [box((x+a*.36,y+c*.36,1.2),(.012,.012,.56),bk,bev=0) for a in(-1,1) for c in(-1,1)]; area((x,y-.0,3.6),(x,y,1),.18,34,(1,.86,.68))
    case(-1.35,3.0); gltf('ChronographWatch',(-1.35,2.95,.93),H=.17,rot=.35); case(-2.9,4.3); book((-2.9,4.25,.95),(.32,.23,.03),mat((.12,.06,.035),.6),.25); paper((-2.9,4.25,.969),(.29,.2),.25)
    area((x0,3.6,3.7),(x0,5.9,1.65),.3,75,(1,.86,.68)); area((3,-1,3.5),(0,4,.8),2,9,(.45,.62,1)); box((1.9,3.6,.42),(1.5,.4,.06),fr); [box((x,3.6,.2),(.05,.36,.4),bk) for x in(1.3,2.5)]
    figure((.05,3.55,0),math.pi-.22,'female',(.10,.12,.16),'long',4,.86,skirt=True,skirtlen=.30,arm=30,sub=1,scarf=(.25,.09,.04))
    cam((-.75,-.9,1.5),(.25,5.5,1.42),29,5.2,3.4)
if __name__=='__main__':
    for n in sys.argv[1:]:
        try: S[n](); go(n)
        except Exception as e:
            import traceback; traceback.print_exc(); print('FAIL',n,flush=True)
