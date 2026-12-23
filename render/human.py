import bpy,numpy as np,gzip,json,os,math
from mathutils import Vector,Matrix
from mathutils.bvhtree import BVHTree
D='/home/claude/work/ext/mpfb2/src/mpfb/data/'
MH='/home/claude/work/ext/makehuman/makehuman/data/'
_c={}
def base():
    if 'v' in _c: return _c
    V=[];UV=[];F={};g=None
    for l in open(D+'3dobjs/base.obj'):
        p=l.split()
        if not p: continue
        if p[0]=='v': V.append([float(x) for x in p[1:4]])
        elif p[0]=='vt': UV.append([float(x) for x in p[1:3]])
        elif p[0]=='g': g=p[1]
        elif p[0]=='f': F.setdefault(g,[]).append([[int(q) for q in (x.split('/')[:2])] for x in p[1:]])
    _c['v']=np.array(V);_c['uv']=np.array(UV);_c['f']=F
    _c['sk']=json.load(open(MH+'rigs/default.mhskel')); _c['w']=json.load(open(MH+'rigs/default_weights.mhw'))['weights']
    return _c
def tgt(V,name,w):
    p=D+'targets/'+name+'.target.gz'
    if not os.path.exists(p): print('MISSING',name); return
    for l in gzip.open(p,'rt'):
        if l[0]=='#' or not l.strip(): continue
        a=l.split(); V[int(a[0])]+=w*np.array([float(a[1]),float(a[2]),float(a[3])])
def smooth(vals,edges,n,it):
    for _ in range(it):
        s=np.zeros_like(vals);c=np.zeros(len(vals))
        np.add.at(s,edges[:,0],vals[edges[:,1]]);np.add.at(s,edges[:,1],vals[edges[:,0]])
        np.add.at(c,edges[:,0],1);np.add.at(c,edges[:,1],1)
        m=c>0; vals[m]=.4*vals[m]+.6*(s[m]/c[m][:,None])
    return vals
def conv(v): return np.stack([v[:,0],-v[:,2],v[:,1]],1)/10
def mkmesh(name,V,faces,mat,uv=None,sub=0,sm=True):
    used=sorted({i for f in faces for i in f}); m={o:i for i,o in enumerate(used)}
    me=bpy.data.meshes.new(name); me.from_pydata([tuple(V[i]) for i in used],[],[[m[i] for i in f] for f in faces])
    if uv:
        l=me.uv_layers.new(name='UV'); l.data.foreach_set('uv',np.array(uv,'f4').ravel())
    if sm: me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    o=bpy.data.objects.new(name,me); bpy.context.collection.objects.link(o); me.materials.append(mat); me.update()
    if sub: 
        s=o.modifiers.new('s','SUBSURF'); s.levels=sub; s.render_levels=sub
    return o
def nt(name):
    m=bpy.data.materials.new(name); m.use_nodes=True; return m,m.node_tree,m.node_tree.nodes['Principled BSDF']
def N(t,typ,**k):
    n=t.nodes.new(typ)
    for a,b in k.items():
        if a.startswith('_'): n.inputs[a[1:].replace('_',' ')].default_value=b
        else: setattr(n,a,b)
    return n
