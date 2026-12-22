import sys,time; sys.argv=['x','d','999']; 
src=open('/home/claude/film/work/render.py').read(); src=src[:src.index('fr=[]')]; exec(src)
def go(tag):
    r.filepath='/tmp/x.exr'; bpy.ops.render.render(write_still=False) if 0 else None; t=time.time(); c0=time.process_time(); bpy.ops.render.render(write_still=False); print('PROF',tag,round(time.time()-t,1),'cpu',round(time.process_time()-c0,1),flush=True)
r.resolution_x=640; r.resolution_y=360; c.samples=1; c.use_adaptive_sampling=False; c.use_denoising=False

state(90); go('warm'); c.samples=8; go('8spp tree'); c.use_light_tree=False; go('8spp notree'); c.max_bounces=0; go('max0 notree'); c.max_bounces=5
state(15); go('f15 notree'); c.use_light_tree=True; go('f15 tree')
