"""Battle versions of the soldiers: one mesh, one atlas, 16 bones, two levels of detail."""
from cast import *; import json
from mathutils import Quaternion,Euler
GRP={'Pelvis':'hips','Spine':'spine','Spine1':'spine','Spine2':'chest','Neck':'chest','Head':'head'}
for S in 'LR': GRP.update({f'{S} Clavicle':'chest',f'{S} UpperArm':'armU'+S,f'{S} Forearm':'armL'+S,f'{S} Hand':'hand'+S,f'{S} Thigh':'legU'+S,f'{S} Calf':'legL'+S,f'{S} Foot':'foot'+S,f'{S} Toe0':'foot'+S})
BO=[('hips',None,'Pelvis'),('spine','hips','Spine'),('chest','spine','Spine2'),('head','chest','Head')]
for S in 'LR': BO+=[('armU'+S,'chest',S+' UpperArm'),('armL'+S,'armU'+S,S+' Forearm'),('hand'+S,'armL'+S,S+' Hand'),('legU'+S,'hips',S+' Thigh'),('legL'+S,'legU'+S,S+' Calf'),('foot'+S,'legL'+S,S+' Foot')]
def g_(n):
    n=n.replace('Bip01 ','')
    if n in GRP: return GRP[n]
    if 'Finger' in n: return 'hand'+n[0]
    return 'head'
def atlas(name):
    B=Image.open(TMP+name+'_body.png').convert('RGB').resize((1024,1024),Image.LANCZOS); H=Image.open(TMP+name+'_head.png').convert('RGB').resize((1024,1024),Image.LANCZOS); a=Image.new('RGB',(2048,1024)); a.paste(B,(0,0)); a.paste(H,(1024,0)); a.paste((255,255,255),(1024,0,1040,16)); a.save(TMP+name+'_war.png')
    b=Image.open(TMP+name+'_body_n.png').resize((1024,1024)); h=Image.open(TMP+name+'_head_n.png').resize((1024,1024)); n=Image.new('RGB',(2048,1024)); n.paste(b,(0,0)); n.paste(h,(1024,0)); n.paste((128,128,255),(1024,0,1040,16)); n.save(TMP+name+'_war_n.png')
def make(name):
    ar,ob,J,low=build(name); atlas(name)
    for pb in ar.pose.bones:   # hands closed round a rifle
        k=pb.name.replace('Bip01 ','')
        if 'Finger' in k:
            pb.rotation_mode='QUATERNION'; f=k.split('Finger')[1]; s=1 if k[0]=='L' else 1
            ang=(0,0,-.35) if f.startswith('0') else (0,0,-1.0 if len(f)==1 else -.95)
            pb.rotation_quaternion=Euler(ang).to_quaternion()
    bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); parts=[]
    for o in ob:
        if o.name.startswith('hair'): continue
        gn=[g.name for g in o.vertex_groups]; me=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); W_=np.zeros((len(me.vertices),len(BO)),'f4'); names=[b[0] for b in BO]
        for v in o.data.vertices:
            for g in v.groups: W_[v.index,names.index(g_(gn[g.group]))]+=g.weight
        W_/=np.maximum(W_.sum(1,keepdims=True),1e-6); print(o.name,[c.name for c in me.color_attributes],[u.name for u in me.uv_layers]) if name in('sov','ger2') else 0; n=bpy.data.objects.new('p',me); bpy.context.collection.objects.link(n); n.matrix_world=o.matrix_world.copy()
        for i,b in enumerate(names):
            g=n.vertex_groups.new(name=b); 
            for q in np.where(W_[:,i]>.01)[0]: g.add([int(q)],float(W_[q,i]),'REPLACE')
        nl=len(me.loops); isg=o.name.startswith('gear'); uv=np.zeros((nl,2),'f4')
        if not isg: a=np.empty(nl*2,'f4'); me.uv_layers[0].data.foreach_get('uv',a); a=a.reshape(-1,2)%1.0; uv[:,0]=a[:,0]*.5+(.5 if o.name.startswith('head') else 0); uv[:,1]=a[:,1]
        else: uv[:]=(.5035,.993)
        while me.uv_layers: me.uv_layers.remove(me.uv_layers[0])
        l=me.uv_layers.new(name='uv'); l.data.foreach_set('uv',uv.ravel())
        if isg: src=np.empty(len(me.vertices)*4,'f4'); me.color_attributes['Col'].data.foreach_get('color',src); [me.color_attributes.remove(c) for c in list(me.color_attributes)]
        else: src=np.ones(len(me.vertices)*4,'f4'); [me.color_attributes.remove(c) for c in list(me.color_attributes)]
        ca=me.color_attributes.new('Col','FLOAT_COLOR','POINT'); ca.data.foreach_set('color',src); parts.append(n)
    for o in ob: bpy.data.objects.remove(o)
    J=bones(ar); bpy.data.objects.remove(ar); bpy.ops.object.select_all(action='DESELECT'); [p.select_set(True) for p in parts]; bpy.context.view_layer.objects.active=parts[0]; bpy.ops.object.transform_apply(location=True,rotation=True,scale=True); bpy.ops.object.join(); o=bpy.context.view_layer.objects.active; o.name='soldier'; me=o.data; me.materials.clear(); m=mat_tex(name+'_warm',Image.open(TMP+name+'_war.png'),None,.85); t=m.node_tree; j=t.nodes.new('ShaderNodeTexImage'); j.image=bpy.data.images.load(TMP+name+'_war_n.png'); j.image.colorspace_settings.name='Non-Color'; q=t.nodes.new('ShaderNodeNormalMap'); t.links.new(j.outputs[0],q.inputs['Color']); t.links.new(q.outputs[0],t.nodes['Principled BSDF'].inputs['Normal']); m.name='skin'; me.materials.append(m); me.polygons.foreach_set('material_index',[0]*len(me.polygons)); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); me.color_attributes.active_color=me.color_attributes['Col']; me.color_attributes.render_color_index=me.color_attributes.find('Col')
    A=bpy.data.armatures.new('rig'); ro=bpy.data.objects.new('rig',A); bpy.context.collection.objects.link(ro); bpy.context.view_layer.objects.active=ro; bpy.ops.object.mode_set(mode='EDIT')
    for nm,pa,src in BO:
        b=A.edit_bones.new(nm); p=Vector(J[src]); 
        if nm=='spine': p=Vector(J['Spine'])+Vector((0,0,.10))
        b.head=p; b.tail=p+Vector((0,0,.08)); b.roll=0
        if pa: b.parent=A.edit_bones[pa]
    bpy.ops.object.mode_set(mode='OBJECT'); o.parent=ro; md=o.modifiers.new('a','ARMATURE'); md.object=ro; return o,{k:J[s].round(3).tolist() for k,_,s in BO}
