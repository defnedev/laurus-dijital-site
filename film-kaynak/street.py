import cv2
# sidewalk + kerb following the fronts
SW=2.35; KH=.13
left=[f for f in FR if f[2]=='L']; right=[f for f in FR if f[2]=='R']
pts=[f[0] for f in left[::-1]]+[left[0][1]]+[right[0][0]]+[f[1] for f in right]
pts=[Vector((p.x,p.y,0)) for p in pts]
def offs(d):
    o=[]
    for i,p in enumerate(pts):
        a=(pts[i]-pts[i-1]).normalized() if i>0 else None; b=(pts[i+1]-pts[i]).normalized() if i<len(pts)-1 else None
        t=((a or b)+(b or a)).normalized(); n=Vector((t.y,-t.x,0)); c=n.dot(Vector(((b or a).y,-(b or a).x,0))); o.append(p+n*(d/c))
    return o
P1=offs(SW-.16)
pi=[p-Vector((0,-1,0))*.5 for p in pts]
for i in range(len(pts)-1): G.quad([(pi[i].x,pi[i].y,KH),(P1[i].x,P1[i].y,KH),(P1[i+1].x,P1[i+1].y,KH),(pi[i+1].x,pi[i+1].y,KH)],'walk')
K0=offs(SW-.17)
for i in range(len(pts)-1):
    a,b=K0[i],K0[i+1]; L=(b-a).length; n=max(1,round(L/.92)); ang=math.atan2(b.y-a.y,b.x-a.x)
    for k in range(n):
        G.M=Matrix.Translation(a+(b-a)*(k/n))@Matrix.Rotation(ang,4,'Z'); G.box(.004,L/n-.004,-.17+rnd.uniform(-.005,.005),0,-.1,KH+.012+rnd.uniform(-.005,.005),'granite',.022)
G.M=I4.copy()
# road: really displaced cobbles, puddles are a true flat water level
disp=cv2.imread('/home/claude/film/assets/tex/cobblestone_floor_08_disp.jpg',0).astype(np.float32)/255; disp=cv2.GaussianBlur(disp,(0,0),2.0); TS=2.3
def lowf(x,y,seed,scale):
    r=np.random.RandomState(seed); g=r.rand(64,64).astype(np.float32); return cv2.remap(cv2.GaussianBlur(np.tile(g,(3,3)),(0,0),.8)[64:128,64:128],np.mod(x/scale+7,62).astype(np.float32),np.mod(y/scale+9,62).astype(np.float32),cv2.INTER_CUBIC)-.5
def road(x0,x1,y0,y1,st):
    nx=int((x1-x0)/st)+1; ny=int((y1-y0)/st)+1; X,Y=np.meshgrid(np.linspace(x0,x1,nx),np.linspace(y0,y1,ny))
    h=cv2.remap(disp,(np.mod(X/TS,1)*(disp.shape[1]-1)).astype(np.float32),((1-np.mod(Y/TS,1))*(disp.shape[0]-1)).astype(np.float32),cv2.INTER_LINEAR)
    z=(h-.55)*.050+lowf(X,Y,3,2.6)*.075+lowf(X,Y,8,.9)*.018
    # favour puddles along the centre line where the sign mirrors, and in the gutter
    z-=.029*np.exp(-(X/3.2)**2)*(1-.45*np.exp(-((Y+9.5)/.9)**2)); z-=.02*np.exp(-((Y+2.75)/.4)**2)
    lev=-.0168; wet=np.clip((lev-z)/.006+.5,0,1); z2=np.maximum(z,lev)-.004
    V=np.stack([X,Y,z2],-1).reshape(-1,3); I=np.arange(nx*ny).reshape(ny,nx); F=np.stack([I[:-1,:-1],I[:-1,1:],I[1:,1:],I[1:,:-1]],-1).reshape(-1,4)
    me=bpy.data.meshes.new('road'); me.vertices.add(len(V)); me.vertices.foreach_set('co',V.astype(np.float32).ravel()); me.loops.add(F.size); me.loops.foreach_set('vertex_index',F.ravel().astype(np.int32)); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start',np.arange(0,F.size,4,dtype=np.int32)); me.update(calc_edges=True)
    uv=me.uv_layers.new(name='UVMap'); uv.data.foreach_set('uv',(V[F.ravel(),:2]/TS).astype(np.float32).ravel()); at=me.attributes.new('wet','FLOAT','POINT'); at.data.foreach_set('value',wet.astype(np.float32).ravel()); me.polygons.foreach_set('use_smooth',np.ones(len(F),bool))
    o=bpy.data.objects.new('road',me); SETC.objects.link(o); me.materials.append(MATS['ROAD']); return X,Y,wet
