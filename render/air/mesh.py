import numpy as np, json, struct
from scipy.interpolate import PchipInterpolator
# game axes: x right, y up, nose at -z
class M:
    def __init__(s): s.p={}
    def add(s,mat,V,F,smooth=40):
        V=np.asarray(V,float);F=np.asarray(F,int); s.p.setdefault(mat,[]).append((V,F,smooth))
def grid(R,closed=True,flip=False):
    R=np.asarray(R); n,m,_=R.shape; V=R.reshape(-1,3); F=[]
    for i in range(n-1):
        for j in range(m if closed else m-1):
            a=i*m+j;b=i*m+(j+1)%m;c=(i+1)*m+(j+1)%m;d=(i+1)*m+j; F+=[(a,b,c),(a,c,d)]
    F=np.array(F); return V,(F[:,::-1] if flip else F)
def caps(V,F,m,n):
    V=list(map(tuple,V)); F=list(map(tuple,F))
    for ring,fl in((0,0),(n-1,1)):
        c=len(V); V.append(tuple(np.mean([V[ring*m+j] for j in range(m)],0)))
        for j in range(m):
            a,b=ring*m+j,ring*m+(j+1)%m; F.append((c,b,a) if not fl else (c,a,b))
    return np.array(V),np.array(F)
def loft(sec,m=32,n=46,cap=True,arc=None,ox=0,oy=0):
    """sec: [z,halfwidth,top,bottom,exponent,centre-y]"""
    S=np.array([list(s)+[ (s[2]+s[3])/2 ]*(6-len(s)) for s in sec],float); z=S[:,0]
    t=np.linspace(0,1,n); zi=np.unique(np.concatenate([z[0]+(z[-1]-z[0])*t,z])); f=[PchipInterpolator(z,S[:,k])(zi) for k in range(1,6)]
    a=np.linspace(0,2*np.pi,m,endpoint=False) if arc is None else np.linspace(arc[0],arc[1],m)
    R=[]
    for i,zz in enumerate(zi):
        w,tp,bt,e,cy=[q[i] for q in f]; c,s_=np.cos(a),np.sin(a); x=w*np.sign(c)*np.abs(c)**(2/e); h=np.where(s_>=0,tp-cy,cy-bt); y=cy+h*np.sign(s_)*np.abs(s_)**(2/e)
        R.append(np.stack([x+ox,y+oy,np.full_like(x,zz)],1))
    V,F=grid(R,arc is None)
    if cap and arc is None: V,F=caps(V,F,m,len(zi))
    return V,F
def foil(t,n=14,camber=.02):
    b=np.linspace(0,np.pi,n); x=(1-np.cos(b))/2; y=5*t*(.2969*np.sqrt(x)-.126*x-.3516*x**2+.2843*x**3-.1036*x**4); c=camber*4*x*(1-x)
    return np.concatenate([np.stack([x[::-1],(c+y)[::-1]],1),np.stack([x[1:-1],(c-y)[1:-1]],1)])
def wing(st,sub=6,vert=False,tip=.35,camber=.02,mirror=True):
    """st: [span, z leading edge, chord, height, thickness]; rounded tip added"""
    S=np.array(st,float); s=[]
    for i in range(len(S)-1):
        for k in range(sub): s.append(S[i]+(S[i+1]-S[i])*k/sub)
    L=S[-1]; R=(S[-1][0]-S[-2][0]); s.append(L)
    for q in (.35,.62,.82,.94,1.0):
        k=np.sqrt(max(0,1-q*q)); c=L[2]*max(k,.06); s.append(np.array([L[0]+tip*q,L[1]+(L[2]-c)*.38,c,L[3]+(L[3]-S[-2][3])/max(R,.01)*tip*q,L[4]*max(k,.3)]))
    out=[]
    for a in s:
        f=foil(a[4],camber=0 if vert else camber); 
        if vert: out.append(np.stack([f[:,1]*a[2]+0,np.full(len(f),a[0]),a[1]+f[:,0]*a[2]],1))
        else: out.append(np.stack([np.full(len(f),a[0]),a[3]+f[:,1]*a[2],a[1]+f[:,0]*a[2]],1))
    m=len(out[0]); V,F=grid(out,True); V,F=caps(V,F,m,len(out))
    r=[(V,F if vert else F[:,::-1])]
    r=[(V,fixn(V,F))]
    if mirror and not vert: W=V.copy();W[:,0]*=-1; r.append((W,fixn(W,F)))
    return r
def fixn(V,F):
    F=np.array(F); a,b,c=V[F[:,0]],V[F[:,1]],V[F[:,2]]; vol=np.einsum('ij,ij->i',a-V.mean(0),np.cross(b-V.mean(0),c-V.mean(0))).sum(); return F if vol>0 else F[:,::-1]
def tube(a,b,r0,r1=None,m=12,cap=True):
    a,b=np.array(a,float),np.array(b,float); r1=r0 if r1 is None else r1; d=b-a; d/=np.linalg.norm(d); u=np.cross(d,[0,1,0] if abs(d[1])<.9 else [1,0,0]); u/=np.linalg.norm(u); v=np.cross(d,u); t=np.linspace(0,2*np.pi,m,endpoint=False)
    R=[p+r*(np.cos(t)[:,None]*u+np.sin(t)[:,None]*v) for p,r in((a,r0),(b,r1))]; V,F=grid(R); V,F=caps(V,F,m,2) if cap else (V,F); return V,fixn(V,F)
