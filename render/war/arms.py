from mk import *
ST=(.27,.28,.29); WD=(.36,.20,.10); BK=(.13,.13,.14)
def sec(y,z0,z1,w,n=12,p=2.6): # superellipse cross-section at y
    return [(w*np.sign(math.cos(q))*abs(math.cos(q))**(2/p),y,(z0+z1)/2+(z1-z0)/2*np.sign(math.sin(q))*abs(math.sin(q))**(2/p)) for q in np.linspace(0,2*math.pi,n,endpoint=False)]
mst=lambda:[mat('steel',.36,.85),mat('wood',.52),mat('paint',.7),mat('cloth',.95),mat('skin',.6)]
# all guns: muzzle toward +Y, origin at the grip/trigger, z up. exporter turns +Y into -Z (three.js forward)
def rifle(m,L=.0,wd=WD,mosin=False):
    m.loft([sec(-.40,-.155,-.035,.0205),sec(-.385,-.160,-.030,.0225),sec(-.25,-.125,-.022,.0215),sec(-.12,-.075,-.014,.0195),sec(-.06,-.055,-.006,.0175),sec(-.02,-.052,.004,.0195),sec(.06,-.052,.012,.0225),sec(.16,-.050,.016,.0225),sec(.30,-.040,.018,.0205),sec(.50,-.030,.017,.0175),sec(.60+L,-.022,.016,.0155)],wd,1,var=.10)
    m.box((0,-.401,-.095),(.040,.008,.122),ST,0,.003)
    m.cyl((0,.10,.022),(0,.74+L,.022),.0088,ST,0,12,.0076); m.cyl((0,.08,.022),(0,.17,.022),.0135,ST,0,14,.010); m.cyl((0,-.055,.023),(0,.085,.023),.0140,ST,0,14); m.box((0,.01,.013),(.028,.15,.020),ST,0,.003)
    m.cyl((0,-.115,.026),(0,-.05,.026),.0085,ST,0,12); m.cyl((0,-.135,.026),(0,-.115,.026),.0105,ST,0,12)
    m.cyl((.010,-.052,.024),(.048,-.056,.004),.0042,ST,0,8); m.ball((.052,-.057,.001),.0092,ST,0)
    for q in(.33,.58+L): m.loft([[(x*1.10,q+d,z*1.0+(z+.007)*.10) for x,_,z in sec(0,-.036 if q<.4 else -.024,.031,.0195 if q<.4 else .0165)] for d in(-.007,.007)],ST,0)
    m.box((0,.135,.046),(.014,.05,.010),ST,0,.002); m.box((-.0055,.113,.054),(.004,.006,.010),ST,0,0); m.box((.0055,.113,.054),(.004,.006,.010),ST,0,0)
    m.box((0,.725+L,.034),(.004,.014,.014),ST,0,.001); m.box((0,.725+L,.040),(.0022,.006,.012),ST,0,0)
    m.loft([sec(-.012,-.082,-.076,.0045,8),sec(.036,-.082,-.076,.0045,8)],ST,0); m.box((0,-.014,-.066),(.009,.004,.034),ST,0,.001); m.box((0,.038,-.066),(.009,.004,.034),ST,0,.001); m.box((0,.010,-.064),(.005,.006,.024),ST,0,.001)
    m.box((0,.055,-.053),(.028,.09,.010 if not mosin else .05),ST,0,.003)
def mp40(m):
    m.cyl((0,-.10,.02),(0,.16,.02),.019,BK,0,14); m.cyl((0,.16,.02),(0,.40,.02),.0085,ST,0,12); m.cyl((0,.16,.02),(0,.19,.02),.021,ST,0,14); m.cyl((0,.385,.02),(0,.41,.02),.012,ST,0,12); m.box((0,.03,-.008),(.032,.24,.032),(.10,.07,.05),1,.008); m.loft([sec(-.035,-.115,-.02,.014),sec(.0,-.11,-.012,.015)],(.10,.07,.05),1)
    m.box((0,.135,-.11),(.020,.034,.20),ST,0,.004); m.box((0,.135,-.018),(.032,.055,.03),ST,0,.004); m.box((-.024,.06,.026),(.022,.008,.008),ST,0,.002)
    for z in(.004,-.0): m.cyl((.019,-.09,z-.004),(.019,-.36,-.03),.0045,ST,0,8); m.cyl((-.019,-.09,z-.004),(-.019,-.36,-.03),.0045,ST,0,8)
    m.box((0,-.365,-.055),(.05,.012,.115),ST,0,.004); m.box((0,.09,.044),(.012,.012,.014),ST,0,.002); m.loft([[(.011*math.cos(q),y,.045+.011*math.sin(q)) for q in np.linspace(0,6.28,12,endpoint=False)] for y in(.385,.397)],ST,0,False); m.box((0,.391,.044),(.0025,.004,.016),ST,0,0); m.box((0,.03,-.055),(.006,.06,.004),ST,0,.001)
