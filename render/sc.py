import sys,bpy,math,time,random,bmesh,os; sys.path.insert(0,'/home/claude/work/r')
from human import *; from port import area,cam
OUT='/home/claude/work/out/'; os.makedirs(OUT,exist_ok=True); R=np.random.default_rng(7); random.seed(7)
def start(spp=90,w=1600,h=900,world=(.01,.012,.016),exp=0):
    bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; s.render.engine='CYCLES'; c=s.cycles; c.samples=int(os.environ.get('SPP',spp)); c.use_denoising=True; c.use_adaptive_sampling=True; c.adaptive_threshold=.05; c.max_bounces=5; c.diffuse_bounces=3; c.glossy_bounces=3; c.transmission_bounces=4; c.transparent_max_bounces=8; c.sample_clamp_indirect=4; c.caustics_reflective=False; c.caustics_refractive=False
    k=float(os.environ.get('K',1)); s.render.resolution_x=int(w*k); s.render.resolution_y=int(h*k); s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Medium High Contrast'; s.view_settings.exposure=exp
    s.view_layers[0].use_pass_z=True; wd=bpy.data.worlds.new('w'); s.world=wd; wd.use_nodes=True; bg=wd.node_tree.nodes.get('Background') or wd.node_tree.nodes.new('ShaderNodeBackground'); bg.inputs[0].default_value=(*world,1); 
    out=wd.node_tree.nodes.get('World Output') or wd.node_tree.nodes.new('ShaderNodeOutputWorld'); wd.node_tree.links.new(bg.outputs[0],out.inputs[0]); return s
