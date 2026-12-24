/* Cinematic scene renderer: path-traced stills brought to life with depth parallax, weather, fire, water and film grain. */
(function(){
const V=`attribute vec2 p;varying vec2 v;void main(){v=p*.5+.5;gl_Position=vec4(p,0.,1.);}`;
const F=`precision highp float;varying vec2 v;
uniform sampler2D a,da,b,db;uniform vec2 r;uniform float t,mix_,flash,shake,dim,grain,heart,red,lift;
uniform vec4 camA,camB;/* x,y,zoom,- */uniform vec4 fA,fB;/* fog rgb amt */uniform vec4 wA,wB;/* rain,snow,ash,fire */uniform vec4 uA,uB;/* water y0,y1,amt, flicker */
float h(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
float fbm(vec2 p){float s=0.,q=.5;for(int i=0;i<4;i++){s+=q*n(p);p=p*2.03+7.1;q*=.5;}return s;}
vec2 fit(vec2 u,vec4 c){float A=16./9.,S=r.x/r.y;vec2 q=u-.5;if(S>A)q.y*=A/S;else q.x*=S/A;return q/(c.z)+.5;}
vec3 scene(sampler2D im,sampler2D dm,vec2 u,vec4 c,vec4 f,vec4 w,vec4 wt){
 vec2 q=fit(u,c);
 vec2 off=c.xy;vec2 p=q;for(int i=0;i<7;i++){float d=texture2D(dm,clamp(p,.002,.998)).r;p=q-off*(d-.35);}
 float d=texture2D(dm,clamp(p,.002,.998)).r;
 if(wt.z>0.){float m=smoothstep(wt.x,wt.x+.015,p.y)*(1.-smoothstep(wt.y-.02,wt.y,p.y))*(1.-smoothstep(.62,.72,d));float k=(wt.y-p.y)/(wt.y-wt.x);p.x+=m*wt.z*.0035*sin(p.y*(320.-190.*k)+t*2.1+3.*n(vec2(p.x*18.,t*.5)))*(.3+k);p.y+=m*wt.z*.0014*sin(p.x*70.+t*1.7);}
 p=clamp(p,.003,.997);vec3 col=texture2D(im,p).rgb;
 if(w.w>0.){float hot=smoothstep(.50,.9,col.r)*smoothstep(.10,.42,col.r-col.b);vec2 z=p+vec2((n(vec2(p.x*95.,p.y*42.-t*4.2))-.5)*.010,(n(vec2(p.x*70.+9.,p.y*34.-t*5.))-.62)*.014)*w.w;vec3 c2=texture2D(im,clamp(z,.003,.997)).rgb;float hot2=smoothstep(.45,.9,c2.r)*smoothstep(.10,.4,c2.r-c2.b);col=mix(col,c2,max(hot,hot2*.85));col*=1.+w.w*.16*hot*(n(vec2(t*9.,p.x*14.))-.4);}
 if(wt.w>0.)col*=1.+wt.w*(n(vec2(t*6.5,1.))-.5+.5*(n(vec2(t*17.,4.))-.5));
 if(f.a>0.){float far=1.-d;float fg=fbm(p*vec2(3.2,5.5)+vec2(t*.030,-t*.006)+d*2.)*.9+.35*fbm(p*vec2(8.,11.)-vec2(t*.055,0.));float am=clamp(f.a*pow(far,1.6)*(fg*1.35),0.,.93);col=mix(col,f.rgb*(.85+.3*fg),am);}
 vec2 s=vec2(u.x*r.x/r.y,u.y);
 if(w.x>0.){for(int i=0;i<3;i++){float k=float(i),sc=22.+k*16.;vec2 g=s*vec2(sc,2.2+k*.5);g.y+=t*(3.4+k*.7);g.x+=g.y*.06;vec2 id=floor(g);float e=h(id+k*9.);vec2 l=fract(g)-vec2(.2+.6*e,.5);float dr=smoothstep(.045,.0,abs(l.x))*smoothstep(.5,.0,abs(l.y))*step(.80,e);col+=vec3(.45,.55,.7)*dr*.17*w.x*(1.-d*.6);}}
 if(w.y>0.){for(int i=0;i<6;i++){float k=float(i),sc=4.+k*3.6;vec2 g=s*sc;g.x+=t*(1.5+.5*k)*(.4+.12*sc*.2)+sin(t*.5+k)*.5+g.y*.25;g.y+=t*(1.1+.28*k);vec2 id=floor(g),l=fract(g)-.5;float e=h(id+k*17.);l+=vec2(e-.5,h(id+3.)-.5)*.7;float R=.05+.07*e;float fl=smoothstep(R,R*.25,length(l*vec2(1.,1.2)))*step(.45,e);col=mix(col,vec3(.86,.9,.96)*(f.r*.8+.35),fl*.62*w.y*(1.-k*.09));}}
 if(w.z>0.){for(int i=0;i<4;i++){float k=float(i),sc=5.+k*4.;vec2 g=s*sc;g.x+=sin(t*.4+k*2.+g.y)*.5+t*.25;g.y+=-t*(.35+.12*k)*(mod(k,2.)*2.-1.);vec2 id=floor(g),l=fract(g)-.5;float e=h(id+k*31.);l+=vec2(e-.5,h(id+7.)-.5)*.8;float R=.018+.03*e;float fl=smoothstep(R,0.,length(l))*step(.72,e);float gl=step(.9,e);col+=mix(vec3(-.12),vec3(1.,.42,.1)*(1.+sin(t*8.+e*40.)*.4),gl)*fl*w.z;}}
 return col;}
void main(){vec2 u=v;u+=shake*vec2(sin(t*61.)+.6*sin(t*37.),cos(t*53.)+.5*sin(t*71.))*.006;
 vec3 c=scene(a,da,u,camA,fA,wA,uA);if(mix_>0.)c=mix(c,scene(b,db,u,camB,fB,wB,uB),smoothstep(0.,1.,mix_));
 c*=1.+lift*vec3(1.7,1.75,1.9);
 vec2 q=u-.5;float vg=smoothstep(.95,.25,length(q*vec2(1.05,1.15)));c*=mix(.32,1.,vg);
 float l=dot(c,vec3(.3,.59,.11));c=mix(vec3(l),c,1.-.5*red);c=mix(c,c*vec3(1.25,.55,.5),heart*(1.-vg*.7));
 float g=h(v*r+fract(t)*91.7)-.5;c+=g*grain*(.35+.65*(1.-l));
 c*=1.-dim;c=mix(c,vec3(1.,.985,.95),flash);gl_FragColor=vec4(c,1.);}`;
const S={ /* per scene look: fog, weather, water, flicker */
 dhaka:{w:[.9,0,0,0],f:[.05,.09,.16,.35],u:[0,0,0,.02]},
 dhaka_dark:{w:[.35,0,0,0],f:[.03,.05,.09,.55],u:[0,0,0,0]},
 office:{w:[0,0,.12,0],f:[.42,.48,.58,.30],u:[0,0,0,0]},
 train:{w:[0,0,.10,1],f:[.40,.24,.17,.42],u:[0,0,0,.05]},
 ruins_day:{w:[0,0,.9,0],f:[.50,.44,.36,1.0],u:[0,0,0,0]},
 ruins_snow:{w:[0,1,0,0],f:[.16,.21,.30,.95],u:[0,0,0,.05]},
 cellar_k:{w:[0,0,.10,.6],f:[.10,.05,.03,.18],u:[0,0,0,.34]},
 cellar:{w:[0,0,.10,.6],f:[.10,.05,.03,.18],u:[0,0,0,.34]},
 bunker:{w:[0,0,.08,.4],f:[.16,.11,.06,.22],u:[0,0,0,.09]},
 volga:{w:[0,0,1.0,1.2],f:[.34,.12,.045,.80],u:[.12,.485,1,.10]},
 archive:{w:[0,0,.07,0],f:[.07,.07,.065,.55],u:[0,0,0,.03]},
 ridge:{w:[0,0,.8,.8],f:[.50,.30,.18,.55],u:[0,0,0,0]},
 airfield:{w:[0,0,0,0],f:[.70,.55,.40,1.1],u:[0,0,0,0]},
 ice:{w:[0,1.25,0,0],f:[.66,.70,.76,1.2],u:[0,0,0,0]},
 greenhell:{w:[.5,0,0,0],f:[.42,.52,.45,1.2],u:[0,0,0,0]},
 steppe:{w:[0,1.25,0,0],f:[.66,.70,.76,1.35],u:[0,0,0,0]},
 dugout:{w:[0,.10,.05,.5],f:[.05,.06,.09,.1],u:[0,0,0,.16]},
 barisal:{w:[0,0,.10,0],f:[.86,.58,.42,.62],u:[.14,.56,1,0]},
 wolf_yard:{w:[0,0,.10,0],f:[.10,.13,.18,.85],u:[0,0,0,.03]},
 wolf_hall:{w:[0,0,.05,0],f:[.16,.10,.05,.30],u:[0,0,0,.05]},
 wolf_room:{w:[0,0,.06,0],f:[.12,.15,.20,.40],u:[0,0,0,.03]},
 wolf_shadow:{w:[0,0,.05,0],f:[.14,.08,.04,.18],u:[0,0,0,.14]},
 museum:{w:[0,0,.05,0],f:[.08,.08,.08,.15],u:[0,0,0,0]}};
const View=window.View={ok:true,reduce:false,q:1};
let gl,pr,L={},tex={},cur=null,nxt=null,mixv=0,mixd=1.2,t0=performance.now(),fx={flash:0,shake:0,dim:0,heart:0,red:0,lift:0,tdim:0,theart:0,tred:0,tlift:0},mx=0,my=0,smx=0,smy=0,cam={a:null,b:null},push=0,tpush=0,cv;
function sh(ty,s){const o=gl.createShader(ty);gl.shaderSource(o,s);gl.compileShader(o);if(!gl.getShaderParameter(o,gl.COMPILE_STATUS))throw new Error(gl.getShaderInfoLog(o));return o}
View.init=function(c){cv=c;gl=c.getContext('webgl',{alpha:false,antialias:false,powerPreference:'high-performance'});if(!gl){View.ok=false;return}
 pr=gl.createProgram();gl.attachShader(pr,sh(gl.VERTEX_SHADER,V));gl.attachShader(pr,sh(gl.FRAGMENT_SHADER,F));gl.linkProgram(pr);gl.useProgram(pr);
 gl.bindBuffer(gl.ARRAY_BUFFER,gl.createBuffer());gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),gl.STATIC_DRAW);const l=gl.getAttribLocation(pr,'p');gl.enableVertexAttribArray(l);gl.vertexAttribPointer(l,2,gl.FLOAT,false,0,0);
 ['a','da','b','db','r','t','mix_','flash','shake','dim','grain','heart','red','lift','camA','camB','fA','fB','wA','wB','uA','uB'].forEach(k=>L[k]=gl.getUniformLocation(pr,k));
 addEventListener('pointermove',e=>{mx=e.clientX/innerWidth-.5;my=e.clientY/innerHeight-.5});
 c.addEventListener('webglcontextlost',e=>{e.preventDefault();location.reload()});
 requestAnimationFrame(frame)};
