"""temporal fusion of rendered frames + depth-reprojected in-betweens -> graded webp"""
import sys,os; sys.path.insert(0,'/home/claude/film/work')
import numpy as np,cv2,post,shot,warp,flow
from PIL import Image
fmt=sys.argv[1]; Q=int(sys.argv[2]); only=[int(x) for x in sys.argv[3].split(',')] if len(sys.argv)>3 else range(1,151)
T=shot.track(fmt); S=f'/home/claude/film/work/exr/{fmt}/f%03d.exr'; have=[f for f in range(1,151) if os.path.exists(S%f)]; C={}
def get(f):
    if f not in C:
        if len(C)>5: C.pop(next(iter(C)))
        rgb,m=post.load(S%f); R,_=warp.rays(fmt,f-1,T,m.shape[1],m.shape[0]); C[f]=(rgb,warp.depth(m,R),m)
    return C[f]
def same(a,b): return abs(shot.lit(a)-shot.lit(b))<.02
def make(f):
    pv=[h for h in have if h<f][-1:]; nx=[h for h in have if h>f][:1]
    if f in have:
        ref=get(f); nb=[h for h in pv+nx if same(h,f) and abs(h-f)<=3]
        if not nb or f>=36: return ref[0],ref[2]
        # rendered frames get the same softness as the in-betweens, so the sharpness does not pulse
        o,_=warp.synth(fmt,T,f-1,[(h-1,get(h)[0],get(h)[1],.25) for h in nb],ref=(ref[0],ref[1],.5)); return o,ref[2]
    a,b=pv[0],nx[0]; w=(f-a)/(b-a); A,B=get(a),get(b)
    if f<=(115 if fmt=='d' else 116):
        st=lambda K:np.dstack([K[0],K[2]]); o=flow.synth(fmt,T,f-1,st(A),st(B),a-1,b-1).astype(np.float32); return o[...,:3].copy(),np.clip(o[...,3],0,1).copy()
    ks=[(a-1,A[0],A[1],1-w),(b-1,B[0],B[1],w)]; ks=ks if w<=.5 else ks[::-1]
    o,D=warp.synth(fmt,T,f-1,ks,moving=f>=79); R,_=warp.rays(fmt,f-1,T,D.shape[1],D.shape[0]); return o,np.clip(D*np.linalg.norm(R,axis=-1)/60,0,1).astype(np.float32)
def save(o,p,q):
    o=(np.clip(o,0,1)*255+np.random.RandomState(1).uniform(0,1,o.shape[:2]+(1,))).clip(0,255).astype(np.uint8); Image.fromarray(o).save(p+'.part','WEBP',quality=q,method=6); os.replace(p+'.part',p)
if __name__=='__main__':
    dst=os.environ.get('DST',f'/home/claude/film/frames/{fmt}'); os.makedirs(dst,exist_ok=True)
    for f in only:
        o,m=make(f); save(post.grade(o,m,fmt,f,shot.CAM[fmt]['res']),f'{dst}/f{f:03d}.webp',Q); print(f,flush=True)
