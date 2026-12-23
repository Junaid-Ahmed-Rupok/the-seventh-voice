"""Motion capture (Microsoft Rocketbox, MIT) packed as int16 quaternions."""
import sys,os,json; from cast import *
from mathutils import Quaternion
AN='/home/claude/work/ext/rbx/Assets/Animations/all_animations_max_motextr_'
# name: (file, start s, length s (0 = whole), loop)
C=dict(run=('xy/m_run_neutral',0,0),sprint=('xy/m_run_fast_01',0,0),walk=('xy/m_walk_neutral',0,0),walk2=('xy/m_walk_neutral_02',0,0),stroll=('xy/m_walk_slow_01',0,0),limp=('xy/m_walk_bruised',0,0),hurt=('xy/m_run_injured',0,0),fwalk=('xy/f_walk_neutral',0,0),
 idle=('static/m_idle_neutral_01',0,8),idle2=('static/m_idle_neutral_03',0,8),breathe=('static/m_idle_breathe_01',0,7),look=('static/m_idle_look_around_01',0,8),nervous=('static/m_idle_nervous_01',0,8),wait=('static/m_idle_waiting_01',0,8),angry=('static/m_idle_angry_01',0,7),cough=('static/m_idle_cough_01',0,6),
 talk=('static/m_gestic_talk_neutral_01',1,9),talk2=('static/m_gestic_talk_neutral_02',1,9),calm=('static/m_gestic_talk_relaxed_01',1,9),sad=('static/m_gestic_talk_sad_01',1,8),listen=('static/m_gestic_listen_neutral_01',0,9),lsad=('static/m_gestic_listen_sad_01',0,8),lnerv=('static/m_gestic_listen_nervous_01',0,8),nod=('static/m_gestic_listen_accept_01',0,6),think=('static/m_gestic_thoughtful_01',0,9),present=('static/m_gestic_presentation_right_01',0,6),shrug=('static/m_gestic_shrug_01',0,3),
 crouch=('static/m_crouch_idle',0,7),sit=('static/m_sit_chair_idle_neutral_01',0,9),sitb=('static/m_sit_chair_breathe_01',0,8),sitth=('static/m_sit_chair_gestic_thoughtful',0,8),sitt=('static/m_sit_table_idle_neutral_01',0,8),work=('static/m_work_table',0,9),docs=('static/m_documents_idle',0,8),docsc=('static/m_documents_check',0,8),knock=('static/m_knock_door',0,4),
 fidle=('static/f_idle_neutral_01',0,8),fbreathe=('static/f_idle_breathe_01',0,7),ftalk=('static/f_gestic_talk_neutral_01',1,9),ftalk2=('static/f_gestic_talk_neutral_02',1,9),fsad=('static/f_gestic_talk_sad_01',1,8),flisten=('static/f_gestic_listen_neutral_01',0,8),flsad=('static/f_gestic_listen_sad_01',0,8),fcrouch=('static/f_crouch_idle',0,7),fsit=('static/f_sit_chair_idle_neutral_01',0,8),fangry=('static/f_idle_angry_01',0,7))
FACE=['Eye','Jaw','Lip','Tongue','Mouth','Masseter','Caninus','Cheek','brow','Nose','Nub','Footsteps']
Y=Matrix(((1,0,0,0),(0,0,1,0),(0,-1,0,0),(0,0,0,1))); FPS=20; BL=None; blob=[]; out={}; off=0
for name,(f,st,ln) in C.items():
    reset(); p=f'{AN}{f}.max.fbx'
    if not os.path.exists(p): print('MISSING',name); continue
    bpy.ops.import_scene.fbx(filepath=p); ar=[o for o in bpy.data.objects if o.type=='ARMATURE'][0]; sc=bpy.context.scene; fr=ar.animation_data.action.frame_range; tot=(fr[1]-fr[0])/30
    if BL is None: BL=[b.name for b in ar.data.bones if not any(k in b.name for k in FACE)]
    st=min(st,max(0,tot-ln)); L=min(ln or tot,tot-st); n=max(2,int(round(L*FPS))); ex=0 if not ln else min(9,int((tot-st-L)*FPS)); Q=np.zeros((n+ex,len(BL),4),'f4'); T=np.zeros((n+ex,3),'f4')
    for i in range(n+ex):
        t=fr[0]+(st+i/FPS)*30; sc.frame_set(int(t),subframe=t-int(t)); 
        for k,b in enumerate(BL):
            pb=ar.pose.bones[b]
            if pb.parent: m=pb.parent.matrix.inverted()@pb.matrix; q=m.to_quaternion()
            else: m=Y@ar.matrix_world@pb.matrix; q=m.to_quaternion(); T[i]=m.translation
            if i and Q[i-1,k]@np.array(q)<0: q=-q
            Q[i,k]=q
    sp=0
    if f[:2]=='xy':
        d=(T[n-1]-T[0])/(n-1); sp=float(np.hypot(d[0],d[2])*FPS); T[:,0]-=T[0,0]+d[0]*np.arange(n+ex); T[:,2]-=T[0,2]+d[2]*np.arange(n+ex)
    else: T[:,0]-=T[:,0].mean(); T[:,2]-=T[:,2].mean()
    if ex: # cross-fade the loop
        for i in range(ex):
            w=1-(i+1)/(ex+1); a=Q[i]; b=Q[n+i].copy(); s=np.sign((a*b).sum(1,keepdims=True)); s[s==0]=1; b*=s; Q[i]=a*(1-w)+b*w; Q[i]/=np.linalg.norm(Q[i],axis=1,keepdims=True); T[i]=T[i]*(1-w)+T[n+i]*w
        Q=Q[:n];T=T[:n]
    # facing at start
    out[name]=dict(n=n,o=off,s=round(sp,3),l=1 if (ex or f[:2]=='xy') else 0); a=np.concatenate([np.round(T*8000).astype('<i2').reshape(n,-1),np.round(np.clip(Q[:,:,[1,2,3,0]],-1,1)*32767).astype('<i2').reshape(n,-1)],1); blob.append(a.tobytes()); off+=a.size
    print(name,n,'spd',round(sp,2),'y',T[:,1].min().round(2),T[:,1].max().round(2),'fps',FPS,'tot',round(tot,1),'d',(T[-1]-T[0]).round(2),flush=True)
O='/home/claude/the-seventh-voice/assets/cast/'; open(O+'moves.bin','wb').write(b''.join(blob)); json.dump(dict(fps=FPS,bones=[b.replace('Bip01 ','').replace(' ','_') for b in BL],raw=BL,clips=out),open(O+'moves.json','w'),separators=(',',':')); print(len(BL),os.path.getsize(O+'moves.bin')//1024,'KB')
