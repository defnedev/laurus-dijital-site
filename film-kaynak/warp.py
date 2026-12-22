import sys; sys.path.insert(0,'/home/claude/film/work')
import numpy as np,cv2,shot
wz=np.load('/home/claude/film/work/wet.npz'); WET=wz['wet'].astype(np.float32); WS=float(wz['st'])*2
def rays(fmt,i,T,W,H):
    u=(np.arange(W)+.5)/W-.5; v=.5-(np.arange(H)+.5)/H; k=36/T['lens'][i]; X=np.tile(u*k,(H,1)); Z=np.tile(((v*H/W+T['sh'][i])*k)[:,None],(1,W)); a=np.radians(T['yaw'][i]); ca,sa=np.cos(a),np.sin(a)
    return np.stack([X*ca-sa,X*sa+ca,Z],-1),np.array([T['x'][i],T['y'][i],T['z'][i]])
def fwd(m,W): return cv2.medianBlur(m,5)*60   # mist is linear in distance along ray? handled in depth()
def depth(mist,R): # Cycles mist = distance along the view ray / depth ; -> forward depth
    d=cv2.medianBlur(mist.astype(np.float32),5)*60; return d/np.linalg.norm(R,axis=-1)
def splat(D,fmt,ia,it,T,W,H):
    """forward splat depth of key ia into view it"""
    K=3 if ia>=72 else 1
    if K>1: D=cv2.resize(D,(W*K,H*K),interpolation=cv2.INTER_NEAREST)
    R,c=rays(fmt,ia,T,W*K,H*K); P=c+R*D[...,None]; q,Z=shot.project(fmt,it,T,P.reshape(-1,3)); x=(q[:,0]*W-.5); y=(q[:,1]*H-.5); ok=(Z>.05)
    out=np.full(H*W,1e9,np.float32)
    for dx in(0,1):
        for dy in(0,1):
            xi=np.floor(x+dx*.999).astype(int); yi=np.floor(y+dy*.999).astype(int); g=ok&(xi>=0)&(xi<W)&(yi>=0)&(yi<H); np.minimum.at(out,yi[g]*W+xi[g],Z[g].astype(np.float32))
    return out.reshape(H,W)
def sample(img,q,W,H): return cv2.remap(img,(q[:,0]*W-.5).reshape(H,W).astype(np.float32),(q[:,1]*H-.5).reshape(H,W).astype(np.float32),cv2.INTER_CUBIC if img.ndim==3 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
def synth(fmt,T,it,keys,ref=None,moving=False):
    """keys=[(index,rgb,depth,weight)] -> blended frame at index it. ref: own render at it (then others are clamped to it)"""
    H,W=keys[0][1].shape[:2]; R,c=rays(fmt,it,T,W,H)
    if ref is None:
        Ds=[cv2.medianBlur(splat(k[2],fmt,k[0],it,T,W,H),3) for k in keys]; D=np.minimum.reduce(Ds); hole=(D>1e8).astype(np.uint8)
        # where the views disagree a lot keep nearest ; fill cracks from neighbours
        E=cv2.erode(D,np.ones((5,5))); D=np.where(hole>0,E,D); D=np.where(D>1e8,60,D).astype(np.float32); D=cv2.medianBlur(D,3)
    else: D=ref[1]
    P=c+R*D[...,None]; g=(P[...,2]<.06)&(P[...,1]<-2.3)
    wx=((P[...,0]+15)/WS).astype(np.float32); wy=((P[...,1]+20)/WS).astype(np.float32); wet=cv2.remap(WET,wx,wy,cv2.INTER_LINEAR)*g
    wet=cv2.GaussianBlur(wet.astype(np.float32),(0,0),1.0)
    tm=np.where(g,(-.1-c[1])/np.maximum(R[...,1],1e-3),D); PM=c+R*tm[...,None]  # mirrored facade plane seen in puddles
    acc=0;wa=0; first=None
    if ref is not None:
        lo=cv2.erode(ref[0],np.ones((3,3)))-.02; hi=cv2.dilate(ref[0],np.ones((3,3)))+.02; acc=ref[0]*ref[2]; wa=np.full((H,W,1),ref[2],np.float32)
    for ia,rgb,Dk,w in keys:
        q,Z=shot.project(fmt,ia,T,P.reshape(-1,3)); s=sample(rgb,q,W,H); dk=sample(Dk,q,W,H); Z=Z.reshape(H,W); inb=((q[:,0]>0)&(q[:,0]<1)&(q[:,1]>0)&(q[:,1]<1)).reshape(H,W)
        v=np.exp(-np.maximum(np.abs(dk-Z)/Z-.02,0)*30)*inb+1e-4
        if wet.max()>0:
            q2,_=shot.project(fmt,ia,T,PM.reshape(-1,3)); s2=sample(rgb,q2,W,H); s=s*(1-wet[...,None])+s2*wet[...,None]; v=v*(1-wet)+wet*inb
        s=np.maximum(s,0)
        if ref is not None: s=np.clip(s,lo,hi)
        if moving and ref is None:
            # things that grow or swing: where the two views disagree keep the nearer-in-time view instead of a double exposure
            if first is None: first=(s,v>.5)
            else:
                t=lambda a:np.log1p(6*cv2.GaussianBlur(a,(0,0),1.2)); df=np.abs(t(first[0])-t(s)).max(-1); df=cv2.dilate(df,np.ones((5,5))); df=cv2.GaussianBlur(df,(0,0),1.5); a=np.clip((df-.06)/.10,0,1); v=v*(1-a*first[1])
        v=(v*w)[...,None].astype(np.float32); acc=acc+s*v; wa=wa+v
    return (acc/wa).astype(np.float32),D
if __name__=='__main__':
    import post,bpy_ocio; from PIL import Image
    T=shot.track('d'); L={}
    for f in(40,41,43):
        rgb,m=post.load(f'/home/claude/film/work/q1/d/f{f:03d}.exr'); R,_=rays('d',f-1,T,m.shape[1],m.shape[0]); L[f]=(rgb,depth(m,R),m)
    o,D=synth('d',T,40,[(39,L[40][0],L[40][1],.667),(42,L[43][0],L[43][1],.333)])
    a=post.grade(o,L[41][2],'d',41); b=post.grade(L[41][0],L[41][2],'d',41); sv=lambda x,n:Image.fromarray((np.clip(x,0,1)*255).astype(np.uint8)).save(n)
    sv(a,'q1p/warp41.png'); sv(np.abs(a-b)*4,'q1p/diff41.png'); print('mean abs diff',np.abs(a-b).mean()*255, 'noalign',np.abs(post.grade(L[40][0],L[40][2],'d',41)-b).mean()*255)