def sky(top,hor,strength=1.,sun=None):
    t=bpy.context.scene.world.node_tree; L=t.links.new; g=N(t,'ShaderNodeTexCoord'); sp=N(t,'ShaderNodeSeparateXYZ'); L(g.outputs['Generated'],sp.inputs[0])
    n=N(t,'ShaderNodeTexNoise',_Scale=3.,_Detail=8.,_Distortion=.6); mp=N(t,'ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1,1,3.5); L(g.outputs['Generated'],mp.inputs[0]); L(mp.outputs[0],n.inputs['Vector'])
    ad=N(t,'ShaderNodeMath',operation='MULTIPLY_ADD'); ad.inputs[1].default_value=.55; L(n.outputs['Fac'],ad.inputs[0]); ad2=N(t,'ShaderNodeMath',operation='MULTIPLY_ADD'); ad2.inputs[1].default_value=1.5; ad2.inputs[2].default_value=-.25; L(sp.outputs[2],ad2.inputs[0]); L(ad2.outputs[0],ad.inputs[2])
    r=N(t,'ShaderNodeValToRGB'); r.color_ramp.elements[0].color=(*hor,1); r.color_ramp.elements[1].color=(*top,1); r.color_ramp.elements[1].position=.75; L(ad.outputs[0],r.inputs[0]); b=t.nodes['Background']; L(r.outputs[0],b.inputs[0]); b.inputs[1].default_value=strength
def go(name):
    import OpenEXR
    s=bpy.context.scene; t=time.time(); im=s.render.image_settings
    try: im.media_type='MULTI_LAYER_IMAGE'
    except Exception: pass
    im.file_format='OPEN_EXR_MULTILAYER'; s.render.filepath=OUT+name+'.exr'; bpy.ops.render.render(write_still=True)
    try: im.media_type='IMAGE'
    except Exception: pass
    im.file_format='PNG'; bpy.data.images['Render Result'].save_render(OUT+name+'.png',scene=s)
    z=[np.array(c.pixels).squeeze().astype('f4') for p in OpenEXR.File(OUT+name+'.exr').parts for k,c in p.channels.items() if 'Depth' in k][0]; np.save(OUT+name+'_z.npy',z); os.remove(OUT+name+'.exr'); print('RENDER',name,round(time.time()-t),z.min(),np.percentile(z,90),flush=True)
def mat(col,rough=.7,metal=0,scale=3.,var=.35,bump=.4,bs=40.,dist=.01,dirt=.5,emit=0,spec=.5,col2=None,wet=0,detail=8.):
    m,t,b=nt('m'); L=t.links.new
    if emit: b.inputs['Emission Color'].default_value=(*col,1); b.inputs['Emission Strength'].default_value=emit; b.inputs['Base Color'].default_value=(0,0,0,1); return m
    tc=N(t,'ShaderNodeNewGeometry').outputs['Position']; c=np.array(col); c2=np.array(col2) if col2 else c*(1-var)
    n=N(t,'ShaderNodeTexNoise',_Scale=scale,_Detail=detail,_Roughness=.62); L(tc,n.inputs['Vector']); r=N(t,'ShaderNodeValToRGB'); r.color_ramp.elements[0].color=(*c2,1); r.color_ramp.elements[1].color=(*(np.minimum(c*(1+var*.5),1)),1); r.color_ramp.elements[0].position=.36; r.color_ramp.elements[1].position=.64; L(n.outputs['Fac'],r.inputs[0])
    g=N(t,'ShaderNodeTexNoise',_Scale=scale*7,_Detail=6.); L(tc,g.inputs['Vector']); mx=N(t,'ShaderNodeMix',data_type='RGBA',blend_type='MULTIPLY'); mx.inputs[0].default_value=dirt; gr=N(t,'ShaderNodeValToRGB'); gr.color_ramp.elements[0].position=.35; gr.color_ramp.elements[1].position=.6; gr.color_ramp.elements[0].color=(.35,.32,.3,1); L(g.outputs['Fac'],gr.inputs[0]); L(r.outputs[0],mx.inputs[6]); L(gr.outputs[0],mx.inputs[7]); L(mx.outputs[2],b.inputs['Base Color'])
    b.inputs['Metallic'].default_value=metal; b.inputs['Specular IOR Level'].default_value=spec
    mr=N(t,'ShaderNodeMapRange'); mr.inputs['To Min'].default_value=max(.02,rough-.18-wet); mr.inputs['To Max'].default_value=min(1,rough+.15); L(n.outputs['Fac'],mr.inputs[0]); L(mr.outputs[0],b.inputs['Roughness'])
    n2=N(t,'ShaderNodeTexNoise',_Scale=bs,_Detail=9.); L(tc,n2.inputs['Vector']); bp=N(t,'ShaderNodeBump',_Strength=bump,_Distance=dist); L(n2.outputs['Fac'],bp.inputs['Height']); L(bp.outputs[0],b.inputs['Normal']); m['n']=1; return m
def wood(col=(.16,.08,.04),rough=.4,scale=2.,axis='X',gloss=0):
    m=mat(col,rough,0,scale,.5,.25,60,.003,.35); t=m.node_tree; b=t.nodes['Principled BSDF']; L=t.links.new; g=N(t,'ShaderNodeNewGeometry'); mp=N(t,'ShaderNodeMapping'); s={'X':(1,14,14),'Y':(14,1,14),'Z':(14,14,1)}[axis]; mp.inputs['Scale'].default_value=s; L(g.outputs['Position'],mp.inputs[0]); n=N(t,'ShaderNodeTexNoise',_Scale=scale*1.5,_Detail=10.,_Distortion=1.2); L(mp.outputs[0],n.inputs['Vector']); r=N(t,'ShaderNodeValToRGB'); c=np.array(col); r.color_ramp.elements[0].color=(*(c*.42),1); r.color_ramp.elements[1].color=(*(np.minimum(c*1.35,1)),1); r.color_ramp.elements[0].position=.32; r.color_ramp.elements[1].position=.66; L(n.outputs['Fac'],r.inputs[0]); L(r.outputs[0],b.inputs['Base Color']); b.inputs['Coat Weight'].default_value=gloss; b.inputs['Coat Roughness'].default_value=.12; return m
def brick(col=(.30,.10,.06),mort=(.32,.29,.26),sc=1.,plaster=None,amt=.5,axis='xz',snow=0):
    m=mat(col,.88); t=m.node_tree; b=t.nodes['Principled BSDF']; L=t.links.new; g=N(t,'ShaderNodeNewGeometry'); sp=N(t,'ShaderNodeSeparateXYZ'); L(g.outputs['Position'],sp.inputs[0]); ad=N(t,'ShaderNodeMath',operation='ADD'); L(sp.outputs[0],ad.inputs[0]); L(sp.outputs[1],ad.inputs[1]); cb=N(t,'ShaderNodeCombineXYZ'); L(ad.outputs[0],cb.inputs[0]); L(sp.outputs[2],cb.inputs[1])
    k=N(t,'ShaderNodeTexBrick',_Scale=4./sc); k.inputs['Mortar Size'].default_value=.018; k.inputs['Brick Width'].default_value=1.; k.inputs['Row Height'].default_value=.32; k.inputs['Color1'].default_value=(*col,1); k.inputs['Color2'].default_value=(*(np.array(col)*.55),1); k.inputs['Mortar'].default_value=(*mort,1); L(cb.outputs[0],k.inputs['Vector'])
    n=N(t,'ShaderNodeTexNoise',_Scale=.9,_Detail=10.,_Roughness=.68); L(g.outputs['Position'],n.inputs['Vector']); n2=N(t,'ShaderNodeTexNoise',_Scale=5.,_Detail=9.); L(g.outputs['Position'],n2.inputs['Vector'])
    sm=N(t,'ShaderNodeMix',data_type='RGBA',blend_type='MULTIPLY'); sm.inputs[0].default_value=.75; r0=N(t,'ShaderNodeValToRGB'); r0.color_ramp.elements[0].position=.33; r0.color_ramp.elements[0].color=(.18,.16,.15,1); r0.color_ramp.elements[1].position=.62; L(n2.outputs['Fac'],r0.inputs[0]); L(k.outputs['Color'],sm.inputs[6]); L(r0.outputs[0],sm.inputs[7]); last=sm.outputs[2]; hgt=k.outputs['Fac']
    iv=N(t,'ShaderNodeMath',operation='SUBTRACT'); iv.inputs[0].default_value=1; L(k.outputs['Fac'],iv.inputs[1]); H=iv.outputs[0]
    if plaster:
        r=N(t,'ShaderNodeValToRGB'); r.color_ramp.elements[0].position=amt-.012; r.color_ramp.elements[1].position=amt+.012; L(n.outputs['Fac'],r.inputs[0]); pm=N(t,'ShaderNodeMix',data_type='RGBA',blend_type='MULTIPLY'); pm.inputs[0].default_value=.6; pm.inputs[6].default_value=(*plaster,1); L(r0.outputs[0],pm.inputs[7]); mx=N(t,'ShaderNodeMix',data_type='RGBA'); L(r.outputs[0],mx.inputs[0]); L(pm.outputs[2],mx.inputs[6]); L(last,mx.inputs[7]); last=mx.outputs[2]
        hm=N(t,'ShaderNodeMath',operation='MULTIPLY'); L(H,hm.inputs[0]); L(r.outputs[0],hm.inputs[1]); h2=N(t,'ShaderNodeMath',operation='SUBTRACT'); L(hm.outputs[0],h2.inputs[0]); m3=N(t,'ShaderNodeMath',operation='MULTIPLY'); m3.inputs[1].default_value=2.2; L(r.outputs[0],m3.inputs[0]); L(m3.outputs[0],h2.inputs[1]); H=h2.outputs[0]
    L(last,b.inputs['Base Color']); a=N(t,'ShaderNodeMath',operation='MULTIPLY_ADD'); a.inputs[1].default_value=.5; L(n2.outputs['Fac'],a.inputs[0]); L(H,a.inputs[2]); bp=N(t,'ShaderNodeBump',_Strength=.8,_Distance=.02); L(a.outputs[0],bp.inputs['Height']); L(bp.outputs[0],b.inputs['Normal'])
    if snow: snowify(m,snow)
    return m
def snowify(m,amt=.5):
    t=m.node_tree; b=t.nodes['Principled BSDF']; L=t.links.new; g=N(t,'ShaderNodeNewGeometry'); sp=N(t,'ShaderNodeSeparateXYZ'); L(g.outputs['Normal'],sp.inputs[0]); n=N(t,'ShaderNodeTexNoise',_Scale=4.,_Detail=8.); L(g.outputs['Position'],n.inputs['Vector']); a=N(t,'ShaderNodeMath',operation='MULTIPLY_ADD'); a.inputs[1].default_value=.9; L(n.outputs['Fac'],a.inputs[0]); L(sp.outputs[2],a.inputs[2]); r=N(t,'ShaderNodeValToRGB'); r.color_ramp.elements[0].position=min(.98,1-amt*.6); r.color_ramp.elements[1].position=min(1.,1.06-amt*.6); L(a.outputs[0],r.inputs[0]); mx=N(t,'ShaderNodeMix',data_type='RGBA'); mx.inputs[7].default_value=(.78,.83,.9,1); mx.inputs[6].default_value=b.inputs['Base Color'].default_value
    l=[x for x in t.links if x.to_socket==b.inputs['Base Color']]
    if l: L(l[0].from_socket,mx.inputs[6])
    L(r.outputs[0],mx.inputs[0]); L(mx.outputs[2],b.inputs['Base Color']); return m
def obj(o,m): 
    o.data.materials.clear(); o.data.materials.append(m); return o
def _add(bm,l,rot,m,smooth=False,name='o'):
    me=bpy.data.meshes.new(name)
    if smooth: 
        for f in bm.faces: f.smooth=True
    bm.to_mesh(me); bm.free(); me.materials.append(m); o=bpy.data.objects.new(name,me); bpy.context.collection.objects.link(o); o.location=l; o.rotation_euler=rot; return o
def box(l,s,m,rot=(0,0,0),bev=.006):
    bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1); bmesh.ops.scale(bm,vec=s,verts=bm.verts)
    if bev and min(s)>.004: bmesh.ops.bevel(bm,geom=bm.edges[:],offset=min(bev,min(s)*.3),segments=2,profile=.5,affect='EDGES')
    return _add(bm,l,rot,m)
