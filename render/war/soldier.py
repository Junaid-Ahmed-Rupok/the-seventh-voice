from mk import *
BMAP={'root':'hips','spine05':'hips','spine04':'spine','spine03':'spine','spine02':'chest','spine01':'chest','neck01':'chest','neck02':'head','neck03':'head','head':'head'}
for S in 'LR':
    BMAP.update({f'pelvis.{S}':'hips',f'breast.{S}':'chest',f'clavicle.{S}':'chest',f'shoulder01.{S}':'chest',f'upperarm01.{S}':f'armU{S}',f'upperarm02.{S}':f'armU{S}',f'lowerarm01.{S}':f'armL{S}',f'lowerarm02.{S}':f'armL{S}',f'wrist.{S}':f'hand{S}',f'upperleg01.{S}':f'legU{S}',f'upperleg02.{S}':f'legU{S}',f'lowerleg01.{S}':f'legL{S}',f'lowerleg02.{S}':f'legL{S}',f'foot.{S}':f'foot{S}'})
BONES=[('hips',None,'spine05'),('spine','hips','spine04'),('chest','spine','spine02'),('head','chest','neck02')]
for S in 'LR': BONES+=[(f'armU{S}','chest',f'upperarm01.{S}'),(f'armL{S}',f'armU{S}',f'lowerarm01.{S}'),(f'hand{S}',f'armL{S}',f'wrist.{S}'),(f'legU{S}','hips',f'upperleg01.{S}'),(f'legL{S}',f'legU{S}',f'lowerleg01.{S}'),(f'foot{S}',f'legL{S}',f'foot.{S}')]
def weights():
    c=base(); B=c['sk']['bones']; nb=len(c['v']); names=[b[0] for b in BONES]; W=np.zeros((nb,len(names)))
    def res(b):
        while b not in BMAP: b=B[b]['parent']
        return names.index(BMAP[b])
    for b,l in c['w'].items():
        if b not in B: continue
        k=res(b)
        for i,w in l: W[int(i),k]+=w
    W/=np.maximum(W.sum(1),1e-6)[:,None]; return names,W
