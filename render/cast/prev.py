from cast import *
def shot(n,cam,to,lens,f,res=(420,620)):
    s=bpy.context.scene; s.render.engine='CYCLES'; s.cycles.samples=24; s.cycles.use_denoising=True; s.render.resolution_x,s.render.resolution_y=res; s.view_settings.view_transform='AgX'; w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.25,.28,.33,1); w.node_tree.nodes['Background'].inputs[1].default_value=.6
    c=bpy.data.cameras.new('c'); c.lens=lens; o=bpy.data.objects.new('c',c); s.collection.objects.link(o); o.location=cam; o.rotation_euler=(Vector(to)-Vector(cam)).to_track_quat('-Z','Y').to_euler(); s.camera=o
    if not bpy.data.lights: l=bpy.data.lights.new('l','AREA'); l.energy=90; l.size=.8; k=bpy.data.objects.new('l',l); s.collection.objects.link(k); k.location=(-1.6,-1.8,2.6); k.rotation_euler=(Vector((0,0,1.3))-k.location).to_track_quat('-Z','Y').to_euler()
    s.render.filepath=f; bpy.ops.render.render(write_still=True)
L=sys.argv[1:]; ims=[]
for n in L:
    ar,ob,J,low=build(n)
    for m in bpy.data.materials:
        if m.name.startswith('g_'): t=m.node_tree or (setattr(m,'use_nodes',True),m.node_tree)[1]; v=t.nodes.new('ShaderNodeVertexColor'); v.layer_name='Col'; t.links.new(v.outputs[0],t.nodes['Principled BSDF'].inputs['Base Color'])
    e=(J['LEye'][2]+J['REye'][2])/2-low; shot(n,(.9,-3.6,1.25),(0,0,.95),52,f'/tmp/p_{n}0.png'); shot(n,(.28,-1.05,e+.03),(0,-.02,e-.03),70,f'/tmp/p_{n}1.png'); 
    if len(L)<4: shot(n,(-1.2,3.2,1.4),(0,0,1.1),62,f'/tmp/p_{n}2.png')
k=3 if len(L)<4 else 2; c=Image.new('RGB',(420*min(4,len(L))*(1),620*k*((len(L)+3)//4)))
for i,n in enumerate(L):
    for j in range(k): c.paste(Image.open(f'/tmp/p_{n}{j}.png').convert('RGB'),(420*(i%4),620*(j+k*(i//4))))
c.save('/tmp/prev.png')
