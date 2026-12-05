import sys,subprocess,numpy as np
f=sys.argv[1]
raw=subprocess.run(['ffmpeg','-v','error','-i',f,'-t','8','-vf','fps=10,scale=108:192,format=gray','-f','rawvideo','-'],capture_output=True).stdout
fr=np.frombuffer(raw,np.uint8).reshape(-1,192,108).astype(np.float32)
d=np.abs(np.diff(fr,axis=0)).mean(axis=(1,2))
# static = diff<0.4 (captions change small areas: use max region)
dm=np.abs(np.diff(fr,axis=0))
# exclude caption area rows 140-175 (of 192)
dz=np.concatenate([dm[:,:135,:],dm[:,178:,:]],axis=1).mean(axis=(1,2))
runs=[];s=None
for i,v in enumerate(dz):
    if v<0.3:
        if s is None: s=i
    else:
        if s is not None and i-s>=10: runs.append((s/10,i/10))
        s=None
if s is not None and len(dz)-s>=10: runs.append((s/10,len(dz)/10))
print(f.split('/')[-1],'quieto (sin contar subtítulos) >=1s en primeros 8s:',runs)
