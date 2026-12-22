import bpy,numpy as np,math,random
from mathutils import Matrix,Vector
T='/home/claude/film/assets/tex/'
# ---------- materials ----------
MATS={}
def _new(name):
    m=bpy.data.materials.new(name); nt=m.node_tree; 
    b=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED'); MATS[name]=m; return m,nt,b
def _img(nt,path,data):
    n=nt.nodes.new('ShaderNodeTexImage'); n.image=bpy.data.images.load(path,check_existing=True)
    if data: n.image.colorspace_settings.name='Non-Color'
    return n
def N(nt,t,**k):
    n=nt.nodes.new('ShaderNode'+t)
    for a,v in k.items(): setattr(n,a,v)
    return n
def mixc(nt,mode,fac,a,b):
    n=N(nt,'Mix',data_type='RGBA',blend_type=mode)
    for s,v in ((n.inputs[0],fac),(n.inputs[6],a),(n.inputs[7],b)):
        if hasattr(v,'links') : nt.links.new(v,s)
        else: s.default_value=v
    return n.outputs[2]
def math_(nt,op,a,b=0.0,c=None,clamp=False):
    n=N(nt,'Math',operation=op,use_clamp=clamp)
    for i,v in enumerate((a,b) if c is None else (a,b,c)):
        if hasattr(v,'links'): nt.links.new(v,n.inputs[i])
        else: n.inputs[i].default_value=v
    return n.outputs[0]
def rng(nt,v,a,b,c,d,smooth=True):
    n=N(nt,'MapRange',interpolation_type='SMOOTHSTEP' if smooth else 'LINEAR')
    nt.links.new(v,n.inputs[0])
    for i,x in enumerate((a,b,c,d)): n.inputs[i+1].default_value=x
    return n.outputs[0]
def noise(nt,scale,detail=3,vec=None,rough=.55):
    n=N(nt,'TexNoise'); n.inputs['Scale'].default_value=scale; n.inputs['Detail'].default_value=detail; n.inputs['Roughness'].default_value=rough
    if vec is not None: nt.links.new(vec,n.inputs['Vector'])
    return n.outputs[0]
def pos(nt,scale=(1,1,1)):
    g=N(nt,'NewGeometry'); m=N(nt,'Mapping'); m.inputs['Scale'].default_value=scale; nt.links.new(g.outputs['Position'],m.inputs[0]); return m.outputs[0],g
def weather(nt,col,amt=.6):
    """rain streaks, soot, damp base"""
    v,g=pos(nt,(3.2,3.2,.35)); s=noise(nt,1.6,5,v)
    v2,_=pos(nt); l=noise(nt,.7,4,v2)
    a=rng(nt,s,.35,.7,1-amt*.55,1.06); b=rng(nt,l,.3,.75,1-amt*.35,1.05)
    sep=N(nt,'SeparateXYZ'); nt.links.new(g.outputs['Position'],sep.inputs[0])
    h=math_(nt,'ADD',sep.outputs[2],math_(nt,'MULTIPLY',l,-.8)); d=rng(nt,h,-.35,.75,.45,1.0)
    f=math_(nt,'MULTIPLY',math_(nt,'MULTIPLY',a,b),d)
    cc=N(nt,'CombineColor'); [nt.links.new(f,cc.inputs[i]) for i in range(3)]
    return mixc(nt,'MULTIPLY',1.0,col,cc.outputs[0]),d
def pbr(name,tex,size=2.0,tint=(1,1,1),rough=1.0,bump=1.0,weath=.6,coat=0,rot=0,sat=1.0,metal=0,spec=.5):
    if name in MATS: return name
    m,nt,b=_new(name); L=nt.links.new
    uv=N(nt,'UVMap'); mp=N(nt,'Mapping'); mp.inputs['Scale'].default_value=(1/size,)*3; mp.inputs['Rotation'].default_value=(0,0,rot); L(uv.outputs[0],mp.inputs[0])
    d=_img(nt,T+tex+'_diff.jpg',0); r=_img(nt,T+tex+'_rough.jpg',1); n=_img(nt,T+tex+'_nor.jpg',1)
    for i in (d,r,n): L(mp.outputs[0],i.inputs[0])
    c=d.outputs[0]
    if sat!=1:
        h=N(nt,'HueSaturation'); h.inputs['Saturation'].default_value=sat; L(c,h.inputs['Color']); c=h.outputs[0]
    c=mixc(nt,'MULTIPLY',1.0,c,(*tint,1))
    if weath: 
        c,damp=weather(nt,c,weath)
        rr=math_(nt,'MULTIPLY',math_(nt,'MULTIPLY',r.outputs[0],rough),damp)
    else: rr=math_(nt,'MULTIPLY',r.outputs[0],rough)
    L(c,b.inputs['Base Color']); L(rr,b.inputs['Roughness'])
    nm=N(nt,'NormalMap'); nm.inputs['Strength'].default_value=bump; L(n.outputs[0],nm.inputs['Color']); L(nm.outputs[0],b.inputs['Normal'])
    b.inputs['Coat Weight'].default_value=coat; b.inputs['Coat Roughness'].default_value=.12; b.inputs['Metallic'].default_value=metal; b.inputs['Specular IOR Level'].default_value=spec
    return name
