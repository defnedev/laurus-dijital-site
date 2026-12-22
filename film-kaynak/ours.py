# ---------- OUR SHOP (hero) : world coords, x centred ----------
pbr('heroTim','oak_veneer_01',1.4,(.055,.135,.095),rough=.62,weath=.25,coat=.35,bump=.5,sat=.25)
paint('sage',(.40,.46,.36),.75,0,bump=.12); paint('sageD',(.13,.20,.15),.5,0,bump=.1); paint('creamP',(.72,.66,.53),.8,0,bump=.12)
emit('SIGN',(1.0,.77,.47),0); emit('DAY',(1.0,.96,.86),0,(.9,1.1)); emit('bulbOurs',(1.0,.74,.46),0); emit('cardOurs',(1.0,.66,.36),0,(.4,1.1))
# sign: matte green when off, glows when on
nt=MATS['SIGN'].node_tree; em=nt.nodes['EMIT']; d=nt.nodes.new('ShaderNodeBsdfPrincipled'); d.name='OFF'; d.inputs['Base Color'].default_value=(.022,.060,.044,1); d.inputs['Roughness'].default_value=.62; ad=nt.nodes.new('ShaderNodeAddShader'); out=next(n for n in nt.nodes if n.type=='OUTPUT_MATERIAL')
nt.links.new(em.outputs[0],ad.inputs[0]); nt.links.new(d.outputs[0],ad.inputs[1]); nt.links.new(ad.outputs[0],out.inputs[0])
# faint edge fall-off so it reads as a real lightbox
g=nt.nodes.new('ShaderNodeUVMap'); s=nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(g.outputs[0],s.inputs[0])
ex=math_(nt,'ABSOLUTE',math_(nt,'SUBTRACT',s.outputs[0],.5)); ey=math_(nt,'ABSOLUTE',math_(nt,'SUBTRACT',s.outputs[1],.5))
f=math_(nt,'MULTIPLY',rng(nt,ex,.40,.5,1,.82),rng(nt,ey,.20,.5,1,.84)); st=nt.nodes.new('ShaderNodeValue'); st.name='STR'; nt.links.new(math_(nt,'MULTIPLY',f,st.outputs[0]),em.inputs[1])

W=3.25; T_='heroTim'
xs=[-2.1,0,2.1]; ops=[(-2.97,2.97,0,4.0)]+[(x-.55,x+.55,4.75,6.75) for x in xs]
G.wall(-W,W,0,7.6,ops,'plC'); G.M=Matrix.Translation((-W,0,0)); 
G.box(0,.28,.36,8,0,7.6,'plC',.005); G.box(2*W-.28,2*W,.36,8,0,7.6,'plC',.005); G.box(.1,2*W-.1,.36,8,7.4,7.5,'dark',.004); G.quad([(.3,1.7,3.6),(6.2,1.7,3.6),(6.2,1.7,7.5),(.3,1.7,7.5)],'dark'); G.box(.2,2*W-.2,.17,8,3.42,3.6,'dark',.004); G.M=I4.copy()
for i,x in enumerate(xs):
    upwin(x,4.75,1.1,2.0,'heroTim','stoneL',2,4,'cardOurs',cur=True); railing(x-.66,x+.66,4.72,-.24,.62)
    for X in(x-.66,x+.66): G.box(X-.012,X+.012,-.24,0,5.31,5.34,'iron',.003); G.box(X-.012,X+.012,-.24,0,4.78,4.81,'iron',.003)
for sx in(-W,W-.34):
    for i in range(11): o=.025 if i%2 else 0; G.box(sx-(o if sx>0 else 0),sx+.34+(o if sx<0 else 0),-.05,.02,4.32+i*.3,4.32+i*.3+.285,'stoneL',.014)