function mk(img){const o=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,o);gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL,true);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGB,gl.RGB,gl.UNSIGNED_BYTE,img);for(const[k,v]of[[gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE],[gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE],[gl.TEXTURE_MIN_FILTER,gl.LINEAR],[gl.TEXTURE_MAG_FILTER,gl.LINEAR]])gl.texParameteri(gl.TEXTURE_2D,k,v);return o}
const im=u=>new Promise((ok,no)=>{const i=new Image;i.onload=()=>ok(i);i.onerror=()=>no(new Error('Could not load '+u));i.src=u});
View.load=function(n){if(!tex[n])tex[n]=Promise.all([im(`assets/scenes/${n}.webp`),im(`assets/scenes/${n}_d.webp`)]).then(([a,b])=>gl?{n,a:mk(a),d:mk(b)}:{n}).catch(e=>{delete tex[n];throw e});return tex[n]};
View.show=async function(n,mode,dur){const T=await View.load(n);if(!gl)return;const c={mode:mode||'in',t:performance.now()};if(!cur){cur=T;cam.a=c;mixv=0;return}if(nxt){cur=nxt;cam.a=cam.b}if(cur.n===n){nxt=null;mixv=0;cam.a=c;return}nxt=T;cam.b=c;mixv=0;mixd=dur||1.6;View.free(n)};
View.free=function(k){const keep=[k,cur&&cur.n];const ks=Object.keys(tex);if(ks.length>6)for(const x of ks)if(!keep.includes(x)){tex[x].then(T=>{if(T!==cur&&T!==nxt){gl.deleteTexture(T.a);gl.deleteTexture(T.d)}});delete tex[x];break}};
View.fx=(k,v)=>{if('t'+k in fx)fx['t'+k]=v;else fx[k]=v};View.push=v=>tpush=v;View.scene=()=>nxt?nxt.n:cur&&cur.n;
/* where does an image point land on screen? */
View.project=function(x,y){const A=16/9,S=innerWidth/innerHeight,z=1.07+push*.2;let a=(x-.5)*z,b=(y-.5)*z;if(S>A)b*=S/A;else a*=A/S;return[(a+.5)*innerWidth,(b+.5)*innerHeight]};
function cm(c,now){const s=(now-c.t)/1000,k=View.reduce?0:1;let z=1.07,x=smx*.030*k,y=-smy*.018*k;if(c.mode==='push')z+=.16*(1-Math.exp(-s/20))*k;else if(c.mode==='in')z+=.055*(1-Math.exp(-s/16))*k;else{x+=Math.sin(s*.09)*.016*k;z+=.03}x+=Math.sin(s*.21)*.004*k;y+=Math.sin(s*.17+1)*.003*k;return[x,y,z+push*.2,0]}
let fogv=1,last=performance.now(),slow=0,cnt=0;
function frame(now){requestAnimationFrame(frame);const dt=Math.min(.1,(now-last)/1000);last=now;if(document.hidden||!cur||View.paused)return;
 cnt++;if(cnt>40){slow=slow*.95+dt*.05;if(slow>.042&&View.q>.5){View.q-=.12;slow=.02;cnt=0}}
 const d=Math.min(devicePixelRatio||1,1.5)*View.q,w=Math.max(320,Math.round(innerWidth*d)),h=Math.max(180,Math.round(innerHeight*d));if(cv.width!==w||cv.height!==h){cv.width=w;cv.height=h}
 smx+=(mx-smx)*dt*2.2;smy+=(my-smy)*dt*2.2;push+=(tpush-push)*Math.min(1,dt*2);fx.flash*=Math.exp(-dt*1.5);if(fx.flash<.004)fx.flash=0;fx.shake*=Math.exp(-dt*2.6);for(const k of['dim','heart','red','lift'])fx[k]+=(fx['t'+k]-fx[k])*Math.min(1,dt*2.4);
 if(nxt){mixv+=dt/mixd;if(mixv>=1){cur=nxt;cam.a=cam.b;nxt=null;mixv=0}}
 gl.viewport(0,0,w,h);const B=nxt||cur;[[0,cur.a,'a'],[1,cur.d,'da'],[2,B.a,'b'],[3,B.d,'db']].forEach(([i,x,k])=>{gl.activeTexture(gl.TEXTURE0+i);gl.bindTexture(gl.TEXTURE_2D,x);gl.uniform1i(L[k],i)});
 const pa=S[cur.n],pb=S[B.n],T=((now-t0)/1000)%3600;gl.uniform2f(L.r,w,h);gl.uniform1f(L.t,T);gl.uniform1f(L.mix_,mixv);gl.uniform1f(L.flash,View.reduce?Math.min(fx.flash,.35):fx.flash);gl.uniform1f(L.shake,View.reduce?0:fx.shake);gl.uniform1f(L.dim,fx.dim);gl.uniform1f(L.grain,.085);
 gl.uniform1f(L.heart,fx.heart*(.55+.45*Math.pow(Math.abs(Math.sin(T*3.4)),6)));gl.uniform1f(L.red,fx.red);gl.uniform1f(L.lift,fx.lift);
 gl.uniform4fv(L.camA,cm(cam.a,now));gl.uniform4fv(L.camB,cm(nxt?cam.b:cam.a,now));fogv+=((View.fog||1)-fogv)*Math.min(1,dt*2.6);gl.uniform4f(L.fA,pa.f[0],pa.f[1],pa.f[2],pa.f[3]*fogv);gl.uniform4f(L.fB,pb.f[0],pb.f[1],pb.f[2],pb.f[3]*fogv);gl.uniform4fv(L.wA,pa.w);gl.uniform4fv(L.wB,pb.w);gl.uniform4fv(L.uA,pa.u);gl.uniform4fv(L.uB,pb.u);gl.drawArrays(gl.TRIANGLES,0,3)}
})();
