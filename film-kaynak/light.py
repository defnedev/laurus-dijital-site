w=sc.world; nt=w.node_tree; nt.nodes.clear(); out=nt.nodes.new('ShaderNodeOutputWorld'); bg=nt.nodes.new('ShaderNodeBackground'); nt.links.new(bg.outputs[0],out.inputs[0])
tc=nt.nodes.new('ShaderNodeTexCoord'); mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value=(0,0,math.radians(200)); nt.links.new(tc.outputs['Generated'],mp.inputs[0])
env=nt.nodes.new('ShaderNodeTexEnvironment'); env.image=bpy.data.images.load('/home/claude/film/assets/hdri/kloppenheim_07_puresky.hdr'); nt.links.new(mp.outputs[0],env.inputs[0])
bw=nt.nodes.new('ShaderNodeRGBToBW'); nt.links.new(env.outputs[0],bw.inputs[0]); lim=math_(nt,'MINIMUM',bw.outputs[0],1.2)
sep=nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['Generated'],sep.inputs[0]); hz=rng(nt,sep.outputs[2],-.02,.55,0,1)
col=mixc(nt,'MIX',hz,(.105,.215,.200,1),(.016,.052,.058,1))  # hazy teal horizon -> deep green-blue
cl=rng(nt,lim,.0,.55,.55,1.7,False); cc=N(nt,'CombineColor'); [nt.links.new(cl,cc.inputs[i]) for i in range(3)]
nt.links.new(mixc(nt,'MULTIPLY',1.0,col,cc.outputs[0]),bg.inputs[0]); bg.inputs[1].default_value=1.0; bg.name='BG'
light('AREA','moonfill',-9,-15,15,(.40,.80,.84),1500,9,(math.radians(48),0,math.radians(-30)))
light('AREA','rim',10,9,16,(.35,.75,.78),1300,7,(math.radians(-55),0,math.radians(-40)))