G.box(-W-.04,W+.04,-.565,.55,7.68,7.772,'tBrown',.006); cornice(-W-.03,W+.03,7.25,'stoneL',.5,.44); tiles(-W-.05,W+.05,-.58,7.78,3.6,9.9,'clay'); gutter(-W,W,7.78,-.64,W-.10); chimney(-2.3,2.2,9.0,1.35)
for x in(-1.05,1.05):
    G.box(x-.52,x+.52,.45,2.3,8.05,9.15,'plC',.01); sash(x-.36,x+.36,8.25,9.0,2,2,'heroTim',y=.42); G.quad([(x-.4,.5,8.2),(x+.4,.5,8.2),(x+.4,.5,9.05),(x-.4,.5,9.05)],'cardD'); tiles(x-.68,x+.68,.2,9.12,2.6,9.8,'clay')
# timber front
H=2.86
for p,q in((-2.97,-2.70),(-.93,-.62),(.62,.93),(2.70,2.97)):
    G.box(p,q,-.11,.14,.13,H,T_,.012); G.box(p-.025,q+.025,-.15,.12,.13,.46,T_,.014); G.box(p-.02,q+.02,-.14,.12,H-.13,H,T_,.012); G.box(p-.01,q+.01,-.125,.12,H-.2,H-.17,T_,.006)
    c=(p+q)/2
    for k in(-.055,0,.055): G.box(c+k-.014,c+k+.014,-.122,-.09,.6,H-.34,T_,.007)
for p,q in((-2.70,-.93),(.93,2.70)):
    bz=.60; G.box(p,q,-.03,.14,.13,bz,T_,.008)
    for i in range(2): X0=p+(q-p)*i/2+.07; X1=p+(q-p)*(i+1)/2-.07; G.box(X0,X1,-.058,-.02,.22,bz-.08,T_,.016); G.box(X0+.06,X1-.06,-.07,-.04,.28,bz-.14,T_,.01)
    G.box(p-.02,q+.02,-.135,.16,bz,bz+.06,T_,.014); top=2.30
    sash(p,q,bz+.06,top,1,1,T_,y=.0,t=.05,bar=.03,gl='GLASS'); G.box(p,q,-.04,.12,top,top+.06,T_,.009); sash(p,q,top+.06,H,4,1,T_,y=.0,t=.04,bar=.022,gl='GLASS')
    G.box(p+.05,q-.05,.13,.62,.60,.68,'oak',.008)
G.box(-.66,.66,-.16,.34,.13,.165,'granite',.012)
for p,q in((-.62,-.56),(.56,.62)): G.box(p,q,-.02,.13,.165,H,T_,.006)
G.box(-.56,.56,-.02,.13,2.30,2.36,T_,.007); sash(-.56,.56,2.36,H,3,1,T_,y=.02,t=.04,bar=.022,gl='GLASS')
# fascia + cornice + brackets
G.box(-3.02,3.02,-.13,.14,H,4.05,T_,.012)
G.prof([(.02,4.05),(-.16,4.05),(-.18,4.09),(-.27,4.15),(-.36,4.17),(-.38,4.19),(-.38,4.24),(.02,4.30)],-3.12,3.12,T_)
G.box(-3.12,3.12,-.385,.02,4.245,4.262,'pipe',.004)
for X in(-3.0,2.82): G.prof([(-.12,H-.1),(-.2,H),(-.21,H+.45),(-.28,H+.85),(-.34,4.05),(-.10,4.05)],X,X+.18,T_)
# sign lightbox: face 4.60 x 0.92 at y=-0.300
SX,SZ0,SZ1,SY=2.30,3.0,3.92,-.300
G.box(-SX-.05,SX+.05,-.285,-.12,SZ0-.05,SZ1+.05,'sgGreen',.01)
for a,b,c,d in((-SX-.055,SX+.055,SZ1,SZ1+.05),(-SX-.055,SX+.055,SZ0-.05,SZ0),(-SX-.055,-SX,SZ0,SZ1),(SX,SX+.055,SZ0,SZ1)): G.box(a,b,-.325,-.13,c,d,'brass',.006)
G.quad([(-SX,SY,SZ0),(SX,SY,SZ0),(SX,SY,SZ1),(-SX,SY,SZ1)],'SIGN',[(0,0),(1,0),(1,1),(0,1)])
# pots at both sides of the door
for s_ in(-1,1):
    G.lathe([(0,0),(.15,0),(.165,.02),(.20,.30),(.225,.31),(.225,.37),(.195,.37),(.18,.31),(0,.31)],(s_*.92,-.36,.13),'terra2' if 'terra2' in MATS else pbr('terra2','grey_plaster_03',.6,(.60,.55,.46),weath=.5),28)
    G.lathe([(0,0),(.183,.0),(0,.03)],(s_*.92,-.36,.435),'soil',20)
