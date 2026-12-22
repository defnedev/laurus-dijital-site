import bpy,os,glob
A='/home/claude/film/assets/models'
bpy.ops.wm.read_factory_settings(use_empty=True)
MULTI={'pachira_aquatica_01','calathea_orbifolia_01','anthurium_botany_01','shrub_01','shrub_04','periwinkle_plant','fern_02'}
for n in sorted(os.listdir(A)):
    f=f'{A}/{n}/{n}.gltf'
    if not os.path.exists(f): continue
    before=set(bpy.data.objects)
    try: bpy.ops.import_scene.gltf(filepath=f)
    except Exception as e: print('ERR',n,e); continue
    new=[o for o in bpy.data.objects if o not in before]
    ms=[o for o in new if o.type=='MESH']
    c=bpy.data.collections.new(n); bpy.context.scene.collection.children.link(c)
    # bake transforms
    for o in ms:
        mw=o.matrix_world.copy(); 
        if o.data.users>1: o.data=o.data.copy()
        o.data.transform(mw); 
    for o in ms: o.parent=None; o.matrix_world.identity()
    if n not in MULTI and len(ms)>1:
        bpy.ops.object.select_all(action='DESELECT')
        for o in ms: o.select_set(True)
        bpy.context.view_layer.objects.active=ms[0]; bpy.ops.object.join(); ms=[ms[0]]
    for o in new:
        try:
            if o.type!='MESH': bpy.data.objects.remove(o)
        except ReferenceError: pass
    for i,o in enumerate(sorted(ms,key=lambda o:o.name)):
        for cc in list(o.users_collection): cc.objects.unlink(o)
        c.objects.link(o)
        vs=[v.co for v in o.data.vertices]
        mn=[min(v[k] for v in vs) for k in range(3)]; mx=[max(v[k] for v in vs) for k in range(3)]
        # origin: centre xy, base z
        from mathutils import Matrix,Vector
        o.data.transform(Matrix.Translation((-(mn[0]+mx[0])/2,-(mn[1]+mx[1])/2,-mn[2])))
        o.name=f'{n}.{i}' if n in MULTI else n
        print(o.name,'dim',[round(mx[k]-mn[k],2) for k in range(3)],'tris',sum(len(p.vertices)-2 for p in o.data.polygons),'mats',[m.name for m in o.data.materials])
bpy.ops.wm.save_as_mainfile(filepath='/home/claude/film/work/lib.blend')
