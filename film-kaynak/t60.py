import sys,time; sys.path.insert(0,'.'); from m60 import *; from PIL import Image
F=Film(sys.argv[1]); 
for a in sys.argv[2].split(','):
    f=float(a); t=time.time(); px=F.cast(f,F.W,F.H,1); t1=time.time(); r,m=F.frame(f,0. if f<66 else 1); t2=time.time(); r,m=F.frame(f,0. if f<66 else 1);t3=time.time(); o=grade(r,m,f,float(F.sp['sh'](f))); t4=time.time(); print(f,'cast %.2f first %.2f frame %.2f grade %.2f'%(t1-t,t2-t1,t3-t2,t4-t3),'holes',int(F.holes.sum()),flush=True); Image.fromarray((o*255+.5).astype(np.uint8)).save(f'n60_{sys.argv[1]}_{f:.2f}.png')