def cyl(l,r,d,m,rot=(0,0,0),v=32,r2=None,bev=0):
    bm=bmesh.new(); bmesh.ops.create_cone(bm,cap_ends=True,segments=v,radius1=r,radius2=r if r2 is None else r2,depth=d)
    for f in bm.faces: f.smooth=len(f.verts)==4
    for e in bm.edges: e.smooth=not any(len(f.verts)>4 for f in e.link_faces)
    return _add(bm,l,rot,m)
def ball(l,r,m,sc=(1,1,1)): 
    bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=28,v_segments=16,radius=r); o=_add(bm,l,(0,0,0),m,True); o.scale=sc; return o
def lathe(l,prof,m,n=40):
    V=[];F=[]; k=len(prof)
    for i in range(n):
        a=6.28318*i/n; V+=[(r*math.cos(a),r*math.sin(a),z) for r,z in prof]
    for i in range(n):
        for j in range(k-1): F.append([i*k+j,((i+1)%n)*k+j,((i+1)%n)*k+j+1,i*k+j+1])
    o=mkmesh('l',np.array(V,float),F,m); o.location=l; return o
def tube(P,r,m,cyc=False):
    cu=bpy.data.curves.new('t','CURVE'); cu.dimensions='3D'; cu.bevel_depth=r; cu.bevel_resolution=3; sp=cu.splines.new('POLY'); sp.points.add(len(P)-1)
    for q,p in zip(sp.points,P): q.co=(*p,1)
    sp.use_cyclic_u=cyc; o=bpy.data.objects.new('t',cu); bpy.context.collection.objects.link(o); cu.materials.append(m); return o