def build(team,seed,lod):
    reset(); h=Human('male',(0,0,1),[24,31,40][seed%3],fat=[-.2,.0,.1][seed%3],mods={},seed=seed,armdown=0,sub=0); V=h.V.copy(); names,W=weights(); V[:,2]-=h.floor; J={k:v-np.array([0,0,h.floor]) for k,v in h.j.items()}; ec=h.ec-np.array([0,0,h.floor]); u=h.u
    for o in list(bpy.data.objects): bpy.data.objects.remove(o)
    fs=[[q[0]-1 for q in f] for f in h.F['body']]; G=dict(ger=dict(tun=(.33,.35,.30),tr=(.35,.36,.32),lea=(.13,.10,.08),hel=(.27,.29,.27)),sov=dict(tun=(.44,.37,.25),tr=(.38,.34,.23),lea=(.16,.13,.10),hel=(.27,.31,.20)),gerw=dict(tun=(.42,.43,.42),tr=(.40,.41,.38),lea=(.13,.10,.08),hel=(.62,.63,.64)),sovw=dict(tun=(.47,.43,.34),tr=(.45,.41,.32),lea=(.2,.17,.14),hel=(.42,.36,.28)))[team]
    sk=(.70,.52,.42); a=M(); idx=[]
    dom=W.argmax(1); isb=lambda n:[names.index(x) for x in n]
    def region(sel,off,sm,col,var=.05,mt=0):
        keep=[f for f in fs if all(sel(i) for i in f)]
        if sm:
            E=np.array(list({tuple(sorted((f[i],f[(i+1)%len(f)]))) for f in keep for i in range(len(f))})); X=V.copy(); smooth(X,E,len(V),sm)
        else: X=V.copy()
        n=np.zeros_like(V)
        for f in keep:
            q=np.cross(X[f[1]]-X[f[0]],X[f[2]]-X[f[0]])
            for i in f: n[i]+=q
        n/=np.maximum(np.linalg.norm(n,axis=1),1e-9)[:,None]
        wr=.004*np.sin(V[:,2]*62+V[:,0]*25)*np.sin(V[:,1]*38+V[:,2]*21) if sm else 0
        X=X+n*(off+(wr if sm else 0))[:,None] if sm else X+n*off
        used=sorted({i for f in keep for i in f}); m={x:i for i,x in enumerate(used)}; a.add(X[used],[[m[i] for i in f] for f in keep],col,mt,var); idx.extend(W[used].tolist())
    head=isb(['head']); hands=isb(['handL','handR']); leg=isb(['legLL','legLR','footL','footR']); th=isb(['legUL','legUR']); arm=isb(['armUL','armUR','armLL','armLR']); zn=J['neck'][2]-.005; zk=.44; zh=J['pelvis'][2]
    region(lambda i:(V[i,2]>zn-.03 and abs(V[i,0])<.13) or W[i][hands].sum()>.5,0,0,sk)
    region(lambda i:(V[i,2]<zn+.02 and V[i,2]>zh-.10 and W[i][hands].sum()<.6) or (W[i][arm].sum()>.5 and W[i][hands].sum()<.6),.024,10,G['tun'])
    region(lambda i:V[i,2]<zh+.06 and V[i,2]>zk-.10 and W[i][hands+arm].sum()<.3,.018,8,G['tr'])
    region(lambda i:V[i,2]<zk and W[i][hands+arm].sum()<.3,.016,5,G['lea'],mt=1)
    kd=KDTree(13380); bi=sorted({i for f in fs for i in f}); 
    for i in bi: kd.insert(Vector(V[i]),i)
    kd.balance()
    def sync(rigid=None):
        for v in a.V[len(idx):]:
            if rigid: w=np.zeros(len(names)); w[names.index(rigid)]=1; idx.append(w.tolist())
            else: idx.append(W[kd.find(Vector(v))[1]].tolist())
    # skirt of the tunic / coat
    c0=np.array([0,J['pelvis'][1]-.01]); L=.24 if team in('ger','sov') else .42; n=26;k=5; S=[]
    for j in range(k):
        t=j/(k-1); S.append([(c0[0]+(.185+.055*t+.010*math.sin(5*q+j))*math.cos(q),c0[1]+(.148+.055*t+.008*math.sin(4*q))*math.sin(q),zh+.06-L*t) for q in np.linspace(0,2*math.pi,n,endpoint=False)])
    a.loft(S,G['tun'],0,False); 
    lo=len(idx)
    for v in a.V[lo:]:
        t=max(0,min(1,(zh+.06-v[2])/L)); w=np.zeros(len(names)); s=max(0,min(1,.5+v[0]/.16)); w[names.index('hips')]=1-.62*t; w[names.index('legUL')]+=.62*t*s; w[names.index('legUR')]+=.62*t*(1-s); idx.append(w.tolist())
    # belt, pouches, straps, pack
    by=c0[1]; bz=zh+.075; ring=lambda r1,r2,z,h_:[[((r1+dr)*math.cos(q),by+(r2+dr)*math.sin(q),z+dz) for q in np.linspace(0,2*math.pi,24,endpoint=False)] for dz,dr in((-h_,0),(-h_,.008),(h_,.008),(h_,0))]
    a.loft(ring(.190,.152,bz,.022),G['lea'],1,False)
    for sg in(-1,1):
        for q in range(3): 
            if team[:3]=='ger': a.box((sg*(.07+.052*q),by-.160+.018*q,bz-.012),(.046,.036,.062),G['lea'],1,.006,(0,0,sg*.3*q))
        if team[:3]=='sov': a.box((sg*.10,by-.162,bz-.03),(.10,.05,.11),(.36,.33,.23),0,.012)
    a.box((-.15,by+.13,bz-.10),(.17,.09,.19),(.36,.34,.26),0,.03); a.cyl((.14,by+.15,bz-.02),(.14,by+.15,bz-.17),.055,(.30,.28,.22),0,10); sync('hips')
    zc=J['neck'][2]-.27
    if team[:3]=='ger':
        a.cyl((.05,by+.185,zh+.20),(.05,by+.185,zh+.02),.055,(.25,.27,.24),1,10); a.box((-.06,by+.17,zh+.21),(.16,.07,.15),(.38,.37,.28),0,.02)
    else:
        a.loft([[(x*math.cos(q)*1.0,by+.02+(.16+.045*math.cos(p))*math.sin(q),zc+.02+x*0+(.21+.045*math.cos(p))*math.cos(q)*1.02+.0) for q in np.linspace(0,2*math.pi,18,endpoint=False)] for p,x in ((0,.0),)][:0] or [[(.0,0,0)]*3]*2,(.4,.36,.26),0,False) if False else None
        P=[(.17*math.cos(q)-.02,by-.015+.165*math.sin(p_),zc+.03+.23*math.sin(q)) for q,p_ in ((t,0) for t in())]
        a.box((0,by+.17,zc-.02),(.26,.11,.28),(.42,.38,.26),0,.05)
    sync('chest')
    # headgear
    hc=np.array([ec[0],ec[1]+.095,ec[2]+.050]); 
    if team=='sovw': # ushanka
        S=[[(hc[0]+r*math.cos(q),hc[1]+r*1.14*math.sin(q),hc[2]+z) for q in np.linspace(0,2*math.pi,16,endpoint=False)] for z,r in((-.02,.112),(-.02,.128),(.045,.130),(.05,.112),(.105,.098),(.125,.05))]; a.loft(S,G['hel'],0); 
        for sg in(-1,1): a.box((hc[0]+sg*.112,hc[1]+.0,hc[2]-.06),(.035,.11,.12),G['hel'],0,.012)
        a.box((hc[0],hc[1]-.142,hc[2]+.02),(.15,.03,.07),(.36,.30,.22),0,.012)
    else:
        prof=[(.113,.03),(.111,.06),(.104,.085),(.085,.107),(.055,.12),(.015,.127)]; S=[]
        for z,r in ([(-.055,.150),(-.030,.128),(-.012,.121)] if team[:3]=='ger' else [(-.040,.134),(-.020,.125),(-.005,.119)]):
            S.append([(hc[0]+r*math.cos(q),hc[1]+r*1.17*math.sin(q),hc[2]+z+(.028 if team[:3]=='ger' else .012)*max(0,-math.sin(q))) for q in np.linspace(0,2*math.pi,20,endpoint=False)])
        for r,z in[(.120,.02)]+prof: S.append([(hc[0]+r*math.cos(q),hc[1]+r*1.17*math.sin(q),hc[2]+z) for q in np.linspace(0,2*math.pi,20,endpoint=False)])
        a.loft(S,G['hel'],1); a.cyl((hc[0]-.1,ec[1]+.04,ec[2]-.02),(hc[0]-.03,ec[1]+.0,ec[2]-1.12*u),.006,G['lea'],1,5); a.cyl((hc[0]+.1,ec[1]+.04,ec[2]-.02),(hc[0]+.03,ec[1]+.0,ec[2]-1.12*u),.006,G['lea'],1,5)
    sync('head')
    # scarf / collar
    nk=J['neck']; S=[[(nk[0]+(r)*math.cos(q),nk[1]-.005+(r*1.05)*math.sin(q),nk[2]-.02+z-.015*max(0,-math.sin(q))) for q in np.linspace(0,2*math.pi,16,endpoint=False)] for r,z in((.078,-.03),(.098,-.02),(.095,.02),(.074,.035))]; a.loft(S,G['tun'],0,False); sync('chest')
    mats=[mat('cloth',.95),mat('leather',.6)]; o=obj(a,'soldier',mats,aod=.35,ground=-.01,sharp=1.2)
    for i,nm in enumerate(names):
        g=o.vertex_groups.new(name=nm)
    Wt=np.array(idx); 
    for i in range(len(names)):
        g=o.vertex_groups[i]
        for v in np.where(Wt[:,i]>.02)[0]: g.add([int(v)],float(Wt[v,i]),'REPLACE')
    # face paint: eyes, brows darker
    ca=o.data.color_attributes['Col']; 
    for v in o.data.vertices:
        x,y,z=v.co
        if y<ec[1]+.03 and v.index<len(o.data.vertices):
            for sg in(-1,1):
                d=math.hypot((x-sg*.031)/1.6,z-ec[2])
                if d<.010 and abs(x)<.06: ca.data[v.index].color=(.06,.045,.04,1)
                if abs(z-ec[2]-.021)<.0055 and abs(abs(x)-.032)<.02 and y<ec[1]: ca.data[v.index].color=(.05,.035,.025,1)
    d=o.modifiers.new('d','DECIMATE'); d.ratio=lod; bpy.context.view_layer.objects.active=o; bpy.ops.object.modifier_apply(modifier='d')
    ar=bpy.data.armatures.new('rig'); ro=bpy.data.objects.new('rig',ar); bpy.context.collection.objects.link(ro); bpy.context.view_layer.objects.active=ro; bpy.ops.object.mode_set(mode='EDIT'); c=base(); B=c['sk']['bones']
    for nm,pa,src in BONES:
        b=ar.edit_bones.new(nm); p=Vector(J[B[src]['head']]); b.head=p; b.tail=p+Vector((0,0,.08)); b.roll=0
        if pa: b.parent=ar.edit_bones[pa]
    bpy.ops.object.mode_set(mode='OBJECT'); o.parent=ro; m=o.modifiers.new('a','ARMATURE'); m.object=ro
    print({nm:[round(float(x),3) for x in J[B[src]['head']]] for nm,pa,src in BONES} if team=='ger' and lod>.2 else '')
def go():
    for t in('ger','sov','gerw','sovw'):
        for sfx,l in(('',.32),('_far',.085)): build(t,dict(ger=0,sov=1,gerw=2,sovw=1)[t],l); export(t+sfx)
if __name__=='__main__': go()
