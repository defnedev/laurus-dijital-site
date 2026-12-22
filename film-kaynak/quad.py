import sys,json,os; sys.path.insert(0,'/home/claude/film/work')
import numpy as np,tmap,shot; from m60 import Film
O='/home/claude/film/frames60'
def proj(o,i,P,W,H):
    P=np.atleast_2d(P).astype(float); a=np.radians(o['yaw'][i]); q=P-np.array([o['x'][i],o['y'][i],o['z'][i]]); X=q[:,0]*np.cos(a)+q[:,1]*np.sin(a); Z=-q[:,0]*np.sin(a)+q[:,1]*np.cos(a); k=o['lens'][i]/36/Z; return np.stack([.5+X*k,.5-(q[:,2]*k-o['sh'][i])*W/H],-1),Z
def quads():
    J={'fps':tmap.FPS,'n':tmap.N,'d':[],'m':[],'lit':[]}
    for fm in 'dm':
        F=Film(fm,False); t,g,f,o=tmap.path(fm,F.sp)
        for i in range(tmap.N):
            q,Z=proj(o,i,shot.SIGN,F.W,F.H); J[fm].append([float(v) for v in q.ravel()] if Z.min()>.05 else None)
    J['lit']=[float(min(max(v,0),1)) for v in tmap.swell(t)]; return J
if __name__=='__main__':
    J=quads(); json.dump(J,open(O+'/quad.json','w'),separators=(',',':')); print({k:(len(v) if isinstance(v,list) else v) for k,v in J.items()}, 'first null d',J['d'].index(None),'m',J['m'].index(None), 'json MB',os.path.getsize(O+'/quad.json')/1e6)