def pt(l,e,col,r=.03): d=bpy.data.lights.new('p','POINT'); d.energy=e; d.color=col; d.shadow_soft_size=r; o=bpy.data.objects.new('p',d); bpy.context.collection.objects.link(o); o.location=l; return o
def sun(rot,e,col,ang=.02): d=bpy.data.lights.new('s','SUN'); d.energy=e; d.color=col; d.angle=ang; o=bpy.data.objects.new('s',d); bpy.context.collection.objects.link(o); o.rotation_euler=rot; return o
def terrain(x0,x1,y0,y1,n,fn,m,ny=None):
    ny=ny or n; X,Y=np.meshgrid(np.linspace(x0,x1,n),np.linspace(y0,y1,ny)); Z=fn(X,Y); V=np.stack([X.ravel(),Y.ravel(),Z.ravel()],1); i=np.arange(n*ny).reshape(ny,n); F=np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1).reshape(-1,4)
    me=bpy.data.meshes.new('t'); me.from_pydata(V.tolist(),[],F.tolist()); me.polygons.foreach_set('use_smooth',[True]*len(F)); o=bpy.data.objects.new('t',me); bpy.context.collection.objects.link(o); me.materials.append(m); return o
def fbm(X,Y,s=1.,o=5,seed=0):
    from numpy import sin,cos; r=np.random.default_rng(seed); z=0; a=1
    for _ in range(o):
        for _ in range(3): th=r.random()*6.28; z=z+a*sin((X*cos(th)+Y*sin(th))*s*r.uniform(.7,1.4)+r.random()*6.28)/3
        s*=2.03;a*=.5
    return z
def rubble(cx,cy,sx,sy,n,mats,smin=.04,smax=.35,fn=None,pile=0,seed=1):
    r=np.random.default_rng(seed); base_=[]
    for k in range(14):
        bpy.ops.mesh.primitive_cube_add(size=1,location=(0,0,-50)); o=bpy.context.object; bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.subdivide_edges(bm,edges=bm.edges,cuts=3,use_grid_fill=True)
        bmesh.ops.bevel(bm,geom=[e for e in bm.edges if e.calc_face_angle(0)>1],offset=.02,segments=1,affect='EDGES')
        for v in bm.verts:
            q=np.array(v.co); q=q+.16*np.array([math.sin(5*q[1]+k),math.sin(6*q[2]+k*2),math.sin(5*q[0]+k*3)])+r.normal(0,.022,3); v.co=q
        bm.to_mesh(o.data); bm.free(); obj(o,mats[k%len(mats)]); base_.append(o)
    for i in range(n):
        x=cx+(r.random()-.5)*sx if not pile else cx+r.normal(0,sx/4); y=cy+(r.random()-.5)*sy if not pile else cy+r.normal(0,sy/4); s=smin+(smax*.62-smin)*r.random()**4; z=(fn(np.array(x),np.array(y)) if fn else 0)+(pile*math.exp(-((x-cx)**2/(sx/3.2)**2+(y-cy)**2/(sy/3.2)**2))*r.random()**.3 if pile else 0)
        o=base_[r.integers(14)].copy(); bpy.context.collection.objects.link(o); o.location=(x,y,float(z)+s*.12); f=r.random(3); o.scale=(s*(1+f[0]),s*(.5+f[1]*.8),s*(.35+f[2]*.6)); o.rotation_euler=r.random(3)*6.28*np.array([.25,.25,1])
