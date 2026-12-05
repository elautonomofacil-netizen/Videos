import sys,subprocess,numpy as np,re,json
def an(f):
    dur=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout or 0)
    raw=subprocess.run(['ffmpeg','-v','error','-i',f,'-vf','fps=10,scale=90:160,format=gray','-f','rawvideo','-'],capture_output=True).stdout
    fr=np.frombuffer(raw,np.uint8).reshape(-1,160,90).astype(np.float32)
    d=np.abs(np.diff(fr,axis=0)).mean(axis=(1,2))
    cuts=np.sum(d>18)  # hard cuts / big changes
    big=np.sum(d>6)    # strong motion frames
    still=np.mean(d<0.6)
    first=d[:30]; # first 3s
    ttm=next((i/10 for i,v in enumerate(d) if v>3),None)
    # speech rate via loudness: skip; audio loudness
    lo=subprocess.run(['ffmpeg','-i',f,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr
    I=re.findall(r'I:\s+(-?[\d.]+) LUFS',lo)
    return dict(f=f.split('/')[-1],dur=round(dur,1),cortes_por_10s=round(cuts/dur*10,1),mov_fuerte_pct=round(big/len(d)*100),quieto_pct=round(still*100),mov_medio_3s=round(float(first.mean()),1),primer_mov_s=ttm,LUFS=I[-1] if I else None)
R=[an(f) for f in sys.argv[1:]]
for r in R: print(r)
