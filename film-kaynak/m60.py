import sys,os,types,ctypes as C,glob,re,time,json
sys.path.insert(0,'/home/claude/film/work'); sys.modules.setdefault('bpy',types.ModuleType('bpy'))
import numpy as np,cv2,shot
from scipy.interpolate import CubicSpline
from scipy.ndimage import gaussian_filter1d
import laurel; from laurel import nz,sm
cv2.setNumThreads(2)
class Cam(C.Structure): _fields_=[(k,C.c_double) for k in('x','y','z','yaw','lens','sh')]
class Src(C.Structure): _fields_=[('c',Cam),('door',C.c_double),('lv',C.c_void_p),('rgb',C.c_void_p),('dist',C.c_void_p),('rim',C.c_void_p),('W',C.c_int),('H',C.c_int),('w',C.c_double)]
PX=np.dtype({'names':['P','t','geom','prim','u','v','V','two','wet','ox','oy'],'formats':['3f4','f4','i4','u4','f4','f4','3f4','u1','u1','f4','f4'],'offsets':[0,12,16,20,24,28,32,44,45,48,52],'itemsize':56})
L=C.CDLL('/home/claude/film/work/libibr.so'); L.dyn_new.restype=C.c_void_p; L.dyn_new.argtypes=[C.c_void_p,C.c_int,C.c_void_p,C.c_int,C.c_double,C.c_int]; L.dyn_free.argtypes=[C.c_void_p]; L.cast.argtypes=[C.c_void_p,C.POINTER(Cam),C.c_int,C.c_int,C.c_void_p,C.c_int]; L.halo.argtypes=[C.c_void_p,C.c_int,C.c_int]+[C.c_double]*3; L.fuse.argtypes=[C.c_void_p,C.c_int,C.c_int,C.POINTER(Cam),C.c_double]+[C.c_void_p]*2+[C.POINTER(Src),C.c_int]+[C.c_void_p]*6
assert L.px_size()==56
L.shutter.argtypes=[C.c_void_p,C.c_int,C.c_int,C.POINTER(Cam),C.POINTER(Cam),C.c_double,C.c_void_p,C.c_void_p]
# laurel without blender
class Lau(laurel.Laurel):
    def build(s,n):
        F=[];o=0;s.K=6
        for st in s.stems:
            m=len(st['P']);st['o']=o
            for i in range(m-1):
                for k in range(6): F.append((o+i*6+k,o+i*6+(k+1)%6,o+(i+1)*6+(k+1)%6,o+(i+1)*6+k))
            o+=m*6
        s.ns=o; q=np.vstack([s.lf,np.array(F)+n*45]); s.tri=np.ascontiguousarray(np.vstack([q[:,[0,1,2]],q[:,[0,2,3]]]).astype(np.uint32)); s.C={}
    def verts(s,f):
        k=round(f,6)
        if k in s.C: return s.C[k]
        got={}
        class A:  # capture what set() would write into the meshes
            def __init__(z,n): z.n=n; z.vertices=z; z.attributes={'gold':types.SimpleNamespace(data=types.SimpleNamespace(foreach_set=lambda *a:None))}
            def foreach_set(z,a,v): got[z.n]=v
            def update(z): pass
        s.O=types.SimpleNamespace(data=A('l'));s.S=types.SimpleNamespace(data=A('s')); s.set(f)
        v=np.concatenate([got['l'],got['s']]).astype(np.float32).copy() if got else None
        if len(s.C)>45: s.C.pop(next(iter(s.C)))
        s.C[k]=v; return v