def facade(x0,y0,ang,w,floors,m,trim,fh=3.4,bay=2.6,thick=.5,ruin=.5,seed=0,back=True,glass=None,depth=7):
    r=np.random.default_rng(seed); nb=int(w/bay); par=bpy.data.objects.new('fac',None); bpy.context.collection.objects.link(par); H=[]; h=r.uniform(.5,1)
    for i in range(nb*3): h=np.clip(h+r.normal(0,.13),1-ruin,1.05); H.append(h*floors*fh+r.uniform(0,.5))
    def b(x,y,z,sx,sy,sz,mm=m,bv=.012):
        c=H[min(len(H)-1,max(0,int(x/bay*3)))]
        if z-sz/2>c: return
        if z+sz/2>c: t=c-(z-sz/2); z=z-sz/2+t/2; sz=t
        if sz<.05: return
        o=box((x,y,z),(sx,sy,sz),mm,bev=bv); o.parent=par
    ww,wh,sill=1.15,1.95,.85
    for f in range(floors):
        z=f*fh
        for i in range(nb):
            cx=(i+.5)*bay; sd=(bay-ww)/2
            for sg in(-1,1):
                for q in range(4): hz=fh/4; b(cx+sg*(ww/2+sd/2),0,z+(q+.5)*hz,sd,thick,hz,bv=0)
            b(cx,0,z+sill/2,ww,thick,sill,bv=0); b(cx,0,z+(sill+wh+fh)/2,ww,thick,fh-sill-wh,bv=0)
            b(cx,-thick/2-.04,z+sill,ww+.3,.16,.1,trim); b(cx,-thick/2-.05,z+sill+wh+.12,ww+.36,.14,.22,trim)
            if r.random()<.45: 
                b(cx,.05,z+sill+wh/2,.05,.05,wh,trim,.003); b(cx,.05,z+sill+wh*.62,ww,.05,.05,trim,.003)
        b2=[b((i+.5)*bay/3,-thick/2-.06,z+fh-.05,bay/3,.2,.18,trim) for i in range(nb*3)]
        if back:
            for i in range(nb):
                if r.random()>ruin*.8: b((i+.5)*bay,depth/2,z+fh,bay,depth,.22)
                if r.random()<.35: b(i*bay,depth/2,z+fh/2,.2,depth,fh)
    if back:
        for i in range(nb):
            for f in range(floors):
                if r.random()>ruin*.6: b((i+.5)*bay,depth,f*fh+fh/2,bay,.3,fh)
    par.location=(x0,y0,0); par.rotation_euler=(0,0,ang); return par
HELM=[(0,.112),(.03,.110),(.06,.101),(.085,.083),(.103,.055),(.112,.02),(.115,-.015),(.118,-.02)]
def helmet(h,m,o=(0,.012,.006)):
    V=[];F=[];n=48;c=np.array([h.ec[0],h.ec[1]+.095,h.ec[2]+.045])+o; k=len(HELM)+3
    for i in range(n):
        a=6.28318*i/n; f=-math.sin(a); sd=abs(math.cos(a)); 
        fl=.022+.014*max(0,-f)+.012*max(0,f); dr=-.045*(1-max(0,f)**1.5)-.004
        for r,z in HELM: V.append((c[0]+r*math.cos(a)*.98,c[1]+r*math.sin(a)*1.18,c[2]+z*1.05))
        V.append((c[0]+(.119)*math.cos(a)*.98,c[1]+.119*math.sin(a)*1.18,c[2]-.02+dr*.6)); V.append((c[0]+(.121+fl*.5)*math.cos(a)*.98,c[1]+(.121+fl*.5)*math.sin(a)*1.18,c[2]-.022+dr)); V.append((c[0]+(.121+fl)*math.cos(a)*.98,c[1]+(.121+fl)*math.sin(a)*1.18,c[2]-.027+dr))
    for i in range(n):
        for j in range(k-1): F.append([i*k+j,((i+1)%n)*k+j,((i+1)%n)*k+j+1,i*k+j+1])
    V=[c+(np.array(v)-c)*np.array([1.09,1.09,1.02]) for v in V]
    o=mkmesh('helm',np.array(V),F,m); s=o.modifiers.new('s','SOLIDIFY'); s.thickness=.002; s=o.modifiers.new('ss','SUBSURF'); s.render_levels=1; return o
