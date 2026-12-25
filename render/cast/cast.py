"""Builds the cast from Microsoft Rocketbox avatars (MIT): period clothes painted over the scans, helmets and webbing added, lip-sync shapes kept."""
import sys,os,glob,subprocess; sys.path.insert(0,'/home/claude/work/war')
from mk import *; from PIL import Image,ImageFilter; import cv2
AV='/home/claude/work/ext/rbx/Assets/Avatars/'; TMP='/home/claude/work/cast/tmp/'; os.makedirs(TMP,exist_ok=True)
def path(n): return glob.glob(AV+'*/'+n)[0]
KEYS={'AA_VI_01_PP':'PP','AA_VI_02_FF':'FF','AA_VI_10_aa':'aa','AA_VI_11_E':'E','AA_VI_13_O':'O','AA_VI_14_U':'U','AK_25_JawOpen':'jaw','AK_03_BrowInnerUp':'browUp','AK_44_MouthSmileLeft':'smileL','AK_45_MouthSmileRight':'smileR','AK_30_MouthFrownLeft':'frownL','AK_31_MouthFrownRight':'frownR','AK_09_EyeBlinkLeft':'blinkL','AK_10_EyeBlinkRight':'blinkR','AK_01_BrowDownLeft':'browDL','AK_02_BrowDownRight':'browDR'}
def load(n):
    b=set(bpy.data.objects); bpy.ops.import_scene.fbx(filepath=f'{path(n)}/Export/{n}_facial.fbx'); new=[o for o in bpy.data.objects if o not in b]; ar=[o for o in new if o.type=='ARMATURE'][0]; ms=[o for o in new if o.type=='MESH']
    for o in [ar]+ms: o.animation_data_clear()
    for pb in ar.pose.bones: pb.matrix_basis=Matrix()
    for o in new:
        if o.type=='EMPTY': bpy.data.objects.remove(o)
    bpy.ops.object.select_all(action='DESELECT'); 
    for o in [ar]+ms: o.select_set(True)
    bpy.context.view_layer.objects.active=ar; bpy.ops.object.parent_clear(type='CLEAR_KEEP_TRANSFORM'); 
    for o in [ar]+ms: o.data.use_fake_user=False
    bpy.ops.object.transform_apply(location=True,rotation=True,scale=True)
    bpy.ops.object.select_all(action='DESELECT'); ms[0].select_set(True); bpy.context.view_layer.objects.active=ms[0]; bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.separate(type='MATERIAL'); bpy.ops.object.mode_set(mode='OBJECT')
    P={}
    for o in bpy.data.objects:
        if o.type=='MESH' and o not in b and o.data.materials:
            k=o.data.polygons and o.data.materials[o.data.polygons[0].material_index].name.split('.')[0].split('_')[-1]
            if k: P.setdefault(k,o)
    low=min((o.matrix_world@v.co).z for o in P.values() for v in o.data.vertices); return ar,P,low
def bones(ar): return {b.name.replace('Bip01 ',''):np.array(ar.matrix_world@b.head_local) for b in ar.data.bones}
def tex(n,kind,what='color'):
    f=[x for x in glob.glob(f'{path(n)}/Textures/*_{kind}_{what}*.tga') if 'wrinkle' not in x]; return Image.open(f[0]) if f else None
# ---- painting ----
def cloth_paint(im,nm,cfg):
    """replace printed cloth by plain wool, keeping the folds of the scan"""
    a=np.asarray(im.convert('RGB').resize((2048,2048))).astype('f4')/255; N=a.shape[0]; y,x=np.mgrid[0:N,0:N]/N; l=a@np.array([.3,.59,.11],'f4')
    fold=cv2.GaussianBlur(l,(0,0),cfg.get('blur',12)); m=cv2.GaussianBlur(l,(0,0),90); f=np.clip(fold/np.maximum(m,.02),.5,1.5)
    n=np.asarray(nm.convert('RGB').resize((2048,2048))).astype('f4')/255; ny=(n[...,1]-.5)*2; nx=(n[...,0]-.5)*2; f=f*(1+.38*ny+.16*nx)
    r=np.random.default_rng(1); w=r.normal(0,1,(N,N)).astype('f4'); w=cv2.GaussianBlur(w,(0,0),1.1)*2.2; big=cv2.resize(r.normal(0,1,(40,40)).astype('f4'),(N,N),interpolation=cv2.INTER_CUBIC); f=f*(1+.05*w)*(1+.03*big)
    legs=(y<.455)&((x<.293)|(x>.707)); boots=(y>.69)&(((x>.24)&(x<.318))|((x<.76)&(x>.682))|((y>.885)&(x>.24)&(x<.76))); hands=(y>.832)&((x<.255)|(x>.745)); col=np.ones((N,N,3),'f4')*np.array(cfg['tunic'],'f4'); col[legs]=cfg['trousers']
    o=col*f[...,None]
    if cfg.get('jack'):
        s=np.clip((y-.30)/.012,0,1)*legs; o=o*(1-s[...,None])+np.array(cfg['boot'],'f4')*(f*(1+.12*big))[...,None]*s[...,None]
    dirt=np.clip(big*.5+.5*cv2.resize(r.normal(0,1,(150,150)).astype('f4'),(N,N),interpolation=cv2.INTER_CUBIC)-cfg.get('clean',.55),0,1)[...,None]*cfg.get('dirt',.5)*.45; o=o*(1-dirt)+np.array([.30,.25,.19],'f4')*dirt*f[...,None]*.9
    o[boots]=(np.array(cfg['boot'],'f4')*np.clip(l/np.maximum(cv2.GaussianBlur(l,(0,0),60),.05),.45,1.7)[...,None])[boots]; hd=a*np.array(cfg.get('skin',(.93,.90,.88)),'f4')*(1-.25*np.clip(big,0,1)[...,None]*cfg.get('dirt',.5)*2); o[hands]=hd[hands]
    return Image.fromarray((np.clip(o,0,1)*255).astype('u1'))
