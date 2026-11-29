import soundfile as sf, numpy as np, subprocess
from kokoro_onnx import Kokoro
k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin")
def gen(t,v,sp=1.0,lang="en-us"):
    a,sr=k.create(t,voice=v,speed=sp,lang=lang); i=np.where(np.abs(a)>0.01)[0]; return a[max(0,i[0]-600):i[-1]+2400],sr
NARR=("Two hundred tanks. Thousands of jets. Millions of soldiers. "
      "But who is truly the strongest? Today, we rank the top ten military powers of twenty twenty six. "
      "Number one... the United States of America.")
for v,sp in [("am_fenrir",0.95),("am_onyx",0.95),("bm_george",0.95),("am_michael",0.95)]:
    a,sr=gen(NARR,v,sp); sf.write(f"samples/narrator_{v}.wav",a,sr); print(v,round(len(a)/sr,1))
# character dialogue sample: narrator + countryballs (pitched up for cartoon feel)
lines=[("am_fenrir",0.95,0,"Number two. Russia."),
       ("am_onyx",0.85,3,"Is me. Russia. I have more tanks than you have hamburgers."),
       ("am_puck",1.1,4,"Bro, I have eleven aircraft carriers. Eleven!"),
       ("am_onyx",0.85,3,"Hmm. Is good number. But winter is also good number."),
       ("am_fenrir",0.95,0,"And at number three, a giant is waking up.")]
out=[];sr=24000
for v,sp,semi,t in lines:
    a,sr=gen(t,v,sp); 
    if semi:
        sf.write("tmp.wav",a,sr); r=2**(semi/12)
        subprocess.run(["ffmpeg","-y","-loglevel","error","-i","tmp.wav","-af",f"asetrate={int(sr*r)},aresample={sr},atempo={1/r:.4f}","tmp2.wav"]); a,_=sf.read("tmp2.wav")
    out+= [a,np.zeros(int(.35*sr))]
sf.write("samples/dialogue_sample.wav",np.concatenate(out),sr)
