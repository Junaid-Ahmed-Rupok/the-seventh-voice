"""Turns the path-traced scenes into walkable 3D sets: geometry + baked global illumination + a list of lights, actors and the camera."""
import sys,os,json,time; sys.path.insert(0,'/home/claude/work/r'); sys.argv=[sys.argv[0]]+sys.argv[1:]
import scenes,sc,wolf,cv2,port
from scenes import *
OUT_='/home/claude/work/sets/out/'; os.makedirs(OUT_,exist_ok=True); REC={}
def rec_fig(loc,rot=0,sex='male',coat=None,head='helmet',seed=0,ht=1.,**k): REC['fig'].append(dict(p=[float(x) for x in loc],r=float(rot),sex=sex,head=head,h=ht)); e=bpy.data.objects.new('fig',None); bpy.context.collection.objects.link(e); return e
def rec_cam(loc,to,lens,dof=None,f=2.8): REC['cam']=dict(p=list(loc),t=list(to),lens=lens,dof=dof); return port_cam(loc,to,lens,dof,f)
port_cam=port.cam
def rec_area(loc,to,size,e,col): REC['L'].append(dict(k='area',p=list(loc),t=list(to),s=size,e=e,c=list(col))); return port_area(loc,to,size,e,col)
port_area=port.area; sc_pt=sc.pt; sc_sun=sc.sun
def rec_pt(l,e,col,r=.03): REC['L'].append(dict(k='pt',p=list(l),e=e,c=list(col))); return sc_pt(l,e,col,r)
def rec_sun(rot,e,col,ang=.02): d=Vector((0,0,1)); from mathutils import Euler; d.rotate(Euler(rot)); REC['L'].append(dict(k='sun',d=list(d),e=e,c=list(col))); return sc_sun(rot,e,col,ang)
for m in (scenes,wolf): m.figure=rec_fig; m.cam=rec_cam; m.area=rec_area; m.pt=rec_pt; m.sun=rec_sun
def emis(m):
    if not m or not m.node_tree: return None
    b=m.node_tree.nodes.get('Principled BSDF')
    if b is None: return None
    s=b.inputs['Emission Strength'].default_value; return None if s<=0 or b.inputs['Emission Color'].is_linked else [float(x)*float(s) for x in b.inputs['Emission Color'].default_value[:3]]
def rough(m):
    b=m and m.node_tree and m.node_tree.nodes.get('Principled BSDF'); 
    if not b: return .9
    l=[x for x in m.node_tree.links if x.to_socket==b.inputs['Roughness']]
    if l and l[0].from_node.type=='MAP_RANGE': n=l[0].from_node; r=(n.inputs['To Min'].default_value+n.inputs['To Max'].default_value)/2
    else: r=b.inputs['Roughness'].default_value
    return float(max(.12,r-.25*b.inputs['Coat Weight'].default_value))
