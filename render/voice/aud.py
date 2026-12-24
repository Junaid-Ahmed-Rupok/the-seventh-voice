from lib import *
import sherpa_onnx,time,sys
d='x_wh/sherpa-onnx-whisper-base.en/base.en-'
R=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=d+'encoder.int8.onnx',decoder=d+'decoder.int8.onnx',tokens=d+'tokens.txt',num_threads=2)
def asr(a,sr):
    s=R.create_stream(); s.accept_waveform(sr,a.astype(np.float32)); R.decode_stream(s); return s.result.text.strip()
def f0(a,sr):
    n=int(sr*.04); o=[]
    for i in range(0,len(a)-n*2,n):
        x=a[i:i+n*2]
        if np.sqrt((x**2).mean())<.03: continue
        c=np.correlate(x,x,'full')[len(x)-1:]; lo,hi=int(sr/400),int(sr/60); k=lo+c[lo:hi].argmax()
        if c[k]>.5*c[0]: o.append(sr/k)
    return (round(np.median(o)),round(np.std(o))) if o else None
T={'junaid':"I was born fifty-six years after it. I know how it ends. The answers are always true.",'emil':"He's got a pistol, Professor. One week of leave for every month you lived. I never took one day.",'veith':"You built CHRONOS. I paid for it. I was your sponsor. You always suffer, and you always tell me.",'hitler':"If he is a prophet, he will live. There is no such thing.",'vera':"They took my father in thirty-seven, for a joke. I'm here because this is my street."}
C=[('junaid',{'hm_omega':1},None,1),('junaid',{'hm_omega':.5,'bm_george':.5},None,.95),('junaid',{'hm_psi':.6,'am_michael':.4},None,.95),('junaid',{'hm_omega':.6,'am_michael':.4},None,.95),
('emil',{'am_puck':1},'de',1),('emil',{'am_liam':.5,'bm_fable':.5},'de',1),('emil',{'am_puck':.6,'am_liam':.4},'de1',1),
('veith',{'bm_george':1},'de1',.9),('veith',{'bm_george':.6,'bm_lewis':.4},'de',.9),('hitler',{'am_onyx':.6,'bm_lewis':.4},'de',.8),('vera',{'bf_emma':.7,'af_kore':.3},'ru',.92),('vera',{'af_kore':1},'ru',.92)]
if __name__=='__main__':
    for i,(w,m,ac,sp) in enumerate(C):
        t=time.time(); a,sr=kok(T[w],m,'en-gb' if 'b' in list(m)[0][0] else 'en-us',ac,sp); print(w,m,ac,round(len(a)/sr,1),'s gen',round(time.time()-t,1),'f0',f0(a,sr),'|',asr(a,sr)); sf.write(f'a{i}.wav',a,sr)
    print(ph("The answers are always true.",'en-us'))
