from scenes import *
def logs(x0,x1,y,z0,z1,m,ax='x',r=.13):
    n=int((z1-z0)/(r*1.86))
    for i in range(n+1):
        z=z0+r+i*r*1.86; cyl(((x0+x1)/2,y,z) if ax=='x' else (y,(x0+x1)/2,z),r,abs(x1-x0),m,(0,1.5708,0) if ax=='x' else (1.5708,0,0),18)
UNI=(.052,.057,.047)
def him(l,rot,seed=11): return figure(l,rot,coat=(.075,.066,.052),head='back',seed=seed,skirt=False,sub=1,hc=(.022,.014,.009),arm=40)
@scene
def wolf_yard():
    start(world=(.010,.015,.028),exp=1.0); g=mat((.055,.042,.028),.95,0,1.6,.6,.8,9,.08,.6); hf=lambda X,Y:.10*fbm(X,Y,.5,5,2); terrain(-26,26,-4,46,260,hf,g)
    bk=mat((.075,.052,.038),.95,0,2,.6,1.,14,.05,.6); r=random.Random(4)
    for i in range(80):
        x,y=r.uniform(-17,17),r.uniform(4,40)
        if abs(x-1.2)<5.2 and 9<y<18 or abs(x-.4)<2.2 and y<12: continue
        cyl((x,y,8),r.uniform(.13,.24),17,bk,(r.uniform(-.02,.02),r.uniform(-.02,.02),0),14)
    lg=wood((.13,.085,.05),.8,1.4,'X'); ly=wood((.13,.085,.05),.8,1.4,'Y'); rf=mat((.05,.055,.035),.95,0,3,.6,.7,18,.05)
    logs(-3,-.05,11,0,2.9,lg); logs(1.15,5,11,0,2.9,lg); logs(11,17,-3,0,2.9,ly,'y'); logs(-.05,1.15,11,2.25,2.9,lg); box((1,13.6,3.55),(9.4,7.4,.22),rf,(.0,0,0),.08); box((1,10.2,3.3),(9.4,.1,.35),ly)
    box((.55,11.1,1.1),(1.1,.07,2.2),wood((.085,.045,.025),.6,1.6,'Z')); box((.55,10.7,.07),(1.7,.8,.14),ly)
    w=mat((1,.6,.26),emit=5); box((-1.6,10.92,1.6),(1.0,.05,.85),w,bev=0); box((3.2,10.92,1.6),(1.0,.05,.85),w,bev=0); [window(x,10.86,1.6,1.05,.9,ly,2,2) for x in(-1.6,3.2)]
    pt((.55,10.4,2.55),70,(1,.62,.3),.05); ball((.55,10.45,2.6),.07,mat((1,.7,.4),emit=30)); area((-1.6,10.6,1.6),(-1.6,6,0),.8,24,(1,.6,.28)); area((3.2,10.6,1.6),(3.2,6,0),.8,24,(1,.6,.28))
    figure((-.55,9.9,0),.05,coat=UNI,head='helmet',seed=3,sub=1); figure((1.75,9.9,0),-.05,coat=UNI,head='helmet',seed=5,sub=1); figure((.05,5.1,0),math.pi-.05,coat=(.035,.035,.04),head='hat',seed=6,skirt=True,sub=1)
    area((-1.8,-3.6,.9),(.2,10,1.0),.25,260,(1,.86,.62)); area((-.6,-3.6,.9),(.8,10,1.0),.25,260,(1,.86,.62)); sun((math.radians(50),0,.7),.12,(.5,.65,1),.05)
    cam((-1.2,-1.6,1.45),(.55,10,1.75),32,7.5,4)
