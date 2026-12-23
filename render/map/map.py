import json,math,cairocffi as C,numpy as np,random,cv2
def draw(out,lon0,lon1,lat0,lat1,W,H,city=True,arrows='42',seed=1):
    s=C.ImageSurface(C.FORMAT_RGB24,W,H); c=C.Context(s); my=lambda la:math.log(math.tan(math.pi/4+math.radians(la)/2)); y0,y1=my(lat0),my(lat1)
    P=lambda lo,la:((lo-lon0)/(lon1-lon0)*W,(1-(my(la)-y0)/(y1-y0))*H); k=W/2048
    c.set_source_rgb(.63,.70,.68); c.paint(); g=json.load(open('land.json')); fs=g['features'] if 'features' in g else [g]
    c.set_fill_rule(C.FILL_RULE_EVEN_ODD)
    for f in fs:
        ge=f['geometry']; po=ge['coordinates'] if ge['type']=='MultiPolygon' else [ge['coordinates']]
        for poly in po:
            for r in poly:
                a=np.array(r)
                if a[:,0].max()<lon0-3 or a[:,0].min()>lon1+3 or a[:,1].max()<lat0-3 or a[:,1].min()>lat1+3: continue
                for i,q in enumerate(r):
                    x,y=P(q[0],max(-80,min(84,q[1]))); (c.move_to if i==0 else c.line_to)(x,y)
                c.close_path()
    # inland water: the Caspian and Azov come from the data
    c.set_source_rgb(.86,.79,.62); c.fill_preserve(); c.set_source_rgb(.25,.32,.36); c.set_line_width(2.2*k); c.stroke()
    def line(pts,w,col,dash=None,wob=.0):
        r=random.Random(len(pts)); Q=[]
        for (a,b),(d,e) in zip(pts[:-1],pts[1:]):
            for t in np.linspace(0,1,14)[:-1]: Q.append((a+(d-a)*t+wob*math.sin(t*9+a*7)*math.sin(t*3.14),b+(e-b)*t+wob*.7*math.sin(t*11+b*5)*math.sin(t*3.14)))
        Q.append(pts[-1]); c.set_source_rgba(*col); c.set_line_width(w*k); c.set_line_join(C.LINE_JOIN_ROUND); c.set_dash([x*k for x in dash] if dash else [])
        for i,q in enumerate(Q): (c.move_to if i==0 else c.line_to)(*P(*q))
        c.stroke(); c.set_dash([])
    R=(.20,.36,.44,1)
    volga=[(32.5,57.2),(34.3,56.3),(35.9,56.86),(38.8,58.0),(39.9,57.6),(41,57.7),(43.9,56.3),(46,56.1),(49,55.75),(49.3,54.6),(48.4,54.3),(50.1,53.2),(48.6,53.1),(47.9,52.1),(46.0,51.5),(45.4,50.1),(44.6,48.75),(45.9,48.0),(47.2,47.0),(48,46.3),(48.6,45.7)]
    don=[(38.3,54.0),(38.9,52.6),(39.2,51.6),(39.7,50.9),(40.8,49.8),(42.3,49.6),(43.2,49.45),(43.5,48.7),(42.7,48.0),(41.6,47.55),(40.3,47.4),(39.4,47.1)]
    dnep=[(33.0,55.2),(32.0,54.8),(30.4,54.5),(30.3,53.0),(30.6,51.6),(30.55,50.45),(32.1,49.3),(33.4,49.05),(35.1,48.45),(35.1,47.8),(34.4,47.3),(33.4,46.8),(32.3,46.55)]
    donets=[(36.8,50.4),(36.9,49.6),(38.0,48.95),(39.3,48.7),(40.3,48.2),(40.9,47.6)]
    for r,w in((volga,6),(don,4.6),(dnep,5),(donets,2.6),([(28.0,55.6),(26,56.5),(24.1,57)],3),([(28.5,49.2),(29.5,48.3),(30.8,47.6),(32,46.9)],2.6),([(25,48.7),(27.5,48.3),(29.2,47),(30.4,46.2)],2.6),([(43,43.8),(45.5,43.8),(47,43.8)],2.4),([(38.4,45),(40,45.2),(41.9,44.9)],2.4)): line(r,w,R,None,.16)
    for lo in range(int(lon0),int(lon1)+1,5): c.set_source_rgba(.3,.27,.2,.35); c.set_line_width(1*k); c.move_to(*P(lo,lat0)); c.line_to(*P(lo,lat1)); c.stroke()
    for la in range(int(lat0),int(lat1)+1,5): c.move_to(*P(lon0,la)); c.line_to(*P(lon1,la)); c.stroke()
    T=[('Moskau',37.6,55.75,2),('Leningrad',30.3,59.93,2),('Kiew',30.52,50.45,2),('Stalingrad',44.5,48.7,3),('Charkow',36.25,50,1),('Rostow',39.7,47.23,1),('Woronesch',39.2,51.67,1),('Kursk',36.2,51.73,1),('Smolensk',32.05,54.78,1),('Orel',36.07,52.97,0),('Minsk',27.56,53.9,1),('Odessa',30.72,46.48,1),('Sewastopol',33.5,44.6,0),('Saratow',46,51.53,1),('Astrachan',48.04,46.35,1),('Kalatsch',43.5,48.68,0),('Winniza',28.47,49.23,0),('Warschau',21,52.23,1),('Riga',24.1,56.95,1),('Gorki',44,56.3,1),('Kasan',49.1,55.8,1),('Tula',37.6,54.2,0),('Baku',49.87,40.4,1),('Grosny',45.7,43.3,0),('Maikop',40.1,44.6,0),('Dnjepropetrowsk',35.05,48.46,0),('Poltawa',34.55,49.6,0),('Kuibyschew',50.1,53.2,1),('Pensa',45,53.2,0),('Tambow',41.45,52.7,0),('Brest',23.7,52.1,0),('Lemberg',24.03,49.84,1)]
    c.select_font_face('serif')
    for n,lo,la,z in T:
        if not(lon0<lo<lon1 and lat0<la<lat1): continue
        x,y=P(lo,la); r=(3,4.2,5.5,7)[z]*k; c.new_path(); c.set_source_rgb(.13,.10,.08); c.arc(x,y,r,0,7); c.fill(); 
        if z>1: c.set_line_width(1.6*k); c.arc(x,y,r*1.7,0,7); c.stroke()
        c.set_font_size((17,22,31,38)[z]*k); c.move_to(x+r*1.9,y-r*.7); c.show_text(n); c.new_path()
    front=[(30.9,59.75),(31.5,58.5),(31.4,57.6),(32.9,56.8),(33.9,56.0),(34.6,55.2),(34.3,54.0),(35.9,53.3),(37.2,52.3),(38.9,51.75),(39.6,50.9),(40.9,49.7),(42.6,49.5),(43.6,49.3),(44.45,48.85),(44.4,48.4),(44.2,47.6),(44.6,45.6),(45.0,43.7),(43.2,43.3),(39.6,43.95),(37.8,44.7)]
    if arrows: line(front,9,(.62,.10,.06,.92),None,.05); line([(a-.22,b-.02) for a,b in front],5,(.12,.16,.34,.85),(16,9),.05)
    def arrow(p,q,w,col):
        (x0,y0_),(x1,y1_)=P(*p),P(*q); a=math.atan2(y1_-y0_,x1-x0); L=math.hypot(x1-x0,y1_-y0_); c.save(); c.translate(x0,y0_); c.rotate(a); c.set_source_rgba(*col); c.move_to(0,-w*k*.35); c.curve_to(L*.4,-w*k*.9,L*.6,-w*k*.6,L*.82,-w*k*.6); c.line_to(L*.80,-w*k*1.5); c.line_to(L,0); c.line_to(L*.80,w*k*1.5); c.line_to(L*.82,w*k*.6); c.curve_to(L*.6,w*k*.6,L*.4,0,0,w*k*.35); c.close_path(); c.fill(); c.restore()
    if arrows=='42': 
        for a,b in(((38.6,50.2),(43.9,48.8)),((39.8,47.4),(44.0,48.3)),((39.9,47),(44.2,43.6)),((36.6,51.4),(39,51.5))): arrow(a,b,17,(.12,.18,.42,.75))
    s.flush(); a=np.ndarray((H,W,4),'u1',s.get_data())[...,:3].astype('f4')/255; r=np.random.default_rng(seed); N=lambda n:cv2.resize(r.normal(0,1,(n,n*W//H)).astype('f4'),(W,H),interpolation=cv2.INTER_CUBIC)
    a*=(1+.05*N(5)+.03*N(30)+.018*r.normal(0,1,(H,W)))[...,None]; y,x=np.mgrid[0:H,0:W]; e=np.minimum(np.minimum(x,W-x),np.minimum(y,H-y))/(W*.03); a*=(.80+.2*np.clip(e,0,1))[...,None]
    for fx in(.25,.5,.75): d=np.abs(x-W*fx-3*np.sin(y*.01)); a*=(1-.13*np.exp(-(d/(2.2*k))**2)+.05*np.exp(-((d-5*k)/(3*k))**2))[...,None]
    for fy in(.33,.66): d=np.abs(y-H*fy); a*=(1-.12*np.exp(-(d/(2.2*k))**2))[...,None]
    cv2.imwrite(out,(np.clip(a*np.array([.93,.98,1.0]),0,1)*255).astype('u1'))
draw('east.png',17,56,41,61.5,3072,1472); draw('don.png',38.2,48.2,45.2,51.6,3072,2048,seed=4)