def ppsh(m):
    m.loft([sec(-.42,-.13,-.02,.020),sec(-.20,-.09,-.01,.021),sec(-.06,-.055,.0,.017),sec(.02,-.045,.010,.020),sec(.20,-.030,.010,.020)],WD,1); m.cyl((0,-.09,.024),(0,.18,.024),.018,ST,0,12); m.box((0,.32,.02),(.034,.28,.040),ST,0,.008); m.cyl((0,.16,.02),(0,.50,.02),.0075,ST,0,10); m.cyl((0,.075,-.075),(0,.135,-.075),.072,ST,0,22)
def mg(m): # MG 42 on bipod
    m.box((0,.05,.0),(.052,.40,.075),ST,0,.010); m.box((0,.48,.012),(.044,.50,.050),ST,0,.010)
    for y in np.linspace(.28,.68,8):
        for sg in(-1,1): m.box((sg*.0225,y,.012),(.003,.032,.022),(.03,.03,.03),0,.002)
        m.box((0,y,.0375),(.018,.032,.003),(.03,.03,.03),0,.001)
    m.cyl((0,.70,.012),(0,.80,.012),.013,ST,0,12); m.cyl((0,.80,.012),(0,.87,.012),.012,ST,0,14,.024); m.loft([sec(-.16,-.03,.03,.018),sec(-.24,-.045,.028,.018),sec(-.36,-.085,.035,.024),sec(-.38,-.085,.035,.022)],(.12,.09,.07),1); m.loft([sec(-.045,-.135,-.03,.013),sec(-.01,-.13,-.03,.015)],(.12,.09,.07),1); m.box((0,.10,.045),(.056,.17,.022),ST,0,.006)
    m.box((0,.22,.062),(.012,.03,.022),ST,0,.002); m.box((0,.72,.055),(.004,.012,.030),ST,0,.001)
    for sg in(-1,1): m.cyl((sg*.015,.66,-.01),(sg*.14,.70,-.27),.007,ST,0,8); m.box((sg*.143,.70,-.272),(.03,.05,.012),ST,0,.003)
    r=np.random.default_rng(1)
    for i in range(16): # belt
        t=i/15; x=-.035-.13*t; z=.02-.20*t*t-.01; m.cyl((x,.075,z),(x,.150,z),.0055,(.62,.44,.18),0,8); m.cyl((x,.150,z),(x,.172,z),.0045,(.55,.30,.18),0,8,.0015); m.box((x,.095,z-.001),(.013,.028,.009),ST,0,0)
    m.box((-.17,.11,-.27),(.09,.19,.14),(.27,.28,.24),2,.008)