m,nt,b=kit._new('ROAD'); L=nt.links.new; uv=N(nt,'UVMap')
d=kit._img(nt,T+'cobblestone_floor_08_diff.jpg',0); r=kit._img(nt,T+'cobblestone_floor_08_rough.jpg',1); n=kit._img(nt,T+'cobblestone_floor_08_nor.jpg',1)
for i in(d,r,n): L(uv.outputs[0],i.inputs[0])
at=N(nt,'Attribute',attribute_name='wet'); v,_=pos(nt); big=noise(nt,.45,3,v)
damp=rng(nt,big,.35,.65,.55,1.0)  # drier/wetter patches of film
c=mixc(nt,'MULTIPLY',1.0,d.outputs[0],(.36,.38,.37,1)); c=mixc(nt,'MIX',math_(nt,'MULTIPLY',at.outputs['Fac'],.8),c,(.012,.017,.015,1)); L(c,b.inputs['Base Color'])
rr=math_(nt,'MULTIPLY',math_(nt,'MULTIPLY',r.outputs[0],damp),.62); rr=math_(nt,'ADD',math_(nt,'MULTIPLY',rr,math_(nt,'SUBTRACT',1.0,at.outputs['Fac'])),.018); L(rr,b.inputs['Roughness'])
nm=N(nt,'NormalMap'); L(n.outputs[0],nm.inputs['Color']); L(math_(nt,'MULTIPLY',math_(nt,'SUBTRACT',1.0,at.outputs['Fac']),.7),nm.inputs['Strength'])
rp=N(nt,'Bump'); rp.inputs['Strength'].default_value=.05; rp.inputs['Distance'].default_value=.01; L(noise(nt,5,2,v),rp.inputs['Height']); L(nm.outputs[0],rp.inputs['Normal']); L(rp.outputs[0],b.inputs['Normal'])
b.inputs['Coat Weight'].default_value=.5; b.inputs['Coat Roughness'].default_value=.10; b.inputs['IOR'].default_value=1.45
X,Y,WET=road(-15,15,-20,-1.6,.024); np.savez_compressed('/home/claude/film/work/wet.npz',x0=-15,y0=-20,st=.024,wet=cv2.resize(WET,None,fx=.5,fy=.5).astype(np.float16))
# street furniture
for x,y,s,r_ in((-5.9,-2.05,1.12,0),(6.6,-2.15,1.12,0)):
    put('street_lamp_01',x,y,KH,r_,s); light('POINT','lamp',x,y,KH+3.60*s,WARM,900,.07)
# foreground, out of focus
put('street_lamp_01',7.4,-11.2,0,90,1.12) if 0 else None
# bollards
for x in(-4.4,4.4): 
    G.lathe([(0,0),(.09,0),(.09,.06),(.065,.09),(.06,.62),(.075,.65),(.075,.70),(.055,.74),(.065,.80),(.05,.86),(0,.88)],(x,-2.02,KH),'iron',18)
# wires, well above the sign
def wire(a,b,sag,r=.009):
    a=Vector(a);b=Vector(b); G.tube([a.lerp(b,t)+Vector((0,0,-sag*4*t*(1-t))) for t in np.linspace(0,1,22)],r,'iron',5,False)
wire((-9,-1.2,7.6),(3.3,-.25,7.2),.35); wire((-9,-1.2,7.75),(3.3,-.25,7.35),.5); wire((3.3,-.2,7.25),(14,-3.0,7.3),.4); wire((-3.3,-.25,7.0),(-16,-6,7.4),.4); wire((-14,-5.5,8.6),(13,-4.0,8.9),.7,.011)
# background town : hazy silhouettes with a few windows, and a round stone tower
paint('bg',(.05,.065,.062),.9,.3); 
for i in range(26):
    y=13+rnd.random()*24; x=-34+i*2.75+rnd.uniform(-1,1); w=rnd.uniform(4,6.5); h=6.5+(y-10)*.30+rnd.uniform(-1.2,2.0)
    G.box(x-w/2,x+w/2,y,y+5,0,h,'bg',.03); G.prof([(y-.3,h),(y+2.5,h+1.9),(y+5.3,h)],x-w/2-.2,x+w/2+.2,'bg'); G.box(x+w*.2,x+w*.2+.6,y+1.5,y+2.1,h+.5,h+2.4,'bg',.02)
    for _ in range(5):
        if rnd.random()<.6: X=x+rnd.uniform(-w*.38,w*.38); Z=h-rnd.uniform(.9,3.2); G.quad([(X-.25,y-.03,Z),(X+.25,y-.03,Z),(X+.25,y-.03,Z+.75),(X-.25,y-.03,Z+.75)],rnd.choice(['cardA','cardB']),[(0,0),(1,0),(1,1),(0,1)])
tx,ty=17.5,44; G.lathe([(3.6,0),(3.5,21),(3.9,21.4),(3.9,22),(3.5,22.2),(3.4,25),(3.8,25.3),(3.8,25.8),(3.2,26),(3.1,28),(3.5,28.2),(1.8,31.5),(.15,35.5),(.06,37.5),(0,37.6)],(tx,ty,0),'bg',30)
for k in range(9):
    t=math.radians(200+k*17.5)
    for zc,h_ in((23.4,1.2),(26.6,.9)): X=tx+3.62*math.cos(t); Yy=ty+3.62*math.sin(t); u=Vector((-math.sin(t),math.cos(t),0))*.26; G.quad([(X-u.x,Yy-u.y,zc),(X+u.x,Yy+u.y,zc),(X+u.x,Yy+u.y,zc+h_),(X-u.x,Yy-u.y,zc+h_)],'cardA',[(0,0),(1,0),(1,1),(0,1)])
# opposite side of the street, only seen in glass and puddles
for i in range(7):
    x=-19+i*6.2; h=8+rnd.random()*2; G.box(x-3,x+3,-27,-25,0,h,'bg',.02)
    for a in range(3):
        for z in(4.3,6.6):
            if rnd.random()<.55: X=x-1.8+a*1.8; G.quad([(X+.45,-24.97,z),(X-.45,-24.97,z),(X-.45,-24.97,z+1.5),(X+.45,-24.97,z+1.5)],'cardB',[(0,0),(1,0),(1,1),(0,1)])