def dec(o,r):
    d=o.modifiers.new('d','DECIMATE'); d.ratio=r; bpy.context.view_layer.objects.active=o; bpy.ops.object.modifier_move_to_index(modifier='d',index=0); bpy.ops.object.modifier_apply(modifier='d')
def leg_moves():
    AN='/home/claude/work/ext/rbx/Assets/Animations/all_animations_max_motextr_'; reset(); a,P,l=load('Military_Male_05'); Y=Matrix(((1,0,0),(0,0,1),(0,-1,0))); R={k:(Y@(a.matrix_world@a.data.bones['Bip01 '+s].matrix_local).to_3x3()@Y.transposed()) for k,_,s in BO}; out={}
    for nm,f in dict(run='xy/m_run_neutral',sprint='xy/m_run_fast_01',walk='xy/m_walk_neutral',hurt='xy/m_run_injured').items():
        reset(); bpy.ops.import_scene.fbx(filepath=f'{AN}{f}.max.fbx'); ar=[o for o in bpy.data.objects if o.type=='ARMATURE'][0]; sc=bpy.context.scene; fr=ar.animation_data.action.frame_range; n=int(fr[1]-fr[0]); F=[]
        P0=None
        for i in range(n):
            sc.frame_set(int(fr[0])+i); row=[]; 
            for k,_,s in BO:
                M_=(ar.matrix_world@ar.pose.bones['Bip01 '+s].matrix); d=(Y@M_.to_3x3().normalized()@Y.transposed())@R[k].normalized().transposed(); q=d.to_quaternion(); row+=[round(q.x,4),round(q.y,4),round(q.z,4),round(q.w,4)]
                if k=='hips': t=Y@M_.translation; hy=t.y
            F.append([round(hy,4)]+row)
        sc.frame_set(int(fr[0])); p0=(Y@(ar.matrix_world@ar.pose.bones['Bip01 Pelvis'].matrix).translation).copy(); sc.frame_set(int(fr[0])+n); p1=Y@(ar.matrix_world@ar.pose.bones['Bip01 Pelvis'].matrix).translation; out[nm]=dict(n=n,s=round((p1-p0).length/n*30,3),f=F); print(nm,n,out[nm]['s'],hy)
    json.dump(dict(b=[b[0] for b in BO],c=out),open('/home/claude/the-seventh-voice/assets/war/legs.json','w'),separators=(',',':'))
if __name__=='__main__':
    if 'legs' in sys.argv: leg_moves()
    for n in [x for x in sys.argv[1:] if x!='legs']:
        o,J=make(n); print(n,len(o.data.polygons),J['hips'],J['head'],J['handL']); exportc(n,TMP+n+'_w.glb',False); dec(o,.13); exportc(n,TMP+n+'_wf.glb',False); print('OK',len(o.data.polygons),flush=True)
