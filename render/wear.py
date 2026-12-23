from human import *
def pol(h,pts): # points in units u relative to (0, zt)
    return [(x*h.u,h.zt+z*h.u) for x,z in pts]
def mir(p): return [(-x,z) for x,z in p][::-1]
def plain(col,rough=.6,metal=0):
    m,t,b=nt('pl'); b.inputs['Base Color'].default_value=(*col,1); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal; return m
def suit(h,col=(.035,.036,.042),shirt=(.55,.53,.48),tie=(.03,.028,.04),off=.013,coat=False):
    f=fabric(col); sh=fabric(shirt,1500,.8,.15,False,.06); tm=fabric(tie,1200,.5,.2,True,.2)
    h.garment(f,off); sb=h.gb
    # shirt V, tie, lapels
    h.panel(pol(h,[(-.42,.12),(.42,.12),(.30,-.5),(.03,-2.0),(-.03,-2.0),(-.30,-.5)]),sh,.0015,.002)
    k=pol(h,[(-.10,.02),(.10,.02),(.065,-.17),(-.065,-.17)]); h.panel(k,tm,.013,.012,.004,sub=2)
    h.panel(pol(h,[(-.06,-.14),(.06,-.14),(.16,-1.9),(-.16,-1.9)]),tm,.0065,.004,.005)
    L=[(.40,.16),(.56,.10),(.86,-.42),(.70,-.52),(.80,-.70),(.10,-2.05),(.02,-2.05),(.30,-.55)]
    if coat: L=[(.40,.2),(.62,.12),(1.08,-.38),(.82,-.60),(1.0,-.85),(.16,-2.2),(.02,-2.2),(.30,-.55)]
    for p in(L,mir(L)): h.panel(pol(h,p),f,.0085,.0045,.005)
    h.collar(sh,.034,gap=.25,flare=.008); h.collar(f,.028,gap=1.5,flare=.02,z=h.zt-.016)
def shirtonly(h,col,off=.009,band=False,open_=.0):
    f=fabric(col,1300,.85,.2,False,.12); h.garment(f,off,sm=14); h.panel(pol(h,[(-.09,.0),(.09,.0),(.09,-2.2),(-.09,-2.2)]),f,.003,.002)
    bt=plain((.5,.45,.36),.4)
    for z in(-.25,-.95,-1.65):
        r=h.gb.ray_cast(Vector((0,-2,h.zt+z*h.u)),Vector((0,1,0))); bpy.ops.mesh.primitive_cylinder_add(radius=.0055,depth=.003,location=(0,r[0][1]-.006,h.zt+z*h.u),rotation=(1.57,0,0)); bpy.context.object.data.materials.append(bt)
    h.collar(f,.034 if not band else .028,gap=.35+open_,flare=.012,fold=not band)