def head_paint(im,cfg):
    a=np.asarray(im.convert('RGB').resize((2048,2048))).astype('f4')/255; N=2048; r=np.random.default_rng(3); g=cv2.resize(r.normal(0,1,(60,60)).astype('f4'),(N,N),interpolation=cv2.INTER_CUBIC); g2=cv2.resize(r.normal(0,1,(300,300)).astype('f4'),(N,N),interpolation=cv2.INTER_CUBIC); y,x=np.mgrid[0:N,0:N]/N; keep=((x<.2)&(y>.68))|((x<.36)&(y>.82)); k=cfg.get('grime',0)*(.16+.55*cv2.GaussianBlur(np.clip(g*.5+g2*.22+.1,0,1),(0,0),9)+.18*np.clip(g2*.5,0,1)); k[keep]=0
    sat=a.mean(2,keepdims=True); b=sat+(a-sat)*cfg.get('sat',.85); b=b*np.array(cfg.get('tint',(1,1,1)),'f4'); b=b*(1-k[...,None])+np.array([.20,.16,.13],'f4')*k[...,None]
    c=np.where(keep[...,None],a,b)
    if cfg.get('dark'): e=np.hypot((x-.5)/.215,(y-.30)/.205); h=np.clip((e-1)/.1,0,1)*np.clip((.42-y)/.05,0,1); c=c*(1-.78*h[...,None])
    if cfg.get('black'): l=cv2.GaussianBlur(a.mean(2),(0,0),5); sk=(a[...,0]-a[...,2]); h=np.clip((.40-l)/.10,0,1)*(np.hypot((x-.5)/.19,(y-.33)/.20)>.62)*np.clip((.50-y)/.06,0,1); brow=0; c=c*(1-h[...,None])+np.array([.035,.030,.028],'f4')*(.6+a.mean(2)*1.6)[...,None]*h[...,None]
    if cfg.get('eyes'): d=np.hypot(x-.2637,y-.9325); w_=(np.clip((d-.0185)/.002,0,1)*np.clip((.052-d)/.014,0,1))[...,None]; c=c*(1-w_)+np.clip((c.mean(2,keepdims=True)*.72+c*.28)*1.22,0,.86)*w_; i=np.clip((.0190-d)/.0015,0,1)[...,None]; c=c*(1-i)+c*np.array([.75,.48,.32] if cfg['eyes']==1 else [.46,.30,.22],'f4')*i
    if cfg.get('brow'):
        l=cv2.GaussianBlur(a.mean(2),(0,0),3); k_=np.clip((cv2.GaussianBlur(l,(0,0),45)-l-.012)*13,0,1)*np.clip((np.minimum(y-.228,.261-y))/.010,0,1)*np.clip((np.minimum(x-.395,.605-x))/.012,0,1); k_=np.clip(cv2.GaussianBlur(cv2.dilate(k_.astype('f4'),np.ones((9,5))),(0,0),4)*.95,0,1); c=c*(1-.62*k_[...,None])+np.array([.05,.04,.035],'f4')*(.62*k_[...,None])

    if cfg.get('collar'): m=(y>.47)&~keep; lum=cv2.GaussianBlur(a.mean(2),(0,0),12); c=np.where((m&(a.max(2)-a.min(2)<.18))[...,None],np.array(cfg['collar'],'f4')*np.clip(lum/.5,.6,1.3)[...,None],c)
    return Image.fromarray((np.clip(c,0,1)*255).astype('u1'))
def plain(im,cfg):
    a=np.asarray(im.convert('RGB').resize((2048,2048))).astype('f4')/255; s=a.mean(2,keepdims=True); N=2048; y,x=np.mgrid[0:N,0:N]/N; hands=(y>.832)&((x<.255)|(x>.745)); 
    if cfg.get('noprint'): m=np.zeros((N,N),'u1'); m[int(.52*N):int(.70*N),int(.43*N):int(.57*N)]=1; a=cv2.inpaint((a[::4,::4]*255).astype('u1'),m[::4,::4],4,cv2.INPAINT_TELEA); a=cv2.resize(a,(N,N)).astype('f4')/255*(m[...,None])+np.asarray(im.convert('RGB').resize((N,N))).astype('f4')/255*(1-m[...,None]); s=a.mean(2,keepdims=True)
    o=s+(a-s)*cfg.get('sat',.6); o=np.clip(o*np.array(cfg.get('mul',(1,1,1)),'f4')+cfg.get('add',0),0,1); o[hands]=(a*np.array(cfg.get('skin',(.95,.92,.9)),'f4'))[hands]
    if cfg.get('recolor'): q=cv2.GaussianBlur((((a[...,2]-a[...,0])>.07)&(s[...,0]>.18)&~hands).astype('f4'),(0,0),2)[...,None]; o=o*(1-q)+np.clip(s*np.array(cfg['recolor'],'f4')*1.12,0,1)*q
    if cfg.get('shirt'): q=((a[...,2]-a[...,1])>.02)&(s[...,0]>.30)&~hands; q=cv2.GaussianBlur(q.astype('f4'),(0,0),3)[...,None]; o=o*(1-q)+np.clip(s*np.array([1.30,1.20,1.24],'f4'),0,.86)*q
    return Image.fromarray((o*255).astype('u1'))