def make(name,size=4096,lsize=2048,spp=64,hook=None):
    global REC; REC=dict(fig=[],L=[],cam=None); t0=time.time(); random.seed(7); S=scenes.S; S[name](); s=bpy.context.scene; dg=bpy.context.evaluated_depsgraph_get(); exp=s.view_settings.exposure; cp=np.array(REC['cam']['p']); ct=np.array(REC['cam']['t']); fw=(ct-cp)/np.linalg.norm(ct-cp)
    # flatten everything to plain meshes
    P=[];new=[]
    for it in dg.object_instances:
        o=it.object
        if o.type not in('MESH','CURVE'): continue
        if it.matrix_world.translation.z<-20: continue
        m0=o.original.data.materials[0] if len(o.original.data.materials) else None
        if m0 and m0.node_tree and any(n.type=='EMISSION' for n in m0.node_tree.nodes) and not m0.node_tree.nodes.get('BK') and any(n.type=='BSDF_TRANSPARENT' for n in m0.node_tree.nodes):
            q=[it.matrix_world@Vector(c) for c in o.bound_box]; REC.setdefault('fire',[]).append([sum(v.x for v in q)/8,min(v.z for v in q),-sum(v.y for v in q)/8,max(v.x for v in q)-min(v.x for v in q),max(v.z for v in q)-min(v.z for v in q)]); continue
        me=bpy.data.meshes.new_from_object(o); me.transform(it.matrix_world); mats=[m for m in (o.original.data.materials if o.original.data.materials else [])]
        if not len(me.polygons): bpy.data.meshes.remove(me); continue
        P.append((me,mats))
    for o in list(bpy.data.objects):
        if o.type in('MESH','CURVE','EMPTY'): bpy.data.objects.remove(o)
    E=[];B=[]
    for me,mats in P:
        m=mats[0] if mats else None; ob=bpy.data.objects.new('m',me); bpy.context.collection.objects.link(ob); e=emis(m); 
        if not me.materials and m: me.materials.append(m)
        if e: ob['e']=e; E.append(ob); continue
        bm=bmesh.new(); bm.from_mesh(me); op=any(len(x.link_faces)==1 for x in bm.edges) and len(bm.faces)>2
        if op: # open sheets (vaults, curtains, paper): turn them towards the lens
            v_=0
            for f_ in bm.faces: v_+=(1 if (Vector(cp)-f_.calc_center_median()).dot(f_.normal)>0 else -1)*f_.calc_area()
            if v_<0: bmesh.ops.reverse_faces(bm,faces=bm.faces[:]); bm.to_mesh(me)
        bm.free()
        n=np.empty(len(me.vertices)*3,'f4'); me.vertices.foreach_get('co',n); c=n.reshape(-1,3); d=c-cp; al=d@fw; dist=float(np.linalg.norm(d,axis=1).min()); vis=al.max()>.1; w=np.clip(3.2/max(dist,.6),.16,2.2)*(1 if vis else .3); w=min(3.0,w*5) if m and m.name.startswith('map') else w; ob['w']=float(w); ob['np']=len(me.polygons); a=me.attributes.new('rgh','FLOAT','FACE'); a.data.foreach_set('value',[rough(m)]*len(me.polygons)); a=me.attributes.new('wt','FLOAT','FACE'); a.data.foreach_set('value',[float(w)]*len(me.polygons)); 
        if me.uv_layers: 
            nm=(me.uv_layers.active or me.uv_layers[0]).name
            for l in [l.name for l in me.uv_layers]:
                if l!=nm: me.uv_layers.remove(me.uv_layers[l])
            me.uv_layers[0].name='src'
        else: me.uv_layers.new(name='src')
        for mm in me.materials:
            if mm and mm.node_tree:
                for q in mm.node_tree.nodes:
                    if q.type=='TEX_IMAGE' and not q.inputs['Vector'].is_linked: u=mm.node_tree.nodes.new('ShaderNodeUVMap'); u.uv_map='src'; mm.node_tree.links.new(u.outputs[0],q.inputs['Vector'])
        B.append(ob)
    tot=sum(o['np'] for o in B)
    if tot>170000:
        for o in sorted(B,key=lambda o:-o['np'])[:200]:
            if o['np']>1500: d=o.modifiers.new('d','DECIMATE'); d.ratio=max(.08,min(1,150000/tot)); bpy.context.view_layer.objects.active=o; bpy.ops.object.modifier_apply(modifier='d')
    bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in B]; bpy.context.view_layer.objects.active=B[0]; bpy.ops.object.join(); o=bpy.context.view_layer.objects.active; o.name='set'; me=o.data; print(name,'polys',tot,'->',len(me.polygons),'emit',len(E),'t',round(time.time()-t0),flush=True)
    # drop faces no camera inside the set can ever see
    pts=[cp]+[cp+(ct-cp)*t for t in(.25,.5,.75)]+[np.array(f['p'])+np.array(v) for f in REC['fig'] for v in((0,0,1.6),(1.1,0,1.5),(-1.1,0,1.5),(0,1.1,1.5),(0,-1.1,1.5),(0,0,.4))]+[cp+np.array(v) for v in((.7,0,0),(-.7,0,0),(0,0,.5),(0,0,-.7))]; pts=np.array(pts,'f4'); N=len(me.polygons); nn=np.empty(N*3,'f4'); me.polygons.foreach_get('normal',nn); nn=nn.reshape(-1,3); cc=np.empty(N*3,'f4'); me.polygons.foreach_get('center',cc); cc=cc.reshape(-1,3); ok=np.zeros(N,bool)
    for q in pts: ok|=((q-cc)*nn).sum(1)>-.002
    bm=bmesh.new(); bm.from_mesh(me); bm.faces.ensure_lookup_table(); bmesh.ops.delete(bm,geom=[bm.faces[i] for i in np.where(~ok)[0]],context='FACES'); bm.to_mesh(me); bm.free(); print(' seen',int(ok.sum()),'of',N)
    me.uv_layers.new(name='uv'); me.uv_layers.active=me.uv_layers['uv']; me.uv_layers['uv'].active_render=True; bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(angle_limit=1.15,island_margin=0,area_weight=0,scale_to_bounds=False,correct_aspect=False); bpy.ops.object.mode_set(mode='OBJECT')
    # world-true islands, weighted by nearness to the lens
    nl=len(me.loops); uv=np.empty(nl*2,'f4'); me.uv_layers['uv'].data.foreach_get('uv',uv); uv=uv.reshape(-1,2); co=np.empty(len(me.vertices)*3,'f4'); me.vertices.foreach_get('co',co); co=co.reshape(-1,3); vi=np.empty(nl,'i4'); me.loops.foreach_get('vertex_index',vi); ls=np.empty(len(me.polygons),'i4'); me.polygons.foreach_get('loop_start',ls); lt=np.empty(len(me.polygons),'i4'); me.polygons.foreach_get('loop_total',lt); w=np.empty(len(me.polygons),'f4'); me.attributes['wt'].data.foreach_get('value',w); ar=np.empty(len(me.polygons),'f4'); me.polygons.foreach_get('area',ar)
    fi=np.repeat(np.arange(len(ls)),lt); nx=np.arange(nl)+1; nx[ls+lt-1]=ls; ua=np.abs(np.bincount(fi,uv[:,0]*uv[nx,1]-uv[nx,0]*uv[:,1]))/2; k=np.sqrt(ar/np.maximum(ua,1e-12)); k=np.where(ua<1e-10,np.median(k),k)
    # one scale per island (faces sharing uv corners)
    key=np.round(uv*1e5).astype('i8'); _,inv=np.unique(np.concatenate([key,vi[:,None]],1),axis=0,return_inverse=True); inv=inv.ravel(); par=np.arange(len(ls))
    first={}; 
    def find(a):
        while par[a]!=a: par[a]=par[par[a]]; a=par[a]
        return a
    od=np.argsort(inv,kind='stable'); si=inv[od]; sf=fi[od]; same=np.where(si[1:]==si[:-1])[0]
    for q in same:
        a=find(sf[q]); b=find(sf[q+1])
        if a!=b: par[a]=b
    root=np.array([find(i) for i in range(len(ls))]); _,isl=np.unique(root,return_inverse=True); sa=np.bincount(isl,ar); su=np.bincount(isl,ua); sw=np.bincount(isl,w*ar)/np.maximum(sa,1e-12); sk=np.sqrt(sa/np.maximum(su,1e-12))*sw; cen=np.stack([np.bincount(isl[fi],uv[:,j])/np.bincount(isl[fi]) for j in(0,1)],1)
    uv=(uv-cen[isl[fi]])*sk[isl[fi]][:,None]; me.uv_layers['uv'].data.foreach_set('uv',uv.astype('f4').ravel())
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.select_all(action='SELECT'); bpy.ops.uv.pack_islands(rotate=False,scale=True,margin_method='FRACTION',margin=.0012,shape_method='AABB'); bpy.ops.object.mode_set(mode='OBJECT'); print(' islands',len(sa),'t',round(time.time()-t0),flush=True)
    c=s.cycles; c.use_denoising=False; c.max_bounces=6; c.diffuse_bounces=5; c.use_adaptive_sampling=False; s.render.bake.margin=6; s.render.bake.use_clear=True; bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active=o
    def bake(kind,sz,n,filt):
        im=bpy.data.images.new(kind+str(sz),sz,sz,float_buffer=True,alpha=False); im.colorspace_settings.name='Linear Rec.709' if 'Linear Rec.709' in [x.identifier for x in im.colorspace_settings.bl_rna.properties['name'].enum_items] else 'Non-Color'
        for m in me.materials:
            t=m.node_tree; q=t.nodes.new('ShaderNodeTexImage'); q.image=im; t.nodes.active=q; q.name='BK'
        c.samples=n; t1=time.time(); bpy.ops.object.bake(type='DIFFUSE',pass_filter=filt); a=np.empty(sz*sz*4,'f4'); im.pixels.foreach_get(a); print('  bake',kind,sz,round(time.time()-t1),flush=True)
        for m in me.materials:
            t=m.node_tree; [t.nodes.remove(q) for q in list(t.nodes) if q.name.startswith('BK')]
        return a.reshape(sz,sz,4)[...,:3][::-1]
    for m in me.materials: # metals bake as dark plastic, so give them a diffuse share
        b=m.node_tree.nodes.get('Principled BSDF')
        if b: b.inputs['Metallic'].default_value=min(b.inputs['Metallic'].default_value,.0); b.inputs['Transmission Weight'].default_value=0
    col=bake('color',size,2,{'COLOR'}); L=bake('light',lsize,spp,{'DIRECT','INDIRECT'})
    # clean the light: robust, edge-keeping, then bring to full size
    l=np.log1p(np.clip(L,0,None)*20).astype('f4').copy(); l=cv2.medianBlur(l,5); 
    for _ in range(2): l=cv2.bilateralFilter(l,7,.22,3.)
    Lc=np.expm1(l)/20; Lf=cv2.resize(Lc,(size,size),interpolation=cv2.INTER_CUBIC); F=np.clip(col*Lf,0,None)*(2**exp); M=float(np.clip(np.percentile(F[F.sum(2)>0],99.7),.4,3.5)); F=F/M; mx=F.max(2,keepdims=True); F=np.where(mx>1,F/np.maximum(mx,1e-6)*(1)+(1-F/np.maximum(mx,1e-6))*np.clip((mx-1)*.12,0,.7),F); enc=np.clip(F,0,1); enc=np.where(enc<=.0031308,enc*12.92,1.055*np.power(np.maximum(enc,1e-9),1/2.4)-.055)
    d=np.random.default_rng(0).uniform(-.5,.5,enc.shape[:2]+(1,)); im=np.clip(enc*255+d+.0,0,255).round().astype('u1'); cv2.imwrite(OUT_+name+'.png',im[...,::-1])
    me.uv_layers.remove(me.uv_layers['src'])
    # roughness goes to vertex colour, emitters keep their own mesh
    rg=np.empty(len(me.polygons),'f4'); me.attributes['rgh'].data.foreach_get('value',rg); ca=me.color_attributes.new('Col','BYTE_COLOR','CORNER'); q=np.ones((nl,4),'f4'); q[:,0]=q[:,1]=q[:,2]=rg[fi]; ca.data.foreach_set('color_srgb',q.ravel()); 
    for a in('rgh','wt'): me.attributes.remove(me.attributes[a])
    dm=bpy.data.materials.new('set'); me.materials.clear(); me.materials.append(dm); me.polygons.foreach_set('material_index',[0]*len(me.polygons))
    if E:
        PV=[];PC=[];PF=[];k0=0
        for e in E:
            m_=e.data; n_=len(m_.vertices); v_=np.empty(n_*3,'f4'); m_.vertices.foreach_get('co',v_); PV.append(v_.reshape(-1,3)); PC.append(np.tile(np.array([min(1,x*(2**exp)/64) for x in e['e']]+[1],'f4'),(n_,1))); PF+=[[q+k0 for q in p.vertices] for p in m_.polygons]; k0+=n_
        me2=bpy.data.meshes.new('emit'); me2.from_pydata(np.concatenate(PV).tolist(),[],PF); ca=me2.color_attributes.new('Col','FLOAT_COLOR','POINT'); ca.data.foreach_set('color',np.concatenate(PC).ravel()); me2.materials.append(bpy.data.materials.new('emit')); eo=bpy.data.objects.new('emit',me2); bpy.context.collection.objects.link(eo); bpy.context.view_layer.objects.active=eo
    bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); [bpy.context.view_layer.objects.active.select_set(True) for _ in (1,) if E]
    bpy.ops.export_scene.gltf(filepath=OUT_+name+'.glb',export_format='GLB',use_selection=True,export_animations=False,export_materials='PLACEHOLDER',export_vertex_color='ACTIVE',export_yup=True,export_normals=True)
    f=lambda v:[round(float(v[0]),3),round(float(v[2]),3),round(-float(v[1]),3)]
    R=REC; J=dict(fire=[[round(float(v),2) for v in f] for f in REC.get('fire',[])],M=round(M,3),exp=round(2**exp,3),cam=dict(p=f(R['cam']['p']),t=f(R['cam']['t']),lens=R['cam']['lens'],dof=R['cam']['dof']),fig=[dict(p=f(x['p']),r=round(x['r'],3),sex=x['sex'],h=x['h']) for x in R['fig']],L=[dict(k=x['k'],e=round(x['e'],3),c=[round(float(q),3) for q in x['c']],**({'p':f(x['p'])} if 'p' in x else {}),**({'t':f(x['t']),'s':x['s'] if isinstance(x['s'],(int,float)) else 1} if 't' in x else {}),**({'d':f(x['d'])} if 'd' in x else {})) for x in R['L']]); json.dump(J,open(OUT_+name+'.json','w'),separators=(',',':')); print('SET',name,round(time.time()-t0),'s M',round(M,2),os.path.getsize(OUT_+name+'.glb')//1024,'KB',flush=True)
if __name__=='__main__':
    q=float(os.environ.get('Q',1))
    for n in sys.argv[1:]:
        try: make(n,int(4096*q),int(2048*q),int(float(os.environ.get('SP',64))))
        except Exception: import traceback; traceback.print_exc(); print('FAIL',n,flush=True)
