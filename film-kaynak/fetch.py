import json,os,urllib.request,concurrent.futures as cf
A='/home/claude/film/assets'
def get(u):
    for k in range(4):
        try:
            r=urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0 film-asset-fetch'}); return urllib.request.urlopen(r,timeout=90).read()
        except Exception as e: err=e
    raise err
def save(u,p):
    if os.path.exists(p) and os.path.getsize(p)>0: return
    os.makedirs(os.path.dirname(p),exist_ok=True); b=get(u); open(p,'wb').write(b)
models="street_lamp_01 street_lamp_02 painted_wooden_bench outdoor_table_chair_set_01 potted_plant_01 potted_plant_02 potted_plant_04 planter_box_01 planter_pot_clay modern_ceiling_lamp_01 hanging_industrial_lamp lantern_chandelier_01 wooden_lantern_01 wooden_display_shelves_01 wooden_bookshelf_worn steel_frame_shelves_01 steel_frame_shelves_03 round_wooden_table_01 WoodenTable_03 modern_arm_chair_01 mid_century_lounge_chair standing_chalkboard_01 tea_set_01 decorative_book_set_01 book_encyclopedia_set_01 wicker_basket_01 wicker_basket_02 croissant carrot_cake strawberry_chocolate_cake ceramic_vase_01 ceramic_vase_02 ceramic_vase_03 ceramic_vase_04 antique_ceramic_vase_01 brass_vase_01 brass_vase_02 brass_vase_04 brass_pot_01 pachira_aquatica_01 calathea_orbifolia_01 anthurium_botany_01 shrub_01 shrub_04 periwinkle_plant fern_02 vintage_cabinet_01 chinese_cabinet drawer_cabinet modern_wooden_cabinet ornate_mirror_01 marble_bust_01 fancy_picture_frame_01".split()
t2="cobblestone_floor_08 cobblestone_square large_grey_tiles beige_wall_001 red_brick_03 whitewashed_brick white_sandstone_blocks_02".split()
t1="granite_tile yellow_brick large_red_bricks dark_brick_wall blue_plaster_weathered red_plaster_weathered grey_plaster_03 plastered_wall_04 painted_plaster_wall clay_roof_tiles_02 clay_roof_tiles_03 roof_slates_03 herringbone_parquet long_white_tiles rectangular_facade_tiles rounded_square_tiled_wall dark_wood oak_veneer_01 wood_table_001 wood_cabinet_worn_long blue_painted_planks".split()
def model(n):
    try:
        d=json.loads(get(f'https://api.polyhaven.com/files/{n}'))['gltf']; r='1k' if '1k' in d else sorted(d)[0]
        g=d[r]['gltf']; save(g['url'],f'{A}/models/{n}/{n}.gltf')
        for p,i in g['include'].items(): save(i['url'],f'{A}/models/{n}/{p}')
        return n,'ok',sum(i['size'] for i in g['include'].values())//1024
    except Exception as e: return n,'ERR',repr(e)
def tex(a):
    n,r=a
    try:
        d=json.loads(get(f'https://api.polyhaven.com/files/{n}')); o=[]
        for k,s in (('Diffuse','diff'),('nor_gl','nor'),('Rough','rough'),('Displacement','disp')):
            if k in d: save(d[k][r]['jpg']['url'],f'{A}/tex/{n}_{s}.jpg'); o.append(s)
        return n,'ok',o
    except Exception as e: return n,'ERR',repr(e)
with cf.ThreadPoolExecutor(10) as ex:
    for r in ex.map(model,models): print(*r)
    for r in ex.map(tex,[(n,'2k') for n in t2]+[(n,'1k') for n in t1]): print(*r)
for h in ['kloppenheim_07_puresky','kloppenheim_02_puresky']:
    d=json.loads(get(f'https://api.polyhaven.com/files/{h}')); save(d['hdri']['2k']['hdr']['url'],f'{A}/hdri/{h}.hdr')
