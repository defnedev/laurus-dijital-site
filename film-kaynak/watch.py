import sys,os,glob,time; sys.path.insert(0,'/home/claude/film/work')
import numpy as np,post,shot
from PIL import Image
done=set(); 
while True:
    n=0
    for fmt in('d','m'):
        os.makedirs(f'/home/claude/film/frames/{fmt}',exist_ok=True)
        for p in sorted(glob.glob(f'/home/claude/film/work/exr/{fmt}/f???.exr')):
            if p in done: continue
            f=int(os.path.basename(p)[1:4]); rgb,m=post.load(p); o=post.grade(rgb,m,fmt,f,shot.CAM[fmt]['res']); q=f'/home/claude/film/frames/{fmt}/f{f:03d}.webp'; Image.fromarray((o*255+.5).astype(np.uint8)).save(q+'.part','WEBP',quality=74,method=5); os.replace(q+'.part',q); done.add(p); n+=1
    if os.path.exists('/home/claude/film/work/STOPWATCH'): break
    time.sleep(5)