def fedora(h,m,band):
    c=np.array([h.ec[0],h.ec[1]+.09,h.ec[2]+.055]); o=lathe((0,0,0),[(0,.105),(.04,.118),(.075,.115),(.092,.10),(.099,.05),(.103,.0),(.11,-.006),(.15,-.004),(.172,.006),(.173,.008),(.15,-.001),(.104,.004)],m,56); o.scale=(.95,1.14,.92); o.location=c+np.array([0,0,.006]); o.rotation_euler=(.06,0,0)
    q=lathe((0,0,0),[(.1035,.0),(.1045,.002),(.1035,.034),(.101,.036)],band,56); q.scale=(.955,1.145,.92); q.location=c+np.array([0,0,.006]); q.rotation_euler=(.06,0,0)
def wrap(h,m,z=None,h_=.075,r=.075,turns=1,seed=0,front=.02,big=.016):
    # scarf: thick folded ring around the neck
    rg=np.random.default_rng(seed); nk=h.j['neck']; z=z or h.ec[2]-1.42*h.u; n=96;k=26;V=[];F=[]; ph=rg.random(5)*6.28
    for i in range(n):
        a=6.28318*i/n; f=max(0,-math.sin(a)); 
        for j in range(k):
            t=6.28318*j/k; w=.006*math.sin(3*t+2*a+ph[0])+.005*math.sin(5*t-3*a+ph[1])+.003*math.sin(9*t+4*a+ph[2])
            hd=h.bvh.ray_cast(Vector((nk[0]+.5*math.cos(a),nk[1]+.5*math.sin(a),z)),Vector((-math.cos(a),-math.sin(a),0))); r0=min(.5-hd[3],.1) if hd[0] is not None else r
            rr=r0+.012+big+(big+w)*math.cos(t)+front*f*(.6-.4*math.sin(t)); V.append((nk[0]+rr*math.cos(a),nk[1]+rr*math.sin(a),z+(h_/2+w)*math.sin(t)-.02*f+.012*max(0,math.sin(a))+.006*math.sin(2*a+ph[3])))
    for i in range(n):
        for j in range(k): F.append([i*k+j,((i+1)%n)*k+j,((i+1)%n)*k+(j+1)%k,i*k+(j+1)%k])
    o=mkmesh('scarf',np.array(V),F,m); s=o.modifiers.new('ss','SUBSURF'); s.render_levels=1; return o
def hood(h,m,off=.020,front=.36,seed=0,chin=True):
    # headscarf / balaclava: shell of the head with a face opening
    fs=[[q[0]-1 for q in f] for f in h.F['body']]; V=h.V; u=h.u; e=h.ec
    def inn(i): 
        p=V[i]; x=(p[0]-e[0])/u; z=(p[2]-e[2])/u; y=p[1]-e[1]
        if p[2]<e[2]-1.62*u or abs(p[0])>.12: return False
        if y>.075: return True
        return not((x/.60)**2+((z+.28)/(.80+(.0 if chin else .3)))**2<1) and not (y<.03 and z<-.4 and z>-.95 and abs(x)<.5)
    keep=[f for f in fs if all(inn(i) for i in f)]; E=np.array(list({tuple(sorted((f[i],f[(i+1)%len(f)]))) for f in keep for i in range(len(f))})); W=V.copy(); smooth(W,E,len(V),9)
    nn=np.zeros_like(V)
    for f in keep:
        a=np.cross(W[f[1]]-W[f[0]],W[f[2]]-W[f[0]])
        for i in f: nn[i]+=a
    nn/=np.maximum(np.linalg.norm(nn,axis=1),1e-9)[:,None]; r=np.random.default_rng(seed); p=r.random(6)*6.28
    w=.0035*(np.sin(70*V[:,2]+25*V[:,0]+p[0])+.7*np.sin(110*V[:,1]+60*V[:,2]+p[1])); W=W+nn*(off+w)[:,None] if False else W+nn*(off+w[:,None])
    o=mkmesh('hood',W,keep,m); s=o.modifiers.new('so','SOLIDIFY'); s.thickness=.006; s.offset=1; s=o.modifiers.new('ss','SUBSURF'); s.render_levels=2; return o
