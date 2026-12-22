import sys,os,math,time,argparse; sys.path.insert(0,'/home/claude/film/work')
import bpy,numpy as np
import shot
from laurel import Laurel
ap=argparse.ArgumentParser(); ap.add_argument('fmt'); ap.add_argument('frames'); ap.add_argument('--out',default='/home/claude/film/work/exr'); ap.add_argument('--w',type=int); ap.add_argument('--spp',type=int,default=24); ap.add_argument('--thr',type=float,default=.05); ap.add_argument('--force',action='store_true'); ap.add_argument('--pre',default='FAST'); ap.add_argument('--keys',action='store_true'); ap.add_argument('--budget',type=float,default=1e9)
a=ap.parse_args(); bpy.ops.wm.open_mainfile(filepath='/home/claude/film/work/scene.blend'); sc=bpy.context.scene
cam=bpy.data.cameras.new('cam'); co=bpy.data.objects.new('cam',cam); sc.collection.objects.link(co); sc.camera=co; cam.sensor_width=36; cam.sensor_fit='HORIZONTAL'; cam.dof.use_dof=True; cam.dof.aperture_blades=0; cam.clip_start=.03; cam.clip_end=200
W,H=shot.CAM[a.fmt]['res']; w=a.w or W; r=sc.render; r.resolution_x=w; r.resolution_y=round(w*H/W); r.resolution_percentage=100; r.engine='CYCLES'; r.use_persistent_data=True; r.threads_mode='AUTO'
c=sc.cycles; c.device='CPU'; c.samples=a.spp; c.use_adaptive_sampling=True; c.adaptive_threshold=a.thr; c.adaptive_min_samples=min(12,a.spp); c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.denoising_input_passes='RGB_ALBEDO_NORMAL'; c.denoising_prefilter=a.pre; c.denoising_quality='HIGH'
c.max_bounces=5; c.diffuse_bounces=2; c.glossy_bounces=3; c.transmission_bounces=2; c.transparent_max_bounces=14; c.caustics_reflective=False; c.caustics_refractive=False; c.sample_clamp_indirect=3; c.sample_clamp_direct=30; c.blur_glossy=1.0; c.use_light_tree=True; r.use_motion_blur=False; r.film_transparent=False if hasattr(r,'film_transparent') else False
c.pixel_filter_type='BLACKMAN_HARRIS'; c.filter_width=1.5; c.tile_size=4096
sc.world.mist_settings.start=0; sc.world.mist_settings.depth=60; sc.world.mist_settings.falloff='LINEAR'; vl=sc.view_layers[0]; vl.use_pass_mist=True
im=r.image_settings; im.media_type='MULTI_LAYER_IMAGE'; im.file_format='OPEN_EXR_MULTILAYER'; im.color_depth='16'; im.exr_codec='ZIPS' if 'ZIPS' in im.bl_rna.properties['exr_codec'].enum_items else 'ZIP'
LA=Laurel(); DOOR=bpy.data.objects['DOORPIVOT']; T=shot.track(a.fmt)
LI=[(o,o.data['base'],o['shop']) for o in bpy.data.objects if o.type=='LIGHT' and 'shop' in o]
M=bpy.data.materials; sign=M['SIGN'].node_tree.nodes['STR'].outputs[0]; bulb=M['bulbOurs'].node_tree.nodes['EMIT'].inputs[1]
def strength(mat,v):
    nt=M[mat].node_tree; e=nt.nodes['EMIT'].inputs[1]
    if e.links: # graded card: last multiply holds the strength
        e.links[0].from_node.inputs[1].default_value=v
    else: e.default_value=v
from scipy.interpolate import CubicSpline
SP={k:CubicSpline(np.arange(1,151),T[k]) for k in T}
def state(f,v=''):
    f=f+.5 if v=='h' else f
    L=1. if v=='on' else 0. if v=='off' else shot.lit(f); D=shot.day(f)-.10*shot.lit(f)+.10*L; LA.set(f); DOOR.rotation_euler=(0,0,math.radians(shot.door(f)))
    for o,b,k in LI: o.data.energy=b*(L if k=='ours' else D if k=='day' else .35*L+.65*float(shot.smooth(84,112,f))); o.hide_render=o.data.energy<=0
    for o in bpy.data.objects:
        if o.name=='lan': o.data.energy=6*L; o.hide_render=L<=0
    sign.default_value=1.25*L; bulb.default_value=9*L; strength('cardOurs',.75*L**1.5); strength('DAY',3.2*D); e=M['DAY'].node_tree.nodes['EMIT'].inputs[0]; q=shot.smooth(100,126,f); e.default_value=(1,.66+.29*q,.34+.49*q,1)
    TT={k:np.array([float(SP[k](f))]*3) for k in T}; T_=TT; i=1; co.location=(T_['x'][i],T_['y'][i],T_['z'][i]); co.rotation_euler=(math.radians(90),0,math.radians(T_['yaw'][i])); cam.lens=T_['lens'][i]; cam.shift_y=T_['sh'][i]; y=T_['y'][i]; q_=shot.smooth(122,136,f); cam.dof.focus_distance=float((1-q_)*max(0.,-.25-y)+q_*max(1.4,7.2-y)); cam.dof.aperture_fstop=shot.fstop(a.fmt,f); c.seed=int(f*2)
fr=[]
for p in a.frames.split(','):
    if '-' in p: s,e=p.split('-'); e,*st=e.split(':'); fr+=list(range(int(s),int(e)+1,int(st[0]) if st else 1))
    else: fr.append(p)
import re
fr=[(int(re.match(r'\d+',str(f)).group()),re.sub(r'^\d+','',str(f))) for f in fr]
if a.keys: fr=shot.keys(a.fmt)
os.makedirs(f'{a.out}/{a.fmt}',exist_ok=True); t00=time.time()
for f,v in fr:
    p=f'{a.out}/{a.fmt}/f{f:03d}{v}.exr'
    if os.path.exists(p) and not a.force: continue
    if time.time()-t00>a.budget: print('budget end'); break
    t0=time.time(); state(f,v); r.filepath=p[:-4]+'.tmp'; bpy.ops.render.render(write_still=True)
    q=[x for x in (r.filepath,r.filepath+'.exr') if os.path.exists(x)][0]; os.replace(q,p); print(f'FRAME {f} {time.time()-t0:.1f}s',flush=True)
