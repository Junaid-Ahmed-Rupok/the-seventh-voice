from sc import *; from port import *
import port
def pscene():
    bpy.ops.wm.read_factory_settings(use_empty=True); s=port.scene(int(900*K),int(1150*K),int(os.environ.get('SPP',72))); s.view_settings.look='AgX - Medium High Contrast'; s.view_settings.exposure=.35; return s
K=float(os.environ.get('K',1)); P={}
def fin(h,name,to=-.03,dx=.22,k=1.): 
    e=h.ec; light(h,k=k); cam((e[0]+dx,e[1]-1.25,e[2]+.015),(e[0]+.005,e[1]+.06,e[2]+to-.012),92,1.24,5.6); s=bpy.context.scene; s.render.filepath=OUT+'p_'+name+'.png'; t=time.time(); bpy.ops.render.render(write_still=True); print('RENDER',name,round(time.time()-t),flush=True)
def lapelcoat(h,col,off=.018):
    f=fabric(col,700,.95,.35); h.garment(f,off,bottom=.8,sm=20)
    for p in([(.10,.05),(.75,.02),(1.12,-.55),(.88,-.80),(.98,-1.0),(.12,-2.2),(.02,-2.2)],): 
        for q in(p,[(-x,z) for x,z in p][::-1]): h.panel([(x*h.u,h.zt+z*h.u) for x,z in q],f,.011,.007,.0032,sub=2)
    return f
def veith():
    h=Human('male',(0,0,1),50,fat=-.3,mods={'head/head-rectangular':.45,'nose/nose-hump-incr':.5,'cheek/l-cheek-bones-incr':.5,'eyes/l-eye-bag-incr':.35,'chin/chin-prominent-incr':.3},skincol=(.66,.46,.36),eye=(.12,.17,.2),seed=2)
    h.hair((.03,.022,.017),'back',.05,n=16000,grey=.25,side=.1); h.brows((.03,.022,.017)); h.beard(n=5000,l=.0009,grey=.2); lapelcoat(h,(.030,.031,.036)); wrap(h,fabric((.30,.28,.24),900,.95,.4),big=.012,h_=.07); fedora(h,fabric((.035,.035,.04)),fabric((.012,.012,.012))); glasses(h); fin(h,'veith',-.05)
def emil():
    h=Human('male',(0,0,1),19,fat=-.25,mods={'head/head-oval':.6,'nose/nose-scale-horiz-decr':.3,'ears/l-ear-scale-incr':.2,'expression/units/caucasian/eyebrows-left-inner-up':.35,'expression/units/caucasian/eyebrows-right-inner-up':.35},skincol=(.74,.52,.42),eye=(.10,.15,.12),flush=.6,seed=5)
    h.brows((.10,.065,.035),.9,420); h.beard((.10,.065,.035),n=1800,l=.0008); lapelcoat(h,(.085,.09,.078)); hood(h,fabric((.13,.13,.115),600,.95,.4),.016); wrap(h,fabric((.10,.10,.09),500,.95,.4),big=.017,h_=.085,seed=3); helmet(h,mat((.10,.105,.095),.6,.25,9,.5,.35,60,.002)); fin(h,'emil',-.045)
def vera():
    h=Human('female',(0,0,1),34,fat=-.35,mods={'head/head-oval':.4,'cheek/l-cheek-bones-incr':.6,'eyes/l-eye-bag-incr':.25,'chin/chin-width-decr':.3},skincol=(.70,.49,.39),eye=(.13,.13,.08),flush=.55,seed=7)
    h.hair((.05,.03,.018),'side',.05,n=9000,hl=.56); h.brows((.05,.032,.02),.75,420,up=.001); lapelcoat(h,(.10,.075,.055)); hood(h,fabric((.20,.05,.045),420,.95,.45,var=.3),.017,seed=4); wrap(h,fabric((.19,.05,.045),420,.95,.45),big=.014,h_=.07,seed=5); fin(h,'vera',-.05)
def tahmina():
    h=Human('female',(0,.25,.75),38,fat=.05,mods={'head/head-oval':.5,'nose/nose-scale-horiz-incr':.15,'mouth/mouth-scale-vert-incr':.3},skincol=(.46,.27,.17),eye=(.045,.022,.012),flush=.15,seed=9)
    h.hair((.012,.008,.007),'long',.30,n=30000,k=14,rad=.00007); h.brows((.012,.008,.007),1.,600); f=fabric((.03,.10,.12),1200,.8,.3); h.garment(f,.012,bottom=.8); wrap(h,fabric((.36,.13,.05),1000,.8,.5),big=.013,h_=.07,seed=8); fin(h,'tahmina',-.05)
if __name__=='__main__':
    for n in sys.argv[1:]:
        try: pscene(); globals()[n]()
        except Exception: import traceback; traceback.print_exc()