class Film:
    def __init__(s,fmt,geo=True):
        s.fmt=fmt; s.W,s.H=shot.CAM[fmt]['res']; s.sw,s.sh=(1280,720) if fmt=='d' else (576,1024)
        T=shot.track(fmt); s.sp={k:CubicSpline(np.arange(1,151),T[k]) for k in T}; s.lau=Lau(); s.src={}
        s.scan()
        if geo: L.ibr_init(b'/home/claude/film/work')
        s.pool={}
    def scan(s):
        fs=[os.path.basename(p)[1:-4] for p in glob.glob(f'/home/claude/film/work/exr/{s.fmt}/f*.exr') if 'tmp' not in p]; off=[];on=[]
        for n in fs:
            f=int(n[:3]);v=n[3:]
            if v=='h': f+=.5; v=''; on.append((f,n)); continue
            if v=='off' or (v=='' and shot.lit(f)==0): off.append((f,n))
            if v=='on' or (v=='' and shot.lit(f)==1): on.append((f,n))
        d={}; [d.setdefault(f,n) for f,n in off]; s.off=sorted(d.items()); d={}; [d.setdefault(f,n) for f,n in on]; s.on=sorted(d.items())
    def cam(s,f): return Cam(*[float(s.sp[k](f)) for k in('x','y','z','yaw','lens','sh')])
    def dyn(s,f):   # f = story time
        v=s.lau.verts(f); t=s.lau.tri; return L.dyn_new(v.ctypes.data if v is not None else None,0 if v is None else len(v)//3,t.ctypes.data,len(t),float(shot.door(f)),int(v is not None))
    def cast(s,f,W,H,second,c=None,g=None):
        d=s.dyn(f); a=np.empty(W*H,PX); c=c or s.cam(f); g=f if g is None else g; L.cast(d,C.byref(c),W,H,a.ctypes.data,second); L.dyn_free(d)
        if second:
            y=c.y; dd=max(0.,-.25-y); q=shot.smooth(122,136,g); foc=(1-q)*dd+q*max(1.4,7.2-y); L.halo(a.ctypes.data,W,H,c.lens/1000,float(shot.fstop(s.fmt,g)),float(foc))
        return a
    def load(s,f,n):
        if n in s.src: s.src[n]=s.src.pop(n); return s.src[n]
        import post
        rgb,_=post.load(f'/home/claude/film/work/exr/{s.fmt}/f{n}.exr'); rgb=np.ascontiguousarray(np.log1p(4*np.maximum(rgb,0)).astype(np.float32)); H,W=rgb.shape[:2]
        k='D%.1f'%f; dist=s.src.get(k)
        if dist is None: a=s.cast(float(f),W,H,1); dist=(a['t'].copy(),((a['ox']!=0)|(a['oy']!=0)).astype(np.uint8)); s.src[k]=dist
        while len(s.src)>75: s.src.pop(next(iter(s.src)))
        s.src[n]=(rgb,dist[0],dist[1]); return s.src[n]
    def weights(s,keys,f):
        x=np.array([k for k,_ in keys],float); sp=np.gradient(x) if len(x)>1 else np.ones(1)
        g=np.exp(-.5*((x-f)/3.)**2); loc=float((g*sp).sum()/g.sum()); sig=max(.68*loc,.62); f=min(max(f,x[0]-.5*sig),x[-1]+.5*sig); w=np.maximum(np.exp(-.5*((x-f)/sig)**2)-.012,0)*sp; w=w/w.sum(); d=np.abs(x-f); fb=.01*np.exp(-d/2.2)*np.clip((16-d)/3,0,1)   # far frames only speak where no near frame has seen the surface
        m=[(keys[i],max(w[i],.0102)) for i in np.nonzero(w>1e-3)[0]]; far=[(keys[i],fb[i]) for i in np.argsort(d) if w[i]<=1e-3 and fb[i]>1e-6]; return m+far
    def fuse(s,px,f,keys,c,g):
        K=s.weights(keys,g); S=(Src*len(K))(); hold=[]; tot=1.
        for i,((fk,n),w) in enumerate(K):
            rgb,dist,rim=s.load(fk,n); v=s.lau.verts(float(fk)); hold+= [rgb,dist,v,rim]; S[i]=Src(s.cam(fk),float(shot.door(fk)),v.ctypes.data if v is not None else None,rgb.ctypes.data,dist.ctypes.data,rim.ctypes.data,rgb.shape[1],rgb.shape[0],w/tot)
        W,H=s.W,s.H; A=np.empty((H,W,3),np.float32);B=np.empty_like(A);va=np.empty((H,W),np.float32);wa=va.copy();vb=va.copy();wb=va.copy(); lv=s.lau.verts(f)
        L.fuse(px.ctypes.data,W,H,C.byref(c),float(shot.door(f)),lv.ctypes.data if lv is not None else None,s.lau.tri.ctypes.data,S,len(K),*[a.ctypes.data for a in(A,va,wa,B,vb,wb)])
        s.holes=wa<=0
        if s.holes.any(): # disoccluded in every neighbour: diffuse the valid surroundings in
            h=s.holes; m=(~h).astype(np.float32); acc=np.zeros_like(A); left=h.copy()
            for q in(3,7,15,41):
                if not left.any(): break
                n_=cv2.blur(m,(q,q)); c=cv2.blur(A*m[...,None],(q,q)); ok=left&(n_>.05); A[ok]=c[ok]/n_[ok][:,None]; left&=~ok
        weak=(cv2.dilate((wa<.12).astype(np.uint8),np.ones((3,3),np.uint8))>0)
        if weak.any():
            md=np.dstack([cv2.medianBlur(A[...,i].copy(),5) for i in range(3)]); k=cv2.blur(weak.astype(np.float32),(3,3))[...,None]; A=A*(1-k)+md*k
        two=(wb>0)
        if keys is s.on: two&=(px['wet']>0).reshape(H,W)   # lit rooms: the faint window reflection is not worth a second guess
        if two.any():
            va2=cv2.GaussianBlur(np.where(wa>0,va,.05),(0,0),3)+2e-5; vb2=cv2.GaussianBlur(np.where(two,vb,.05),(0,0),3)+2e-5; r=(va2/(va2+vb2))[...,None]; r=np.clip((r-.35)/.5,0,1)*cv2.blur(two.astype(np.float32),(3,3))[...,None]*two[...,None]; A=A*(1-r)+B*r; s.r=r[...,0]
        return A
    def frame(s,f,w,c=None,g=None,c2=None,shut=.42):
        """linear rgb (tone-expanded), distance ; w = light level (None: single set)"""
        c=c or s.cam(f); g=f if g is None else g; px=s.cast(f,s.W,s.H,1,c,g); e=lambda a:np.expm1(a)*.25; d=px['t'].reshape(s.H,s.W)
        if w<=0: out=e(s.fuse(px,f,s.off,c,g))
        elif w==1: out=e(s.fuse(px,f,s.on,c,g))
        else: a=e(s.fuse(px,f,s.off,c,g)); b=e(s.fuse(px,f,s.on,c,g)); out=np.maximum(a+(b-a)*w,0)
        if c2 is not None:
            o2=np.empty_like(out); out=np.ascontiguousarray(out.astype(np.float32)); L.shutter(px.ctypes.data,s.W,s.H,C.byref(c),C.byref(c2),shut,out.ctypes.data,o2.ctypes.data); out=o2
        return out,np.minimum(d/60,1).astype(np.float32)
_ag=None
def fb(a,sg):
    k=1 if sg<5 else 2 if sg<10 else 4 if sg<30 else 8
    if k==1: return cv2.GaussianBlur(a,(0,0),max(.6,sg))
    h,w=a.shape[:2]; b=cv2.resize(a,(w//k,h//k),interpolation=cv2.INTER_AREA); return cv2.resize(cv2.GaussianBlur(b,(0,0),sg/k),(w,h),interpolation=cv2.INTER_CUBIC if k<8 else cv2.INTER_LINEAR)
def grade(rgb,mist,f,sh):
    global _ag
    if _ag is None: import bpy_ocio; _ag=bpy_ocio.agx
    H,W=rgb.shape[:2]; ins=float(shot.smooth(128,142,f)); cy=.5+sh*W/H; yy=(np.arange(H,dtype=np.float32)[:,None]+.5)/H
    if ins<1:
        ks=np.clip(.42*np.exp(-np.maximum(cy-yy,0)*2.2),0,1); far=np.clip((cv2.GaussianBlur(mist,(0,0),1.6)-.5)/.5,0,1)
        if far.max()>0: k=((ks*far)*(1-ins))[...,None].astype(np.float32); rgb=rgb*(1-k)+(np.array([.050,.108,.100],np.float32)+fb(np.minimum(rgb,6),W*.055)*.35)*k
    hi=np.maximum(rgb-1.1,0); hi=hi/(1+hi.max(-1,keepdims=True)*.05); b=0
    for s,wt in((.0025,.10),(.008,.075),(.024,.055),(.07,.040)): b=b+wt*fb(hi,W*s)
    rgb=rgb+b*np.array([1.12,.92,.74],np.float32); lum=rgb@np.array([.2126,.7152,.0722],np.float32); rgb=np.maximum(lum[...,None]+(rgb-lum[...,None])*1.14,0)
    x=(np.arange(W,dtype=np.float32)+.5)/W*2-1; y=(np.arange(H,dtype=np.float32)+.5)/H*2-1; r2=(x[None]**2*(W/H if W<H else 1)+y[:,None]**2*(1 if W>H else .8))
    rgb=rgb*(1-.20*(1-ins)*np.clip(r2/2,0,1)**1.3)[...,None]; out=_ag((rgb*2**.70).astype(np.float32)); a=float(shot.smooth(134,149.5,f))
    if a>0:
        tgt=np.array([238,240,228],np.float32)/255; k=float(shot.smooth(.08,.75,a)); out=out*(1-k)+fb(out,W*.02*a+.1)*k if k>0 else out
        rad=np.exp(-r2*(1.6*(1-a)))[...,None]; m=np.clip(a**1.4*(.55+.45*rad)+a**5,0,1); m=m*.985+.015*float(shot.smooth(.9,1,a)); out=out*(1-m)+tgt*m
    return np.clip(out,0,1)