def paint(name,col,rough=.42,weath=.45,metal=0,coat=0,bump=.12,var=.25):
    if name in MATS: return name
    m,nt,b=_new(name); L=nt.links.new
    v,_=pos(nt); n=noise(nt,9,5,v,.65); v2,_=pos(nt,(22,22,2.2)); g=noise(nt,3,4,v2)
    k=rng(nt,n,.3,.7,1-var,1+var*.35); cc=N(nt,'CombineColor'); [L(k,cc.inputs[i]) for i in range(3)]
    c=mixc(nt,'MULTIPLY',1.0,(*col,1),cc.outputs[0])
    if weath: c,_d=weather(nt,c,weath)
    L(c,b.inputs['Base Color']); L(rng(nt,n,.3,.7,rough*.75,rough*1.25),b.inputs['Roughness'])
    bp=N(nt,'Bump'); bp.inputs['Strength'].default_value=bump; bp.inputs['Distance'].default_value=.01; L(math_(nt,'ADD',g,n),bp.inputs['Height']); L(bp.outputs[0],b.inputs['Normal'])
    b.inputs['Metallic'].default_value=metal; b.inputs['Coat Weight'].default_value=coat; b.inputs['Coat Roughness'].default_value=.1
    return name
def emit(name,col,strength,grad=None):
    if name in MATS: return name
    m,nt,b=_new(name); nt.nodes.remove(b); e=N(nt,'Emission'); e.name='EMIT'; e.inputs[0].default_value=(*col,1); e.inputs[1].default_value=strength
    out=next(n for n in nt.nodes if n.type=='OUTPUT_MATERIAL'); nt.links.new(e.outputs[0],out.inputs[0])
    if grad:
        uv=N(nt,'UVMap'); s=N(nt,'SeparateXYZ'); nt.links.new(uv.outputs[0],s.inputs[0])
        v,_=pos(nt); n=noise(nt,1.7,2,v)
        f=math_(nt,'MULTIPLY',rng(nt,s.outputs[1],0,1,grad[0],grad[1]),rng(nt,n,.3,.7,.55,1.2)); nt.links.new(math_(nt,'MULTIPLY',f,strength),e.inputs[1])
    return name
def glass(name,tint=(1,1,1),refl=1.0):
    if name in MATS: return name
    m,nt,b=_new(name); nt.nodes.remove(b); out=next(n for n in nt.nodes if n.type=='OUTPUT_MATERIAL')
    t=N(nt,'BsdfTransparent'); t.inputs[0].default_value=(*tint,1); g=N(nt,'BsdfAnisotropic'); g.inputs['Roughness'].default_value=.015
    v,_=pos(nt); bp=N(nt,'Bump'); bp.inputs['Strength'].default_value=.05; bp.inputs['Distance'].default_value=.02; nt.links.new(noise(nt,1.3,1,v),bp.inputs['Height']); nt.links.new(bp.outputs[0],g.inputs['Normal'])
    f=N(nt,'Fresnel'); f.inputs[0].default_value=1.5; x=N(nt,'MixShader'); lp=N(nt,'LightPath')
    k=math_(nt,'MULTIPLY',math_(nt,'MULTIPLY',f.outputs[0],1.7*refl,clamp=True),math_(nt,'SUBTRACT',1.0,math_(nt,'MAXIMUM',lp.outputs['Is Shadow Ray'],lp.outputs['Is Diffuse Ray'])))
    nt.links.new(k,x.inputs[0]); nt.links.new(t.outputs[0],x.inputs[1]); nt.links.new(g.outputs[0],x.inputs[2]); nt.links.new(x.outputs[0],out.inputs[0]); return name
