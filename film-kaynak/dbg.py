import sys; sys.path.insert(0,'.'); from m60 import *; import tmap; from PIL import Image
F=Film('d'); t,g,f,o=tmap.path('d',F.sp); i=960; c=Cam(*[float(o[k][i]) for k in('x','y','z','yaw','lens','sh')])
px=F.cast(float(f[i]),1600,900,1,c,float(g[i])); A=F.fuse(px,float(f[i]),F.on,c,float(g[i])); H=F.holes
im=(np.clip(A/np.log1p(4*1.5),0,1)*255).astype(np.uint8); halo=((px['ox']!=0)|(px['oy']!=0)).reshape(900,1600); lv=(px['geom']==2).reshape(900,1600)
m=np.zeros((900,1600,3),np.uint8); m[lv]=(0,120,0); m[halo]=(90,90,200); m[H]=(255,0,0)
s=(slice(120,300),slice(300,480)); Image.fromarray(np.hstack([im[s],m[s]])).resize((1440,720),0).save('crop.png'); print(F.weights(F.on,float(g[i])),H.sum())