def figure(loc,rot=0,sex='male',coat=(.05,.05,.045),head='helmet',seed=0,ht=1.,skirt=True,arm=34,scarf=None,hm=None,sub=0,skirtlen=.42,hc=(.02,.015,.01),boots=True):
    """standing figure in a long coat; returns parent empty"""
    before=set(bpy.data.objects); h=Human(sex,(0,0,1),32,mods={},seed=seed,armdown=arm,sub=sub); f=fabric(coat,500,.95,.3); (h.hair(hc,head,.05 if head!='long' else .22,n=9000,k=7,rad=.00014) if head not in('helmet','hat','hood',None) else 0); h.garment(f,.022,sm=16,bottom=.02,thick=.004); z1=h.floor+1.02; z0=h.floor+skirtlen
    c0=np.array([0,h.j['pelvis'][1] if 'pelvis' in h.j else 0]); n=80;k=16;V=[];F=[]; rg=np.random.default_rng(seed); ph=rg.random(4)*6.28
    if skirt:
        for i in range(n):
            a=6.28318*i/n
            for j in range(k):
                t=j/(k-1); w=t*(.018*math.sin(7*a+ph[0])+.012*math.sin(11*a+ph[1]+t)); V.append((c0[0]+(.178+.075*t+w)*math.cos(a),c0[1]+(.140+.085*t+w)*math.sin(a),z1+(z0-z1)*t+.01*math.sin(3*a+ph[2])))
        for i in range(n):
            for j in range(k-1): F.append([i*k+j,((i+1)%n)*k+j,((i+1)%n)*k+j+1,i*k+j+1])
        o=mkmesh('skirt',np.array(V),F,f); s=o.modifiers.new('s','SOLIDIFY'); s.thickness=.006
        tube([(c0[0]+.185*math.cos(a),c0[1]+.15*math.sin(a),z1+.015) for a in np.linspace(0,6.28,40)],.018,mat((.02,.015,.01),.5))
    wrap(h,scarf and fabric(scarf) or f,big=.018,h_=.09)
    if head=='helmet': helmet(h,hm or mat((.055,.06,.05),.55,.3,8,.4,.2,80,.002))
    elif head=='hat': fedora(h,fabric((.03,.03,.032)),fabric((.01,.01,.01)))
    elif head=='hood': hood(h,fabric(np.array(coat)*.8),.022)
    bt=mat((.02,.017,.014),.45)
    for sg in(-1,1) if boots else (): 
        a=h.j['l-ankle' if sg>0 else 'r-ankle'] if 'l-ankle' in h.j else (sg*.1,0,h.floor+.08); cyl((a[0],a[1]+.005,h.floor+.2),.072,.42,bt,r2=.082); ball((a[0],a[1]-.075,h.floor+.045),.062,bt,(.8,1.9,.75))
    e=bpy.data.objects.new('fig',None); bpy.context.collection.objects.link(e)
    for o in set(bpy.data.objects)-before-{e}: o.parent=e
    e.location=(loc[0],loc[1],loc[2]-h.floor*ht); e.scale=(ht,)*3; e.rotation_euler=(0,0,rot); return e
def gltf(name,loc,scale=1,rot=0,H=None):
    d=f'/home/claude/work/ext/gltf/Models/{name}/'; p=d+f'glTF/{name}.gltf'; p=p if os.path.exists(p) else d+f'glTF-Binary/{name}.glb'; b=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=p); new=[o for o in bpy.data.objects if o not in b]; bpy.context.view_layer.update()
    pts=np.array([list(o.matrix_world@Vector(c)) for o in new if o.type=='MESH' for c in o.bound_box]); mn,mx=pts.min(0),pts.max(0); s=(H/(mx[2]-mn[2])) if H else scale; e=bpy.data.objects.new(name,None); bpy.context.collection.objects.link(e)
    for o in new:
        if o.parent is None: o.parent=e
    c=(mn+mx)/2; cr,sr=math.cos(rot),math.sin(rot); e.scale=(s,)*3; e.rotation_euler=(0,0,rot); e.location=(loc[0]-s*(c[0]*cr-c[1]*sr),loc[1]-s*(c[0]*sr+c[1]*cr),loc[2]-s*mn[2]); return e
def paper(l,s=(.21,.297),rot=0,m=None,lines=True,tilt=0,ink=(.05,.045,.05)):
    m=m or mat((.55,.48,.36),.9,0,6,.25,.1,30,.001,.25); box(l,(s[0],s[1],.0012),m,(tilt,0,rot),0)
    if lines:
        im=mat(ink,.9); r=random.Random(int(l[0]*999+l[1]*77)); c,sn=math.cos(rot),math.sin(rot)
        for i in range(int(s[1]/.013)-3):
            y=s[1]/2-.03-i*.013; w=s[0]*.8*r.uniform(.45,1); x=-s[0]*.4+w/2; box((l[0]+x*c-y*sn,l[1]+x*sn+y*c,l[2]+.0009+0),(w,.0026,.0004),im,(0,0,rot),0)
def book(l,s,m,rot=0): box(l,s,m,(0,0,rot),.003); p=mat((.5,.45,.34),.9); box((l[0]+.004*math.cos(rot),l[1]+.004*math.sin(rot),l[2]),(s[0]*.995,s[1]*1.0-.012,s[2]*.8),p,(0,0,rot),0)

