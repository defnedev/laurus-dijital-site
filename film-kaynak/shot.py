"""camera, lighting cues and sign projection : pure numpy, shared by render / post / json"""
import numpy as np
NF=150; F=np.arange(1,NF+1)
def pchip(K,x):
    k=np.array(K,float); X,Y=k[:,0],k[:,1]; h=np.diff(X); d=np.diff(Y)/h; m=np.zeros(len(X))
    for i in range(1,len(X)-1):
        if d[i-1]*d[i]>0: w1=2*h[i]+h[i-1]; w2=h[i]+2*h[i-1]; m[i]=(w1+w2)/(w1/d[i-1]+w2/d[i])
    m[-1]=d[-1]*.6
    i=np.clip(np.searchsorted(X,x)-1,0,len(h)-1); t=np.clip((x-X[i])/h[i],0,1)
    return (2*t**3-3*t**2+1)*Y[i]+(t**3-2*t**2+t)*h[i]*m[i]+(-2*t**3+3*t**2)*Y[i+1]+(t**3-t**2)*h[i]*m[i+1]
def tr(K,s=3.0):
    x=np.arange(-14,NF+16); v=pchip(K,np.clip(x,1,NF)); k=np.exp(-.5*(np.arange(-12,13)/s)**2); k/=k.sum(); return np.convolve(v,k,'same')[15:15+NF]
CAM={'d':dict(res=(1600,900),
  x=[(1,-2.4),(35,-1.9),(84,.60),(112,.12),(122,0),(150,0)], y=[(1,-17.6),(35,-16.3),(60,-13.0),(72,-10.7),(86,-8.6),(112,-8.0),(121,-6.8),(134,-2.2),(150,5.3)], z=[(1,.85),(35,.90),(84,1.35),(120,1.5),(150,1.6)],
  yaw=[(1,-4.6),(35,-3.6),(84,2.0),(112,.4),(122,0),(150,0)], lens=[(1,25),(35,25.5),(84,31),(120,31),(150,26)], sh=[(1,.105),(35,.100),(62,.085),(86,.078),(112,.088),(130,.02),(150,.0)]),
 'm':dict(res=(720,1280),
  x=[(1,-1.7),(35,-1.3),(84,.45),(112,.10),(122,0),(150,0)], y=[(1,-16.0),(35,-15.0),(60,-12.6),(72,-11.0),(86,-9.6),(112,-8.9),(121,-7.6),(134,-2.6),(150,5.3)], z=[(1,.95),(35,1.0),(84,1.4),(120,1.5),(150,1.6)],
  yaw=[(1,-3.4),(35,-2.7),(84,1.5),(112,.3),(122,0),(150,0)], lens=[(1,41),(35,43),(84,58),(112,58),(134,40),(150,26)], sh=[(1,.32),(35,.31),(84,.24),(112,.24),(132,.05),(150,0)])}
def track(fmt):
    c=CAM[fmt]; return {k:tr(c[k]) for k in('x','y','z','yaw','lens','sh')}
def lit(f):
    K={56:0,57:.0,58:.55,59:.62,60:.10,61:.02,62:.0,63:.0,64:.42,65:.78,66:.70,67:.22,68:.30,69:.74,70:.86,71:.93,72:.98,73:1}
    return 0. if f<=57 else 1. if f>=73 else K[f]
def smooth(a,b,f): x=np.clip((f-a)/(b-a),0,1); return x*x*(3-2*x)
def day(f): return .10*lit(f)+.55*smooth(100,122,f)+1.6*smooth(120,148,f)
def door(f): return 104*smooth(114,131,f)
def focus(fmt,i,T):
    y=T['y'][i]; f=i+1; d=max(.0,-.25-y); a=smooth(122,136,f); return (1-a)*d+a*max(1.4,7.2-y)
def fstop(fmt,f): 
    b=.38+(.62-.38)*smooth(40,80,f); b=b+(1.6-b)*smooth(118,134,f); return b*(1.0 if fmt=='d' else 1.9)
SIGN=np.array([(-2.30,-.30,3.92),(2.30,-.30,3.92),(2.30,-.30,3.0),(-2.30,-.30,3.0)])
def project(fmt,i,T,P):
    """-> normalised (x right, y down) ; depth. lens in mm on 36 mm wide sensor, shift in sensor widths"""
    P=np.atleast_2d(P).astype(float); a=np.radians(T['yaw'][i]); c=np.array([T['x'][i],T['y'][i],T['z'][i]]); r=np.array([np.cos(a),np.sin(a),0]); fw=np.array([-np.sin(a),np.cos(a),0]); q=P-c
    X=q@r; Y=q[:,2]; Z=q@fw; W,H=CAM[fmt]['res']; k=T['lens'][i]/36/np.where(np.abs(Z)<1e-3,1e-3,Z)
    return np.stack([.5+X*k,.5-(Y*k-T['sh'][i])*W/H],-1),Z

def keys(fmt):
    if fmt=='d': a=list(range(1,150,2))+[150]; b=list(range(58,73,2))          # every 2nd, then the flicker frames for real
    else: a=list(range(1,150,3))+[150]; a=[f for f in a if not 116<=f<=142]; b=[f for f in range(58,73) if f not in a]+list(range(116,143))
    return [(f,'') for f in a+b]