def grenade(m): m.cyl((0,0,-.12),(0,0,.12),.012,(.55,.38,.22),1,10); m.cyl((0,0,.12),(0,0,.20),.035,(.27,.29,.24),2,16); m.cyl((0,0,-.135),(0,0,-.12),.014,ST,0,10)
def hand(m,side,curls,thumb,seed=0,glove=None,sleeve=(.33,.35,.30)):
    h=Human('male',(0,0,1),30,armdown=0,sub=0,seed=seed); V=h.V.copy(); j=h.j; c=base(); B=c['sk']['bones']; w=c['w']; S=side
    for o in list(bpy.data.objects): bpy.data.objects.remove(o)
    P=lambda b,e='head':np.array(j[B[b][e]]); wr=P(f'wrist.{S}'); kn=P(f'finger3-1.{S}'); f=kn-wr; f/=np.linalg.norm(f); s=P(f'finger2-1.{S}')-P(f'finger5-1.{S}'); s-=f*(s@f); s/=np.linalg.norm(s); n=np.cross(f,s)
    el=P(f'lowerarm01.{S}'); pal=P(f'finger3-3.{S}')-kn
    if n@pal<0: n=-n   # n points out of the palm
    desc=lambda b:[x for x in B if x==b or _anc(B,x,b)]
    def rot(b,ang,ax):
        global _anc
        pv=P(b); ds=[x for x in B if anc(B,x,b)]; W=np.zeros(len(V))
        for d in ds:
            for i,q in w.get(d,[]): W[int(i)]+=q
        W=np.clip(W,0,1); R=np.array(Matrix.Rotation(ang,3,Vector(ax))); nonlocal_V=(V-pv)@R.T+pv; V[:]=V*(1-W[:,None])+nonlocal_V*W[:,None]
        for d in ds:
            for e in('head','tail'):
                k=B[d][e]
                if d==b and e=='head': continue
                if k in j: j[k]=R@(np.array(j[k])-pv)+pv
    ax=np.cross(f,n) # rotating f toward n
    for i in(2,3,4,5):
        for k in(1,2,3): rot(f'finger{i}-{k}.{S}',math.radians(curls[i-2][k-1]),ax)
    for k,(a1,a2) in enumerate(thumb): rot(f'finger1-{k+1}.{S}',math.radians(a1),ax); rot(f'finger1-{k+1}.{S}',math.radians(a2),f)
    fs=[[q[0]-1 for q in g] for g in h.F['body']]; W=np.zeros(len(V)); 
    for b in B:
        if anc(B,b,f'wrist.{S}') or anc(B,b,f'lowerarm01.{S}'):
            for i,q in w.get(b,[]): W[int(i)]+=q
    fr=np.stack([s,f,n],1) # local: x=toward index side, y=fingers, z=palm normal
    L=(V-wr)@fr; keep=[g for g in fs if all(W[i]>.6 and L[i,1]>-.05 for i in g)]; used=sorted({i for g in keep for i in g}); mp={x:i for i,x in enumerate(used)}
    b=bmesh.new(); vs=[b.verts.new(L[i]) for i in used]; [b.faces.new([vs[mp[i]] for i in g]) for g in keep]; bmesh.ops.subdivide_edges(b,edges=b.edges[:],cuts=1,use_grid_fill=True,smooth=.6); m.bm(b,glove or (.72,.52,.42),3 if glove else 4,None,.03)
    e=(el-wr)@fr; e=np.array(e); d=e/np.linalg.norm(e); u=np.cross(d,[1,0,0]); u/=np.linalg.norm(u); v=np.cross(d,u); sc=[]
    for t,r in((-.012,.030),(-.022,.044),(.02,.050),(.03,.0465),(.10,.052),(.20,.060),(.34,.070),(.52,.078)):
        q0=d*t; sc.append([tuple(q0+u*(r+.003*math.sin(3*q+t*40))*math.cos(q)+v*(r*.88+.003*math.sin(4*q+t*31))*math.sin(q)) for q in np.linspace(0,6.283,20,endpoint=False)])
    m.loft(sc,sleeve,3,True,.04)
def anc(B,x,b):
    while x:
        if x==b: return True
        x=B[x]['parent']
    return False
def go():
    reset(); hr=M(); hand(hr,'R',[[38,48,28],[62,68,40],[66,70,42],[70,72,44]],[(28,-18),(18,0),(22,0)]); hl=M(); hand(hl,'L',[[42,52,30],[46,55,32],[50,58,34],[54,60,36]],[(12,-25),(8,0),(10,0)]); reset(); ms=mst()
    for nm,fn in(('kar',rifle),('mosin',lambda m:rifle(m,.10,(.40,.24,.12),True)),('mp40',mp40),('ppsh',ppsh),('mg42',mg),('stick',grenade)):
        m=M(); fn(m); obj(m,nm,ms,aod=.10,sharp=.7,aon=48)
    obj(hr,'handR',ms,aod=.08,sharp=2.5); obj(hl,'handL',ms,aod=.08,sharp=2.5); export('arms')
if __name__=='__main__': go()
