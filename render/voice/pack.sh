set -e
A=/home/claude/the-seventh-voice; mkdir -p $A/assets/voice $A/render/voice; cd /home/claude/work/vo; node ext.js > ext.txt
python3 - <<'P'
import json,subprocess,shutil,os,glob
A='/home/claude/the-seventh-voice/assets/voice/'; L=json.load(open('lines.json')); B=json.load(open('barks.json')); d={}
want=[o['k'] for o in L]+[k for l in B.values() for k in l]
for f in glob.glob(A+'*.mp3'): os.remove(f)
miss=[o for o in L if not os.path.exists(f"out/{o['k']}.mp3")]
for k in want:
    f=f'out/{k}.mp3'
    if not os.path.exists(f): continue
    shutil.copy(f,A); x=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f])); 
    if k in {o['k'] for o in L}: d[k]=round(x,2)
open(A+'../../js/voice-list.js','w').write('/* length in seconds of each recorded line; see render/voice */\nwindow.VOICES='+json.dumps(d,separators=(',',':'))+';\nwindow.BARKS='+json.dumps(B,separators=(',',':'))+';\n')
print(len(d),'lines',round(sum(d.values())/60,1),'min; missing',[(o['w'],o['t'][:50]) for o in miss])
P
du -sh $A/assets/voice
