/* Recorded voices: finds the clip for a line, plays it, and tells the actors how loud it is so their mouths follow. */
(function(){
const K=(w,t)=>{let x=0x811c9dc5;const s=w+'|'+t;for(let i=0;i<s.length;i++){x^=s.charCodeAt(i);x=Math.imul(x,0x01000193)>>>0}return x.toString(36)};
const raw={},U=k=>`assets/voice/${k}.mp3`,ROOM={n:.02,junaid:.10,emil:.14,veith:.16,hitler:.30,vera:.18,misha:.18,shama:.10,sys:.35,karim:.05,girl:.35,teacher:.35};
let cur=null,barks={},an=null,buf=null;
const V=window.Voice={on:true,vol:1,key:K,D:()=>window.VOICES||{},has:(w,t)=>V.on&&!!V.D()[K(w||'n',t)],
 get(k){return raw[k]||(raw[k]=fetch(U(k)).then(r=>{if(!r.ok)throw 0;return r.arrayBuffer()}).catch(e=>{delete raw[k];throw e}))},
 ahead(l){let i=0;const go=()=>{if(i<l.length){V.get(l[i++]).catch(()=>{}).then(go)}};go();go()},
 stop(){if(cur){const c=cur;cur=null;try{c.g.gain.setTargetAtTime(0,c.C.currentTime,.03);c.s.stop(c.C.currentTime+.15)}catch(e){}Sound.duck&&Sound.duck(1);c.end()}},
 async play(w,t,o={}){V.stop();w=w||'n';const k=K(w,t),d=V.D()[k],x=Sound.ctx&&Sound.ctx();if(!V.on||!d||!x)return null;const my=V.n=(V.n||0)+1;let b;try{b=await x.C.decodeAudioData((await V.get(k)).slice(0))}catch(e){return null}if(my!==V.n)return null;
  const s=x.C.createBufferSource(),g=x.C.createGain(),r=x.C.createGain();if(!an||an.context!==x.C){an=x.C.createAnalyser();an.fftSize=512;buf=new Uint8Array(512)}s.buffer=b;g.gain.value=1.15*V.vol*(o.v||1);r.gain.value=o.room??ROOM[w]??.06;s.connect(g);g.connect(x.voice||x.bus);g.connect(r);r.connect(x.rev);g.connect(an);
  let end;const done=new Promise(q=>end=q);const c=cur={s,g,C:x.C,end};s.onended=()=>{if(cur===c){cur=null;Sound.duck&&Sound.duck(1)}end()};Sound.duck&&Sound.duck(.42);s.start();return{dur:b.duration,done}},
 level(){if(!cur||!an)return 0;an.getByteTimeDomainData(buf);let m=0;for(let i=0;i<512;i+=2){const v=Math.abs(buf[i]-128);if(v>m)m=v}return Math.min(1,m/62)},
 /* shouts on the battlefield */
 async loadBarks(){const x=Sound.ctx&&Sound.ctx();if(!x||V.bl)return;V.bl=1;for(const g in window.BARKS||{}){barks[g]=[];for(const k of BARKS[g])V.get(k).then(a=>x.C.decodeAudioData(a.slice(0))).then(b=>barks[g].push(b)).catch(()=>{})}},
 bark(g){const l=V.on&&barks[g];return l&&l.length?l[Math.random()*l.length|0]:null}};
})();
