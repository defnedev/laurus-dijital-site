import sys; sys.path.insert(0,'/home/claude/film/work')
import bpy,numpy as np,math,random
bpy.ops.wm.open_mainfile(filepath='/home/claude/film/work/lib.blend')
from kit import *
import kit
sc=bpy.context.scene; rnd=random.Random(11)
LIB={}
for c in list(sc.collection.children):
    for o in c.objects: LIB[o.name]=o.data; o.data.use_fake_user=True
    sc.collection.children.unlink(c)
for o in list(bpy.data.objects): bpy.data.objects.remove(o)
G=Geo(); I4=Matrix.Identity(4)
SETC=bpy.data.collections.new('SET'); sc.collection.children.link(SETC)
def put(n,x,y,z=0,rot=0,s=1.0,tilt=0,ns=None):
    o=bpy.data.objects.new(n,LIB[n]); SETC.objects.link(o)
    sv=Vector((s,s,s)) if not hasattr(s,'__len__') else Vector(s)
    o.matrix_world=G.M@Matrix.Translation((x,y,z))@Matrix.Rotation(math.radians(rot),4,'Z')@Matrix.Rotation(math.radians(tilt),4,'X')@Matrix.Diagonal((*sv,1)); return o
def light(kind,name,x,y,z,col,power,size=.1,rot=(0,0,0),size_y=None,cam=False,shop=None):
    l=bpy.data.lights.new(name,kind); l.color=col; l.energy=power
    if kind=='AREA':
        l.size=size
        if size_y: l.shape='RECTANGLE'; l.size_y=size_y
    else: l.shadow_soft_size=size
    o=bpy.data.objects.new(name,l); sc.collection.objects.link(o)
    o.matrix_world=G.M@Matrix.Translation((x,y,z))@(Matrix.Rotation(rot[2],4,'Z')@Matrix.Rotation(rot[1],4,'Y')@Matrix.Rotation(rot[0],4,'X'))
    o.visible_camera=cam; l['base']=power
    if shop: o['shop']=shop
    return o
WARM=(1.0,.54,.21); WARM2=(1.0,.61,.29); AMBER=(1.0,.52,.20)
# ---------- shared materials ----------
glass('GLASS'); glass('GLASS_UP',refl=1.3)
pbr('stone','grey_plaster_03',1.6,(.80,.78,.72),weath=.7); pbr('stoneL','beige_wall_001',1.8,(.92,.88,.80),weath=.7,bump=1.5)
pbr('granite','granite_tile',1.3,(.62,.64,.62),rough=.55,weath=.2,coat=.35)
pbr('walk','large_grey_tiles',2.4,(.50,.52,.50),rough=.30,weath=0,coat=.8,bump=1.0)
pbr('parquet','herringbone_parquet',1.6,(.95,.86,.74),rough=.75,weath=0); pbr('floorB','wood_cabinet_worn_long',1.8,(.8,.7,.6),weath=0)
pbr('oak','oak_veneer_01',1.2,(.62,.47,.34),weath=0); pbr('walnut','dark_wood',1.2,(.55,.45,.40),weath=0)
paint('iron',(.018,.021,.02),.38,0,metal=.6); paint('pipe',(.055,.062,.06),.4,.3,metal=.5); paint('brass',(.78,.52,.20),.24,0,metal=1,bump=.05,var=.15)
paint('white',(.62,.61,.55),.45,.5); paint('soil',(.03,.02,.013),.95,0,bump=.9)
cloth('linen',(.72,.66,.55),.5); cloth('sheer',(.86,.84,.76),.6)
paint('innerC',(.62,.50,.36),.8,0,bump=.15); paint('innerG',(.30,.36,.28),.8,0); paint('innerR',(.42,.22,.15),.8,0); paint('ceil',(.70,.66,.58),.9,0)
emit('bulb',(1.0,.66,.34),38); emit('bulbSoft',(1.0,.70,.40),9)
emit('cardA',(1.0,.50,.18),1.15,(.35,1.15)); emit('cardB',(1.0,.58,.27),.9,(.4,1.1)); emit('cardC',(1.0,.60,.30),.5,(.3,1.1)); paint('cardD',(.012,.018,.017),.8,0)
paint('dark',(.02,.024,.022),.8,0)
for m in bpy.data.materials:
    if m.name.endswith('_glass') or m.name=='modern_ceiling_lamp_01_glass':
        nt=m.node_tree; nt.nodes.clear(); src=MATS['GLASS'].node_tree
        o=nt.nodes.new('ShaderNodeOutputMaterial'); t=nt.nodes.new('ShaderNodeBsdfTransparent'); g=nt.nodes.new('ShaderNodeBsdfAnisotropic'); g.inputs['Roughness'].default_value=.03; x=nt.nodes.new('ShaderNodeMixShader'); f=nt.nodes.new('ShaderNodeFresnel'); nt.links.new(f.outputs[0],x.inputs[0]); nt.links.new(t.outputs[0],x.inputs[1]); nt.links.new(g.outputs[0],x.inputs[2]); nt.links.new(x.outputs[0],o.inputs[0])
    if m.name.endswith(('_bulb','_lamp')) and m.name.startswith(('street','lantern')) :
        nt=m.node_tree; nt.nodes.clear(); o=nt.nodes.new('ShaderNodeOutputMaterial'); e=nt.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value=(1,.62,.30,1); e.inputs[1].default_value=60; nt.links.new(e.outputs[0],o.inputs[0])
    if m.name in('modern_ceiling_globe',):
        nt=m.node_tree; nt.nodes.clear(); o=nt.nodes.new('ShaderNodeOutputMaterial'); e=nt.nodes.new('ShaderNodeEmission'); e.name='EMIT'; e.inputs[0].default_value=(1,.72,.44,1); e.inputs[1].default_value=5; nt.links.new(e.outputs[0],o.inputs[0])

