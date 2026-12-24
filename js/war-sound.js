/* Real recordings for the battles: guns, shells, engines. Falls back to the generated sounds until they are loaded. */
import {V3,clamp,rnd,Snd} from './war-core.js';
const B={},old={gun:Snd.gun,cannon:Snd.cannon,boom:Snd.boom,engine:Snd.engine,stop:Snd.stop,init:Snd.init,bark:Snd.bark,whiz:Snd.whiz,shell:Snd.shell,clank:Snd.clank,hit:Snd.hit,step:Snd.step};let started=0;
const load=c=>{if(started)return;started=1;const v=new URL(import.meta.url).search;for(const n in window.SFX||{}){const k=SFX[n],m=k<0?1:k;B[n]=[];for(let i=0;i<m;i++)fetch(`assets/sfx/${n}${i}.mp3${v}`).then(r=>{if(!r.ok)throw 0;return r.arrayBuffer()}).then(a=>c.decodeAudioData(a)).then(b=>B[n].push(b)).catch(()=>{})}};
Object.assign(Snd,{loops:{},bank:B,
 init(){old.init.call(this);if(this.c)load(this.c)},
 /* one take of a recorded sound. near: how far it carries; cut: high frequencies lost over distance */
 play(n,o={}){const c=this.c,l=B[n];if(!c)return true;if(!l||!l.length)return false;const a=o.p?this.at(o.p,o.near||16):{g:1,pan:o.pan||0,d:0},v=a.g*(o.v??1);if(v<.01)return true;const s=c.createBufferSource(),g=this.chain(a,o.cut||16000);let i=Math.random()*l.length|0;if(l.length>1&&l.li===i)i=(i+1)%l.length;l.li=i;s.buffer=l[i];s.playbackRate.value=(o.rate||1)*rnd(.965,1.035);g.gain.value=v;s.connect(g);s.start(c.currentTime+(o.near_?0:Math.min(1.6,a.d/340))+(o.t||0),o.end?Math.max(0,s.buffer.duration-o.end):o.from||0);return true},
 gun(k,p,w){if(!this.c)return;const mine=p==='mine'||!p;if(!B.mg42||!B.mg42.length)return old.gun.call(this,k,p);if(mine){const n=w||(k==='rifle'?'kar':k==='mg'?'mg42':'mp40');this.play(n,{v:n==='air'?.62:n==='mg42'?.72:n==='mp40'?.72:.95});return}
  const d=this.cam?p.distanceTo(this.cam.position):0,far=d>42;if(this.lim('g'+far+k,far?55:26))return;const n=w==='mosin'||w==='kar'||w==='ppsh'||w==='mg42'||w==='mp40'||w==='air'?w:k==='rifle'?'mosin':k==='mg'?'mg42':'ppsh';if(far){const f={mosin:'riflefar',kar:'riflefar',mp40:'mp40far',ppsh:'ppshfar',mg42:'mg42far',air:'mg42far'}[n];this.play(f,{p,near:44,v:.85})}else this.play(n,{p,near:15,v:.85,cut:12000})},
 cannon(p){if(!this.play('cannon',{p,near:46,v:1.0}))old.cannon.call(this,p)},
 boom(p,s=1){if(!this.c)return;const d=this.cam&&p?p.distanceTo(this.cam.position):0;if(!B.boom||!B.boom.length)return old.boom.call(this,p,s);const r=clamp(1.12-s*.10,.62,1.1);if(d<120+s*30){if(!this.lim('bm',45))this.play('boom',{p,near:24+22*s,v:Math.min(1.25,.75+s*.16),rate:r,cut:15000})}if(d>50&&!this.lim('bf',160))this.play('boomfar',{p,near:110+50*s,v:.8,rate:clamp(r+.1,.7,1.1)});if(d<11*s)this.ring(1-d/(11*s))},
 /* men: real voices, never a machine's. pain, death, scream, agony, shout, charge */
 man(k,p,v=1){const w={pain:[14,.8,170],death:[17,.95,210],scream:[24,1.05,420],agony:[13,1,900],shout:[24,.8,700],charge:[42,1.05,2600]}[k];if(!this.c||this.lim('m'+k,w[2]))return;this.play(k,{p,near:w[0],v:w[1]*v,rate:k==='charge'?rnd(.94,1.04):rnd(.86,1.05),cut:9500})},
 cry(p){this.man('pain',p)},
 bark(k,p,v=1){if(this.tongue&&k.startsWith('sov')&&Math.random()<.4)return old.bark.call(this,k,p,v*.8);this.man(k.endsWith('w')?'pain':'shout',p,v);return true},
 whiz(){if(this.lim('w',70))return;if(!this.play('crack',{v:.75,pan:rnd(-.85,.85),rate:rnd(.8,1.25)}))old.whiz.call(this)},
 shell(p,t=1.5){if(this.lim('s',260))return;if(!this.play('incoming',{p:p||undefined,near:60,near_:1,v:p?.8:.4,end:t+.05}))old.shell.call(this,p)},
 clank(v=.3,f=1900){if(!B.metal||!B.metal.length)return old.clank.call(this,v,f);if(f>1000)this.play('bolt',{v:v*2.4,rate:clamp(f/1500,.7,1.5)});else this.play('metal',{v:v*1.3,rate:clamp(f/900,.55,1.1)})},
 hit(p){if(this.lim('h',55))return;if(!this.play('body',{p:p||undefined,near:9,v:p?.9:1.1,rate:rnd(.75,1)}))old.hit.call(this,p)},
 step(v=.16){const n=this.floor_||'snow';if(!this.play(n,{v:v*(n==='wood'?1.5:3.4),rate:(n==='snow'?this.snowy?1:.8:1)*rnd(.9,1.1),cut:n==='snow'&&!this.snowy?2600:9000,pan:rnd(-.15,.15)}))old.step.call(this,v)},
 /* a real Messerschmitt going over. secs: when it is closest */
 pass(p,secs,v=1){this.play('fly109',{near:1,v,pan:0,t:Math.max(0,secs-2.7),from:Math.max(0,2.7-secs),near_:1})},
 /* ears after a close explosion */
 ring(k){const c=this.c;if(!c||this.lim('ring',2500))return;const t=c.currentTime,o=c.createOscillator(),g=c.createGain();o.frequency.value=3350;g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(.045*k,t+.05);g.gain.exponentialRampToValueAtTime(.0004,t+3.4);o.connect(g);g.connect(this.out);o.start(t);o.stop(t+3.5)},
 /* running sounds: engines, fire, rain, the siren of a dive bomber */
 loop(id,n,v,rate=1,pan=0,cut=18000,k=.08){const c=this.c;if(!c)return;let h=this.loops[id];if(h&&h.n!==n){this.unloop(id);h=null}if(!h){if(v<=.002||!B[n]||!B[n].length)return;const s=c.createBufferSource(),g=c.createGain(),f=c.createBiquadFilter(),p=c.createStereoPanner?c.createStereoPanner():c.createGain();s.buffer=B[n][0];s.loop=true;s.loopStart=.12;s.loopEnd=.12-SFX[n];g.gain.value=0;f.type='lowpass';f.frequency.value=cut;s.connect(f);f.connect(g);g.connect(p);p.connect(this.out);s.start(0,.12+rnd(-SFX[n]*.9));h=this.loops[id]={n,s,g,f,p}}const t=c.currentTime;h.g.gain.setTargetAtTime(v,t,k);h.s.playbackRate.setTargetAtTime(clamp(rate,.25,3),t,.08);h.f.frequency.setTargetAtTime(cut,t,.1);if(h.p.pan)h.p.pan.setTargetAtTime(clamp(pan,-.9,.9),t,.08)},
 unloop(id){const h=this.loops[id];if(!h)return;try{h.s.stop()}catch(e){}h.p.disconnect();delete this.loops[id]},
 hush(){for(const k in this.loops)this.loops[k].g.gain.setTargetAtTime(0,this.c.currentTime,.05)},
 engine(v,r=1){if(!B.tankhi||!B.tankhi.length)return;const m=clamp((r-1)/.9,0,1);this.loop('t0','tanklo',v*3.2*(1-m*.8),.9+m*.3);this.loop('t1','tankhi',v*4.2*m,.82+m*.3)},
 stop(){old.stop.call(this);for(const k of Object.keys(this.loops))this.unloop(k)}});