def box(c,s):
    c,s=np.array(c),np.array(s)/2; V=np.array([[x,y,z] for x in(-1,1) for y in(-1,1) for z in(-1,1)])*s+c
    F=[(0,1,3),(0,3,2),(4,6,7),(4,7,5),(0,4,5),(0,5,1),(2,3,7),(2,7,6),(0,2,6),(0,6,4),(1,5,7),(1,7,3)]; return V,fixn(V,np.array(F))
def tear(c,L,r,m=16,n=14,sy=1):  # bomb / drop body along z
    t=np.linspace(0,1,n); rr=r*np.sqrt(np.clip(4*t*(1-t),0,1))**.55; rr*=np.where(t>.55,1-(t-.55)**1.5*1.7,1); rr=np.clip(rr,.004,None); a=np.linspace(0,2*np.pi,m,endpoint=False)
    V,F=grid([np.stack([c[0]+q*np.cos(a),c[1]+sy*q*np.sin(a),np.full(m,c[2]+(k-.5)*L)],1) for k,q in zip(t,rr)]); V,F=caps(V,F,m,n); return V,fixn(V,F)
def bake(parts,uvf):
    """split corners, smooth normals inside a crease angle, uv by projection"""
    P,N,U,I=[],[],[],[]; base=0
    for V,F,sm in parts:
        fn=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]); ar=np.linalg.norm(fn,axis=1); ok=ar>1e-9; F,fn,ar=F[ok],fn[ok],ar[ok]; fu=fn/ar[:,None]
        key={}; ids=np.array([key.setdefault(tuple(np.round(v,4)),len(key)) for v in V]); inc=[[] for _ in key]
        for f,t in enumerate(F):
            for v in t: inc[ids[v]].append(f)
        cs=np.cos(np.radians(sm)); seen={}
        reg=uvf(None,fu) if uvf else np.zeros(len(F),int)
        for f,t in enumerate(F):
            for v in t:
                g=[q for q in inc[ids[v]] if fu[q]@fu[f]>cs]; n=fn[g].sum(0); n/=np.linalg.norm(n); k=(ids[v],reg[f],tuple(np.round(n,2)))
                if k not in seen: seen[k]=base; base+=1; P.append(V[v]); N.append(n); U.append(uvf(V[v],reg[f]) if uvf else (0,0))
                I.append(seen[k])
    return np.array(P,np.float32),np.array(N,np.float32),np.array(U,np.float32),np.array(I,np.uint32)
def glb(path,nodes,mats,images):
    """nodes: [(name,pivot,[(mat,P,N,U,I)])]"""
    bin_=b'';bv=[];ac=[];mesh=[];nd=[]
    def put(a,tgt=None):
        nonlocal bin_; bin_+=b'\0'*(-len(bin_)%4); bv.append({'buffer':0,'byteOffset':len(bin_),'byteLength':len(a),**({'target':tgt} if tgt else {})}); bin_+=a; return len(bv)-1
    def acc(a,ty,ct,tgt): ac.append({'bufferView':put(a.tobytes(),tgt),'componentType':ct,'count':len(a),'type':ty,**({'min':a.min(0).tolist(),'max':a.max(0).tolist()} if ty=='VEC3' else {})}); return len(ac)-1
    mi={m['name']:i for i,m in enumerate(mats)}
    for name,pv,pr in nodes:
        ps=[]
        for m,P,N,U,I in pr:
            P=P-np.array(pv,np.float32); ps.append({'attributes':{'POSITION':acc(P,'VEC3',5126,34962),'NORMAL':acc(N,'VEC3',5126,34962),'TEXCOORD_0':acc(U,'VEC2',5126,34962)},'indices':acc(I,'SCALAR',5125,34963),'material':mi[m]})
        mesh.append({'primitives':ps}); nd.append({'name':name,'mesh':len(mesh)-1,'translation':list(map(float,pv))})
    im=[{'bufferView':put(b),'mimeType':'image/webp'} for b in images]
    j={'asset':{'version':'2.0'},'scene':0,'scenes':[{'nodes':list(range(len(nd)))}],'nodes':nd,'meshes':mesh,'materials':mats,'accessors':ac,'bufferViews':bv,'buffers':[{'byteLength':len(bin_)}]}
    if im: j.update(images=im,samplers=[{'magFilter':9729,'minFilter':9987}],textures=[{'sampler':0,'extensions':{'EXT_texture_webp':{'source':i}}} for i in range(len(im))],extensionsUsed=['EXT_texture_webp'])
    s=json.dumps(j,separators=(',',':')).encode(); s+=b' '*(-len(s)%4); bin_+=b'\0'*(-len(bin_)%4)
    open(path,'wb').write(struct.pack('<4sII',b'glTF',2,20+len(s)+8+len(bin_))+struct.pack('<I4s',len(s),b'JSON')+s+struct.pack('<I4s',len(bin_),b'BIN\0')+bin_)