# ---------- parts ----------
def arch_frame(x0,x1,z0,z1,mat,w=.14,d=.06,key=True,sill='stone'):
    G.box(x0-w,x0,-d,.05,z0,z1,mat,.012); G.box(x1,x1+w,-d,.05,z0,z1,mat,.012); G.box(x0-w-.03,x1+w+.03,-d-.03,.05,z1,z1+w*1.15,mat,.012)
    if key: c=(x0+x1)/2; G.box(c-.09,c+.09,-d-.07,.04,z1-.02,z1+w*1.45,mat,.015)
    G.box(x0-w-.05,x1+w+.05,-.15,.12,z0-.10,z0,sill,.015)
def sash(x0,x1,z0,z1,nx,nz,fm,y=.13,t=.055,bar=.026,gl='GLASS_UP'):
    G.box(x0,x0+t,y,y+.07,z0,z1,fm,.006);G.box(x1-t,x1,y,y+.07,z0,z1,fm,.006);G.box(x0+t,x1-t,y,y+.07,z1-t,z1,fm,.006);G.box(x0+t,x1-t,y,y+.07,z0,z0+t*1.3,fm,.006)
    a,b,c,d=x0+t,x1-t,z0+t*1.3,z1-t
    for i in range(1,nx): X=a+(b-a)*i/nx; w=bar*(1.7 if nx%2==0 and i==nx//2 else 1); G.box(X-w/2,X+w/2,y+.01,y+.06,c,d,fm,.005)
    for k in range(1,nz): Z=c+(d-c)*k/nz; G.box(a,b,y+.012,y+.058,Z-bar/2,Z+bar/2,fm,.005)
    G.quad([(a,y+.035,c),(b,y+.035,c),(b,y+.035,d),(a,y+.035,d)],gl)
def curtain(x0,x1,z0,z1,y,mat='linen',side='both',open_=.62):
    W=x1-x0; w=W*(1-open_)/2 if side=='both' else W*(1-open_)
    for sgn,xa in ((1,x0),(-1,x1)) if side=='both' else ((1,x0),):
        ph=rnd.random()*6
        def fn(u,v): 
            pinch=1-.45*math.exp(-((v-.38)/.16)**2) if open_>.4 else 1
            return (xa+sgn*(u*w*pinch),y+.035*math.sin(u*w*60+ph)+.01*math.sin(v*9+u*5),z0+(z1-z0)*v)
        G.grid(fn,26,10,mat)
def upwin(x,z,w,h,fm,trim='stone',nx=2,nz=3,card='cardD',cur=True,shut=None,sill='stone',key=True,pot=None):
    x0,x1=x-w/2,x+w/2; arch_frame(x0,x1,z,z+h,trim,key=key,sill=sill); sash(x0,x1,z,z+h,nx,nz,fm)
    if cur: curtain(x0+.03,x1-.03,z+.02,z+h-.02,.30,'sheer' if card!='cardD' else 'linen',open_=rnd.choice([.45,.6,.7]))
    G.quad([(x0-.5,1.1,z-.4),(x1+.5,1.1,z-.4),(x1+.5,1.1,z+h+.3),(x0-.5,1.1,z+h+.3)],card,[(0,0),(1,0),(1,1),(0,1)])
    if card!='cardD' and rnd.random()<.8: # something standing in the room
        put(rnd.choice(['ceramic_vase_02','brass_vase_01','antique_ceramic_vase_01']),x+rnd.uniform(-.25,.25)*w,.24,z+.03,rnd.random()*360,.8)
    if shut:
        for s in(-1,1):
            a=(x0-.14-w*.5) if s<0 else x1+.14; b=a+w*.5
            G.box(a,a+.05,-.075,-.03,z,z+h,shut,.006);G.box(b-.05,b,-.075,-.03,z,z+h,shut,.006)
            for zz in (z,z+h*.5-.03,z+h-.06): G.box(a+.05,b-.05,-.072,-.033,zz,zz+.06,shut,.005)
            n=int(h/.055)
            for i in range(n):
                zz=z+.05+i*(h-.1)/n; G.quad([(a+.05,-.068,zz),(b-.05,-.068,zz),(b-.05,-.038,zz+.05),(a+.05,-.038,zz+.05)],shut)
    if pot: flowerbox(x0,x1,z,pot)
PL=['periwinkle_plant.0','periwinkle_plant.1','periwinkle_plant.2','fern_02.0','fern_02.3','anthurium_botany_01.4','anthurium_botany_01.5']
def flowerbox(x0,x1,z,mat='iron'):
    G.box(x0-.02,x1+.02,-.36,-.16,z+.0,z+.19,mat,.012); G.box(x0,x1,-.345,-.175,z+.17,z+.195,'soil',.004)
    n=int((x1-x0)/.13)
    for i in range(n): put(rnd.choice(PL),x0+(i+.5)*(x1-x0)/n,-.26+rnd.uniform(-.04,.04),z+.17,rnd.random()*360,rnd.uniform(.7,1.05))
def cornice(x0,x1,z,mat,h=.38,p=.34,dent=True):
    G.prof([(.02,z),(-.06,z),(-.08,z+h*.18),(-.10,z+h*.2),(-.12,z+h*.36),(-p*.62,z+h*.52),(-p*.7,z+h*.55),(-p*.72,z+h*.72),(-p*.95,z+h*.84),(-p,z+h*.88),(-p,z+h),(.02,z+h)],x0,x1,mat)
    if dent:
        n=int((x1-x0)/.17)
        for i in range(n): X=x0+(i+.5)*(x1-x0)/n; G.box(X-.045,X+.045,-.17,-.08,z+h*.2,z+h*.42,mat,.008)
def band(x0,x1,z,mat,h=.14,p=.07): G.prof([(.02,z),(-p*.6,z),(-p,z+h*.3),(-p,z+h*.75),(-p*.5,z+h),(.02,z+h)],x0,x1,mat)
def tiles(x0,x1,y0,z0,y1,z1,mat,tw=.23,cl=.34):
    L=math.hypot(y1-y0,z1-z0); nc=int(L/cl); nu=int((x1-x0)/tw)*8; d=((y1-y0)/L,(z1-z0)/L); nn=(-d[1],d[0]); jit={}
    def h(u,i): 
        x=x0+(x1-x0)*u; k=int(x/tw); j=jit.setdefault((k,i),rnd.uniform(-.008,.008)); return .055*abs(math.cos(math.pi*x/tw))**.8+j
    V=[];F=[];UV=[]
    for i in range(nc):
        for e,(t,o) in enumerate(((i*L/nc,.035),((i+1)*L/nc+.02,.0))):
            for q in range(nu+1):
                u=q/nu; H=h(u,i)+o; V.append((x0+(x1-x0)*u,y0+d[0]*t+nn[0]*H,z0+d[1]*t+nn[1]*H))
    for i in range(nc*2-1):
        for q in range(nu):
            a=i*(nu+1)+q; F.append([a,a+1,a+nu+2,a+nu+1])
            for (qq,ii) in ((q,i),(q+1,i),(q+1,i+1),(q,i+1)): UV.append((x0+(x1-x0)*qq/nu,ii*L/nc/2))
    G.add(mat,V,F,UV,True)
def gutter(x0,x1,z,y=-.42,down=None,mat='pipe'):
    G.prof([(y+.075*math.cos(t),z+.075*math.sin(t)) for t in np.linspace(math.pi,2*math.pi,9)]+[(y+.062*math.cos(t),z+.062*math.sin(t)+.004) for t in np.linspace(2*math.pi,math.pi,9)],x0,x1,mat,True)
    if down is not None:
        x=down; G.tube([(x,y,z-.06),(x,y,z-.16),(x,-.10,z-.42),(x,-.10,z-.6),(x,-.10,.35),(x,-.12,.2),(x,-.2,.13)],.045,mat,10)
        for zz in np.arange(.9,z-.7,1.5): G.box(x-.062,x+.062,-.16,0,zz,zz+.035,mat,.006)
        G.tube([(x,-.10,z-.62),(x,-.10,z-.56)],.056,mat,10); G.tube([(x,-.1,2.0),(x,-.1,2.06)],.056,mat,10)
def chimney(x,y,z,h,mat='brickD'):
    G.box(x-.32,x+.32,y-.25,y+.25,z,z+h,mat,.01); G.box(x-.38,x+.38,y-.31,y+.31,z+h,z+h+.09,'stone',.015)
    for k in(-.15,.15): G.lathe([(.0,0),(.10,0),(.09,.28),(.115,.3),(.115,.34),(.07,.34),(.07,.1)],(x+k,y,z+h+.09),'terra',14)
def railing(x0,x1,z,y,h=.95,mat='iron',step=.11):
    for zz,r in((z+h,.022),(z+.07,.014),(z+h-.13,.012)): G.box(x0,x1,y-r,y+r,zz-r,zz+r,mat,.004)
    n=int((x1-x0)/step)
    for i in range(n+1):
        X=x0+(x1-x0)*i/n; G.box(X-.008,X+.008,y-.008,y+.008,z,z+h,mat,.002)
        if i<n and i%2==0: # little rings
            c=(X+step/2,y,z+h-.065); G.tube([(c[0]+.042*math.cos(t),y,c[2]+.042*math.sin(t)) for t in np.linspace(0,2*math.pi,11)],.006,mat,5,False)
def balcony(x0,x1,z,p=.75,mat='stone',plants=True):
    G.box(x0,x1,-p,.0,z-.14,z,mat,.02); band(x0+.02,x1-.02,z-.26,mat,.12,.1)
    for X in np.linspace(x0+.25,x1-.25,max(2,int((x1-x0)/1.1)+1)): G.prof([(0,z-.14),(-p*.8,z-.14),(-p*.78,z-.24),(-p*.35,z-.34),(-.12,z-.62),(0,z-.66)],X-.07,X+.07,mat)
    railing(x0+.04,x1-.04,z,-p+.05)
    for X in(x0+.04,x1-.04):
        for yy in np.arange(-p+.05,-.02,.11): G.box(X-.008,X+.008,yy-.008,yy+.008,z,z+.95,'iron',.002)
        G.box(X-.022,X+.022,-p+.05,0,z+.93,z+.972,'iron',.004)
    if plants:
        for X in(x0+.3,x1-.35): put(rnd.choice(['potted_plant_02','potted_plant_01']),X,-p*.45,z,rnd.random()*360,.62)
def awning(x0,x1,z,p,drop,mA,mB,sw=.24,val=.2):
    n=int(round((x1-x0)/sw)); sw=(x1-x0)/n
    for i in range(n):
        a=x0+i*sw; mt=mA if i%2==0 else mB
        G.grid(lambda u,v:(a+u*sw,-.06-p*v,z-drop*v-.05*math.sin(math.pi*v)+.012*math.sin((a+u*sw)*7)*v),3,8,mt)
        G.grid(lambda u,v:(a+u*sw,-.06-p-.006*math.sin(v*4)-.01*v,z-drop-v*(val*.55+val*.45*math.sin(math.pi*u))+.012*math.sin((a+u*sw)*7)),6,3,mt)
    G.tube([(x0,-.06-p,z-drop),(x1,-.06-p,z-drop)],.014,'iron',6)
    for X in(x0+.03,x1-.03): G.tube([(X,-.02,z-drop-.35),(X,-.06-p,z-drop)],.011,'iron',6)
def globe(x,y,z,r,mat,top): G.lathe([(r*math.sin(t),-r*math.cos(t)) for t in np.linspace(0.02,math.pi-.02,12)],(x,y,z),mat,18); G.tube([(x,y,z+r),(x,y,top)],.006,'iron',5); G.lathe([(0,0),(r*.35,0),(r*.3,.07),(.0,.1)],(x,y,z+r-.02),'brass',12)
def shelf(x0,x1,zs,y,d,mat,items,s=1.0,fill=.85,step=.24,ends=True):
    for z in zs:
        G.box(x0,x1,y-d,y,z-.03,z,mat,.004)
        x=x0+.1
        while x<x1-.08:
            if rnd.random()<fill:
                n=rnd.choice(items); w=LIB[n].vertices and max(abs(v.co.x) for v in list(LIB[n].vertices)[::37])*2*s
                if x+w<x1: put(n,x+w/2,y-d*.5+rnd.uniform(-.03,.03),z,rnd.uniform(-20,20) if w>.3 else rnd.random()*360,s*rnd.uniform(.88,1.06)); x+=w+rnd.uniform(.03,.10); continue
            x+=step
    for X in((x0,x1) if ends else ()): G.box(X-.02,X+.02,y-d,y,zs[0]-.4,zs[-1]+.35,mat,.004)
def room(W,D,H,wall,floor,x0=0,ceil='ceil'):
    a,b=x0+.12,x0+W-.12
    G.quad([(a,.16,.16),(b,.16,.16),(b,D,.16),(a,D,.16)],floor); G.quad([(a,.16,H),(a,D,H),(b,D,H),(b,.16,H)],ceil)
    G.quad([(a,D,.16),(b,D,.16),(b,D,H),(a,D,H)],wall); G.quad([(a,.16,.16),(a,D,.16),(a,D,H),(a,.16,H)],wall); G.quad([(b,.16,.16),(b,.16,H),(b,D,H),(b,D,.16)],wall)
    G.box(a,b,D-.03,D,.16,.3,'white',.005)
def shopfront(W,tim,sign,sH=2.95,door='R',base=None,nmul=3,trans=True,gap=.0,fas=.62,fasZ=None):
    """timber shopfront between x=.25 and W-.25; returns bays"""
    a,b=.28,W-.28; dw=1.0; H=sH
    if door=='R': dx=(b-.28-dw,b-.28); bays=[(a+.2,dx[0]-.18)]
    elif door=='L': dx=(a+.28,a+.28+dw); bays=[(dx[1]+.18,b-.2)]
    else: c=W/2; dx=(c-dw/2,c+dw/2); bays=[(a+.2,dx[0]-.16),(dx[1]+.16,b-.2)]
    # pilasters
    pil=[(a-.02,a+.2),(b-.2,b+.02)]+([(dx[0]-.18,dx[0])] if door!='L' else [])+([(dx[1],dx[1]+.18)] if door!='R' else [])
    for p,q in pil:
        G.box(p,q,-.10,.12,.13,H,tim,.01); G.box(p-.02,q+.02,-.13,.10,.13,.42,tim,.012); G.box(p-.02,q+.02,-.13,.10,H-.12,H,tim,.012); G.box(p+.045,q-.045,-.112,-.09,.55,H-.25,tim,.006)
    for p,q in bays:
        bz=.62
        G.box(p,q,-.03,.12,.13,bz,base or tim,.008)
        if not base:
            n=max(1,int((q-p)/.7))
            for i in range(n): X0=p+(q-p)*i/n+.07; X1=p+(q-p)*(i+1)/n-.07; G.box(X0,X1,-.052,-.02,.22,bz-.09,tim,.014)
        G.box(p-.02,q+.02,-.12,.14,bz,bz+.06,tim,.012)
        top=H-.55 if trans else H
        sash(p,q,bz+.06,top,nmul,1,tim,y=.0,t=.05,bar=.035,gl='GLASS')
        if trans: G.box(p,q,-.03,.10,top,top+.06,tim,.008); sash(p,q,top+.06,H,nmul*2,1,tim,y=.0,t=.04,bar=.025,gl='GLASS')
    x0,x1=dx; G.box(x0,x1,-.12,.3,.13,.17,'granite',.012)
    for p,q in((x0,x0+.06),(x1-.06,x1)): G.box(p,q,.0,.12,.17,H,tim,.006)
    G.box(x0,x1,0,.12,H-.5,H-.43,tim,.006); sash(x0+.06,x1-.06,H-.43,H,2,1,tim,y=.02,t=.04,gl='GLASS')
    u,v=x0+.065,x1-.065; G.box(u,v,.05,.1,.18,.85,tim,.006); G.box(u+.12,v-.12,.035,.06,.3,.74,tim,.014); sash(u,v,.85,H-.5,1,1,tim,y=.05,t=.1,gl='GLASS'); G.lathe([(0,0),(.028,.0),(.03,.03),(0,.05)],(u+.05,.02,1.12),'brass',10); G.box(u+.03,u+.07,.03,.05,1.0,1.25,'brass',.004)
    z=fasZ or H; G.box(a-.05,b+.05,-.14,.12,z,z+fas,tim,.012); G.box(a+.18,b-.18,-.165,-.12,z+.09,z+fas-.09,sign,.016)
    G.prof([(.02,z+fas),(-.16,z+fas),(-.18,z+fas+.03),(-.26,z+fas+.08),(-.30,z+fas+.09),(-.30,z+fas+.13),(.02,z+fas+.17)],a-.12,b+.12,tim)
    for X in(a-.06,b-.10): G.prof([(-.12,z-.12),(-.2,z-.02),(-.2,z+fas*.4),(-.27,z+fas*.75),(-.29,z+fas),(-.10,z+fas)],X,X+.16,tim)
    return bays,dx
def body(W,H,mat,D=6):
    G.box(0,.3,.36,D,0,H,mat,.005); G.box(W-.3,W,.36,D,0,H,mat,.005); G.box(.3,W-.3,D-.3,D,0,H,mat,.005); G.box(.05,W-.05,.4,D,H-.1,H,'dark',.005)
    G.quad([(.3,1.6,3.3),(W-.3,1.6,3.3),(W-.3,1.6,H),(.3,1.6,H)],'dark'); G.box(.1,W-.1,.17,D,3.32,3.5,'dark',.004)
def sconce(x,z,p=14): 
    put('street_lamp_02',x,-.42,z,0,.55); light('POINT','sconce',x,-.55,z+.42,WARM,p*3,.05)
def base_course(W,mat,h=.5,ops=()):
    pass
def spot(x,z,w=1.2,p=9): light('AREA','fas',x,-.55,z,WARM2,p*2.2,w,(math.radians(-38),0,0),.08)

brk=pbr('brickR','red_brick_03',2.0,(.80,.70,.64),weath=.55); pbr('brickD','large_red_bricks',2.4,(.62,.50,.44)); pbr('brickW','whitewashed_brick',2.2,(.86,.82,.74),weath=.65); pbr('brickY','yellow_brick',2.2,(.85,.75,.6))
pbr('sand','white_sandstone_blocks_02',2.6,(.90,.80,.66),weath=.7); pbr('plO','plastered_wall_04',2.4,(1.0,.66,.34),weath=.8,bump=1.6); pbr('plB','blue_plaster_weathered',2.2,(.62,.80,.80),weath=.7,sat=.75); pbr('plR','red_plaster_weathered',2.2,(.95,.72,.62),weath=.7,sat=.85)
pbr('plC','painted_plaster_wall',2.4,(.98,.93,.78),weath=.75,bump=1.5)
pbr('tileW','long_white_tiles',1.0,(.85,.88,.80),rough=.5,weath=.3,coat=.6); pbr('tileG','rectangular_facade_tiles',1.0,(.55,1.0,.80),rough=.5,weath=.3,coat=.7)
pbr('terra','clay_roof_tiles_03',1.2,(.80,.62,.52),weath=.7); pbr('clay','clay_roof_tiles_02',2.0,(.80,.60,.50),rough=.7,weath=.8,bump=.6); pbr('slate','roof_slates_03',2.2,(.62,.70,.70),rough=.55,weath=.6,coat=.3)
paint('tGreen',(.028,.075,.055),.34,.35,coat=.25); paint('tOx',(.16,.022,.018),.36,.35,coat=.25); paint('tBlue',(.035,.075,.10),.36,.35,coat=.25); paint('tCream',(.55,.48,.34),.4,.45); paint('tOlive',(.12,.13,.055),.4,.4); paint('tBlk',(.018,.02,.02),.32,.3,coat=.4); paint('tTeal',(.05,.16,.15),.38,.4,coat=.2); paint('tBrown',(.10,.045,.02),.4,.4,coat=.2)
paint('shG',(.06,.13,.09),.5,.5); paint('shB',(.10,.17,.20),.5,.5)
paint('sgCream',(.60,.52,.36),.4,.35); paint('sgGreen',(.03,.09,.065),.35,.3); paint('sgBlk',(.02,.022,.022),.3,.3); paint('sgBlue',(.05,.11,.15),.35,.3); paint('sgRed',(.22,.035,.025),.35,.3)
cloth('awR',(.30,.035,.022),.35); cloth('awC',(.62,.55,.42),.4); cloth('awG',(.035,.11,.075),.35); cloth('awO',(.50,.24,.06),.4)

def L1():  # brick, 3 storeys, bakery-cafe
    W=5.2; ops=[(.28,W-.28,0,3.6)]; xs=[1.05,2.6,4.15]
    for f,z in((0,4.45),(1,7.15)): ops+=[(x-.5,x+.5,z,z+(1.75 if f==0 else 1.55)) for x in xs]
    G.wall(0,W,0,10.0,ops,'brickR'); body(W,10,'brickR')
    cards=[['cardA','cardD','cardB'],['cardD','cardC','cardD']]
    for f,z in((0,4.45),(1,7.15)):
        for i,x in enumerate(xs): upwin(x,z,1.0,1.75 if f==0 else 1.55,'white','stoneL',2,3,cards[f][i],pot='iron' if f==0 and i!=1 else None)
    band(0,W,4.0,'stoneL',.2,.1); band(0,W,6.75,'stoneL'); cornice(-.05,W+.05,9.2,'stoneL',.5,.42); G.box(0,W,-.1,.3,9.7,10.15,'brickR',.01); G.box(-.05,W+.05,-.16,.36,10.15,10.25,'stoneL',.015)
    for x in(0,W-.32): 
        for i in range(17): 
            if 4.2+i*.3<9.1: G.box(x-(.02 if i%2 else 0),x+.32+(.02 if i%2 else 0),-.045,.02,4.22+i*.3,4.22+i*.3+.28,'stoneL',.012)
    bays,dx=shopfront(W,'tOx','sgCream',door='R',base='tileW',nmul=3)
    awning(.35,W-.35,2.98,1.25,.62,'awR','awC')
    room(W,3.6,3.2,'innerC','floorB')
    G.box(.5,3.0,.9,1.35,.16,1.05,'walnut',.01); G.box(.45,3.05,.85,1.4,1.05,1.1,'stoneL',.01)
    for i in range(3): put('carrot_cake' if i%2 else 'strawberry_chocolate_cake',.85+i*.62,1.1,1.1,i*50,1.15)
    p,q=bays[0]; G.box(p,q,.12,.6,.6,.68,'oak',.006)
    for i in range(5): 
        X=p+.3+i*(q-p-.6)/4; put('wicker_basket_01',X,.36,.68,rnd.uniform(-8,8),.95)
        for k in range(5): put('croissant',X+rnd.uniform(-.1,.1),.36+rnd.uniform(-.07,.07),.74+.035*(k//2),rnd.random()*360,.95)
    shelf(.5,W-1.5,[1.3,1.75,2.2],3.5,.4,'oak',['wicker_basket_02','ceramic_vase_02','brass_pot_01','wicker_basket_01','ceramic_vase_04'],1.1)
    for X in(1.0,2.3,3.6): put('hanging_industrial_lamp',X,1.15,1.95,0,(.75,.75,.92)); globe(X,1.15,2.02,.06,'bulb',2.1); light('POINT','p',X,1.15,1.95,WARM,16,.06)
    light('AREA','L1a',W/2,1.3,3.1,WARM2,150,2.6,(0,0,0),1.6); sconce(.14,2.45,10); sconce(W-.14,2.45,10)
    put('outdoor_table_chair_set_01',1.35,-1.05,.13,82,1.0); put('outdoor_table_chair_set_01',3.1,-1.1,.13,96,1.0); put('tea_set_01',1.35,-1.05,.13+.74,20,.4)
    gutter(0,W,9.1,-.5,None); G.tube([(W-.02,-.12,9.6),(W-.02,-.12,.3),(W-.02,-.25,.16)],.05,'pipe',10)
def L2():  # teal plaster, plants
    W=5.4; xs=[1.0,2.7,4.4]; ops=[(.28,W-.28,0,3.6)]+[(x-.48,x+.48,4.35,6.0) for x in xs]
    G.wall(0,W,0,6.7,ops,'plB'); body(W,6.7,'plB')
    for i,x in enumerate(xs): upwin(x,4.35,.96,1.65,'white','stone',2,2,['cardB','cardA','cardD'][i],shut='shG',pot='terra' if i!=1 else None)
    band(0,W,3.95,'stone',.16,.09); cornice(-.05,W+.05,6.35,'stone',.32,.3)
    G.box(-.1,W+.1,-.485,.55,6.62,6.712,'tBrown',.006); tiles(-.12,W+.12,-.5,6.72,3.6,9.0,'clay'); gutter(-.1,W+.1,6.72,-.56,.14); chimney(4.2,2.2,7.9,1.35)
    # dormer
    G.box(1.55,2.75,.55,2.5,7.0,8.15,'plB',.01); sash(1.75,2.55,7.2,8.0,2,2,'white',y=.52); G.quad([(1.7,.58,7.1),(2.6,.58,7.1),(2.6,.58,8.05),(1.7,.58,8.05)],'cardA',[(0,0),(1,0),(1,1),(0,1)])
    tiles(1.35,2.95,.25,8.12,2.9,8.75,'clay')
    bays,dx=shopfront(W,'tTeal','sgGreen',door='L',nmul=3); room(W,3.4,3.2,'innerG','floorB')
    P=['potted_plant_01','potted_plant_02','pachira_aquatica_01.7','calathea_orbifolia_01.0','anthurium_botany_01.0','anthurium_botany_01.1','fern_02.1','fern_02.2']
    p,q=bays[0]
    G.box(p,q,.14,.7,.55,.66,'oak',.006)
    for i in range(7):
        X=p+.25+i*(q-p-.5)/6; n=['potted_plant_04','potted_plant_02','ceramic_vase_01','potted_plant_04','potted_plant_02','ceramic_vase_03','potted_plant_04'][i]; put(n,X,.42,.66,i*70,(1.3 if n[-1]=='4' else .75 if 'plant' in n else 1.1))
    for X,Y,s in((1.9,1.6,1.1),(3.1,1.9,1.25),(4.4,1.5,1.0),(3.8,2.6,1.3)): put('potted_plant_01',X,Y,.16,X*90,s)
    shelf(1.7,W-.4,[1.25,1.75,2.25],3.3,.4,'oak',['potted_plant_04','ceramic_vase_02','ceramic_vase_04','potted_plant_04','planter_pot_clay'],1.1)
    for X in(2.2,3.6,4.7): put('modern_ceiling_lamp_01',X,1.2,2.2,0,.9)
    light('AREA','L2a',W/2+.4,1.2,3.1,WARM2,135,2.6,(0,0,0),1.4); light('POINT','p',2.9,1.2,2.0,WARM,14,.15)
    for X,Y,n,s,z in((2.0,-.45,'potted_plant_02',.9,.13),(2.7,-.5,'potted_plant_01',.8,.13),(3.35,-.42,'potted_plant_02',.75,.13),(4.9,-.45,'potted_plant_01',.95,.13)): put(n,X,Y,z,X*77,s)
    for X in(3.75,4.35): put('planter_box_01',X-.0,-.75,.13,rnd.uniform(-4,4),.8); [put(rnd.choice(PL),X+rnd.uniform(-.28,.28),-.75+rnd.uniform(-.08,.08),.42,rnd.random()*360,1.1) for _ in range(6)]
    awning(1.5,W-.35,2.98,.95,.45,'awG','awG'); spot(2.7,3.95,3.2,10)
def L3():  # sandstone, taller, arched feel
    W=6.2; xs=[1.1,3.1,5.1]; ops=[(.28,W-.28,0,3.6)]
    for z,h in((4.5,2.0),(7.4,1.7)): ops+=[(x-.52,x+.52,z,z+h) for x in xs]
    G.wall(0,W,0,10.6,ops,'sand'); body(W,10.6,'sand')
    for f,(z,h) in enumerate(((4.5,2.0),(7.4,1.7))):
        for i,x in enumerate(xs): upwin(x,z,1.04,h,'tBrown','stoneL',2,4,[['cardD','cardB','cardA'],['cardC','cardD','cardD']][f][i])
    balcony(2.1,4.1,4.42); band(0,W,4.05,'stoneL',.2,.1); band(0,W,7.0,'stoneL'); cornice(-.05,W+.05,9.8,'stoneL',.6,.5); G.box(0,W,-.05,.3,10.4,11,'sand',.01)
    bays,dx=shopfront(W,'tBrown','sgBlk',door='C',nmul=2); room(W,3.6,3.2,'innerR','floorB')
    put('mid_century_lounge_chair',1.5,1.0,.16,25); put('vintage_cabinet_01',4.6,3.1,.16,0,1.0); put('WoodenTable_03',4.5,1.0,.16,0,1); put('brass_vase_01',4.3,1.0,.98,0,.9); put('marble_bust_01',4.8,1.0,.98,-20,1); put('ornate_mirror_01',1.4,3.45,1.3,0,1.7); put('lantern_chandelier_01',3.1,1.7,2.3)
    light('AREA','L3a',W/2,1.3,3.1,WARM,140,3,(0,0,0),1.4); light('POINT','p',3.1,1.7,2.5,WARM,20,.08); sconce(W-.12,2.6,12); spot(3.1,3.95,3,8)
def R1():  # ochre, bookshop, mansard
    W=5.0; xs=[.95,2.5,4.05]; ops=[(.28,W-.28,0,3.6)]+[(x-.48,x+.48,4.4,6.15) for x in xs]
    G.wall(0,W,0,6.9,ops,'plO'); body(W,6.9,'plO')
    for i,x in enumerate(xs): upwin(x,4.4,.96,1.75,'tCream','stoneL',2,3,['cardD','cardA','cardB'][i],shut='shB',pot=None)
    band(0,W,3.98,'stoneL',.18,.1); cornice(-.05,W+.05,6.55,'stoneL',.42,.38)
    # mansard slate
    G.quad([(-.03,-.08,6.97),(W+.03,-.08,6.97),(W+.03,.85,9.0),(-.03,.85,9.0)],'slate'); G.quad([(-.03,.85,9.0),(W+.03,.85,9.0),(W+.03,3.5,9.6),(-.03,3.5,9.6)],'slate'); G.box(-.05,W+.05,.78,.92,8.96,9.05,'pipe',.02)
    for x in(1.35,3.65):
        G.box(x-.58,x+.58,-.02,1.3,7.25,8.62,'stoneL',.012); sash(x-.42,x+.42,7.42,8.45,2,2,'white',y=-.06); G.quad([(x-.45,-.01,7.4),(x+.45,-.01,7.4),(x+.45,-.01,8.5),(x-.45,-.01,8.5)],'cardC' if x<2 else 'cardA',[(0,0),(1,0),(1,1),(0,1)])
        G.prof([(-.18,8.62),(-.2,8.68),(-.16,8.74),(1.3,8.74),(1.3,8.62)],x-.7,x+.7,'pipe')
    chimney(.45,1.6,8.9,1.3,'brickD'); gutter(-.05,W+.05,6.95,-.44,W-.1)
    bays,dx=shopfront(W,'tBlue','sgCream',door='R',nmul=2); room(W,3.4,3.2,'innerC','floorB')
    p,q=bays[0]; G.box(p,q,.12,.55,.6,.68,'walnut',.006)
    for i in range(4): put('book_encyclopedia_set_01',p+.4+i*(q-p-.7)/3,.4,.68,rnd.uniform(-6,6),1.0)
    for X in(.95,2.35): put('wooden_bookshelf_worn',X,3.05,.16,0,1.0)
    for X in(.95,2.35): 
        for z in np.arange(.38,2.0,.305): [put('book_encyclopedia_set_01',X+k,2.98,z,0,.95) for k in(-.29,.27) if rnd.random()<.95]
    put('modern_arm_chair_01',2.6,1.3,.16,28); put('side',0,0) if 0 else None; put('fancy_picture_frame_01',4.1,3.36,1.5,0,1.4)
    for X in(1.2,2.7): put('modern_ceiling_lamp_01',X,1.25,2.2,0,.9)
    light('AREA','R1a',W/2,1.3,3.1,WARM2,140,2.4,(0,0,0),1.4); light('POINT','p',2.6,1.2,2.0,WARM,14,.15); sconce(.14,2.5,10); spot(2.5,3.98,2.8,9)
    put('painted_wooden_bench',1.75,-.5,.13,0,1.15); put('potted_plant_02',.75,-.42,.13,40,.8); put('standing_chalkboard_01',4.9,-.95,.13,-14,.72)
def R2():  # white brick 3 storey, ceramics
    W=5.4; xs=[1.0,2.7,4.4]; ops=[(.28,W-.28,0,3.6)]
    for z,h in((4.45,1.9),(7.35,1.7)): ops+=[(x-.55,x+.55,z,z+h) for x in xs]
    G.wall(0,W,0,10.4,ops,'brickW'); body(W,10.4,'brickW')
    for f,(z,h) in enumerate(((4.45,1.9),(7.35,1.7))):
        for i,x in enumerate(xs): upwin(x,z,1.1,h,'tBlk','stoneL',3,4,[['cardA','cardC','cardD'],['cardD','cardB','cardD']][f][i],pot='iron' if f==0 and i==2 else None)
    balcony(.3,3.4,7.27,.7); band(0,W,4.0,'stoneL',.2,.1); cornice(-.05,W+.05,9.6,'stoneL',.5,.45); G.box(0,W,-.05,.3,10.1,10.6,'brickW',.01)
    bays,dx=shopfront(W,'tBlk','sgBlue',door='L',base='tileG',nmul=2); room(W,3.4,3.2,'innerC','parquet')
    V=['ceramic_vase_01','ceramic_vase_02','ceramic_vase_03','ceramic_vase_04','antique_ceramic_vase_01','brass_vase_02']
    shelf(1.7,W-.4,[.95,1.45,1.95,2.45],3.3,.4,'oak',V,1.0,.95); p,q=bays[0]; G.box(p,q,.12,.6,.6,.68,'oak',.006)
    for i in range(6): put(V[i],p+.3+i*(q-p-.6)/5,.36,.68,i*40,1.35)
    G.box(3.0,4.2,1.3,1.8,.16,.95,'white',.01); put('antique_ceramic_vase_01',3.4,1.55,.95,0,1.6); put('ceramic_vase_01',3.85,1.5,.95,0,1.3)
    for X in(2.3,3.4,4.5): globe(X,1.0,2.45,.11,'bulbSoft',3.2)
    light('AREA','R2a',W/2+.4,1.3,3.1,WARM2,140,2.6,(0,0,0),1.4); light('POINT','p',3.4,1.0,2.25,WARM,18,.11); spot(2.7,3.98,3,8)
    put('potted_plant_01',W-.55,-.45,.13,10,.95); gutter(0,W,9.5,-.55,None); G.tube([(.05,-.1,9.4),(.05,-.1,.2)],.045,'pipe',10)
def R3():
    W=6.0; xs=[1.1,3.0,4.9]; ops=[(.28,W-.28,0,3.6)]+[(x-.5,x+.5,4.35,6.1) for x in xs]
    G.wall(0,W,0,6.8,ops,'plR'); body(W,6.8,'plR')
    for i,x in enumerate(xs): upwin(x,4.35,1.0,1.75,'white','stoneL',2,3,['cardB','cardD','cardA'][i],shut='shG',pot='iron')
    band(0,W,3.95,'stoneL',.18,.1); cornice(-.05,W+.05,6.45,'stoneL',.36,.34); G.box(-.1,W+.1,-.485,.55,6.75,6.842,'tBrown',.006); tiles(-.12,W+.12,-.5,6.85,3.6,9.2,'clay'); gutter(-.1,W+.1,6.85,-.56,.12); chimney(1.6,2.2,8.1,1.3)
    shopfront(W,'tOlive','sgRed',door='C',nmul=2); awning(.35,W-.35,2.98,1.1,.5,'awO','awC'); room(W,3.4,3.2,'innerR','floorB')
    shelf(.5,W-.5,[1.1,1.6,2.1,2.6],3.3,.4,'walnut',['brass_pot_01','brass_vase_02','brass_vase_01','wicker_basket_02','ceramic_vase_02'],1.0,.9)
    light('AREA','R3a',W/2,1.3,3.1,WARM,140,3,(0,0,0),1.4); put('lantern_chandelier_01',1.6,1.1,2.3); light('POINT','p',1.6,1.1,2.5,WARM,16,.08); put('potted_plant_02',.6,-.5,.13,0,.9)

# ---------- layout ----------
FR=[]
def place_side(fn,W,end,ang,side,back=0):
    a=math.radians(ang)
    if side=='L': ax=Vector((math.cos(a),math.sin(a),0)); org=end-ax*W; new=org.copy()
    else: a=-a; ax=Vector((math.cos(a),math.sin(a),0)); org=end.copy(); new=org+ax*W
    G.M=Matrix.Translation(org)@Matrix.Rotation(a,4,'Z')@Matrix.Translation((0,back,0)); fn(); FR.append((org.copy(),org+ax*W,side)); G.M=I4.copy(); return new
e=Vector((-3.25,0,0)); e=place_side(L1,5.2,e,3,'L',-.05); e=place_side(L2,5.4,e,12,'L',.05); e=place_side(L3,6.2,e,24,'L',-.05)
e=Vector((3.25,0,0)); e=place_side(R1,5.0,e,3,'R',.02); e=place_side(R2,5.4,e,11,'R',-.05); e=place_side(R3,6.0,e,23,'R',.05)
exec(open('/home/claude/film/work/ours.py').read())
exec(open('/home/claude/film/work/street.py').read())
G.flush('set',SETC)
sc.world=bpy.data.worlds.get('W') or bpy.data.worlds.new('W')
exec(open('/home/claude/film/work/light.py').read())
for m in bpy.data.materials:
    n=m.name
    if n.startswith(('bulb','modern_ceiling_globe','street_lamp','lantern_chand','card')) : m.cycles.emission_sampling='NONE'
bpy.ops.wm.save_as_mainfile(filepath='/home/claude/film/work/scene.blend')
print('OBJ',len(bpy.data.objects),'uniq tris',sum(len(m.polygons) for m in bpy.data.meshes if m.users>1 or True))