def cloth(name,col,transl=.45,rough=.9):
    if name in MATS: return name
    m,nt,b=_new(name); out=next(n for n in nt.nodes if n.type=='OUTPUT_MATERIAL')
    b.inputs['Roughness'].default_value=rough; tr=N(nt,'BsdfTranslucent'); x=N(nt,'MixShader'); x.inputs[0].default_value=transl
    v,_=pos(nt); n=noise(nt,5,4,v); k=rng(nt,n,.3,.7,.75,1.05); cc=N(nt,'CombineColor'); [nt.links.new(k,cc.inputs[i]) for i in range(3)]
    c=mixc(nt,'MULTIPLY',1.0,(*col,1),cc.outputs[0]); nt.links.new(c,b.inputs['Base Color']); nt.links.new(c,tr.inputs[0])
    nt.links.new(b.outputs[0],x.inputs[1]); nt.links.new(tr.outputs[0],x.inputs[2]); nt.links.new(x.outputs[0],out.inputs[0]); return name

# ---------- geometry accumulator ----------
class Geo:
    def __init__(s): s.d={}; s.M=Matrix.Identity(4); s.R=random.Random(7)
    def add(s,mat,V,F,UV,smooth=False):
        """V (n,3) F list of index lists, UV per-loop list"""
        V=np.asarray(V,float); M=np.array(s.M); V=V@M[:3,:3].T+M[:3,3]
        e=s.d.setdefault((mat,smooth),[[],[],[],0]); 
        e[1].extend([[i+e[3] for i in f] for f in F]); e[0].append(V); e[2].extend(UV); e[3]+=len(V)
    def box(s,x0,x1,y0,y1,z0,z1,mat,b=.008,uvo=None):
        b=min(b,(x1-x0)*.45,(y1-y0)*.45,(z1-z0)*.45); lo=(x0,y0,z0); hi=(x1,y1,z1); V=[];idx={}
        for i in (0,1):
            for j in (0,1):
                for k in (0,1):
                    c=(i,j,k)
                    for a in range(3):
                        p=[(lo[t]+b if c[t]==0 else hi[t]-b) if t!=a else (lo[t] if c[t]==0 else hi[t]) for t in range(3)]
                        idx[(c,a)]=len(V); V.append(p)
        F=[]
        for a in range(3):
            u,v=[t for t in range(3) if t!=a]
            for sd in (0,1):
                q=[]
                for (p,r) in ((0,0),(1,0),(1,1),(0,1)):
                    c=[0]*3; c[a]=sd; c[u]=p; c[v]=r; q.append(idx[(tuple(c),a)])
                fl=(sd==0)!=(a==1); F.append(q[::-1] if fl else q)
        for a in range(3): # edges parallel to a
            u,v=[t for t in range(3) if t!=a]
            for p in (0,1):
                for r in (0,1):
                    c0=[0]*3;c0[u]=p;c0[v]=r;c1=list(c0);c1[a]=1; c0=tuple(c0);c1=tuple(c1)
                    F.append([idx[(c0,u)],idx[(c1,u)],idx[(c1,v)],idx[(c0,v)]])
        for i in (0,1):
            for j in (0,1):
                for k in (0,1): F.append([idx[((i,j,k),a)] for a in range(3)])
        V=np.array(V); cen=V.mean(0); F2=[]
        for f in F:
            P=V[f]; n=np.cross(P[1]-P[0],P[2]-P[0]); F2.append(f if np.dot(n,P.mean(0)-cen)>0 else f[::-1])
        s.add(mat,V,F2,s._uv(V,F2,uvo))
    def _uv(s,V,F,uvo=None):
        o=uvo if uvo is not None else (s.R.random()*7,s.R.random()*7); UV=[]
        for f in F:
            P=V[f]; n=np.abs(np.cross(P[1]-P[0],P[2]-P[0])); a=int(np.argmax(n)); 
            for p in P: UV.append((p[1]+o[0],p[2]+o[1]) if a==0 else (p[0]+o[0],p[2]+o[1]) if a==1 else (p[0]+o[0],p[1]+o[1]))
        return UV
    def quad(s,P,mat,uv=None):
        P=np.array(P,float); F=[[0,1,2,3]]; s.add(mat,P,F,uv or s._uv(P,F))
    def prof(s,pts,x0,x1,mat,smooth=False):
        """extrude (y,z) profile along x, closed"""
        n=len(pts); V=[(x0,y,z) for y,z in pts]+[(x1,y,z) for y,z in pts]; V=np.array(V)
        F=[[i,(i+1)%n,(i+1)%n+n,i+n] for i in range(n)]+[list(range(n))[::-1],[i+n for i in range(n)]]
        # orient via signed area
        A=sum(pts[i][0]*pts[(i+1)%n][1]-pts[(i+1)%n][0]*pts[i][1] for i in range(n))
        if A>0: F=[f[::-1] for f in F]
        s.add(mat,V,F,s._uv(V,F))
    def tube(s,P,r,mat,n=8,cap=True):
        P=[Vector(p) for p in P]; V=[];F=[];UV=[]; up=Vector((0,0,1)); L=0
        rr=r if hasattr(r,'__len__') else [r]*len(P)
        for i,p in enumerate(P):
            t=(P[min(i+1,len(P)-1)]-P[max(i-1,0)]).normalized(); a=t.cross(up) if abs(t.z)<.95 else t.cross(Vector((0,1,0))); a.normalize(); b=t.cross(a)
            for k in range(n): th=2*math.pi*k/n; V.append(p+(a*math.cos(th)+b*math.sin(th))*rr[i])
        for i in range(len(P)-1):
            for k in range(n): F.append([i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k]); UV+=[(k/n,i),( (k+1)/n,i),((k+1)/n,i+1),(k/n,i+1)]
        if cap: F+=[list(range(n))[::-1],[(len(P)-1)*n+k for k in range(n)]]; UV+=[(0,0)]*2*n
        s.add(mat,V,F,UV,True)
    def lathe(s,pr,c,mat,n=20):
        V=[];F=[];UV=[]
        for r,z in pr:
            for k in range(n): th=2*math.pi*k/n; V.append((c[0]+r*math.cos(th),c[1]+r*math.sin(th),c[2]+z))
        for i in range(len(pr)-1):
            for k in range(n): F.append([i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k]); UV+=[(k/n,pr[i][1]),((k+1)/n,pr[i][1]),((k+1)/n,pr[i+1][1]),(k/n,pr[i+1][1])]
        s.add(mat,V,F,UV,True)
    def grid(s,fn,nu,nv,mat,smooth=True,uvs=(1,1)):
        V=[fn(i/nu,j/nv) for j in range(nv+1) for i in range(nu+1)]; F=[];UV=[]
        for j in range(nv):
            for i in range(nu):
                a=j*(nu+1)+i; F.append([a,a+1,a+nu+2,a+nu+1]); UV+=[(i/nu*uvs[0],j/nv*uvs[1]),((i+1)/nu*uvs[0],j/nv*uvs[1]),((i+1)/nu*uvs[0],(j+1)/nv*uvs[1]),(i/nu*uvs[0],(j+1)/nv*uvs[1])]
        s.add(mat,V,F,UV,smooth)
    def wall(s,x0,x1,z0,z1,ops,mat,th=.35,reveal=None,y=0):
        """front wall with rectangular openings; ops=[(x0,x1,z0,z1)]"""
        xs=sorted({x0,x1,*[o[0] for o in ops],*[o[1] for o in ops]}); zs=sorted({z0,z1,*[o[2] for o in ops],*[o[3] for o in ops]})
        for i in range(len(xs)-1):
            for k in range(len(zs)-1):
                cx=(xs[i]+xs[i+1])/2; cz=(zs[k]+zs[k+1])/2
                if any(o[0]<cx<o[1] and o[2]<cz<o[3] for o in ops): continue
                a,b,c,d=xs[i],xs[i+1],zs[k],zs[k+1]; s.quad([(a,y,c),(b,y,c),(b,y,d),(a,y,d)],mat,[(a,c),(b,c),(b,d),(a,d)])
        rm=reveal or mat
        for a,b,c,d in ops:
            s.quad([(a,y,c),(a,y,d),(a,y+th,d),(a,y+th,c)],rm); s.quad([(b,y,c),(b,y+th,c),(b,y+th,d),(b,y,d)],rm)
            s.quad([(a,y,d),(b,y,d),(b,y+th,d),(a,y+th,d)],rm); s.quad([(a,y,c),(a,y+th,c),(b,y+th,c),(b,y,c)],rm)
    def flush(s,name,coll=None):
        obs=[]
        for (mat,sm),(V,F,UV,n) in s.d.items():
            me=bpy.data.meshes.new(f'{name}_{mat}'); me.from_pydata(np.concatenate(V).tolist(),[],F)
            uv=me.uv_layers.new(name='UVMap'); uv.data.foreach_set('uv',np.array(UV,dtype=np.float32).ravel())
            me.materials.append(MATS[mat]); me.polygons.foreach_set('use_smooth',[sm]*len(F)); me.update()
            o=bpy.data.objects.new(me.name,me); (coll or bpy.context.scene.collection).objects.link(o); obs.append(o)
        s.d={}; return obs
