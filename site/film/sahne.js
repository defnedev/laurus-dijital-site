/* Film karesi + tabeladaki ad: ikisi TEK çizimde birleşir, bu yüzden ad görüntüye göre asla oynamaz.
   Ad, tabelanın üstüne boya gibi işlenir (çarpma); rengi hiç değişmez, yalnız sahnenin ışığını alır. */
class Sahne{
  constructor(tuval,{gren=0}={}){
    this.t=tuval; this.gren=gren; this.q=null; this.yer=[0,0,1,1]; this.boyutKaynak=[1600,900]; this.bant=[0,0]; this.golge=0;
    const g=this.g=tuval.getContext('webgl',{alpha:false,antialias:false,preserveDrawingBuffer:true,powerPreference:'high-performance'});
    if(!g){this.c=tuval.getContext('2d',{alpha:false});return}
    const V='attribute vec2 a;varying vec2 p;void main(){p=a*.5+.5;p.y=1.-p.y;gl_Position=vec4(a,0,1);}';
    const F=`precision highp float;varying vec2 p;uniform sampler2D k,y;uniform vec4 r;uniform mat3 h;uniform float v,z,n,s;uniform vec2 b;
      float ras(vec2 s){return fract(sin(dot(s,vec2(12.9898,78.233)))*43758.5453);}
      void main(){vec2 u=(p-r.xy)/r.zw;vec3 c=vec3(.028,.063,.055);
        if(u.x>=0.&&u.x<=1.&&u.y>=0.&&u.y<=1.){c=texture2D(k,u).rgb;
          if(v>.5){vec3 s=h*vec3(u,1.);vec2 w=s.xy/s.z;
            if(s.z>0.&&w.x>0.&&w.x<1.&&w.y>0.&&w.y<1.){float a=texture2D(y,w).a;c*=mix(vec3(1.),vec3(.11,.19,.15),a);}}}
        c*=1.-s*(.80*smoothstep(.60,1.,p.y)+.42*smoothstep(.26,0.,p.y));          // yazı altı gölgesi
        c+=(ras(p*913.+z)-.5)*n;
        c=mix(c,vec3(.0275,.0627,.0549),max(step(p.y,b.x),step(1.-b.y,p.y)));       // sinema bantları
        gl_FragColor=vec4(c,1.);}`;
    const d=(t,s)=>{const o=g.createShader(t);g.shaderSource(o,s);g.compileShader(o);if(!g.getShaderParameter(o,g.COMPILE_STATUS))throw g.getShaderInfoLog(o);return o};
    const b=g.createProgram();g.attachShader(b,d(g.VERTEX_SHADER,V));g.attachShader(b,d(g.FRAGMENT_SHADER,F));g.linkProgram(b);g.useProgram(b);
    g.bindBuffer(g.ARRAY_BUFFER,g.createBuffer());g.bufferData(g.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),g.STATIC_DRAW);
    const l=g.getAttribLocation(b,'a');g.enableVertexAttribArray(l);g.vertexAttribPointer(l,2,g.FLOAT,false,0,0);
    this.u={};for(const n of['k','y','r','h','v','z','n','s','b'])this.u[n]=g.getUniformLocation(b,n);
    const doku=(i,mip)=>{const t=g.createTexture();g.activeTexture(g.TEXTURE0+i);g.bindTexture(g.TEXTURE_2D,t);
      for(const[a,b]of[[g.TEXTURE_WRAP_S,g.CLAMP_TO_EDGE],[g.TEXTURE_WRAP_T,g.CLAMP_TO_EDGE],[g.TEXTURE_MAG_FILTER,g.LINEAR],[g.TEXTURE_MIN_FILTER,mip?g.LINEAR_MIPMAP_LINEAR:g.LINEAR]])g.texParameteri(g.TEXTURE_2D,a,b);return t};
    this.dk=doku(0,false);this.dy=doku(1,true);g.uniform1i(this.u.k,0);g.uniform1i(this.u.y,1);
    const an=g.getExtension('EXT_texture_filter_anisotropic');if(an)g.texParameterf(g.TEXTURE_2D,an.TEXTURE_MAX_ANISOTROPY_EXT,8);
  }
  yazi(ad){                      // ad bir kez, yüksek çözünürlükte dokuya basılır
    const c=this.yz||(this.yz=document.createElement('canvas'));c.width=2048;c.height=512;const x=c.getContext('2d');
    x.clearRect(0,0,2048,512);x.textAlign='center';x.textBaseline='alphabetic';let b=300;const f=()=>x.font=`700 ${b}px Archivo, Arial, sans-serif`;f();
    const w=x.measureText(ad).width;if(w>1760){b*=1760/w;f()} const m=x.measureText('H');x.fillStyle='#000';x.fillText(ad,1024,256+m.actualBoundingBoxAscent/2);
    if(!this.g)return;const g=this.g;g.activeTexture(g.TEXTURE1);g.texImage2D(g.TEXTURE_2D,0,g.RGBA,g.RGBA,g.UNSIGNED_BYTE,c);g.generateMipmap(g.TEXTURE_2D);
  }
  static ters(q){                // tabela köşeleri (0-1) -> tabela içi koordinat, 3x3 ters homografi
    const [x0,y0,x1,y1,x2,y2,x3,y3]=q,a1=x1-x2,a2=x3-x2,a3=x0-x1+x2-x3,b1=y1-y2,b2=y3-y2,b3=y0-y1+y2-y3,d=a1*b2-a2*b1,g=(a3*b2-a2*b3)/d,k=(a1*b3-a3*b1)/d;
    const A=x1-x0+g*x1,B=x3-x0+k*x3,C=x0,D=y1-y0+g*y1,E=y3-y0+k*y3,F=y0;
    const m=[E-F*k,C*k-B,B*F-C*E, F*g-D,A-C*g,C*D-A*F, D*k-E*g,B*g-A*k,A*E-B*D], s=(m[6]*(x0+x2)/2+m[7]*(y0+y2)/2+m[8])<0?-1:1;
    return new Float32Array([m[0],m[3],m[6],m[1],m[4],m[7],m[2],m[5],m[8]].map(v=>v*s));
  }
  kaynak(s,w,h){this.boyutKaynak=[w,h];this.sonKaynak=s;if(this.g){const g=this.g;g.activeTexture(g.TEXTURE0);g.texImage2D(g.TEXTURE_2D,0,g.RGB,g.RGB,g.UNSIGNED_BYTE,s)}}
  ciz(){                         // yer: karenin tuval içindeki yeri (0-1), q: tabela köşeleri
    const {t,yer,q}=this;if(this.g){const g=this.g,u=this.u;g.viewport(0,0,t.width,t.height);g.uniform4fv(u.r,yer);g.uniform1f(u.v,q?1:0);if(q)g.uniformMatrix3fv(u.h,false,Sahne.ters(q));
      g.uniform1f(u.n,this.gren);g.uniform1f(u.s,this.golge);g.uniform2fv(u.b,this.bant);g.uniform1f(u.z,(performance.now()/42|0)%97*.013);g.drawArrays(g.TRIANGLES,0,3);return}
    const c=this.c,W=t.width,H=t.height;if(!this.sonKaynak)return;c.setTransform(1,0,0,1,0,0);c.fillStyle='#07100e';c.fillRect(0,0,W,H);c.drawImage(this.sonKaynak,yer[0]*W,yer[1]*H,yer[2]*W,yer[3]*H);
    if(q&&this.yz){const X=i=>(yer[0]+q[i]*yer[2])*W,Y=i=>(yer[1]+q[i]*yer[3])*H;c.setTransform((X(2)-X(0))/2048,(Y(3)-Y(1))/2048,(X(6)-X(0))/512,(Y(7)-Y(1))/512,X(0),Y(1));c.globalAlpha=.88;c.drawImage(this.yz,0,0);c.globalAlpha=1}
    c.setTransform(1,0,0,1,0,0);c.fillStyle='#07100e';c.fillRect(0,0,W,H*this.bant[0]);c.fillRect(0,H*(1-this.bant[1]),W,H);
  }
}