@scene
def wolf_hall():
    start(world=(.004,.004,.005),exp=.9); pl=wood((.14,.085,.045),.55,1.5,'Z',.1); fl=wood((.09,.05,.028),.35,1.6,'Y',.25); dr=wood((.10,.05,.026),.4,1.6,'Z',.3); br=mat((.45,.30,.10),.25,1,10,.3,.05); rn=fabric((.12,.018,.016),200,.95,.4)
    box((0,4,-.05),(2.7,14,.1),fl); box((0,4,.006),(1.15,14,.012),rn,bev=0); box((0,4,2.75),(2.7,14,.1),pl)
    for sx in(-1,1):
        for i in range(48): box((sx*1.36,-2.8+i*.29,1.35),(.06,.283,2.7),pl,bev=.008)
        box((sx*1.31,4,.95),(.05,14,.08),dr); box((sx*1.31,4,.08),(.05,14,.16),dr)
        for y in(2.2,5.4): box((sx*1.325,y,1.08),(.05,1.0,2.12),dr); ball((sx*1.27,y+.38,1.05),.03,br)
    box((0,9.2,1.35),(2.7,.1,2.7),pl)
    for sx in(-1,1): box((sx*.445,9.1,1.12),(.86,.09,2.24),dr); [box((sx*.445,9.04,z),(.6,.03,h),dr,bev=.012) for z,h in((.55,.7),(1.55,.95))]; ball((sx*.08,9.0,1.08),.032,br)
    box((0,9.04,1.12),(.014,.02,2.2),mat((1,.72,.4),emit=60),bev=0); box((0,9.0,.012),(1.75,.03,.01),mat((1,.72,.4),emit=40),bev=0); area((0,8.7,.03),(0,6,.0),1.2,10,(1,.7,.4))
    figure((-.98,8.35,0),.5,coat=UNI,head='helmet',seed=3,sub=1); figure((.98,8.35,0),-.5,coat=UNI,head='helmet',seed=5,sub=1)
    for y in(.8,4.4,7.6): lathe((0,y,2.42),[(.02,.16),(.05,.13),(.17,.02),(.175,0)],mat((.02,.13,.06),.2)); ball((0,y,2.42),.035,mat((1,.75,.45),emit=40)); tube([(0,y,2.55),(0,y,2.72)],.007,br); pt((0,y,2.38),20 if y<7 else 26,(1,.68,.38),.03)
    figure((.42,3.0,0),math.pi+.03,coat=(.035,.035,.04),head='hat',seed=6,skirt=True,sub=1)
    cam((-.42,-1.5,1.5),(.03,9,1.28),28,6,4)
def room():
    pl=wood((.13,.08,.045),.6,1.5,'Z',.05); fl=wood((.08,.045,.026),.4,1.6,'Y',.2); fr=wood((.09,.05,.028),.5,1.6,'Z'); oak=wood((.13,.07,.035),.4,1.4,'X',.25)
    box((0,2,-.05),(9,12,.1),fl); box((0,2,3.05),(9,12,.1),pl)
    for i in range(40): box((-4.4,-3.8+i*.3,1.5),(.06,.29,3),pl,bev=.008); box((4.4,-3.8+i*.3,1.5),(.06,.29,3),pl,bev=.008)
    for i in range(6): box((0,-3+i*2,2.9),(9,.22,.22),oak)
    return pl,fl,fr,oak
def bigmap(oak,y=2.6,w=3.6,d=1.9):
    box((0,y,.78),(w,d,.07),oak,bev=.012); [box((sx*(w/2-.16),y+sy*(d/2-.16),.38),(.13,.13,.76),oak) for sx in(-1,1) for sy in(-1,1)]
    terrain(-w/2+.08,w/2-.08,y-d/2+.08,y+d/2-.08,90,lambda X,Y:.822+.0015*fbm(X,Y,3.,3,1),mat((.50,.43,.30),.85,0,2.2,.3,.08,30,.001,.25,col2=(.34,.36,.26)))
    q=random.Random(5); rd=mat((.42,.04,.03),.6); bl=mat((.05,.09,.2),.6); bk=mat((.10,.20,.30),.8)
    rv=lambda t:(.55-.3*t+.2*math.sin(5*t)+.1*math.sin(11*t),y-d/2+.1+(d-.2)*t,.828); tube([rv(t) for t in np.linspace(0,1,90)],.010,bk)
    for i in range(30): x=q.uniform(-1.6,1.6); tube([(x+.06*math.sin(k*.6+i),y-d/2+.1+k*(d-.2)/19,.827) for k in range(20)],.0009,mat((.2,.15,.1),.9))
    for i in range(16): t=q.random(); p=rv(t); box((p[0]-q.uniform(.05,.4),p[1],.835),(.06,.04,.015),bl,(0,0,q.random()),.002); box((p[0]+q.uniform(.05,.4),p[1],.835),(.06,.04,.015),rd,(0,0,q.random()),.002)
    for a,b in(((-1.1,y-.5),(.3,y+.1)),((-1.2,y+.5),(.35,y+.25))): tube([(a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t+.12*math.sin(3.14*t),.829) for t in np.linspace(0,1,16)],.007,bl)
