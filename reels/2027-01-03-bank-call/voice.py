import json,re,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro('/home/user/work/kokoro/kokoro-v1.0.onnx','/home/user/work/kokoro/voices-v1.0.bin')
L=[("hook","One phone call. A hundred and four thousand dollars, gone in two hours."),
("bank","The caller said they were from her bank's fraud department."),
("match","She checked the number. It matched the one online."),
("word","So she gave them her secret word. That's how they got in."),
("src","It happened to a business owner in Halifax. CBC News reported it in December."),
("fake","Here's the trick. Caller ID can be faked."),
("hang","So if your bank calls you, hang up."),
("wait","Wait ten minutes, or grab another phone. Then call the number on the back of your card."),
("never","And never say a password, a code or a secret word on a call you didn't start."),
("cta","Send this to whoever does the banking at your work. For a free security check, call Akaal Technology.")]
out=[];t=0.55;T=[];sr=24000;out.append(np.zeros(int(sr*t)))
for i,x in L:
    ph=k.tokenizer.phonemize(x,'en-us')
    ph=ph.replace('ˈækɑːl','əkˈɑːl')
    if 'Akaal' in x: print(ph)
    a,sr=k.create(ph,voice='af_heart',speed=1.08,is_phonemes=True)
    a=np.trim_zeros(np.where(abs(a)<0.004,0,a))
    g=np.zeros(int(sr*0.24)); T.append(dict(id=i,say=x,start=round(t,3),end=round(t+len(a)/sr,3)))
    out+= [a,g]; t+=(len(a)+len(g))/sr
out.append(np.zeros(int(sr*1.6)));v=np.concatenate(out)
sf.write('voice.wav',v,sr);json.dump(dict(total=round(len(v)/sr,2),lines=T),open('timed.json','w'),indent=1);print(len(v)/sr);[print(x) for x in T]
