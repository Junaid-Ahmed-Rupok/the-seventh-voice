import sys,os,bpy,math,random,bmesh,numpy as np; sys.path.insert(0,'/home/claude/work/r'); sys.path.insert(0,'/home/claude/work/war')
from human import Human,base,smooth
from mathutils import Vector,Matrix
from mathutils.bvhtree import BVHTree
from mathutils.kdtree import KDTree
OUT='/home/claude/the-seventh-voice/assets/war/'; os.makedirs(OUT,exist_ok=True)
def reset(): bpy.ops.wm.read_factory_settings(use_empty=True)
def lin(c): return tuple(x**2.2 for x in c)
class M:
    """mesh accumulator with per-vertex colour and material slot"""
    def __init__(s): s.V=[];s.F=[];s.C=[];s.mat=[];s.W=[]
    def add(s,V,F,col,mat=0,var=.08,seed=0,w=None):
        o=len(s.V); r=np.random.default_rng(seed+o); V=np.asarray(V,float); s.V+=V.tolist(); s.F+=[[i+o for i in f] for f in F]; s.mat+=[mat]*len(F)
        c=np.array(lin(col)); n=1+var*r.normal(0,1,len(V)); s.C+=(c[None]*np.clip(n,.4,1.8)[:,None]).tolist(); s.W+=(w if w is not None else [None]*len(V)); return o
    def bm(s,bm,col,mat=0,M_=None,var=.08):
        if M_ is not None: bm.transform(M_)
        bm.verts.index_update(); s.add([v.co[:] for v in bm.verts],[[v.index for v in f.verts] for f in bm.faces],col,mat,var); bm.free()
    def hull(s,P,col,mat=0,bev=.02,M_=None,seg=1,var=.08):
        b=bmesh.new(); vs=[b.verts.new(p) for p in P]; r=bmesh.ops.convex_hull(b,input=vs); 
        bmesh.ops.delete(b,geom=[v for v in b.verts if not v.link_faces],context='VERTS'); bmesh.ops.dissolve_limit(b,angle_limit=.02,verts=b.verts,edges=b.edges); bmesh.ops.recalc_face_normals(b,faces=b.faces)
        if bev: bmesh.ops.bevel(b,geom=b.edges[:],offset=bev,segments=seg,profile=.5,affect='EDGES',clamp_overlap=True)
        s.bm(b,col,mat,M_,var)
    def box(s,c,d,col,mat=0,bev=.01,rot=(0,0,0),var=.08):
        b=bmesh.new(); bmesh.ops.create_cube(b,size=1); bmesh.ops.scale(b,vec=d,verts=b.verts)
        if bev: bmesh.ops.bevel(b,geom=b.edges[:],offset=min(bev,min(d)*.3),segments=1,affect='EDGES')
        from mathutils import Euler
        s.bm(b,col,mat,Matrix.Translation(c)@Euler(rot).to_matrix().to_4x4(),var)
    def cyl(s,a,b_,r,col,mat=0,n=12,r2=None,cap=True,var=.05):
        a=Vector(a);b_=Vector(b_); d=b_-a; b=bmesh.new(); bmesh.ops.create_cone(b,cap_ends=cap,segments=n,radius1=r,radius2=r if r2 is None else r2,depth=d.length); s.bm(b,col,mat,Matrix.Translation((a+b_)/2)@d.to_track_quat('Z','Y').to_matrix().to_4x4(),var)
    def ball(s,c,r,col,mat=0,sc=(1,1,1),n=10,var=.05):
        b=bmesh.new(); bmesh.ops.create_uvsphere(b,u_segments=n+2,v_segments=n,radius=r); s.bm(b,col,mat,Matrix.Translation(c)@Matrix.Diagonal((*sc,1)),var)
    def loft(s,secs,col,mat=0,cap=True,var=.05):
        V=[];F=[];n=len(secs[0]);k=len(secs)
        for q in secs: V+=q
        for i in range(k-1):
            for j in range(n): F.append([i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j])
        if cap: F.append(list(range(n))[::-1]); F.append([(k-1)*n+j for j in range(n)])
        s.add(V,F,col,mat,var)
def ao(V,N,bv,n=40,d=1.2,pw=1.):
    r=np.random.default_rng(0); D=r.normal(0,1,(n,3)); D/=np.linalg.norm(D,axis=1)[:,None]; out=np.ones(len(V))
    for i,(v,nn) in enumerate(zip(V,N)):
        nv=Vector(nn); o=Vector(v)+nv*.004; h=0;t=0
        for q in D:
            q=Vector(q); c=q.dot(nv)
            if c<0: q=-q;c=-c
            t+=c; x=bv.ray_cast(o,q,d)
            if x[0] is not None: h+=c*(1-.6*x[3]/d)
        out[i]=(1-h/t)**pw
    return out
def obj(m,name,mats,parent=None,sharp=.55,aod=1.2,ground=None,rust=0,loc=(0,0,0),aon=36):
    me=bpy.data.meshes.new(name); me.from_pydata(m.V,[],m.F); me.update()
    for x in mats: me.materials.append(x)
    me.polygons.foreach_set('material_index',m.mat); o=bpy.data.objects.new(name,me); bpy.context.collection.objects.link(o)
    bpy.context.view_layer.objects.active=o; o.select_set(True); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.normals_make_consistent(inside=False); bpy.ops.object.mode_set(mode='OBJECT'); o.select_set(False)
    me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); me.set_sharp_from_angle(angle=sharp)
    N=np.empty(len(me.vertices)*3); me.vertices.foreach_get('normal',N); N=N.reshape(-1,3); V=np.array(m.V)
    P=[p[:] for p in m.V]; F=[list(f) for f in m.F]
    if ground is not None: k=len(P); P+=[(-20,-20,ground),(20,-20,ground),(20,20,ground),(-20,20,ground)]; F.append([k,k+1,k+2,k+3])
    a=ao(V,N,BVHTree.FromPolygons([Vector(p) for p in P],F),aon,aod); C=np.array(m.C)*(.22+.78*a[:,None])
    ca=me.color_attributes.new('Col','FLOAT_COLOR','POINT'); ca.data.foreach_set('color',np.concatenate([np.clip(C,0,1),np.ones((len(C),1))],1).astype('f4').ravel()); me.color_attributes.active_color=ca
    if parent: o.parent=parent
    o.location=loc; return o
def mat(n,rough=.8,metal=0):
    m=bpy.data.materials.get(n)
    if m: return m
    m=bpy.data.materials.new(n); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal; return m
def export(name,**k):
    bpy.ops.export_scene.gltf(filepath=OUT+name+'.glb',export_format='GLB',export_yup=True,export_apply=False,export_animations=False,export_vertex_color='ACTIVE',export_all_vertex_colors=False,export_active_vertex_color_when_no_material=True,export_skins=True,export_morph=False,export_tangents=False,export_texcoords=False,export_cameras=False,export_lights=False,**k); print(name,os.path.getsize(OUT+name+'.glb')//1024,'KB',sum(len(p.vertices)-2 for o in bpy.data.objects if o.type=='MESH' for p in o.data.polygons),'tris',flush=True)