def flame(l,w,h,e=30,seed=0,m=[None]):
    m,t,b=nt('fl'); L=t.links.new; o_=t.nodes['Material Output']; tc=N(t,'ShaderNodeTexCoord'); sp=N(t,'ShaderNodeSeparateXYZ'); L(tc.outputs['UV'],sp.inputs[0])
    mp=N(t,'ShaderNodeMapping'); mp.inputs['Scale'].default_value=(2.2*w/h,1.1,1); mp.inputs['Location'].default_value=(seed*3.7,seed*1.3,seed); L(tc.outputs['UV'],mp.inputs[0]); n=N(t,'ShaderNodeTexNoise',_Scale=2.4,_Detail=7.,_Distortion=1.3); L(mp.outputs[0],n.inputs['Vector'])
    # density = noise + (1-y) - |x-.5|*2
    f=lambda op,a,b_: (lambda q:(L(a,q.inputs[0]) if not isinstance(a,(int,float)) else setattr(q.inputs[0],'default_value',a), L(b_,q.inputs[1]) if not isinstance(b_,(int,float)) else setattr(q.inputs[1],'default_value',b_), q.outputs[0])[2])(N(t,'ShaderNodeMath',operation=op))
    x=f('ABSOLUTE',f('SUBTRACT',sp.outputs[0],.5),0); d=f('SUBTRACT',f('ADD',f('MULTIPLY',n.outputs['Fac'],1.7),-.42),f('ADD',f('MULTIPLY',x,1.7),f('MULTIPLY',f('POWER',sp.outputs[1],.9),.85)))
    r=N(t,'ShaderNodeValToRGB'); r.color_ramp.elements[0].color=(.25,.02,.0,1); r.color_ramp.elements[1].color=(1,.62,.22,1); r.color_ramp.elements[1].position=.5; q=r.color_ramp.elements.new(.18); q.color=(1,.17,.02,1); L(d,r.inputs[0]); em=N(t,'ShaderNodeEmission'); L(r.outputs[0],em.inputs[0]); st=f('MULTIPLY',f('MAXIMUM',d,0),e); L(st,em.inputs[1]); tr=N(t,'ShaderNodeBsdfTransparent'); mx=N(t,'ShaderNodeMixShader'); al=N(t,'ShaderNodeMapRange'); al.inputs['From Max'].default_value=.16; L(d,al.inputs[0]); L(al.outputs[0],mx.inputs[0]); L(tr.outputs[0],mx.inputs[1]); L(em.outputs[0],mx.inputs[2]); L(mx.outputs[0],o_.inputs[0])
    me=bpy.data.meshes.new('f'); me.from_pydata([(-w/2,0,0),(w/2,0,0),(w/2,0,h),(-w/2,0,h)],[],[(0,1,2,3)]); u=me.uv_layers.new(); u.data.foreach_set('uv',[0,0,1,0,1,1,0,1]); o=bpy.data.objects.new('f',me); bpy.context.collection.objects.link(o); me.materials.append(m); o.location=l; return o
def collect(e):
    c=bpy.data.collections.new('fc')
    def rec(o):
        for k in list(o.children): rec(k)
        for q in list(o.users_collection): q.objects.unlink(o)
        c.objects.link(o)
    z=tuple(e.location); e.location=(0,0,0); e.rotation_euler=(0,0,0); rec(e); return c,z
def inst(c,l,rot,s=1): o=bpy.data.objects.new('i',None); o.instance_type='COLLECTION'; o.instance_collection=c; bpy.context.collection.objects.link(o); o.location=l; o.rotation_euler=(0,0,rot); o.scale=(s,)*3; return o

def mapmat(file,x0,x1,z0,z1,ax='xy',rough=.85,mul=.75):
    m,t,b=nt('map'); L=t.links.new; g=N(t,'ShaderNodeNewGeometry'); sp=N(t,'ShaderNodeSeparateXYZ'); L(g.outputs['Position'],sp.inputs[0]); cb=N(t,'ShaderNodeCombineXYZ')
    for i,(o,a,c) in enumerate(((0,x0,x1),(1 if ax=='xy' else 2,z0,z1))):
        r=N(t,'ShaderNodeMapRange'); r.inputs['From Min'].default_value=a; r.inputs['From Max'].default_value=c; L(sp.outputs[o],r.inputs[0]); L(r.outputs[0],cb.inputs[i])
    im=N(t,'ShaderNodeTexImage'); im.image=bpy.data.images.load('/home/claude/work/map/'+file); im.extension='EXTEND'; L(cb.outputs[0],im.inputs['Vector']); mx=N(t,'ShaderNodeMix',data_type='RGBA',blend_type='MULTIPLY'); mx.inputs[0].default_value=1; mx.inputs[7].default_value=(mul,mul,mul,1); L(im.outputs[0],mx.inputs[6]); L(mx.outputs[2],b.inputs['Base Color']); b.inputs['Roughness'].default_value=rough; return m
