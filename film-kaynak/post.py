import sys,os,glob; sys.path.insert(0,'/home/claude/film/work')
import numpy as np,cv2,OpenEXR,shot,bpy_ocio
from PIL import Image
def load(p):
    with OpenEXR.File(p) as f:
        ch=f.parts[0].channels; out={}
        for part in f.parts:
            for k,v in part.channels.items(): out[k]=v.pixels
    rgb=mist=None
    for k,v in out.items():
        if 'Combined' in k: rgb=v if v.ndim==3 else None
        if 'Mist' in k: mist=v if v.ndim==2 else v[...,0]
    if rgb is None: rgb=np.stack([out[next(k for k in out if k.endswith('Combined.'+c))] for c in 'RGB'],-1)
    return np.nan_to_num(rgb[...,:3].astype(np.float32)),mist.astype(np.float32)
def grade(rgb,mist,fmt,f,size=None):
    H,W=rgb.shape[:2]; D=mist*60
    ins=float(shot.smooth(128,142,f))
    # air: teal haze by distance, thicker towards the horizon behind the roofs
    cy=.5+shot.track(fmt)['sh'][f-1]*W/H; yy=(np.arange(H)[:,None]+.5)/H
    ks=np.clip(.42*np.exp(-np.maximum(cy-yy,0)*2.2),0,1); far=np.clip((cv2.GaussianBlur(cv2.medianBlur(mist.astype(np.float32),5),(0,0),1.0)-.5)/.5,0,1)
    k=(ks*far)*(1-ins)   # only the background town and sky carry haze: the street itself stays crisp
    glow=cv2.GaussianBlur(np.minimum(rgb,6),(0,0),W*.055)
    fog=np.array([.050,.108,.100],np.float32)+glow*.35
    rgb=rgb*(1-k[...,None])+fog*k[...,None]
    # halation / bloom, energy mostly from real light sources
    hi=np.maximum(rgb-1.1,0); hi=hi/(1+hi.max(-1,keepdims=True)*.05); b=0
    for s,wt in((.0025,.10),(.008,.075),(.024,.055),(.07,.040)): b=b+wt*cv2.GaussianBlur(hi,(0,0),max(.6,W*s))
    rgb=rgb+b*np.array([1.12,.92,.74],np.float32)
    x=(np.arange(W)+.5)/W*2-1; y=(np.arange(H)+.5)/H*2-1; r2=(x[None]**2*(W/H if W<H else 1)+y[:,None]**2*(1 if W>H else .8))
    lum=rgb@np.array([.2126,.7152,.0722],np.float32); rgb=np.maximum(lum[...,None]+(rgb-lum[...,None])*1.14,0)
    rgb=rgb*(1-.20*(1-ins)*np.clip(r2/2,0,1)**1.3)[...,None]
    out=bpy_ocio.agx(rgb*2**EXPO)
    # final wash to daylight
    a=float(shot.smooth(134,149.5,f)); 
    if a>0:
        tgt=np.array([238,240,228],np.float32)/255; lum=cv2.GaussianBlur(out,(0,0),W*.02*a+.1); out=out*(1-min(1,a*1.2))+lum*min(1,a*1.2) if a>.25 else out
        rad=np.exp(-r2*(1.6*(1-a)))[...,None]; m=np.clip(a**1.4*(.55+.45*rad)+a**5,0,1)*.985; out=out*(1-m)+tgt*m
    if size and size!=(W,H): out=cv2.resize(np.clip(out,0,1),size,interpolation=cv2.INTER_LANCZOS4)
    return np.clip(out,0,1)
EXPO=float(os.environ.get('EXPO','0.70'))
if __name__=='__main__':
    fmt,src,dst=sys.argv[1:4]; os.makedirs(dst,exist_ok=True)
    for p in sorted(glob.glob(f'{src}/{fmt}/f*.exr')):
        f=int(os.path.basename(p)[1:4]); o=grade(*load(p),fmt,f); Image.fromarray((o*255+.5).astype(np.uint8)).save(f'{dst}/{fmt}{f:03d}.png'); print(f)
