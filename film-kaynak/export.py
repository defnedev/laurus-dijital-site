import bpy,numpy as np
bpy.ops.wm.open_mainfile(filepath='/home/claude/film/work/scene.blend')
V=[];K=[];DV=[];DK=[]; cache={}
piv=bpy.data.objects['DOORPIVOT']
for o in bpy.context.scene.objects:
    if o.type!='MESH' or o.hide_render: continue
    me=o.data
    if me.name not in cache:
        me.calc_loop_triangles(); n=len(me.loop_triangles); t=np.empty(n*3,np.int32); me.loop_triangles.foreach_get('vertices',t); m=np.empty(n,np.int32); me.loop_triangles.foreach_get('material_index',m)
        v=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',v); g=np.array([1 if (mt and ('GLASS' in mt.name or mt.name.endswith('_glass'))) else 2 if (mt and mt.name=='ROAD') else 0 for mt in me.materials] or [0],np.uint8)
        cache[me.name]=(v.reshape(-1,3),t.reshape(-1,3),g[np.clip(m,0,len(g)-1)])
    v,t,k=cache[me.name]; door=o.parent==piv
    M=np.array(o.matrix_basis if door else o.matrix_world); w=(v@M[:3,:3].T+M[:3,3]).astype(np.float32)
    (DV if door else V).append(w[t]); (DK if door else K).append(k)
V=np.concatenate(V);K=np.concatenate(K);DV=np.concatenate(DV);DK=np.concatenate(DK)
print('TRIS',len(V),'door',len(DV),'glass',(K==1).sum(),'road',(K==2).sum(),'pivot',piv.location[:])
V.tofile('geo_static.bin');K.tofile('geo_static_k.bin');DV.tofile('geo_door.bin');DK.tofile('geo_door_k.bin')