put('wooden_lantern_01',-1.75,-.36,.13,18,.85); put('potted_plant_02',2.35,-.42,.13,60,.95)
light('POINT','lan',-1.75,-.36,.30,AMBER,0,.04,shop='ours')
# ---------- interior ----------
D=7.4; Hc=3.25
G.quad([(-2.95,.15,.165),(2.95,.15,.165),(2.95,D,.165),(-2.95,D,.165)],'parquet'); G.quad([(-2.95,.15,Hc),(-2.95,D,Hc),(2.95,D,Hc),(2.95,.15,Hc)],'ceil')
for x in(-2.95,2.95): 
    P=[(x,.15,.16),(x,D,.16),(x,D,Hc),(x,.15,Hc)]; G.quad(P if x<0 else P[::-1],'creamP')
    sx=1 if x<0 else -1; a,b=sorted((x,x+sx*.035)); G.box(a,b,.15,D,.16,1.15,'sage',.004); a,b=sorted((x,x+sx*.06)); G.box(a,b,.15,D,1.13,1.19,'sage',.01); G.box(a,b,.15,D,.16,.32,'sage',.008); G.box(a,b,.15,D,Hc-.1,Hc,'creamP',.015)
    for k in range(9): y0=.3+k*.78; a,b=sorted((x+sx*.03,x+sx*.05)); G.box(a,b,y0,y0+.66,.42,1.05,'sage',.012)
OW=1.35; OH=2.75
G.wall(-2.95,2.95,.16,Hc,[(-OW,OW,.16,OH)],'creamP',.25,y=D)
for p,q in((-OW-.12,-OW),(OW,OW+.12)): G.box(p,q,D-.05,D+.02,.16,OH+.12,'sage',.012)
G.box(-OW-.12,OW+.12,D-.05,D+.02,OH,OH+.12,'sage',.012)
for i in range(4): p=-OW+i*OW*2/4; sash(p,p+OW/2,.17,OH,2,5,'white',y=D+.05,t=.05,bar=.022,gl='GLASS')
G.quad([(-OW-.4,D+.45,0),(OW+.4,D+.45,0),(OW+.4,D+.45,OH+.4),(-OW-.4,D+.45,OH+.4)],'DAY',[(0,0),(1,0),(1,1),(0,1)])
curtain(-OW-.35,OW+.35,.2,OH+.1,D-.16,'sheer',open_=.70); G.tube([(-OW-.5,D-.16,OH+.14),(OW+.5,D-.16,OH+.14)],.014,'brass',8)
# window displays: calm, universal objects
def items(L):
    for n,x,y,z,r,s in L: put(n,x,y,z,r,s)
items([('ceramic_vase_01',-2.45,.38,.68,0,1.25),('potted_plant_04',-2.12,.36,.68,30,1.1),('ceramic_vase_04',-1.35,.40,.68,120,1.15),('brass_vase_01',-1.12,.36,.68,0,.72),
 ('ceramic_vase_02',1.15,.38,.68,0,1.05),('potted_plant_02',2.35,.40,.68,200,.62),('brass_pot_01',1.55,.36,.68,0,.75),('ceramic_vase_03',1.93,.42,.68,20,1.1)])
