import numpy as np, bpy, math
def nz(v): return v/np.maximum(np.linalg.norm(v,axis=-1,keepdims=True),1e-9)
def sm(x): x=np.clip(x,0,1); return x*x*(3-2*x)
def catmull(P,n):
    P=np.array(P,float); P=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]); o=[]
    for i in range(1,len(P)-2):
        t=np.linspace(0,1,n,endpoint=False)[:,None]; a,b,c,d=P[i-1],P[i],P[i+1],P[i+2]
        o.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t**2+(-a+3*b-3*c+d)*t**3))
    return np.vstack(o+[P[-2][None]])
class Laurel:
    def __init__(s):
        R=np.random.RandomState(5); s.stems=[]; leaves=[]
        A=[(.92,-.36,.42),(.86,-.27,.85),(.79,-.22,1.35),(.80,-.21,1.9),(.86,-.21,2.4),(1.12,-.22,2.72),(1.65,-.22,2.83),(2.15,-.22,2.86),(2.46,-.22,2.98),(2.60,-.21,3.32),(2.56,-.21,3.72),(2.36,-.22,4.02),(1.95,-.28,4.12),(1.45,-.28,4.10),(.95,-.28,4.12),(.52,-.27,4.16)]
        B=[(.95,-.38,.42),(.99,-.31,.8),(.90,-.24,1.25),(.72,-.23,1.7),(.76,-.23,2.15),(.95,-.23,2.55),(1.38,-.23,2.76),(1.9,-.22,2.80),(2.3,-.22,2.84),(2.64,-.21,3.08),(2.72,-.21,3.5),(2.62,-.22,3.9),(2.28,-.30,4.14)]
        C=[(.88,-.35,.42),(.80,-.29,.7),(.84,-.24,1.05),(.93,-.22,1.5),(.84,-.22,2.0),(.72,-.24,2.45),(.55,-.23,2.76),(.30,-.23,2.86)]
        def addstem(P,r0,t0,t1,kind): 
            seg=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; s.stems.append(dict(P=P,s=seg,L=seg[-1],r=r0,t0=t0,t1=t1)); return len(s.stems)-1
        def leaf(si,arc,p,t,sd,ln,gold_bias):
            leaves.append((si,arc,*p,*t,*sd,ln,R.rand(),gold_bias))
        for side in(1,-1):
            for K,(P,t0,t1,step) in enumerate(((A,79,111,.026),(B,82,112,.028),(C,86,106,.03))):
                Q=np.array(P)*[side,1,1]; Q=Q+np.r_[[[0,0,0]],R.normal(0,.012,(len(Q)-1,3))]; Q=catmull(Q,10); si=addstem(Q,.0125 if K<2 else .009,t0+(side<0)*.8,t1+(side<0)*.8,K); st=s.stems[si]
                ph=R.rand()*6
                for k,arc in enumerate(np.arange(.10,st['L'],step)):
                    p=np.array([np.interp(arc,st['s'],Q[:,j]) for j in range(3)]); q=np.array([np.interp(min(arc+.03,st['L']),st['s'],Q[:,j]) for j in range(3)]); t=nz(q-p+1e-6)
                    a=ph+k*2.4; ref=np.array([0,-1.,0]); u=nz(np.cross(t,ref)); v=np.cross(u,t); out=u*math.cos(a)+v*math.sin(a)*.75
                    d=nz(t*R.uniform(.55,.95)+out*R.uniform(.65,1.0)+[0,-.10,.05]); leaf(si,arc,p,d,out,R.uniform(.115,.165)*(1 if arc<st['L']-.3 else .75),arc/st['L'])
                    if k%9==4 and arc>.3 and arc<st['L']-.25: # side twig
                        sg=1 if R.rand()<.5 else -1; td=nz(t*.75+u*sg*.75+np.array([0,-.25,.12])+R.normal(0,.12,3)); L=R.uniform(.16,.30); TP=np.array([p+td*L*x+np.array([0,-.03,.05])*x*x for x in np.linspace(0,1,7)])
                        s.stems.append(dict(P=TP,s=np.linspace(0,L,7),L=L,r=.005,par=si,off=arc)); ti=len(s.stems)-1
                        for m,x in enumerate(np.linspace(.18,1,9)):
                            pp=p+td*L*x+np.array([0,-.03,.05])*x*x; uu=nz(np.cross(td,ref)); o2=(uu*(1 if m%2 else -1)+np.array([0,-.35,0])*R.uniform(-.6,1)); dd=nz(td*R.uniform(.7,1.1)+o2*(.8 if m<8 else .05)); leaf(ti,L*x,pp,dd,nz(o2),R.uniform(.105,.15),arc/st['L'])
        a=np.array(leaves); s.si=a[:,0].astype(int); s.arc=a[:,1]; s.p=a[:,2:5]; s.d=a[:,5:8]; s.o=a[:,8:11]; s.ln=a[:,11]; s.rnd=a[:,12]; s.along=a[:,13]
        # keep out of the doorway and never in front of the sign face
        tip=s.p+s.d*s.ln[:,None]
        bad=(np.abs(tip[:,0])<.66)&(tip[:,2]<2.62); s.d[bad,0]=np.sign(s.p[bad,0])*np.abs(s.d[bad,0]); s.d=nz(s.d)
        ins=(np.abs(tip[:,0])<2.33)&(tip[:,2]>2.97)&(tip[:,2]<3.95); up=s.p[:,2]>3.6
        s.d[ins&up,2]=np.abs(s.d[ins&up,2])*.6; s.d[ins&~up,2]=-np.abs(s.d[ins&~up,2])*.6; sidei=np.abs(s.p[:,0])>2.4; s.d[ins&sidei,0]=np.sign(s.p[ins&sidei,0])*np.abs(s.d[ins&sidei,0]); s.d=nz(s.d)
        tip=s.p+s.d*s.ln[:,None]; ins=(np.abs(tip[:,0])<2.31)&(tip[:,2]>2.98)&(tip[:,2]<3.94); print('laurel leaves',len(a),'still inside sign',ins.sum()); keep=~ins
        for k in('si','arc','p','d','o','ln','rnd','along'): setattr(s,k,getattr(s,k)[keep])
        # leaves near the sign box must stay behind the face plane
        n=len(s.ln); s.up=nz(np.array([0,-1.,.45])+R.normal(0,.38,(n,3)))
        s.gsel=(R.rand(n)<(.15+.40*s.along)); s.gt=99+13*s.along+R.uniform(-2,3,n)
        # leaf template
        U=np.linspace(-1,1,5); Vv=np.linspace(0,1,9); uu,vv=np.meshgrid(U,Vv); w=np.sin(np.pi*np.clip(vv,0,1)**.86)**.85*.17; w[0]=.012; w[-1]=.002
        s.tx=(uu*w).ravel(); s.ty=(vv).ravel(); s.tz=(np.abs(uu)*w*.38).ravel(); s.wave=(uu*np.sin(vv*19)*.012*(1-np.abs(2*vv-1))).ravel(); s.bend=(vv**2).ravel()
        s.nv=45; i=np.arange(45).reshape(9,5); f=np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1).reshape(-1,4); s.lf=(f[None]+np.arange(n)[:,None,None]*45).reshape(-1,4); s.luv=np.stack([(uu.ravel()+1)/2,vv.ravel()],-1)
        s.curl=R.uniform(-.05,.26,n)
        s.build(n)
    def build(s,n):
        def mesh(name,nv,F,mat):
            me=bpy.data.meshes.new(name); me.vertices.add(nv); me.loops.add(F.size); me.loops.foreach_set('vertex_index',F.ravel().astype(np.int32)); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start',np.arange(0,F.size,4,dtype=np.int32)); me.polygons.foreach_set('use_smooth',np.ones(len(F),bool)); me.materials.append(mat); o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o); return o
        s.leafmat=leafmat(); s.O=mesh('laurel',n*45,s.lf,s.leafmat); me=s.O.data; uv=me.uv_layers.new(name='UVMap'); uv.data.foreach_set('uv',np.tile(s.luv,(n,1))[s.lf.ravel()].astype(np.float32).ravel())
        a=me.attributes.new('rnd','FLOAT','POINT'); a.data.foreach_set('value',np.repeat(s.rnd,45).astype(np.float32)); me.attributes.new('gold','FLOAT','POINT')
        F=[];o=0; s.K=6
        for st in s.stems:
            m=len(st['P']); st['o']=o
            for i in range(m-1):
                for k in range(s.K): F.append((o+i*s.K+k,o+i*s.K+(k+1)%s.K,o+(i+1)*s.K+(k+1)%s.K,o+(i+1)*s.K+k))
            o+=m*s.K
        s.ns=o; bark=bpy.data.materials.new('bark'); b=bark.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(.045,.05,.02,1); b.inputs['Roughness'].default_value=.55; s.S=mesh('laurelStem',o,np.array(F),bark)
    def tip(s,st,f):
        if 'par' in st: return np.clip((s.tip(s.stems[st['par']],f)-st['off']-.12)/.9,0,1)*(st['L']+.35)
        x=np.clip((f-st['t0'])/(st['t1']-st['t0']),0,1); x=x*x*(3-2*x)*.55+x*.45; return x*(st['L']+.45)
    def set(s,f):
        vis=f>79.5
        for o in(s.O,s.S): o.hide_render=not vis; o.hide_viewport=not vis
        if not vis: return
        tips=np.array([s.tip(st,f) for st in s.stems]); g=np.clip((tips[s.si]-s.arc)/.42,0,1); sc=1-(1-g)**3*(1+0*g); sc=sc+.10*np.sin(np.pi*g)*g; open_=sm(g*1.1)
        d=nz(s.d*(.25+.75*open_)[:,None]+0); up=s.up; x=nz(np.cross(d,up)); z=np.cross(x,d); L=(s.ln*sc)[:,None,None]
        breathe=0
        loc=np.stack([np.tile(s.tx,(len(d),1)),np.tile(s.ty,(len(d),1)),s.tz+s.wave-(s.curl[:,None]*(1+1.6*(1-open_))[:,None])*s.bend],-1)*L
        V=s.p[:,None]+loc[...,0:1]*x[:,None]+loc[...,1:2]*d[:,None]+loc[...,2:3]*z[:,None]
        # never in front of the sign plane near the sign, never inside the wall
        near=(np.abs(V[...,0])<2.42)&(V[...,2]>2.93)&(V[...,2]<3.99); V[...,1]=np.where(near,np.maximum(V[...,1],-.265),V[...,1])
        me=s.O.data; me.vertices.foreach_set('co',V.astype(np.float32).ravel()); gold=np.where(s.gsel,sm((f-s.gt)/5),0); me.attributes['gold'].data.foreach_set('value',np.repeat(gold,45).astype(np.float32)); me.update()
        W=np.zeros((s.ns,3))
        for st,t in zip(s.stems,tips):
            q=np.minimum(st['s'],min(t,st['L'])); P=np.stack([np.interp(q,st['s'],st['P'][:,j]) for j in range(3)],-1); T=nz(np.gradient(st['P'],axis=0)); a=nz(np.cross(T,[.1,-1.,.13])); b=np.cross(T,a); r=st['r']*(1-.6*st['s']/st['L'])*np.clip((t-st['s'])/.4,0,1); th=np.arange(s.K)*2*np.pi/s.K
            W[st['o']:st['o']+len(P)*s.K]=(P[:,None]+(a[:,None]*np.cos(th)[None,:,None]+b[:,None]*np.sin(th)[None,:,None])*r[:,None,None]).reshape(-1,3)
        s.S.data.vertices.foreach_set('co',W.astype(np.float32).ravel()); s.S.data.update()
