import sys; sys.path.insert(0,'/home/claude/film/work')
import post,shot,warp,numpy as np
from PIL import Image
for i,f in enumerate((10,117,129)):
    rgb,m=post.load(f'exr/d/f{f:03d}.exr'); o=post.grade(rgb,m,'d',f,(1600,900)); Image.fromarray((o*255+.5).astype(np.uint8)).save(f'/home/claude/film/frames/key{i+1}.webp',quality=82,method=6)
