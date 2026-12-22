import sys,json; sys.path.insert(0,'/home/claude/film/work')
import numpy as np,shot,warp
out={'note':'corners order tl,tr,br,bl; normalised 0-1 of frame (x right,y down); null when the sign plane is behind the camera. lit 0..1 = sign brightness. mirror = reflection in wet ground (corners of the mirrored sign, same order as the sign: tl is the mirrored top-left, so it is LOWER on screen); mirrorVis 0..1.','count':shot.NF,'aspect':5.0,'beats':{'wide':[1,35],'dolly':[35,80],'lightUp':[58,73],'laurel':[80,114],'gold':[99,117],'doorOpens':[114,131],'push':[118,150]},'dir':{'d':'d','m':'m'},'size':{'d':[1600,900],'m':[720,1280]}}
MIR=shot.SIGN*[1,1,-1]
for fmt in('d','m'):
    T=shot.track(fmt); L=[]
    for i in range(shot.NF):
        q,Z=shot.project(fmt,i,T,shot.SIGN); r,Zr=shot.project(fmt,i,T,MIR); vis=0
        if Z.min()>.3:
            # sample the mirrored face: in frame? hits road (not kerb/pavement)? puddle or damp stone?
            uu,vv=np.meshgrid(np.linspace(.05,.95,16),np.linspace(.1,.9,6)); P=np.stack([-2.3+4.6*uu,np.full_like(uu,-.3),-(3.92-.92*vv)],-1).reshape(-1,3); s,_=shot.project(fmt,i,T,P); c=np.array([T['x'][i],T['y'][i],T['z'][i]]); t=c[2]/(c[2]-P[:,2]); G=c+(P-c)*t[:,None]
            inn=(s[:,0]>0)&(s[:,0]<1)&(s[:,1]>0)&(s[:,1]<1)&(G[:,1]<-2.55); ix=np.clip(((G[:,0]+15)/warp.WS).astype(int),0,warp.WET.shape[1]-1); iy=np.clip(((G[:,1]+20)/warp.WS).astype(int),0,warp.WET.shape[0]-1); vis=float((inn*(.12+.88*warp.WET[iy,ix])).mean())
        rd=lambda a:[[round(float(x),4) for x in p] for p in a]
        ok=Z.min()>.3; L.append({'f':i+1,'q':rd(q) if ok else None,'lit':round(shot.lit(i+1),3),'mirror':rd(r) if ok else None,'mirrorVis':round(vis,3)})
    out[fmt]=L
json.dump(out,open('/home/claude/film/frames/sign.json','w'),separators=(',',':'))
for k in('d','m'):
    for f in(1,35,66,112,120,126): e=out[k][f-1]; print(k,f,e['q'],e['lit'],e['mirrorVis'])