def skin(col,age=0,red=.25):
    m,t,b=nt('skin'); L=t.links.new
    tc=N(t,'ShaderNodeTexCoord'); 
    n1=N(t,'ShaderNodeTexNoise',_Scale=14.,_Detail=6.); L(tc.outputs['Object'],n1.inputs['Vector'])
    n2=N(t,'ShaderNodeTexNoise',_Scale=120.,_Detail=4.); L(tc.outputs['Object'],n2.inputs['Vector'])
    c=np.array(col)
    r=N(t,'ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.3; r.color_ramp.elements[1].position=.72
    r.color_ramp.elements[0].color=(*(c*[.74,.60,.55]),1); r.color_ramp.elements[1].color=(*(np.minimum(c*[1.08,1.05,1.03],1)),1)
    L(n1.outputs['Fac'],r.inputs['Fac'])
    mx=N(t,'ShaderNodeMix',data_type='RGBA'); mx.inputs[0].default_value=.22; mx.blend_type='OVERLAY'
    L(r.outputs[0],mx.inputs[6]); L(n2.outputs['Color'],mx.inputs[7])
    im=N(t,'ShaderNodeTexImage'); im.image=bpy.data.images.load(D+'textures/mpfb_lips.jpg',check_existing=True); im.image.colorspace_settings.name='Non-Color'
    rr=N(t,'ShaderNodeMix',data_type='RGBA'); rr.inputs[7].default_value=(*(c*[.72,.36,.34]),1)
    rm=N(t,'ShaderNodeMath',operation='MULTIPLY'); rm.inputs[1].default_value=.75; L(im.outputs[0],rm.inputs[0]); L(rm.outputs[0],rr.inputs[0]); L(mx.outputs[2],rr.inputs[6])
    vc=N(t,'ShaderNodeVertexColor',layer_name='flush'); f=N(t,'ShaderNodeMix',data_type='RGBA'); f.inputs[7].default_value=(*(c*[.95,.5,.42]),1)
    fm=N(t,'ShaderNodeMath',operation='MULTIPLY'); fm.inputs[1].default_value=red; L(vc.outputs[0],fm.inputs[0]); L(fm.outputs[0],f.inputs[0]); L(rr.outputs[2],f.inputs[6]); L(f.outputs[2],b.inputs['Base Color'])
    b.inputs['Subsurface Weight'].default_value=.75; b.inputs['Subsurface Radius'].default_value=(1,.32,.16); b.inputs['Subsurface Scale'].default_value=.0045
    b.inputs['Specular IOR Level'].default_value=.42
    ro=N(t,'ShaderNodeMapRange'); ro.inputs['To Min'].default_value=.36; ro.inputs['To Max'].default_value=.62; L(n2.outputs['Fac'],ro.inputs['Value']); L(ro.outputs[0],b.inputs['Roughness'])
    v=N(t,'ShaderNodeTexVoronoi',_Scale=780.); L(tc.outputs['Object'],v.inputs['Vector'])
    n3=N(t,'ShaderNodeTexNoise',_Scale=230.,_Detail=8.); L(tc.outputs['Object'],n3.inputs['Vector'])
    b1=N(t,'ShaderNodeBump',_Strength=.16,_Distance=.0006); L(v.outputs['Distance'],b1.inputs['Height'])
    b2=N(t,'ShaderNodeBump',_Strength=.22+.25*age,_Distance=.0009); L(n3.outputs['Fac'],b2.inputs['Height']); L(b1.outputs[0],b2.inputs['Normal'])
    L(b2.outputs[0],b.inputs['Normal']); return m
def hairmat(col,rough=.32,mel=None):
    m,t,b=nt('hair'); h=t.nodes.new('ShaderNodeBsdfHairPrincipled'); h.parametrization='COLOR'; h.inputs['Color'].default_value=(*col,1); h.inputs['Roughness'].default_value=rough
    h.inputs['Random Roughness'].default_value=.4
    t.links.new(h.outputs[0],t.nodes['Material Output'].inputs[0]); return m
def fabric(col,scale=900,rough=.9,sheen=.35,tw=True,var=.25):
    m,t,b=nt('fab'); L=t.links.new; tc=N(t,'ShaderNodeTexCoord'); c=np.array(col)
    w=N(t,'ShaderNodeTexWave',_Scale=scale/6.3,_Distortion=1.2,_Detail=2.); w.bands_direction='DIAGONAL'; L(tc.outputs['Object'],w.inputs['Vector'])
    n=N(t,'ShaderNodeTexNoise',_Scale=9.,_Detail=8.); L(tc.outputs['Object'],n.inputs['Vector'])
    n2=N(t,'ShaderNodeTexNoise',_Scale=700.,_Detail=3.); L(tc.outputs['Object'],n2.inputs['Vector'])
    r=N(t,'ShaderNodeValToRGB'); r.color_ramp.elements[0].color=(*(c*(1-var)),1); r.color_ramp.elements[1].color=(*(np.minimum(c*(1+var),1)),1); r.color_ramp.elements[0].position=.3; r.color_ramp.elements[1].position=.7; L(n.outputs['Fac'],r.inputs[0])
    mx=N(t,'ShaderNodeMix',data_type='RGBA',blend_type='OVERLAY'); mx.inputs[0].default_value=.35; L(r.outputs[0],mx.inputs[6]); L(n2.outputs['Fac'],mx.inputs[7]); L(mx.outputs[2],b.inputs['Base Color'])
    b.inputs['Roughness'].default_value=rough; b.inputs['Sheen Weight'].default_value=sheen; b.inputs['Sheen Roughness'].default_value=.5
    b1=N(t,'ShaderNodeBump',_Strength=.35 if tw else .1,_Distance=.0008); L(w.outputs['Fac'],b1.inputs['Height'])
    n4=N(t,'ShaderNodeTexNoise',_Scale=16.,_Detail=3.,_Distortion=.6); L(tc.outputs['Object'],n4.inputs['Vector'])
    b2=N(t,'ShaderNodeBump',_Strength=.5,_Distance=.012); L(n4.outputs['Fac'],b2.inputs['Height']); L(b1.outputs[0],b2.inputs['Normal']); L(b2.outputs[0],b.inputs['Normal']); return m
def curves(name,P,rad,mat):
    # P: n x k x 3
    n,k,_=P.shape; hc=bpy.data.hair_curves.new(name); hc.add_curves([k]*n)
    hc.attributes['position'].data.foreach_set('vector',P.astype('f4').ravel())
    r=hc.attributes.get('radius') or hc.attributes.new('radius','FLOAT','POINT')
    prof=np.linspace(1,.15,k)**.6; r.data.foreach_set('value',(rad*np.tile(prof,n)).astype('f4'))
    o=bpy.data.objects.new(name,hc); bpy.context.collection.objects.link(o); hc.materials.append(mat); return o
class Human:
    def __init__(s,sex='male',eth=(0,0,1),age=35,fat=0.,muscle=0.,mods={},skincol=(.72,.5,.38),eye=(.12,.06,.03),flush=.25,seed=0,armdown=38,sub=2,flat=False):
        c=base(); V=c['v'].copy(); s.rng=np.random.default_rng(seed)
        y=1-max(0,min(1,(age-28)/52)); 
        for e,w in zip(('african','asian','caucasian'),eth):
            if w:
                if age<16: 
                    a=(age-1)/15; tgt(V,f'macrodetails/{e}-{sex}-child',w)
                else:
                    tgt(V,f'macrodetails/{e}-{sex}-young',w*y); tgt(V,f'macrodetails/{e}-{sex}-old',w*(1-y))
        for ag,w in ((('child',1.),) if age<16 else (('young',y),('old',1-y))):
            if w: 
                tgt(V,f'macrodetails/universal-{sex}-{ag}-averagemuscle-averageweight',w*(1-abs(fat)))
                if fat: tgt(V,f"macrodetails/universal-{sex}-{ag}-averagemuscle-{'max' if fat>0 else 'min'}weight",w*abs(fat))
        for k,w in mods.items():
            if '/l-' in k: tgt(V,k,w); tgt(V,k.replace('/l-','/r-'),w)
            else: tgt(V,k,w)
        # arms down
        J=c['sk']['joints']; B=c['sk']['bones']; jp=lambda j:V[J[j]].mean(0)
        for side,sg in(('L',1),('R',-1)):
            root='upperarm01.'+side; pv=jp(B[root]['head']); a=math.radians(-armdown)*sg
            desc={root}; ch=True
            while ch:
                ch=False
                for b,d in B.items():
                    if d['parent'] in desc and b not in desc: desc.add(b); ch=True
            W=np.zeros(len(V))
            for b in desc:
                for i,w in c['w'].get(b,[]): W[int(i)]+=w
            W=np.clip(W,0,1); R=np.array([[math.cos(a),-math.sin(a),0],[math.sin(a),math.cos(a),0],[0,0,1]])
            rot=(V-pv)@R.T+pv; V=V*(1-W[:,None])+rot*W[:,None]
        s.j={k:conv(V[v].mean(0)[None])[0] for k,v in J.items()}
        for a,b in dict(neck='neck02',pelvis='spine05',head='head').items(): s.j[a]=s.j[b+'____head']
        for a,b in {'l-hand':'wrist.L','r-hand':'wrist.R','l-ankle':'foot.L','r-ankle':'foot.R'}.items(): s.j[a]=s.j[b+'____head']
        V=conv(V); s.V=V; s.floor=V[:13380,2].min(); F=c['f']; s.F=F
        s.objs=[]; sm=skin(skincol,max(0,(age-40)/40),flush)
        fb=F['body']; s.body=mkmesh('body',V,[[q[0]-1 for q in f] for f in fb],sm,[c['uv'][q[1]-1] for f in fb for q in f],sub)
        s.eyeL=V[[q[0]-1 for f in F['helper-l-eye'] for q in f]].mean(0); s.eyeR=V[[q[0]-1 for f in F['helper-r-eye'] for q in f]].mean(0)
        s.top=V[[q[0]-1 for f in fb for q in f]][:,2].max(); s.ec=(s.eyeL+s.eyeR)/2
        # flush attr
        me=s.body.data; co=np.empty(len(me.vertices)*3); me.vertices.foreach_get('co',co); co=co.reshape(-1,3); s.co=co
        ch=np.zeros(len(co)); u=s.top-s.ec[2]
        for p,r in(((.33*u,-.55*u),.28),((-.33*u,-.55*u),.28),((0,-.47*u),.16),((.66*u,-.3*u),.18),((-.66*u,-.3*u),.18)):
            d=np.hypot(co[:,0]-p[0],co[:,2]-s.ec[2]-p[1])/(r*u); ch+=np.exp(-d*d)*(co[:,2]>s.ec[2]-1.2*u)
        ca=me.color_attributes.new('flush','FLOAT_COLOR','POINT'); ca.data.foreach_set('color',np.repeat(np.clip(ch,0,1),4).astype('f4'))
        # eyes
        for nm,c0 in(('l',s.eyeL),('r',s.eyeR)): s.eye(nm,c0,eye)
        mt,_,bb=nt('teeth'); bb.inputs['Base Color'].default_value=(.75,.68,.55,1); bb.inputs['Roughness'].default_value=.3
        for g in('helper-upper-teeth','helper-lower-teeth'): mkmesh(g,V,[[q[0]-1 for q in f] for f in F[g]],mt,None,1)
        dg=bpy.context.evaluated_depsgraph_get(); 
        s.bvh=BVHTree.FromPolygons([Vector(x) for x in co],[list(p.vertices) for p in me.polygons]); s.u=u
        s.norm=np.empty(len(co)*3); me.vertices.foreach_get('normal',s.norm); s.norm=s.norm.reshape(-1,3)
    def eye(s,nm,c0,col):
        fs=[[q[0]-1 for q in f] for f in s.F[f'helper-{nm}-eye']]; r=np.linalg.norm(s.V[[i for f in fs for i in f]]-c0,axis=1).max()
        m,t,b=nt('eye'); L=t.links.new; g=N(t,'ShaderNodeNewGeometry')
        sb=N(t,'ShaderNodeVectorMath',operation='SUBTRACT'); sb.inputs[1].default_value=c0; L(g.outputs['Position'],sb.inputs[0])
        nr=N(t,'ShaderNodeVectorMath',operation='NORMALIZE'); L(sb.outputs[0],nr.inputs[0]); s.gaze=getattr(s,'gaze',(0,-1,0))
        dt=N(t,'ShaderNodeVectorMath',operation='DOT_PRODUCT'); dt.inputs[1].default_value=s.gaze; L(nr.outputs[0],dt.inputs[0])
        ac=N(t,'ShaderNodeMath',operation='ARCCOSINE'); L(dt.outputs['Value'],ac.inputs[0])
        no=N(t,'ShaderNodeTexNoise',_Scale=90.,_Detail=5.); L(nr.outputs[0],no.inputs['Vector']); ns=N(t,'ShaderNodeMath',operation='MULTIPLY_ADD'); ns.inputs[1].default_value=.05; ns.inputs[2].default_value=-.025; L(no.outputs['Fac'],ns.inputs[0])
        ad=N(t,'ShaderNodeMath',operation='ADD'); L(ac.outputs[0],ad.inputs[0]); L(ns.outputs[0],ad.inputs[1])
        rp=N(t,'ShaderNodeValToRGB'); e=rp.color_ramp.elements; c=np.array(col)
        e[0].position=0; e[0].color=(.002,.002,.002,1); e[1].position=1; e[1].color=(.55,.42,.38,1)
        for p,cc in((.17,(.002,.002,.002)),(.2,c*1.7),(.36,c),(.445,c*.3),(.5,(.62,.57,.53))): x=e.new(p); x.color=(*cc,1)
        L(ad.outputs[0],rp.inputs[0]); L(rp.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=.06; b.inputs['Coat Weight'].default_value=1; b.inputs['Coat Roughness'].default_value=.01; b.inputs['Subsurface Weight'].default_value=.1; b.inputs['Subsurface Scale'].default_value=.002
        bpy.ops.mesh.primitive_uv_sphere_add(segments=48,ring_count=32,radius=r*.985,location=c0); o=bpy.context.object; o.data.materials.append(m); bpy.ops.object.shade_smooth(); s.er=r
    def scalp(s,hl=.62,side=.05,nape=-.95,n=30000):
        # sample points on head polygons in scalp mask. coordinates normalised by u (eye->top)
        me=s.body.data; rng=s.rng; P=[];A=[]
        cx=s.ec[0]; earY=s.j['head'][1] if 'head' in s.j else s.ec[1]+.09
        polys=[p for p in me.polygons if p.center[2]>s.ec[2]-1.3*s.u and abs(p.center[0])<.13]
        pts=[];nn=[];ar=[]
        for p in polys:
            v=[s.co[i] for i in p.vertices]
            for tri in ((0,1,2),(0,2,3))[:len(v)-2]:
                a,b,c=(v[i] for i in tri); area=np.linalg.norm(np.cross(b-a,c-a))/2; ar.append(area); pts.append((a,b,c,*(s.norm[p.vertices[i]] for i in tri)))
        ar=np.array(ar); idx=rng.choice(len(ar),n*6,p=ar/ar.sum()); r=rng.random((n*6,2)); fl=r.sum(1)>1; r[fl]=1-r[fl]; T=np.array(pts)[idx]
        a,b=r[:,:1],r[:,1:]; Q=T[:,0]*(1-a-b)+T[:,1]*a+T[:,2]*b; NN=T[:,3]*(1-a-b)+T[:,4]*a+T[:,5]*b; NN/=np.linalg.norm(NN,axis=1)[:,None]
        x=np.abs(Q[:,0]-cx)/s.u; z=(Q[:,2]-s.ec[2])/s.u; front=s.co[(s.co[:,2]>s.ec[2])][:,1].min(); back=s.co[(s.co[:,2]>s.ec[2])][:,1].max(); d=(Q[:,1]-front)/(back-front)
        lim=np.where(d<.3,hl-.06*(x/.6)**2,np.where(d<.52,np.interp(d,[.3,.40,.52],[hl-.1,side+.12,side]),np.interp(d,[.52,.62,1],[side,-.35,nape])))
        lim=lim+rng.normal(0,.035,len(x))
        ok=(z>lim)&~((d>.45)&(d<.62)&(z<.12)&(x>.62)); Q=Q[ok][:n];NN=NN[ok][:n]; s.sd=(front,back); return Q,NN
    def hair(s,col=(.03,.02,.015),style='side',length=.06,n=26000,k=10,rad=.00006,hl=.62,side=.05,nape=-.95,grey=0,vol=1.):
        Q,NN=s.scalp(hl,side,nape,n); n=len(Q); rng=s.rng; front,back=s.sd
        d=((Q[:,1]-front)/(back-front))[:,None]; x=((Q[:,0]-s.ec[0])/s.u)[:,None]; z=((Q[:,2]-s.ec[2])/s.u)[:,None]
        sg=np.sign(x); 
        if style=='side': # parted on one side, combed across and back
            part=.32; t=np.where(x>part,1.,-1.); D=np.concatenate([t*1.1,.75-.2*(d<.25)+0*x,-.25-.6*(np.abs(x)>.55)],1); L=length*np.where(z>.45,1.35,.45+.6*np.clip(z,0,.6))
        elif style=='back': D=np.concatenate([x*.25,1.1+0*x,-.15-.5*(d>.6)],1); L=length*np.where(z>.35,1.3,.5)
        elif style=='short': D=np.concatenate([x*.3,-.3+.8*d,-.4+0*x],1); L=length*np.where(z>.45,1.1,.4)
        elif style=='bun': D=np.concatenate([-(Q[:,:1]-s.ec[0])*6-0*x,1.0+0*x,(-.1-1.2*(z-(.12)))],1); L=length+0*x
        elif style=='long': D=np.concatenate([sg*.6*(z>.4)+.12*sg,.35+0*x,-1.2-.0*x],1); L=length+0*x
        D=D/np.linalg.norm(D,axis=1)[:,None]
        cl=rng.integers(0,260,n); cj=rng.normal(0,.16,(260,3)); D=D+cj[cl]+rng.normal(0,.07,(n,3))
        L=L*rng.uniform(.75,1.1,(n,1))
        P=np.zeros((n,k,3)); p=Q-NN*.0006; P[:,0]=p; nn=NN.copy(); v=NN*.55*vol+D*.6; v/=np.linalg.norm(v,axis=1)[:,None]
        step=L/(k-1); lay=(.0012+.009*vol*rng.random(n)**1.5)
        for i in range(1,k):
            f=i/(k-1); T=D-nn*(D*nn).sum(1)[:,None]*(1. if style!='long' or f<.5 else .3); T/=np.maximum(np.linalg.norm(T,axis=1),1e-6)[:,None]
            v=v*.35+T*.65; v/=np.linalg.norm(v,axis=1)[:,None]; p=p+v*step
            if style=='long': D=D*[.85,.8,1]+[0,0,-.15]
            for q in range(n):
                hit=s.bvh.find_nearest(p[q])
                if hit[0] is None: continue
                h=np.array(hit[0]); m=np.array(hit[1]); dd=np.dot(p[q]-h,m); nn[q]=m; tg=lay[q]*min(1,2.2*f)+.0004
                if style=='long' and f>.45:
                    if dd<tg: p[q]=p[q]+m*(tg-dd)
                else: p[q]=p[q]+m*(tg-dd)*(1. if dd<tg else .75)
            P[:,i]=p
        w=np.linspace(0,1,k)[None,:,None]; P+=rng.normal(0,.0011,(n,1,3))*w**2+np.sin(w*9+rng.random((n,1,1))*6)*.0007*w
        g=rng.random(n)<grey; mat=hairmat(col)
        if (~g).any(): curves('hair',P[~g],rad,mat)
        if g.any(): curves('hairg',P[g],rad,hairmat((.62,.6,.57)))
        if style=='bun':
            c=np.array([s.ec[0],back+.012,s.ec[2]+.05*s.u]); m=5000; t=rng.random((m,1))*6.28; ph=rng.random((m,1))*6.28; w=np.linspace(0,1,14)[None,:]*4.
            R=.032*vol; rr=.018*np.sqrt(rng.random((m,1)))+.002; th=t+w; 
            B=np.stack([c[0]+(R*.6+rr*np.cos(ph+w*.7))*np.cos(th),c[1]+rr*np.sin(ph+w*.7)*1.2,c[2]+(R*.6+rr*np.cos(ph+w*.7))*np.sin(th)],2); curves('bun',B,rad,mat)
    def surf(s,x,z,off=0.):
        h=s.bvh.ray_cast(Vector((x,-2,z)),Vector((0,1,0)))
        if h[0] is None: return None
        return np.array(h[0])+np.array(h[1])*off,np.array(h[1])
    def brows(s,col=(.03,.02,.015),thick=1.,n=520,up=.0,grey=0):
        rng=s.rng; P=[]
        for e,sg in((s.eyeL,1),(s.eyeR,-1)):
            for _ in range(n):
                t=rng.random(); x=e[0]+sg*(-.019+.043*t); z=e[2]+.0185+up+.0055*math.sin(t*2.5)-.004*max(0,t-.7)*3+rng.normal(0,.0016*thick*(1-.55*t)); r=s.surf(x,z)
                if r is None: continue
                q,nn=r; D=np.array([sg*(.35+.9*t),0,.9*(1-t)-.2+.25*rng.normal()]); D-=nn*np.dot(D,nn); D/=np.linalg.norm(D); l=.0085*rng.uniform(.7,1.1)
                w=np.linspace(0,1,5)[:,None]; P.append(q+D*l*w+nn*(.0012*np.sin(w*2.6)+.0002))
        curves('brow',np.array(P),.00006,hairmat(col))
        # lashes
        P=[]
        for e,sg in((s.eyeL,1),(s.eyeR,-1)):
            for up_,cnt in((1,150),(-1,70)):
                for i in range(cnt):
                    a=rng.uniform(-1,1); x=e[0]+a*.0145; 
                    # find lid edge: scan from the eye centre
                    zz=None
                    for k in range(1,26):
                        z=e[2]+up_*k*.0006; r=s.surf(x,z)
                        if r is not None and r[0][1]<e[1]-math.sqrt(max(0,s.er**2-(x-e[0])**2-(z-e[2])**2))-.0002: zz=z;break
                    if zz is None: continue
                    q=r[0]; D=np.array([a*.5,-1,.35*up_]); D/=np.linalg.norm(D); l=(.0085 if up_>0 else .0045)*rng.uniform(.7,1.1); w=np.linspace(0,1,5)[:,None]
                    P.append(q+D*l*w+np.array([0,0,up_*.0035])*w**2)
        if P: curves('lash',np.array(P),.00005,hairmat((.01,.008,.006)))
    def beard(s,col=(.03,.02,.015),n=9000,l=.0012,grey=0,must=False,full=False):
        rng=s.rng; u=s.u; P=[]; c=0
        while len(P)<n and c<n*12:
            c+=1; x=rng.uniform(-.075,.075); z=s.ec[2]-u*rng.uniform(.5,1.35); r=s.surf(x,z)
            if r is None: continue
            q,nn=r; X=abs(x)/u; Z=(s.ec[2]-z)/u
            up=(.60<Z<.735 and X<.27); lip=(.73<Z<.90 and X<.23); jaw=(Z>.86+.0*X or (X>.42 and Z>.55+1.2*max(0,.62-X)))
            if lip: continue
            if must and not up: continue
            if not(up or jaw): continue
            if rng.random()<.3 and not must: continue
            D=nn*(.6 if not must else .35)+np.array([np.sign(x)*(.2 if not must else 1.0),0,-.9]); D/=np.linalg.norm(D); w=np.linspace(0,1,4)[:,None]; ll=l*rng.uniform(.5,1.2)
            P.append(q+D*ll*w+nn*.0002)
        P=np.array(P); g=rng.random(len(P))<grey
        if (~g).any(): curves('beard',P[~g],.00005,hairmat(col))
        if g.any(): curves('beardg',P[g],.00006,hairmat((.6,.58,.55)))
    # garments
    def garment(s,mat,off=.012,neck=.0,bottom=.75,sm=22,sleeves=True,thick=.003):
        V=s.V.copy(); fs=[[q[0]-1 for q in f] for f in s.F['body']]; nz=s.j['neck'][2] if 'neck' in s.j else s.ec[2]-.17
        zt=s.ec[2]-1.40*s.u+neck; zb=s.floor+bottom
        def ok(i): 
            p=V[i]; return zb<p[2]<zt+.10*min(1,0) or (p[2]>=zt and False)
        keep=[f for f in fs if all(zb<V[i][2] and V[i][2]<zt+.35*max(0,V[i][1]-s.ec[1]-.06) for i in f)]
        hands=s.j.get('l-hand'); 
        if hands is not None: keep=[f for f in keep if all(abs(V[i][0])<abs(hands[0])-.0 or V[i][2]>hands[2]+.03 for i in f)]
        E=np.array(list({tuple(sorted((f[i],f[(i+1)%len(f)]))) for f in keep for i in range(len(f))}))
        W=V.copy(); smooth(W,E,len(V),sm)
        # normals
        nn=np.zeros_like(V)
        for f in keep:
            n=np.cross(W[f[1]]-W[f[0]],W[f[2]]-W[f[0]]); 
            for i in f: nn[i]+=n
        nn/=np.maximum(np.linalg.norm(nn,axis=1),1e-9)[:,None]; W=W+nn*off
        o=mkmesh('garment',W,keep,mat,None,0); so=o.modifiers.new('so','SOLIDIFY'); so.thickness=thick; so.offset=1; ss=o.modifiers.new('s','SUBSURF'); ss.render_levels=2; ss.levels=2
        co=np.empty(len(o.data.vertices)*3); o.data.vertices.foreach_get('co',co); co=co.reshape(-1,3)
        s.gb=BVHTree.FromPolygons([Vector(x) for x in co],[list(p.vertices) for p in o.data.polygons]); s.zt=zt
        import bmesh
        bm=bmesh.new(); bm.from_mesh(s.body.data); used=sorted({i for f in s.F['body'] for i in (q[0]-1 for q in f)}); inv=np.array(used); ks={i for f in keep for i in f}
        lim=zt-.022; dl=[f for f in bm.faces if any(abs(v.co.x)>.085 and v.co.z<s.ec[2]-1.12*s.u for v in f.verts) or all(inv[v.index] in ks and v.co.z<lim+.35*max(0,v.co.y-s.ec[1]-.06) for v in f.verts)]
        bmesh.ops.delete(bm,geom=dl,context='FACES'); bm.to_mesh(s.body.data); bm.free(); return o
    def panel(s,poly,mat,off=.006,thick=.003,res=.006,bvh=None,sub=1):
        poly=np.array(poly); mn=poly.min(0); mx=poly.max(0); from matplotlib.path import Path as MP
        pa=MP(poly); xs=np.arange(mn[0],mx[0]+res,res); zs=np.arange(mn[1],mx[1]+res,res); id={};V=[];F=[]; b=bvh or s.gb
        # boundary-conforming: clamp grid points to polygon
        from shapely.geometry import Polygon,Point
        from shapely.ops import nearest_points
        pg=Polygon(poly)
        for i,x in enumerate(xs):
            for j,z in enumerate(zs):
                p=Point(x,z); 
                if not pg.contains(p):
                    if pg.distance(p)>res*.75: continue
                    q=nearest_points(pg,p)[0]; x2,z2=q.x,q.y
                else: x2,z2=x,z
                h=b.ray_cast(Vector((x2,-2,z2)),Vector((0,1,0)))
                if h[0] is None: h=b.find_nearest(Vector((x2,-.2,z2)))
                y=h[0][1]; id[i,j]=len(V); V.append((x2,y-off,z2))
        for (i,j) in id:
            if all(k in id for k in((i+1,j),(i+1,j+1),(i,j+1))): F.append([id[i,j],id[i+1,j],id[i+1,j+1],id[i,j+1]])
        V=np.array(V); o=mkmesh('panel',V,F,mat,None,0); so=o.modifiers.new('so','SOLIDIFY'); so.thickness=thick; so.offset=0; ss=o.modifiers.new('s','SUBSURF'); ss.render_levels=sub; ss.levels=sub; return o
    def collar(s,mat,h=.035,r0=.066,flare=.012,z=None,gap=.5,tilt=.02,thick=.003,fold=True):
        # stand-and-fall collar around the neck
        nk=s.j['neck'] if 'neck' in s.j else np.array([0,s.ec[1]+.08,s.ec[2]-.16]); z=z if z is not None else s.zt-.012; V=[];F=[];n=48
        prof=[(0,0),(.35*h,.002),(.8*h,.001),(h,.003),(.97*h,.007),(.5*h,.011+flare*.6),(-.15*h,.014+flare)] if fold else [(0,0),(.5*h,0),(h,.002),(h*1.02,.005),(.4*h,.007)]
        for i in range(n+1):
            a=-math.pi/2+gap/2+(2*math.pi-gap)*i/n; fr=max(0,-math.sin(a))
            c=math.cos(a); si=math.sin(a)
            # neck radius by casting from outside
            for (dz,dr) in prof:
                zz=z+dz-tilt*fr+.018*max(0,si); hd=s.bvh.ray_cast(Vector((nk[0]+c*.4,nk[1]+si*.4,zz)),Vector((-c,-si,0)))
                rr=min(.4-hd[3],.105) if hd[0] is not None else r0
                V.append((nk[0]+c*(rr+.004+dr),nk[1]+si*(rr+.004+dr),zz))
        m=len(prof)
        for i in range(n):
            for j in range(m-1): F.append([i*m+j,(i+1)*m+j,(i+1)*m+j+1,i*m+j+1])
        o=mkmesh('collar',np.array(V),F,mat); so=o.modifiers.new('so','SOLIDIFY'); so.thickness=thick; ss=o.modifiers.new('s','SUBSURF'); ss.render_levels=2; return o
def glasses(h,col=(.02,.015,.01),r=.021,round_=True,th=.0011):
    m,t,b=nt('frame'); b.inputs['Base Color'].default_value=(*col,1); b.inputs['Metallic'].default_value=1. if round_ else 0; b.inputs['Roughness'].default_value=.25
    y=min(h.surf(h.eyeL[0],h.eyeL[2]+.018)[0][1],h.surf(0,h.ec[2])[0][1])-.006
    def tube(P,cyc=False):
        cu=bpy.data.curves.new('t','CURVE'); cu.dimensions='3D'; cu.bevel_depth=th; cu.bevel_resolution=4; sp=cu.splines.new('POLY'); sp.points.add(len(P)-1)
        for q,p in zip(sp.points,P): q.co=(*p,1)
        sp.use_cyclic_u=cyc; o=bpy.data.objects.new('t',cu); bpy.context.collection.objects.link(o); cu.materials.append(m)
    for e,sg in((h.eyeL,1),(h.eyeR,-1)):
        w,hh=(r,r) if round_ else (r*1.25,r*.85); n=2 if round_ else 4
        P=[(e[0]+w*np.sign(math.cos(a))*abs(math.cos(a))**(2/n),y+.0,e[2]-.002+hh*np.sign(math.sin(a))*abs(math.sin(a))**(2/n)) for a in np.linspace(0,2*math.pi,64,endpoint=False)]; tube(P,True)
        ex=h.co[(np.abs(h.co[:,2]-e[2])<.01)&(h.co[:,1]<h.ec[1]+.12)][:,0]; ex=np.abs(ex).max()
        tube([(e[0]+sg*w,y,e[2]+.004),(sg*(ex+.004),y+.012,e[2]+.006),(sg*(ex+.003),h.ec[1]+.09,e[2]+.004)])
        gm,gt,gb=nt('lens'); gb.inputs['Transmission Weight'].default_value=1; gb.inputs['Roughness'].default_value=0; gb.inputs['IOR'].default_value=1.02; gb.inputs['Coat Weight'].default_value=.6; gb.inputs['Coat Roughness'].default_value=0
    x=h.eyeL[0]-(r if round_ else r*1.25); tube([(-x,y,h.ec[2]+.003),(-x*.4,y-.003,h.ec[2]+.007),(x*.4,y-.003,h.ec[2]+.007),(x,y,h.ec[2]+.003)])
