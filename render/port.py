import sys,bpy,math,time; sys.path.insert(0,'/home/claude/work/r'); from human import *
def scene(w,h,spp,transparent=True):
    s=bpy.context.scene; s.render.engine='CYCLES'; s.cycles.samples=spp; s.cycles.use_denoising=True; s.cycles.denoiser='OPENIMAGEDENOISE'; s.cycles.use_adaptive_sampling=True; s.cycles.adaptive_threshold=.02
    s.render.resolution_x=w; s.render.resolution_y=h; s.render.film_transparent=transparent; s.render.threads_mode='AUTO'; s.view_settings.view_transform='AgX'; s.render.image_settings.file_format='PNG'; s.render.image_settings.color_mode='RGBA' if transparent else 'RGB'
    s.cycles.max_bounces=6; s.render.use_persistent_data=False; return s
def area(loc,to,size,e,col):
    l=bpy.data.lights.new('a','AREA'); l.energy=e; l.size=size; l.color=col; o=bpy.data.objects.new('a',l); bpy.context.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); return o
def cam(loc,to,lens,dof=None,f=2.8):
    c=bpy.data.cameras.new('c'); c.lens=lens; o=bpy.data.objects.new('c',c); bpy.context.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); bpy.context.scene.camera=o
    if dof: c.dof.use_dof=True; c.dof.focus_distance=dof; c.dof.aperture_fstop=f
    return o
def light(h,warm=(1,.72,.45),cool=(.45,.6,1),k=1.):
    e=h.ec; area((e[0]-.9,e[1]-.75,e[2]+.45),e,.45,17*k,warm); area((e[0]+.9,e[1]+.7,e[2]+.35),e,.5,16*k,cool); area((e[0]+.7,e[1]-1.3,e[2]),e,1.2,3.2*k,cool)
    bpy.context.scene.world=bpy.data.worlds.new('w'); bpy.context.scene.world.color=(.01,.01,.012)