def flier(im,cfg):
    a=np.asarray(im.convert('RGB').resize((2048,2048))).astype('f4')/255; N=2048; y,x=np.mgrid[0:N,0:N]/N; l=a.mean(2); side=(x<.32)|(x>.68); hands=(y<.28)&((x<.19)|(x>.81)); neck=(y>.44)&(y<.535)&(x>.43)&(x<.57); pink=(y>.525)&(y<.64)&(x>.46)&(x<.54)&(a[...,0]>a[...,1]*1.7); legs=side&(y>.535)&(y<.876); boots=side&(y>=.876)
    o=np.array([.30,.205,.135],'f4')*(np.clip(l/.13,.35,2.1)**1.15)[...,None]; o[legs]=(np.array([.33,.345,.33],'f4')*np.clip(l/.36,.4,1.5)[...,None])[legs]; o[boots]=(np.array([.10,.075,.055],'f4')*np.clip(l/.15,.4,1.9)[...,None])[boots]; o[pink]=(np.array([.72,.69,.60],'f4')*np.clip(l/.24,.5,1.25)[...,None])[pink]; k=hands|(neck&(l>.3)); o[k]=(a*np.array(cfg['skin'],'f4'))[k]; return Image.fromarray((np.clip(o,0,1)*255).astype('u1'))
def officer(im,nm,cfg):
    a=np.asarray(im.convert('RGB').resize((2048,2048))).astype('f4')/255; N=2048; y,x=np.mgrid[0:N,0:N]/N; l=a.mean(2); sat=a.max(2)-a.min(2); hands=(y>.832)&((x<.255)|(x>.745)); gold=(sat>.16)&~hands; light=(l>.42)&~hands
    k=cv2.dilate((gold|light).astype('u1'),np.ones((9,9))); base=cv2.inpaint((a*255).astype('u1'),k,5,cv2.INPAINT_TELEA).astype('f4').mean(2)/255; n=np.asarray(nm.convert('RGB').resize((2048,2048))).astype('f4')/255; f=np.clip(base/.10,.55,1.6)*(1+.35*(n[...,1]-.5)*2); r=np.random.default_rng(1); w=cv2.GaussianBlur(r.normal(0,1,(N,N)).astype('f4'),(0,0),1.1)*2.2; f*=1+.05*w
    legs=(y<.455)&((x<.293)|(x>.707)); shoes=(y>.69)&(((x>.24)&(x<.318))|((x<.76)&(x>.682))|((y>.885)&(x>.24)&(x<.76))); o=np.array(cfg['tunic'],'f4')*f[...,None]; o[legs]=(np.array(cfg['trousers'],'f4')*f[...,None])[legs]
    s=np.clip((y-.26)/.012,0,1)*legs; o=o*(1-s[...,None])+np.array([.055,.05,.047],'f4')*(f*1.1)[...,None]*s[...,None]
    btn=gold&(x>.47)&(x<.53)&(y>.5)&(y<.8); o[btn]=(np.array([.42,.40,.34],'f4')*np.clip(l/.5,.4,1.4)[...,None])[btn]; o[shoes]=(np.array([.055,.05,.047],'f4')*np.clip(l/.08,.5,2)[...,None])[shoes]; o[hands]=(a*.93)[hands]; return Image.fromarray((np.clip(o,0,1)*255).astype('u1'))