put('book_encyclopedia_set_01',-1.75,.38,.68,8,.8)
# left wall : shelving with objects
V=['ceramic_vase_01','ceramic_vase_02','ceramic_vase_03','ceramic_vase_04','brass_vase_02','potted_plant_04','book_encyclopedia_set_01','wicker_basket_02','brass_pot_01']
G.M=Matrix.Translation((-2.92,3.0,0))@Matrix.Rotation(math.radians(90),4,'Z'); shelf(-1.6,1.6,[1.45,1.9,2.35,2.75],0,.30,'walnut',V,.95,.95,ends=False); put('modern_wooden_cabinet',0,-.3,.165,0,(1.2,1,1)); G.M=I4.copy()
G.M=Matrix.Translation((2.92,3.4,0))@Matrix.Rotation(math.radians(-90),4,'Z'); shelf(-1.5,1.5,[1.5,1.95,2.4],0,.30,'walnut',V,.95,.9,ends=False); G.M=I4.copy()
# counter right
G.box(1.35,2.05,1.9,4.3,.165,1.08,'sageD',.012); [G.box(1.325,1.36,2.0+k*.76,2.0+k*.76+.68,.3,.98,'sageD',.014) for k in range(3)]; G.box(1.27,2.1,1.85,4.35,1.08,1.13,'oak',.01)
items([('ceramic_vase_02',1.62,2.15,1.13,0,1.1),('potted_plant_04',1.7,3.9,1.13,0,1.2),('tea_set_01',1.7,3.1,1.13,90,.7),('modern_arm_chair_01',-1.75,1.75,.165,38,.98),('round_wooden_table_01',-1.6,4.9,.165,0,.62),('potted_plant_01',-2.3,6.4,.165,0,1.35),('potted_plant_01',2.35,6.3,.165,120,1.3),('ceramic_vase_01',-1.6,4.9,.80,0,1.0),('fancy_picture_frame_01',2.9,5.4,1.6,-90,1.5)])
for x,y in((-1.35,1.25),(1.35,1.25),(-1.0,3.4),(1.0,3.4),(-1.0,5.5),(1.0,5.5)):
    globe(x,y,2.42,.13,'bulbOurs',Hc); light('POINT','pend',x,y,2.42,WARM2,40 if y<2 else 36,.13,shop='ours')
light('AREA','oursA',0,1.4,3.2,WARM2,95,4.6,(0,0,0),1.6,shop='ours'); light('AREA','oursB',0,4.6,3.2,WARM2,80,4.0,(0,0,0),3.0,shop='ours')
light('AREA','day',0,D-.2,1.6,(1.0,.95,.84),260,2.4,(math.radians(-90),0,0),2.4,shop='day')
light('AREA','signfill',0,-4.6,5.3,(1.0,.74,.44),150,3.4,(math.radians(52),0,0),.9,shop='fill')
# door leaf (separate, hinged at x=-.56, y=.05)
G2=G; G=Geo(); a,b=0,1.12
G.box(a,b,0,.05,.175,.92,T_,.007); G.box(a+.13,b-.13,-.015,.065,.33,.80,T_,.016); G.box(a+.20,b-.20,-.028,.078,.40,.73,T_,.01)
G.box(a,a+.12,0,.05,.92,2.295,T_,.007); G.box(b-.12,b,0,.05,.92,2.295,T_,.007); G.box(a+.12,b-.12,0,.05,2.17,2.295,T_,.007)
for k in(1,): G.box(a+.12+(b-a-.24)/2-.012,a+.12+(b-a-.24)/2+.012,.008,.042,.92,2.17,T_,.004)
G.quad([(a+.12,.025,.92),(b-.12,.025,.92),(b-.12,.025,2.17),(a+.12,.025,2.17)],'GLASS')
G.box(b-.085,b-.045,-.012,.0,1.0,1.32,'brass',.004); G.tube([(b-.065,-.01,1.06),(b-.065,-.055,1.08),(b-.065,-.055,1.26),(b-.065,-.01,1.28)],.010,'brass',8); G.box(a+.13,b-.13,-.008,.0,.19,.30,'brass',.003)
DOOR=bpy.data.objects.new('DOORPIVOT',None); sc.collection.objects.link(DOOR)
for o in G.flush('door',SETC): o.parent=DOOR
DOOR.location=(-.56,.05,0); G=G2
