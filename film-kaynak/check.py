import sys,subprocess,json; sys.path.insert(0,'/home/claude/film/work')
import numpy as np,cv2,tmap,quad,shot; from m60 import Film
from scipy.ndimage import gaussian_filter1d,median_filter
fmt=sys.argv[1]; O='/home/claude/film/frames60'; F=Film(fmt,False); W,H=F.W,F.H; N=tmap.N; t,g,f,o=tmap.path(fmt,F.sp); J=json.load(open(O+'/quad.json'))
starts=[int(x) for x in sys.argv[2].split(',')] if len(sys.argv)>2 else []
keep={s+i for s in starts for i in range(6)}; P=subprocess.Popen(['ffmpeg','-v','error','-i',(sys.argv[4] if len(sys.argv)>4 else f'{O}/{fmt}.mp4'),'-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE)
BL=len(sys.argv)>3; OFF=[];EO=[];df=[];lap=[];lum=[];err=[];jit=[];prev=None
# visible boundary: the brass rim stands 25 mm proud, so from below it hides the lowest sliver of the face; sides likewise by the camera's lateral side
def edges(i):
    c=np.array([o['x'][i],o['y'][i],o['z'][i]]); q=lambda x,z,y=-.30:quad.proj(o,i,[(x,y,z)],W,H)[0][0]*[W,H]
    zb=-.319 if c[2]<3.0 else -.30
    return q(-2.3,3.92),q(2.3,3.92),q(2.3,3.0,zb),q(-2.3,3.0,zb)
import bpy_ocio
_x=np.r_[0,np.geomspace(1e-4,40,4000)].astype(np.float32); _d=bpy_ocio.agx(np.repeat(_x[None,:,None],3,2)*2**.70)[0,:,1]*255; _d=np.maximum.accumulate(_d)+np.arange(len(_d))*1e-6
lin=lambda v:np.interp(v,_d,_x)     # undo the film curve: edges are symmetric in linear light only
def track(y,C):
    L=[]; OFF.clear()
    for a,b in((0,1),(1,2),(3,2),(0,3)):
        p,q=np.array(C[a]),np.array(C[b]); d=(q-p)/np.linalg.norm(q-p); n=np.array([-d[1],d[0]]); u=np.linspace(.12,.88,90); s=np.arange(-6,6.01,.25); X=p+(q-p)*u[:,None]; PX=X[:,None]+n*s[:,None]
        if PX[...,0].min()<1 or PX[...,0].max()>W-2 or PX[...,1].min()<1 or PX[...,1].max()>H-2: return None
        v=cv2.remap(y,(PX[...,0]-.5).astype(np.float32),(PX[...,1]-.5).astype(np.float32),cv2.INTER_CUBIC); m=np.median(lin(v),0); sg=1 if np.dot(np.array(C).mean(0)-p,n)<0 else -1; m=m if sg>0 else m[::-1]   # s runs inside -> outside
        ins=np.median(m[(s>-5)&(s<-3)]); ow=m[(s>1.5)&(s<3.2)]; o_=ow.min() if ins>np.median(ow) else ow.max(); h=(ins+o_)/2; z=m-h; cr=[j for j in range(len(s)-1) if z[j]*z[j+1]<=0 and abs(s[j])<3]
        if not cr: return None
        j=min(cr,key=lambda j:abs(s[j])); off=sg*(s[j]+.25*z[j]/(z[j]-z[j+1])); L.append((p+n*off,d)); OFF.append(off*(1 if np.dot(np.array(C).mean(0)-p,n)<0 else -1))
    def X(l,m): A=np.array([l[1],-m[1]]).T; r=np.linalg.solve(A,m[0]-l[0]); return l[0]+l[1]*r[0]
    return np.array([X(L[0],L[3]),X(L[0],L[1]),X(L[2],L[1]),X(L[2],L[3])])
def sel(a): # face is ivory, rim is brass: blue separates them; film curve undone per channel by the grey curve
    return a[...,0].astype(np.float32)
i=0
while True:
    b=P.stdout.read(W*H*3)
    if len(b)<W*H*3: break
    a=np.frombuffer(b,np.uint8).reshape(H,W,3); y=(a@np.array([.0722,.7152,.2126])).astype(np.float32); s=cv2.resize(y,(W//2,H//2),interpolation=cv2.INTER_AREA)
    if prev is not None: df.append(float(np.abs(s-prev).mean()))
    prev=s; lap.append(float(cv2.Laplacian(y,cv2.CV_32F).var())); lum.append(float(y.mean()))
    if i in keep: cv2.imwrite(f'st_{fmt}_{i:04d}.png',a)
    if J[fmt][i] is not None and i%3==0 and (not BL or 490<=i<900):
        C=edges(i); T=track((sel(a) if BL else y),C)
        if T is not None: EO.append((i,*OFF)); err.append((i,*(T-np.array(C)).ravel()))
    i+=1
df=np.array(df);lap=np.array(lap);lum=np.array(lum); np.savez(f'chk_{fmt}.npz',df=df,lap=lap,lum=lum,err=np.array(err)); print(fmt,'frames',i)
nb=np.array([np.median(np.r_[df[max(0,j-5):j],df[j+1:j+6]]) for j in range(len(df))]); r=df/np.maximum(nb,.05); print('diff curve: max/median-neighbour ratio %.3f at frame %d ; second %.3f ; min in 1..18s %.3f'%(r[20:-60].max(),20+r[20:-60].argmax()+1,np.sort(r[20:-60])[-2],df[60:-72].min())); print('diff per .8 s',np.round(df[::48],2))
if BL:
    e=np.array(err);E=e[:,1:].reshape(-1,4,2);q=np.array(EO)
    for a,b in((490,700),(700,900)):
        m=E[(e[:,0]>=a)&(e[:,0]<b)];z=q[(q[:,0]>=a)&(q[:,0]<b)][:,1:];print('BLUE',a,b,'n',len(m),'corner RMS px %.3f'%np.sqrt((m**2).sum(-1).mean()),'edges t,r,b,l mean',np.round(z.mean(0),2),'std',np.round(z.std(0),3))
    sys.exit()
d=np.log(lap)-gaussian_filter1d(np.log(lap),13); w=[]
for s in range(60,1080,60):
    z=d[s:s+120]*np.hanning(120)*2; A=np.abs(np.fft.rfft(z))/60; w.append((A[6:30].max()*100,120/(6+A[6:30].argmax())))
print('sharpness periodic amplitude % per window (periods 4-20 fr):',[('%.2f'%a) for a,_ in w],'max %.2f'%max(a for a,_ in w)); q=np.abs(np.diff(lum,2)); print('luma 2nd diff max %.3f'%q[20:-60].max())
e=np.array(err); E=e[:,1:].reshape(-1,4,2); print('sign corners: n',len(e),'range',e[0,0],e[-1,0],'RMS px %.3f'%np.sqrt((E**2).sum(-1).mean()),'per corner',np.round(np.sqrt((E**2).sum(-1).mean(0)),3),'mean bias',np.round(E.mean(0),2).tolist(),'jitter RMS %.3f'%np.sqrt((np.diff(E,2,axis=0)**2).sum(-1).mean()/6),'max',np.round(np.sqrt((E**2).sum(-1)).max(),2))

q=np.array(EO)
for a,b in((0,415),(490,700),(700,900)):
    m=q[(q[:,0]>=a)&(q[:,0]<b)]; print('edge offset px (outward +) top,right,bottom,left frames',a,b,'mean',np.round(m[:,1:].mean(0),2),'std',np.round(m[:,1:].std(0),2),'rms',np.round(np.sqrt((m[:,1:]**2).mean(0)),2))

for a,b in((490,700),): 
    m=E[(e[:,0]>=a)&(e[:,0]<b)]; print('LITRMS corners px frames',a,b,'%.3f'%np.sqrt((m**2).sum(-1).mean()),'n',len(m))