def lamp(x,y,z,e,r=.26):
    ir=mat((.015,.07,.04),.2); lathe((x,y,z),[(.03,.17),(.07,.14),(r,.0),(r+.006,-.012)],ir); tube([(x,y,z+.17),(x,y,3)],.007,mat((.02,.02,.02),.5)); ball((x,y,z+.02),.04,mat((1,.75,.45),emit=45)); pt((x,y,z-.02),e,(1,.68,.36),.04)
@scene
def wolf_room():
    start(world=(.004,.005,.007),exp=1.0); pl,fl,fr,oak=room(); bigmap(oak); lamp(0,2.6,1.85,46,.30)
    for x in(-4,-2.95,2.95,4): box((x,7.4,1.5),(1.05,.1,3),pl)
    box((0,7.4,.35),(4.9,.1,.7),pl); box((0,7.4,2.8),(4.9,.1,.4),pl); box((0,7.62,1.65),(5,.02,2.0),mat((.32,.46,.72),emit=1.1),bev=0)
    bk=mat((.012,.013,.012),.95); r=random.Random(3); [cyl((x,7.55,1.7),r.uniform(.03,.09),2.2,bk) for x in(-2.1,-1.72,-1.1,-.86,.75,1.3,1.42,2.05)]
    window(0,7.3,1.65,4.85,1.95,fr,5,2); area((0,7.2,1.7),(0,2,.6),2.6,70,(.5,.66,1))
    him((.12,5.9,0),math.pi+.06); figure((-2.15,3.5,0),.75,coat=UNI,head='side',seed=3,sub=1,skirt=False); figure((2.25,3.6,0),-.8,coat=(.05,.054,.05),head='side',seed=8,sub=1,skirt=False,hc=(.2,.19,.18)); figure((2.95,4.6,0),-.7,coat=UNI,head='side',seed=12,sub=1,skirt=False)
    [paper((x,y,.836),rot=a) for x,y,a in((-1.35,2.05,.2),(1.3,2.0,-.3),(1.2,3.1,.1))]; tube([(1.0+.035*math.cos(a),2.2+.035*math.sin(a),.85) for a in np.linspace(0,6.28,24)],.004,mat((.02,.02,.02),.3),True)
    box((-3.1,.6,.5),(.6,.6,.09),mat((.05,.02,.014),.4),bev=.03); box((-3.1,.32,.95),(.6,.08,.7),mat((.05,.02,.014),.4),bev=.03)
    cam((-.35,-1.3,1.55),(.08,5,1.28),29,6.2,4)
@scene
def wolf_shadow():
    start(world=(.003,.0035,.005),exp=.95); pl,fl,fr,oak=room(); bigmap(oak,1.1,3.2,1.5); box((0,5.0,1.5),(9,.1,3),pl)
    m=mat((.50,.42,.28),.9,0,1.1,.35,.1,20,.002,.35,col2=(.30,.34,.24)); box((0,4.92,1.62),(4.6,.02,2.2),m,bev=0); q=random.Random(9); bl=mat((.10,.16,.26),.9); rd=mat((.42,.04,.03),.7)
    for i in range(9): x=-2.0+i*.5; tube([(x+.18*math.sin(k*.35+i*1.7),4.905,.6+k*.105) for k in range(20)],.004,bl)
    tube([(.2+.22*math.sin(k*.3),4.90,.58+k*.109) for k in range(20)],.013,rd); tube([(-1.0+.2*math.sin(k*.22+1),4.90,.58+k*.109) for k in range(20)],.010,mat((.03,.03,.05),.7))
    # his shadow on the map of the East: low hard lamp behind him
    him((-.42,3.0,0),math.pi-.25); pt((-1.10,1.33,.99),110,(1,.62,.30),.016); ball((-1.14,1.25,.98),.03,mat((1,.7,.4),emit=60)); cyl((-1.14,1.25,.86),.05,.1,mat((.45,.30,.10),.25,1)); 
    area((3.8,-1,2.4),(1.5,3,1.2),1,10,(.45,.6,1))
    paper((.55,.72,.836),rot=.15); paper((.75,.95,.8375),rot=-.3); gltf('DiffuseTransmissionTeacup',(.1,.75,.828),H=.07)
    cam((.45,-1.2,1.42),(.30,4.9,1.62),36,4.4,4)
if __name__=='__main__':
    for n in sys.argv[1:]:
        try: S[n](); go(n)
        except Exception:
            import traceback; traceback.print_exc(); print('FAIL',n,flush=True)
