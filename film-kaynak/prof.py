import sys,time; sys.argv=['x','d','999']; 
src=open('/home/claude/film/work/render.py').read(); src=src[:src.index('fr=[]')]; exec(src)
import itertools
def go(tag,f=90):
    r.filepath='/tmp/x.exr'; t=time.time(); bpy.ops.render.render(write_still=False); print('PROF',tag,round(time.time()-t,1),flush=True)
r.resolution_x=640; r.resolution_y=360; c.samples=1; c.use_adaptive_sampling=False
state(90); go('warm 1spp'); state(91); go('1spp'); state(92);go('1spp again'); c.use_denoising=False; go('1spp no denoise,no change')
c.samples=8; go('8spp nodn'); 
for f in(20,128): state(f); go('f%d 8spp'%f)
state(90); go('8spp')
c.use_light_tree=False; go('no lighttree'); c.use_light_tree=True
cam.dof.use_dof=False; go('no dof'); cam.dof.use_dof=True
c.diffuse_bounces=1; go('diff1'); c.max_bounces=3; go('max3'); c.max_bounces=0; go('max0'); c.max_bounces=5; c.diffuse_bounces=2
c.transparent_max_bounces=4; go('transp4'); c.transparent_max_bounces=14
