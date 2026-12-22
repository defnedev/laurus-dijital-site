"""pass 2: equal sharpness, final encode, quad.json, measurements"""
import sys,subprocess,json,os; sys.path.insert(0,'/home/claude/film/work')
import numpy as np,cv2,tmap; from m60 import Film,shot
from scipy.ndimage import gaussian_filter1d
fmt,srcs=sys.argv[1],sys.argv[2].split(','); O='/home/claude/film/frames60'; F=Film(fmt,False); W,H,N=F.W,F.H,tmap.N; YW=np.array([.0722,.7152,.2126],np.float32)
def frames(ps):
    for p in ps:
        p,*r=p.split(':'); cut=[] if not r else ['-vf',f'trim=start_frame={r[0]}:end_frame={r[1]},setpts=PTS-STARTPTS']
        P=subprocess.Popen(['ffmpeg','-v','error','-i',p,*cut,'-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE)
        while True:
            b=P.stdout.read(W*H*3)
            if len(b)<W*H*3: break
            yield np.frombuffer(b,np.uint8).reshape(H,W,3)
def hp(y): return y-cv2.GaussianBlur(y,(0,0),.95)
S=[]
for a in frames(srcs):
    y=a.astype(np.float32)@YW; h=hp(y); l0=cv2.Laplacian(y,cv2.CV_32F); l1=cv2.Laplacian(h,cv2.CV_32F); l0-=l0.mean(); l1-=l1.mean(); S.append((float((l0*l0).mean()),float((l0*l1).mean()),float((l1*l1).mean())))
S=np.array(S); print('frames',len(S)); assert len(S)==N
lv=np.log(S[:,0]+1e-3); T=np.exp(gaussian_filter1d(lv,13,mode='nearest'))*1.22
k=(-S[:,1]+np.sqrt(np.maximum(S[:,1]**2-S[:,2]*(S[:,0]-T),0)))/np.maximum(S[:,2],1e-6); k0=k.copy(); k=np.clip(k,-.5,1.3); pr=S[:,0]+2*k*S[:,1]+k*k*S[:,2]; bad=np.nonzero(np.abs(pr/T-1)>.01)[0]; print('off target frames',bad[:5],bad[-5:],len(bad)); np.savez(f'S_{fmt}.npz',S=S,k=k,T=T); print('sharpen gain range',k.min(),k.max())
E=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','60','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv:flags=accurate_rnd+full_chroma_int+lanczos,format=yuv420p','-c:v','libx264','-profile:v','high','-preset','slow','-crf','14','-x264-params','mbtree=0:ipratio=1.0:pbratio=1.0:keyint=600:bframes=2','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-color_range','tv','-fps_mode','cfr','-r','60','-an','-movflags','+faststart',f'{O}/{fmt}.tmp.mp4'],stdin=subprocess.PIPE)
for i,a in enumerate(frames(srcs)):
    x=a.astype(np.float32); y=x@YW; E.stdin.write((x+(k[i]*hp(y))[...,None]+.5).clip(0,255).astype(np.uint8).tobytes())
E.stdin.close(); assert E.wait()==0; os.replace(f'{O}/{fmt}.tmp.mp4',f'{O}/{fmt}.mp4')
