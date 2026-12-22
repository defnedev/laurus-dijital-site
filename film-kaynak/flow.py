import sys; sys.path.insert(0,'/home/claude/film/work')
import numpy as np,cv2,shot,warp,post
def synth(fmt,T,it,A,B,ia,ib):
    H,W=A.shape[:2]; R,c=warp.rays(fmt,it,T,W,H); w=(it-ia)/(ib-ia); tt=lambda a:np.log1p(8*np.clip(a,0,8))/np.log(65)
    P=c+R*((-.05-c[1])/np.maximum(R[...,1],1e-3))[...,None]      # facade plane
    def al(img,k): q,_=shot.project(fmt,k,T,P.reshape(-1,3)); return q,warp.sample(img,q,W,H)
    qa,a=al(A,ia); qb,b=al(B,ib); u=lambda x:(np.clip(tt(x[...,:3])@np.array([.3,.55,.15],np.float32),0,1)*255).astype(np.uint8)
    cl=cv2.createCLAHE(3,(8,8)); ga,gb=cl.apply(u(a)),cl.apply(u(b)); d=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); d.setFinestScale(0); d.setVariationalRefinementIterations(8)
    fab=d.calc(ga,gb,None); fba=d.calc(gb,ga,None); X,Y=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(H,dtype=np.float32))
    # flow at target time (approx.) and sampling the original images once, so nothing is blurred twice
    def pull(img,q,fx): 
        qx=(q[:,0]*W-.5).reshape(H,W).astype(np.float32); qy=(q[:,1]*H-.5).reshape(H,W).astype(np.float32); mx=cv2.remap(qx,X+fx[...,0],Y+fx[...,1],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); my=cv2.remap(qy,X+fx[...,0],Y+fx[...,1],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); return np.maximum(cv2.remap(img,mx,my,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE),0)
    a2=pull(A,qa,fba*w); b2=pull(B,qb,fab*(1-w))
    t=lambda x:np.log1p(6*cv2.GaussianBlur(x,(0,0),1.0)); df=np.abs(t(a2)-t(b2)).max(-1); df=cv2.GaussianBlur(cv2.dilate(df,np.ones((5,5))),(0,0),1.5); k=np.clip((df-.08)/.12,0,1)[...,None]
    pick=0. if w<=.5 else 1.
    return a2*(1-(w*(1-k)+pick*k))+b2*(w*(1-k)+pick*k)