# ---- wardrobe ----
FG=(.31,.322,.29); KH=(.52,.46,.32); BT=(.085,.07,.058)
GER=dict(tunic=FG,trousers=(.30,.31,.285),boot=BT,jack=1,dirt=.55); SOV=dict(tunic=KH,trousers=(.47,.41,.29),boot=(.10,.085,.07),jack=1,dirt=.6); GEW=dict(GER,tunic=(.36,.37,.35),clean=.3); SOW=dict(SOV,tunic=(.42,.375,.29),clean=.3)
JG=dict(tunic=(.27,.30,.17),trousers=(.25,.275,.165),boot=(.09,.07,.05),jack=0,dirt=.85,clean=.2,skin=(.86,.77,.67))
W=dict(
 junaidv=dict(body='Business_Male_05',head='Male_Adult_20',paint=('plain',dict(sat=.25,mul=(.78,.79,.84),shirt=1,skin=(1.0,1.02,1.0))),hp=dict(tint=(1.02,.995,.925),eyes=2,sat=.97,black=1,brow=1),gear='rect',nohair=1),
 junaidf=dict(body='Military_Male_05',head='Male_Adult_20',paint=('cloth',dict(GER,skin=(1.0,.98,.93),dirt=.35)),hp=dict(dict(tint=(1.02,.995,.925),eyes=2,sat=.97,black=1,brow=1),grime=.10),gear='rect_kit',nohair=1),
 junaidw=dict(body='Military_Male_05',head='Male_Adult_20',paint=('cloth',dict(GEW,tunic=(.70,.71,.70),trousers=(.66,.67,.66),clean=.7,dirt=.4,skin=(1.0,.98,.93))),hp=dict(dict(tint=(1.02,.995,.925),eyes=2,sat=.97,black=1,brow=1),grime=.10),gear='rect_kitw',nohair=1),
 junaidp=dict(body='Military_Male_05',head='Male_Adult_20',paint=('cloth',dict(tunic=(.235,.135,.075),trousers=(.27,.29,.30),boot=BT,jack=1,dirt=.2,skin=(1.0,.98,.93))),hp=dict(tint=(1.02,.995,.925),eyes=2,sat=.97,black=1,brow=1),gear='rect_fly',nohair=1),
 junaidj=dict(body='Military_Male_05',head='Male_Adult_20',paint=('cloth',dict(JG,tunic=(.215,.215,.145),trousers=(.20,.20,.135),skin=(1.0,.96,.90),dirt=.55)),hp=dict(dict(tint=(1.02,.995,.925),eyes=2,sat=.97,black=1,brow=1),grime=.16),gear='rect_kitj',nohair=1),
 junaidh=dict(body='Male_Adult_08',head='Male_Adult_20',paint=('plain',dict(sat=1,skin=(1.0,.99,.95),recolor=(1.12,.56,.20))),hp=dict(tint=(1.02,.995,.925),eyes=2,sat=.97,black=1,brow=1),gear='rect',nohair=1),
 shamaw=dict(body='Female_Adult_07',head='Female_Adult_07',paint=('flier',dict(skin=(.95,.88,.81))),hp=dict(sat=1.0,tint=(.95,.90,.83),eyes=1,grime=.08)),
 ind=dict(body='Military_Male_05',head='Male_Adult_08',paint=('cloth',JG),hp=dict(grime=.5,tint=(.88,.80,.70),sat=.85,eyes=1),gear='ind'),
 ind2=dict(body='Military_Male_05',head='Male_Adult_20',paint=('cloth',dict(JG,tunic=(.30,.315,.19))),hp=dict(grime=.55,tint=(.92,.87,.78),sat=.85,eyes=1),gear='ind'),
 ger=dict(body='Military_Male_05',head='Male_Adult_16',paint=('cloth',GER),hp=dict(grime=.55),gear='ger'),
 ger2=dict(body='Military_Male_05',head='Male_Adult_14',paint=('cloth',GER),hp=dict(grime=.6),gear='ger'),
 sov=dict(body='Military_Male_05',head='Male_Adult_08',paint=('cloth',SOV),hp=dict(grime=.6),gear='sov'),
 sov2=dict(body='Military_Male_05',head='Male_Adult_13',paint=('cloth',SOV),hp=dict(grime=.65,tint=(.93,.86,.78),eyes=1),gear='sov'),
 gerw=dict(body='Military_Male_05',head='Male_Adult_14',paint=('cloth',GEW),hp=dict(grime=.5,tint=(.98,.92,.92)),gear='gerw'),
 sovw=dict(body='Military_Male_05',head='Male_Adult_08',paint=('cloth',SOW),hp=dict(grime=.4),gear='sovw'),
 emil=dict(body='Military_Male_05',head='Male_Adult_16',paint=('cloth',GER),hp=dict(grime=.4),gear='emil'),
 veith=dict(body='Male_Adult_03',head='Male_Adult_03',paint=('plain',dict(sat=.35,mul=(.62,.62,.64))),hp=dict(sat=.8),gear='glasses'),
 off1=dict(body='Pilot_Male_01',head='Pilot_Male_01',paint=('officer',dict(tunic=(.25,.27,.235),trousers=(.22,.225,.21))),hp=dict(sat=.8),cap=(.25,.27,.235)),
 off2=dict(body='Pilot_Male_02',head='Pilot_Male_02',paint=('officer',dict(tunic=(.25,.27,.235),trousers=(.22,.225,.21))),hp=dict(sat=.8),cap=None),
 him=dict(body='Pilot_Male_02',head='Male_Adult_20',paint=('officer',dict(tunic=(.31,.285,.235),trousers=(.06,.06,.06))),hp=dict(sat=.7)),
 vera=dict(body='Female_Adult_09',head='Female_Adult_09',paint=('plain',dict(sat=.5,mul=(.62,.56,.52))),hp=dict(sat=.8,grime=.25)),
 shama=dict(body='Female_Adult_07',head='Female_Adult_07',paint=('plain',dict(sat=.8,mul=(.7,.72,.8),skin=(.95,.88,.81))),hp=dict(sat=1.0,tint=(.95,.90,.83),eyes=1)),
 junaid=dict(body='Male_Adult_03',head='Male_Adult_20',paint=('plain',dict(sat=.4,mul=(.5,.52,.55),skin=(.93,.98,.98))),hp=dict(tint=(.88,.845,.745),eyes=1)),
 karim=dict(body='Male_Child_01',head='Male_Child_01',paint=('plain',dict(sat=.1,mul=(1.05,.95,.75),noprint=1,skin=(.90,.82,.73))),hp=dict(tint=(.90,.82,.73),sat=1.0,grime=.2,eyes=1)),
 girl=dict(body='Female_Child_02',head='Female_Child_02',paint=('plain',dict(sat=.5,mul=(.8,.8,.85),skin=(.92,.85,.77))),hp=dict(tint=(.92,.85,.77),eyes=1)),
 misha=dict(body='Male_Child_01',head='Male_Child_01',paint=('plain',dict(sat=.12,mul=(.72,.62,.50),noprint=1)),hp=dict(sat=.85,grime=.35)),
)
def flat(nm,n):
    a=np.array(nm.convert('RGB').resize((1024,1024),Image.LANCZOS))
    if n.startswith('off') and n.endswith('_head'): a[int(.905*1024):,int(.56*1024):]=(128,128,255)
    if n[:3] in('off','him') and n.endswith('_body'): a[700:790,535:640]=cv2.GaussianBlur(a[700:790,535:640],(0,0),14); a[930:,380:620]=(128,128,255)
    return Image.fromarray(a)
