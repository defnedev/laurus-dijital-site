import sys,time,subprocess,threading,queue; sys.path.insert(0,'/home/claude/film/work')
from m60 import *; import tmap
fmt=sys.argv[1]; rngs=sys.argv[2]; out=sys.argv[3]
F=Film(fmt); t,g,f,o=tmap.path(fmt,F.sp); w=tmap.swell(t); w=np.where(np.abs(w-1)<2e-4,1,np.where(w<1e-5,0,w))
if rngs=='all': ids=range(tmap.N)
else: ids=[i for r in rngs.split(',') for i in (range(*[int(x) for x in r.split('-')]) if '-' in r else [int(r)])]
R=np.random.RandomState(3); DN=(R.rand(F.H,F.W,1)-.5).astype(np.float32)*.9
def enc(p,crf=14): return subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{F.W}x{F.H}','-r','60','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv:flags=accurate_rnd+full_chroma_int,format=yuv420p','-c:v','libx264','-profile:v','high','-preset','medium',*(['-crf',str(crf)] if not out.endswith('.raw.mp4') else ['-qp','6']),'-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-color_range','tv','-r','60','-an','-movflags','+faststart',p],stdin=subprocess.PIPE)
E=(subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{F.W}x{F.H}','-r','60','-i','-','-c:v','ffv1','-level','3','-g','1','-slices','4',out],stdin=subprocess.PIPE) if out.endswith('.mkv') else None); os.makedirs(out,exist_ok=True) if E is None else None
q=queue.Queue(3); lap={}
def work():
    while True:
        it=q.get()
        if it is None: return
        i,rgb,m,sh=it; a=grade(rgb,m,float(f[i]),sh); b=(a*255+.5+DN*.6).clip(0,255).astype(np.uint8)
        y=(a@np.array([.2126,.7152,.0722],np.float32))*255; lap[i]=(float(cv2.Laplacian(y,cv2.CV_32F).var()),float(y.mean()))
        if E: E.stdin.write(b[...,::-1].tobytes())
        else: cv2.imwrite(f'{out}/{i:04d}.png',b[...,::-1])
th=threading.Thread(target=work); th.start(); T0=time.time()
for n,i in enumerate(ids):
    mk=lambda i:Cam(*[float(o[k][i]) for k in('x','y','z','yaw','lens','sh')]); c=mk(i); rgb,m=F.frame(float(f[i]),float(w[i]),c,float(g[i]),mk(min(i+1,tmap.N-1))); q.put((i,rgb,m,float(o['sh'][i])))
    if n%30==0: print(i,'f %.2f'%f[i],'%.2f s/frame'%((time.time()-T0)/(n+1)),flush=True)
q.put(None); th.join()
if E: E.stdin.close(); print('enc',E.wait())
json.dump(lap,open(out.rstrip('/')+'.lap.json','w'))