def leafmat():
    m=bpy.data.materials.new('leaf'); nt=m.node_tree; L=nt.links.new; b=nt.nodes['Principled BSDF']; out=nt.nodes['Material Output']
    def n(t,**k):
        x=nt.nodes.new('ShaderNode'+t); [setattr(x,a,v) for a,v in k.items()]; return x
    r=n('Attribute',attribute_name='rnd'); g=n('Attribute',attribute_name='gold'); uv=n('UVMap'); sp=n('SeparateXYZ'); L(uv.outputs[0],sp.inputs[0]); geo=n('NewGeometry')
    ramp=n('ValToRGB'); e=ramp.color_ramp.elements; e[0].color=(.018,.062,.022,1); e[1].color=(.065,.145,.035,1); e.new(.6).color=(.030,.092,.028,1); L(r.outputs['Fac'],ramp.inputs[0])
    ab=n('Math',operation='ABSOLUTE'); su=n('Math',operation='SUBTRACT'); su.inputs[1].default_value=.5; L(sp.outputs[0],su.inputs[0]); L(su.outputs[0],ab.inputs[0])
    mr=n('MapRange',interpolation_type='SMOOTHSTEP'); L(ab.outputs[0],mr.inputs[0]); [setattr(mr.inputs[i+1],'default_value',v) for i,v in enumerate((.015,.07,1,0))]
    mx=n('Mix',data_type='RGBA'); L(mr.outputs[0],mx.inputs[0]); L(ramp.outputs[0],mx.inputs[6]); mx.inputs[7].default_value=(.13,.20,.06,1)
    bk=n('Mix',data_type='RGBA'); L(geo.outputs['Backfacing'],bk.inputs[0]); L(mx.outputs[2],bk.inputs[6]); bk.inputs[7].default_value=(.085,.13,.055,1)
    gc=n('Mix',data_type='RGBA'); L(g.outputs['Fac'],gc.inputs[0]); L(bk.outputs[2],gc.inputs[6]); gc.inputs[7].default_value=(.96,.66,.24,1); L(gc.outputs[2],b.inputs['Base Color']); L(g.outputs['Fac'],b.inputs['Metallic'])
    ro=n('Mix'); L(g.outputs['Fac'],ro.inputs[0]); ro.inputs[2].default_value=.27; ro.inputs[3].default_value=.33; L(ro.outputs[0],b.inputs['Roughness'])
    mp=n('Mapping'); mp.inputs['Scale'].default_value=(60,3,1); L(uv.outputs[0],mp.inputs[0]); no=n('TexNoise'); no.inputs['Scale'].default_value=1.0; no.inputs['Detail'].default_value=2; L(mp.outputs[0],no.inputs[0])
    wv=n('TexWave'); mp2=n('Mapping'); mp2.inputs['Rotation'].default_value=(0,0,.9); mp2.inputs['Scale'].default_value=(1.2,6,1); L(uv.outputs[0],mp2.inputs[0]); L(mp2.outputs[0],wv.inputs[0]); wv.inputs['Scale'].default_value=1.1
    hh=n('Mix'); L(g.outputs['Fac'],hh.inputs[0]); L(wv.outputs[1],hh.inputs[2]); L(no.outputs[0],hh.inputs[3])
    bp=n('Bump'); bp.inputs['Strength'].default_value=.22; bp.inputs['Distance'].default_value=.004; L(hh.outputs[0],bp.inputs['Height']); L(bp.outputs[0],b.inputs['Normal'])
    b.inputs['Coat Weight'].default_value=.35; b.inputs['Coat Roughness'].default_value=.12
    tr=n('BsdfTranslucent'); tr.inputs[0].default_value=(.10,.20,.03,1); ms=n('MixShader'); q=n('Math',operation='MULTIPLY'); iv=n('Math',operation='SUBTRACT'); iv.inputs[0].default_value=1; L(g.outputs['Fac'],iv.inputs[1]); L(iv.outputs[0],q.inputs[0]); q.inputs[1].default_value=.18; L(q.outputs[0],ms.inputs[0]); L(b.outputs[0],ms.inputs[1]); L(tr.outputs[0],ms.inputs[2]); L(ms.outputs[0],out.inputs[0]); return m