def mat_tex(n,c,nm,rough=.8,alpha=False):
    m=bpy.data.materials.new(n); m.use_nodes=True; t=m.node_tree; b=t.nodes['Principled BSDF']; L=t.links.new; f=TMP+n+'.png'; c.save(f); i=t.nodes.new('ShaderNodeTexImage'); i.image=bpy.data.images.load(f); L(i.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=0
    if alpha: L(i.outputs[1],b.inputs['Alpha'])
    if nm is not None: g=TMP+n+'_n.png'; flat(nm,n).save(g); j=t.nodes.new('ShaderNodeTexImage'); j.image=bpy.data.images.load(g); j.image.colorspace_settings.name='Non-Color'; q=t.nodes.new('ShaderNodeNormalMap'); L(j.outputs[0],q.inputs['Color']); L(q.outputs[0],b.inputs['Normal'])
    return m
def ring(c,rx,ry,z,n=28,fr=0): return [(c[0]+rx*math.cos(q),c[1]+ry*math.sin(q),z+fr*max(0,-math.sin(q))) for q in np.linspace(0,2*math.pi,n,endpoint=False)]
HEADBV=[None]
def gear(kind,J,body):
    """helmets, belts, pouches and packs, returned as (mesh accumulator, bone per vertex)"""
    a=M(); B=[]; S=lambda b: B.extend([b]*(len(a.V)-len(B))); eye=(J['LEye']+J['REye'])/2; hc=np.array([0,eye[1]+.090,eye[2]+.040]); t=kind[:3]; lea=(.10,.075,.055)
    def fit(z,ang):  # body surface distance from the axis at height z
        d=Vector((math.cos(ang),math.sin(ang),0)); c=Vector((0,J['Spine1'][1],z)); h=body.ray_cast(c+d*.6,-d); return .6-h[3] if h[0] else .15
    if kind=='glasses':
        for sg in(-1,1):
            e=J['LEye'] if sg>0 else J['REye']; c=(e[0],e[1]-.027,e[2]-.001); P=[(c[0]+.0205*math.cos(q),c[1]-.001,c[2]+.0195*math.sin(q)) for q in np.linspace(0,2*math.pi,24,endpoint=False)]
            for i in range(24): a.cyl(P[i],P[(i+1)%24],.0009,(.12,.10,.07),1,5)
            a.cyl((c[0]+sg*.020,c[1],c[2]+.004),(sg*.073,c[1]+.075,c[2]+.006),.0009,(.12,.10,.07),1,5)
        a.cyl((-.012,J['LEye'][1]-.029,J['LEye'][2]+.004),(.012,J['LEye'][1]-.029,J['LEye'][2]+.004),.0009,(.12,.10,.07),1,5); S('Head'); return a,B
    if kind[:4]=='rect':   # rectangular black frames
        lr=[]
        for sg in(-1,1):
            e=J['LEye'] if sg>0 else J['REye']; c=(e[0]+sg*.002,e[1]-.0365,e[2]-.004); w,h=.0275,.0172; q=[(-w,h*.72),(-w*.90,h),(w*.90,h),(w,h*.72),(w*.955,-h*.62),(w*.80,-h),(-w*.80,-h),(-w*.955,-h*.62)]; P=[(c[0]+x,c[1]+.0035*abs(x*sg>0)*(x/w)**2,c[2]+z) for x,z in q]; lr.append(c)
            for i in range(8): a.cyl(P[i],P[(i+1)%8],.00125,(.012,.012,.013),1,6)
            a.cyl((c[0]+sg*w,c[1]+.0035,c[2]+h*.55),(sg*.074,c[1]+.030,c[2]+.007),.00125,(.012,.012,.013),1,6); a.cyl((sg*.074,c[1]+.030,c[2]+.007),(sg*.077,c[1]+.105,c[2]+.004),.00125,(.012,.012,.013),1,6)
        a.cyl((lr[0][0]+.0275,lr[0][1],lr[0][2]+.006),(lr[1][0]-.0275,lr[1][1],lr[1][2]+.006),.00125,(.012,.012,.013),1,6)
        # thick black hair in locks, with a fringe that falls over the forehead
        r=np.random.default_rng(11); hv=HEADBV[0]; ct=Vector((0,eye[1]+.092,eye[2]+.030)); front=eye[1]
        NS=3400
        for i in range(NS):
            u=i/NS; el=math.asin(1-u*1.02); az=i*2.39996+r.normal(0,.02); d=Vector((math.cos(az)*math.cos(el),math.sin(az)*math.cos(el),math.sin(el))); h=hv.ray_cast(ct+d*.4,-d)
            if not h[0]: continue
            p=h[0]; n=h[1] if h[1].dot(d)>0 else -h[1]; fr=-d.y
            if p.z<eye[2]+.060 and fr>.35: continue
            if p.z<eye[2]+.012 and abs(d.x)>.6 and d.y<.25: continue
            if p.z<eye[2]-.030: continue
            top=max(0,d.z); crown=fr>.15 or top>.62; tuft=math.sin(d.x*19+d.y*7)*.5+math.sin(d.x*8-d.y*15+1.3)*.5  # neighbours share a direction
            down=Vector((0,0,-1))
            if crown: g=Vector((.75+.35*tuft+r.normal(0,.07),-1.0,0)).normalized()+down*(.15+.45*max(0,fr))
            else: g=down+Vector((d.x*.10+r.normal(0,.06),d.y*.2-.30,0))
            g-=n*g.dot(n); g.normalize()
            L=(.054+.014*tuft+r.uniform(0,.012)) if crown else r.uniform(.020,.032); L*=.74 if fr>.5 else 1; L*=1 if not crown or abs(d.x)<.62 else .72; w=r.uniform(.0016,.0030) if crown else r.uniform(.0014,.0022)
            lift=(.26+.20*tuft)*min(1,top*1.4) if crown else .0; k=r.uniform(.7,1.35); col=(.0135*k,.0108*k,.0095*k); s=n.cross(g).normalized(); q=p-n*.002; dr=(g+n*lift).normalized(); sec=[]
            for j in range(5):
                t=j/4; wj=w*(1-t**2.4)+.0003; nn=s.cross(dr).normalized(); sec.append([tuple(q+s*wj),tuple(q+nn*wj*.5),tuple(q-s*wj),tuple(q-nn*wj*.5)]); q=q+dr*(L/4)
                hh=hv.find_nearest(q); off=(q-hh[0]).dot((q-ct).normalized()) if hh[0] else 1; dr=(dr+(-(q-ct).normalized()*.34 if off>.0035+.0125*top*(.7+.4*tuft) else (q-ct).normalized()*.20)+down*(.05+.10*(1-top))).normalized()
            a.loft(sec,col,0,False)
        S('Head')
        if kind=='rect': return a,B
    hel=dict(ger=(.215,.235,.21),gerw=(.60,.61,.62),emil=(.215,.235,.21),sov=(.25,.29,.17),ind=(.20,.22,.12))
    if kind[:4]=='rect': pass
    elif kind=='sovw':
        fur=(.33,.27,.20); a.loft([ring(hc,r,r*1.17,hc[2]+z) for z,r in((-.012,.100),(-.018,.113),(.0,.121),(.035,.122),(.050,.110))],fur,0); a.loft([ring(hc,r,r*1.17,hc[2]+z) for z,r in((.04,.106),(.085,.101),(.112,.080),(.124,.04))],(.40,.36,.27),0)
        for sg in(-1,1): a.box((hc[0]+sg*.101,hc[1]+.005,hc[2]-.052),(.028,.105,.115),fur,0,.012)
        a.box((hc[0],hc[1]-.128,hc[2]+.012),(.15,.030,.062),fur,0,.013); S('Head')
    else:
        g=t in('ger','emi','ger'); R=[(.124,.014 if t=='ind' else -.004),(.121,.030),(.113,.060),(.098,.086),(.074,.105),(.042,.116),(.012,.119)]
        rim=[(.151,-.056),(.146,-.047),(.133,-.030),(.126,-.014)] if g else [(.186,-.020),(.184,-.014),(.160,-.003),(.131,.004)] if t=='ind' else [(.139,-.042),(.136,-.034),(.128,-.020)]
        fr=.030 if g else .012; k=len(rim); sec=[ring(hc,r*.915,r*1.10,hc[2]+z,40,fr*(1-i/k)) for i,(r,z) in enumerate(rim)]+[ring(hc,r*.915,r*1.10,hc[2]+z,40) for r,z in R]
        a.loft(sec,hel[kind],1,False); a.loft([ring(hc,r*.915-.004,r*1.10-.004,hc[2]+z,40,fr*(1-i/k)) for i,(r,z) in enumerate(rim)]+[ring(hc,r*.915-.004,r*1.10-.004,hc[2]+z-.003,40) for r,z in R],(.06,.05,.045),0,False)
        jaw=J['MJaw']; ch=eye[2]-.105
        for sg in(-1,1): a.cyl((sg*.084,hc[1]-.010,hc[2]-.03),(sg*.068,hc[1]-.035,ch+.012),.0055,lea,1,6); a.cyl((sg*.068,hc[1]-.035,ch+.012),(0,eye[1]-.004,ch-.018),.0055,lea,1,6)
        S('Head')
    if kind=='rect_fly':   # fur collar and a scarf
        n_=J['Neck']
        r=np.random.default_rng(5); sec=[]; K=64; ph=r.uniform(0,6.28,(K,14))
        for i,q in enumerate(np.linspace(-math.pi/2+.26,1.5*math.pi-.26,K)):   # sheepskin collar
            e_=np.array((math.cos(q),math.sin(q),0)); o_=np.array((e_[0]*.090,n_[1]-.012+e_[1]*.082,n_[2]+.036-.034*max(0,-math.sin(q)))); f=.55+.45*math.sin(math.pi*min(1,max(0,min(i,K-1-i)/5+.1))/2)
            sec.append([tuple(o_+(e_*math.cos(t)*.017+np.array((0,0,1))*math.sin(t)*.027)*f*(1+.13*math.sin(ph[i,m]))) for m,t in enumerate(np.linspace(0,2*math.pi,14,endpoint=False))])
        a.loft(sec,(.50,.41,.29),0,False)
        S('Spine2')
    by=J['Spine1'][1]; z=J['Spine1'][2]-.01; A=np.linspace(0,2*math.pi,36,endpoint=False); r=np.array([fit(z,q) for q in A]); r=np.maximum(r,np.roll(r,1)*.5+np.roll(r,-1)*.5)+.007
    a.loft([[((r[i]+d)*math.cos(q),by+(r[i]+d)*math.sin(q),z+h) for i,q in enumerate(A)] for h,d in((-.022,-.004),(-.022,.004),(.022,.004),(.022,-.004))],lea,1,False)
    at=lambda ang,h=0,o=.0:(lambda q:(q*math.cos(ang),by+q*math.sin(ang),z+h))(fit(z+h,ang)+o); fr_=-math.pi/2
    a.box(at(fr_,0,.014),(.052,.010,.044),(.34,.34,.32) if t!='sov' else (.36,.30,.16),1,.003)
    if kind=='rect_fly': S('Spine'); return a,B
    for sg in(-1,1):
        if t!='sov':
            for i in range(3): q=fr_+sg*(.42+.27*i); p=at(q,-.018,.024); a.box(p,(.044,.034,.062),lea,1,.006,(0,0,q-fr_))
        else: q=fr_+sg*.62; a.box(at(q,-.02,.026),(.088,.044,.082),lea,1,.010,(0,0,q-fr_))
    q=math.pi/2+.65; a.box(at(q,-.085,.030),(.18,.070,.20),(.36,.34,.26),0,.03,(0,0,q-math.pi/2)); p=at(math.pi/2-.7,-.09,.045); a.cyl((p[0],p[1],p[2]+.075),(p[0],p[1],p[2]-.07),.050,(.27,.27,.22),0,12); S('Spine')
    if kind=='rect_fly': return a,B
    c=J['Spine2'][2]
    if t!='sov':
        pz=z+.13; o=fit(pz,math.pi/2)+.055; a.cyl((.17,by+o-.02,pz+.10),(-.02,by+o,pz-.10),.055,(.22,.24,.20),1,14); a.box((-.09,by+o-.01,pz+.05),(.15,.07,.14),(.38,.37,.28),0,.02); S('Spine1')
        for sg in(-1,1):  # shoulder straps
            P=[]
            for h in np.linspace(z+.01,J['L Clavicle'][2]+.055,9):
                x=sg*(.085+.02*(h-z)/.4); s=body.ray_cast(Vector((x,-1,h)),Vector((0,1,0))); 
                if s[0]: P.append((x,s[0][1]-.004,h))
            P=[(p[0],min(q[1] for q in P[max(0,k-1):k+2])+.001,p[2]) for k,p in enumerate(P)]; a.loft([[(p[0]-.014,p[1],p[2]),(p[0]-.014,p[1]-.006,p[2]),(p[0]+.014,p[1]-.006,p[2]),(p[0]+.014,p[1],p[2])] for p in P],lea,1,True)
        S('Spine2')
    else:
        # rolled greatcoat slung across the chest
        P=[]
        for q in np.linspace(0,2*math.pi,22,endpoint=False):
            zz=c+.05+.235*math.sin(q+.5); x=.155*math.cos(q); front=math.cos(q-.6)>=0; 
        a.box((0,by+fit(c-.03,math.pi/2)+.045,c-.05),(.25,.10,.27),(.40,.36,.25),0,.05); S('Spine2')
    return a,B
def build(name,film=True):
    c=W[name]; reset(); ar,P,low=load(c['body']); 
    for n in list(P):
        if c['head']!=c['body'] and n!='body' : bpy.data.objects.remove(P.pop(n))
    J=bones(ar)
    if c['head']!=c['body']:
        ar2,P2,l2=load(c['head']); J2=bones(ar2); d=Vector(J['Head']-J2['Head']); bpy.data.objects.remove(P2.pop('body'))
        for n,o in P2.items():
            o.parent=None; [setattr(k.co if 0 else v,'co',v.co+d) for v in o.data.vertices]
            if o.data.shape_keys:
                for kb in o.data.shape_keys.key_blocks:
                    q=np.empty(len(kb.data)*3); kb.data.foreach_get('co',q); q=q.reshape(-1,3)+np.array(d); kb.data.foreach_set('co',q.ravel())
            P[n]=o
        bpy.data.objects.remove(ar2)
    # trim caps off soldiers' own heads is not needed: heads come from civilians
    kind,cfg=c['paint']; bi=tex(c['body'],'body'); bn=tex(c['body'],'body','normal'); img=dict(cloth=lambda:cloth_paint(bi,bn,cfg),plain=lambda:plain(bi,cfg),flier=lambda:flier(bi,cfg),officer=lambda:officer(bi,bn,cfg))[kind](); hi=head_paint(tex(c['head'],'head'),c.get('hp',{}))
    if c['head'].startswith('Pilot'):
        q=np.asarray(hi).astype('f4')/255; y,x=np.mgrid[0:2048,0:2048]/2048; cap=(y>.70)&(x>.42); l=q.mean(2); s=q.max(2)-q.min(2); g=cv2.dilate(((s>.15)&cap).astype('u1'),np.ones((9,9))); q2=cv2.inpaint((q*255).astype('u1'),g,5,cv2.INPAINT_TELEA).astype('f4')/255; top=(y<.88)&cap&(x<.92); z=q2.mean(2); cc=np.array((.25,.27,.235),'f4')*np.clip(z/.09,.6,1.5)[...,None]; q2=np.where(cap[...,None],np.where((y<.865)[...,None],cc,q2),q); hi=Image.fromarray((np.clip(q2,0,1)*255).astype('u1'))
    ob=[]; o=P['body']; o.data.materials.clear(); o.data.materials.append(mat_tex(name+'_body',img,bn,.86)); o.name='body'; ob.append(o)
    o=P['head']; o.data.materials.clear(); o.data.materials.append(mat_tex(name+'_head',hi,tex(c['head'],'head','normal'),.62)); o.name='head'; ob.append(o)
    if c.get('nohair') and 'opacity' in P: bpy.data.objects.remove(P.pop('opacity'))
    if 'opacity' in P:
        o=P['opacity']; oi=tex(c['head'],'opacity'); 
        if c.get('hair'): q=np.array(oi.convert('RGBA')).astype('f4'); l=q[...,:3].mean(2,keepdims=True); q[...,:3]=np.clip(l*np.array(c['hair']),0,255); oi=Image.fromarray(q.astype('u1'))
        o.data.materials.clear(); o.data.materials.append(mat_tex(name+'_hair',oi,None,.6,True)); o.name='hair'; ob.append(o)
    if c.get('nohair'):
        h_=P['head']; ez=float((J['LEye'][2]+J['REye'][2])/2); wd=lambda z:1+.155*math.exp(-((z-(ez-.066))/.048)**2)
        for vs in ([h_.data.vertices]+([kb.data for kb in h_.data.shape_keys.key_blocks] if h_.data.shape_keys else [])):
            for v in vs: v.co.x*=wd(v.co.z)*(1+.16*math.exp(-(v.co.x/.021)**4-((v.co.z-(ez-.043))/.013)**2))
    for o in ob:
        me=o.data; me.materials[0]; [setattr(p,'material_index',0) for p in me.polygons]; me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
        try:
            if me.has_custom_normals: bpy.context.view_layer.objects.active=o; bpy.ops.mesh.customdata_custom_splitnormals_clear()
        except Exception: pass
        if me.shape_keys:
            bpy.context.view_layer.objects.active=o
            for kb in list(me.shape_keys.key_blocks)[1:]:
                if o.name!='head' or kb.name not in KEYS: o.shape_key_remove(kb)
                else: kb.name=KEYS[kb.name]; kb.value=0
            if o.name!='head': o.shape_key_clear()
    if c.get('gear'):
        P_=[];F_=[]
        hh_=[o for o in ob if o.name=='head'][0]; HEADBV[0]=BVHTree.FromPolygons([v.co[:] for v in hh_.data.vertices],[list(p.vertices) for p in hh_.data.polygons])
        for o in ob[:1]: k=len(P_); P_+=[v.co[:] for v in o.data.vertices]; F_+=[[i+k for i in p.vertices] for p in o.data.polygons]
        keep=[f for f in F_ if all(abs(P_[i][0])<.24 for i in f)]; bv=BVHTree.FromPolygons([Vector(p) for p in P_],keep); a,Bn=gear(c['gear'],J,bv); g=obj(a,'gear',[mat('g_cloth',.95),mat('g_hard',.55,.15)],aod=.25,sharp=.9)
        for b in set(Bn): vg=g.vertex_groups.new(name='Bip01 '+b); vg.add([i for i,x in enumerate(Bn) if x==b],1,'REPLACE')
        ob.append(g)
        if c['gear'] not in('glasses',) and not c['gear'].startswith('rect'): # hide hair above the helmet rim
            h=[o for o in ob if o.name=='head'][0]; eye=(J['LEye']+J['REye'])/2; hz=eye[2]+.040; cy=eye[1]+.090
            for n in ('head','hair'):
                for o in ob:
                    if o.name==n and n=='hair':
                        bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.co.z>hz-.02],context='VERTS'); bm.to_mesh(o.data); bm.free()
            def squash(p):
                if p[2]>hz-.012:
                    dx,dy=p[0],(p[1]-cy)/1.19; r=math.hypot(dx,dy); t=min(1,max(0,(p[2]-hz+.012)/.1)); lim=.103*math.sqrt(max(0,1-(t*.82)**2)); s=min(1,lim/max(r,1e-6)); return (dx*s,cy+dy*s*1.19,min(p[2],hz+.105))
                return p
            me=h.data; base_=[squash(v.co[:]) for v in me.vertices]; org=[v.co[:] for v in me.vertices]
            if me.shape_keys:
                for kb in me.shape_keys.key_blocks:
                    for i,v in enumerate(kb.data): 
                        if base_[i]!=org[i]: v.co=base_[i]
            for i,v in enumerate(me.vertices): v.co=base_[i]
    ar.location.z=0
    for o in ob:
        o.parent=ar; o.matrix_parent_inverse=Matrix(); [o.modifiers.remove(m) for m in list(o.modifiers) if m.type=='ARMATURE']; m=o.modifiers.new('a','ARMATURE'); m.object=ar
    ar.name='rig'; ar.location=(0,0,-low); bpy.context.view_layer.update(); return ar,ob,J,low
def exportc(name,out,morph=True):
    bpy.ops.object.select_all(action='SELECT'); bpy.ops.export_scene.gltf(filepath=out,export_format='GLB',export_animations=False,export_morph=morph,export_morph_normal=False,export_skins=True,export_def_bones=False,export_yup=True,export_apply=False,export_vertex_color='ACTIVE',export_all_vertex_colors=False,export_active_vertex_color_when_no_material=True,export_image_format='AUTO',export_all_influences=False)
if __name__=='__main__':
    for n in (sys.argv[1:] or list(W)):
        try: build(n); exportc(n,TMP+n+'.glb'); print('OK',n,os.path.getsize(TMP+n+'.glb')//1024,flush=True)
        except Exception: import traceback; traceback.print_exc(); print('FAIL',n,flush=True)
