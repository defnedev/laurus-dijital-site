import numpy as np
FPS=60; DUR=19.2; N=int(FPS*DUR)
def ss5(x): x=np.clip(x,0,1); return x*x*x*(x*(6*x-15)+10)
def build(fmt='d'):
    """returns t, g (position on the original camera path) and f (story time: laurel, door, wash)"""
    import shot
    from scipy.interpolate import PchipInterpolator,CubicSpline
    from scipy.ndimage import gaussian_filter1d
    ys=shot.track(fmt)['y']; t=np.arange(N)/FPS
    K=KY[fmt]; td=np.arange(-300,N+300)/FPS; k=np.array(K,float); y=PchipInterpolator(k[:,0],k[:,1])(np.clip(td,0,DUR)); v=np.gradient(y,1/FPS); i0,i1=300,300+N-1
    v[:i0+12]=v[i0+13]; v[i1-12:]=v[i1-13]; v=gaussian_filter1d(gaussian_filter1d(v,.40*FPS),.25*FPS)[300:-300]; v*=ss5((t+.05)/.75)*ss5((DUR-1/FPS-t+.05)/.8)
    y=np.concatenate([[0],np.cumsum((v[1:]+v[:-1])/2)/FPS]); y=ys[0]+y*(ys[-1]-ys[0])/y[-1]
    ff=np.linspace(1,150,60000); yy=CubicSpline(np.arange(1,151),ys)(ff); yy=np.maximum.accumulate(yy)+np.arange(60000)*1e-9; g=np.interp(y,yy,ff)
    fs=80+(t-9.0)*33.5/4.5; b=ss5((t-12.6)/2.0); f=(1-b)*fs+b*g; f=np.clip(f,1,150); return t,g,f
KY={'d':[(0,-17.6),(4.5,-14.9),(9.0,-9.0),(11.2,-8.25),(13.5,-7.6),(14.5,-7.0),(15.4,-5.2),(16.3,-2.0),(17.3,2.0),(18.3,4.6),(19.2,5.3)],
    'm':[(0,-16.0),(4.5,-13.85),(9.0,-9.95),(11.2,-9.2),(13.5,-8.5),(14.5,-7.85),(15.4,-5.9),(16.3,-2.3),(17.3,2.0),(18.3,4.6),(19.2,5.3)]}
def path(fmt,sp):
    '''output camera per frame (float): original path, own pacing, lateral/lens moves smoothed in time'''
    from scipy.ndimage import gaussian_filter1d
    t,g,f=build(fmt); b=ss5((t-13.4)/1.8); o={}
    for k in('x','y','z','yaw','lens','sh'):
        r=sp[k](g); o[k]=r if k=='y' else (1-b)*gaussian_filter1d(np.pad(r,120,mode='edge'),.95*FPS)[120:-120]+b*r
    return t,g,f,o
def swell(t,t0=6.95,d=1.2):
    x=(t-t0)/d; return ss5(x)+.022*np.exp(-.5*((t-(t0+d+.10))/.17)**2)*ss5((t-t0-d*.6)/(d*.5))
if __name__=='__main__':
    import sys; sys.path.insert(0,'.'); from m60 import Film; import shot
    for fm in 'dm':
        F=Film(fm,False); t,g,f,o=path(fm,F.sp); w=swell(t); C_=np.stack([o[k] for k in('x','y','z','yaw','lens','sh')],1); df=np.gradient(f)*60
        P=np.array([(-2.3,-.3,3.92),(2.3,-.3,3.0),(-2.7,-.1,.7),(2.7,-.1,.7),(-.6,0,2.3),(.6,0,1),(-1,7.4,2.5),(1,7.4,.5)]); a=np.radians(C_[:,3]); X=P[:,0]-C_[:,:1]; Y=P[:,1]-C_[:,1:2]; Z=X*-np.sin(a)[:,None]+Y*np.cos(a)[:,None]; U=(X*np.cos(a)[:,None]+Y*np.sin(a)[:,None])*C_[:,4:5]/36/Z*F.W; V=(P[:,2]-C_[:,2:3])*C_[:,4:5]/36/Z*F.W-C_[:,5:6]*F.W
        s=np.hypot(np.diff(U,axis=0),np.diff(V,axis=0)); s[(Z[1:]<1.2)]=np.nan; m=np.array([np.nanmean(r) for r in s]); print(fm,'df/dt after 9.5s min',df[(t>9.5)&(t<18.6)].min(),'max g-f',np.abs(g-f)[(t>9)].max())
        r1=(m[1:]/np.maximum(m[:-1],1e-3)); print('mean of |accel| max ratio',np.nanmax(np.abs(np.log(r1[60:-60]))))
        S=np.hypot(np.diff(U[:,1]),np.diff(V[:,1])); mm=S if fm=='d' else S; dx=np.gradient(C_[:,0])*60; print('x speed',np.round(dx[::60],3),'dist x-src',np.abs(C_[:,0]-F.sp['x'](g)).max())
        for x in np.arange(0,19.2,.8): i=int(x*60); print('%.1fs g=%.1f f=%.1f y=%.2f vy=%.2f px/fr=%.2f lit=%.2f'%(x,g[i],f[i],C_[i,1],(C_[min(i+1,N-1),1]-C_[i,1])*60,mm[min(i,N-2)],w[i]))
