/* The four hands-on scenes: crossing, map, strike, radio. Each returns a promise. */
(function(){
const P=window.Play={};const $=s=>document.querySelector(s),box=()=>$('#play');
const open=h=>{const b=box();b.innerHTML=h;b.classList.add('on');return b},close=()=>{const b=box();b.classList.remove('on');b.innerHTML=''};
const wait=ms=>new Promise(r=>setTimeout(r,ms));
/* ---------- crossing: run in the smoke, be a stone when it clears ---------- */
P.cross=function(night){return new Promise(done=>{
 const easy=Game.set.easy,b=open(`<div class="hud"><b id="cT"></b><small id="cS"></small></div><div class="prog"><i id="cP"></i></div><button class="run" id="cR">Hold to run</button>`);
 let held=false,x=0,ph=0,pt=0,dur=2.6,grace=0,hits=0,over=false,stepT=0,last=performance.now(),stun=0,began=false;
 const T=$('#cT'),Sx=$('#cS'),R=$('#cR'),on=e=>{e&&e.preventDefault&&e.preventDefault();held=true;began=true;R.classList.add('held')},off=()=>{held=false;R.classList.remove('held')};
 const kd=e=>{if((e.code==='Space'||e.code==='Enter'||e.code==='ArrowUp'||e.key==='w')&&!e.repeat)on(e);else if(e.code==='Space')e.preventDefault()},ku=e=>{off()};
 R.addEventListener('pointerdown',on);addEventListener('pointerup',off);addEventListener('pointercancel',off);addEventListener('keydown',kd);addEventListener('keyup',ku);addEventListener('blur',off);R.addEventListener('contextmenu',e=>e.preventDefault());
 const txt=night?[['Dark. Go.','Hold the button, or the space bar, to run'],['A flare is climbing.','Let go'],['Light. Be a stone.','Don\u2019t move'],]:[['Smoke. Go.','Hold the button, or the space bar, to run'],['The smoke is thinning.','Let go'],['Clear. Be a stone.','Don\u2019t move']];
 const setP=k=>{ph=k;pt=0;dur=k===0?(2.1+Math.random()*1.9)*(easy?1.4:1):k===1?(easy?1.5:.95):(1.5+Math.random()*1.3)*(easy?.7:1);T.textContent=txt[k][0];Sx.textContent=txt[k][1];if(k===1)Sound.sfx('tick');if(night)View.fx('lift',k===0?0:k===1?.45:1.25);else View.fog=k===0?2.1:k===1?1.1:.3;if(k===0&&!night)Sound.sfx('far')};
 setP(0);dur+=1.5;
 function end(){over=true;removeEventListener('pointerup',off);removeEventListener('pointercancel',off);removeEventListener('keydown',kd);removeEventListener('keyup',ku);removeEventListener('blur',off);View.fog=1;View.fx('lift',0);View.fx('heart',0);View.push(0);close();Game.v.hits=(Game.v.hits||0)+hits;done()}
 function tick(now){if(over)return;if(!R.isConnected){over=true;removeEventListener('pointerup',off);removeEventListener('pointercancel',off);removeEventListener('keydown',kd);removeEventListener('keyup',ku);removeEventListener('blur',off);return}const dt=Math.min(.05,(now-last)/1000);last=now;if(document.hidden||$('#dlg').open){off();requestAnimationFrame(tick);return}
  pt+=dt;if(pt>dur)setP((ph+1)%3);if(stun>0)stun-=dt;
  const run=held&&stun<=0;if(run){x+=dt*(easy?13:10.5);stepT-=dt;if(stepT<0){stepT=.27;Sound.sfx('step');View.fx('shake',.35)}}
  if(ph===2&&run){grace+=dt;if(grace>(easy?.6:.32)){grace=0;hits++;stun=1.3;x=Math.max(0,x-9);Sound.sfx('shot');View.fx('flash',.55);View.fx('shake',2.6);off();T.textContent=hits===1?'Emil drags you down by the collar.':hits===2?'Stone dust in your teeth.':'Too close. Far too close.';Sx.textContent='Move only when it\u2019s '+(night?'dark':'smoky')}}else if(ph!==2)grace=0;
  View.fx('heart',ph===2?.8:.12);View.push(x/100);$('#cP').style.width=x+'%';
  if(x>=100||(hits>=4)){if(hits>=4&&x<100){hits=3;x=100}end();return}requestAnimationFrame(tick)}
 requestAnimationFrame(tick);P._skip=end})};
/* ---------- the map ---------- */
const MAP=(extra='')=>`<svg viewBox="20 0 960 560" role="img" aria-label="Chalk map of the Stalingrad front"><defs><filter id="ck"><feTurbulence baseFrequency=".9" numOctaves="2" seed="3"/><feDisplacementMap in="SourceGraphic" scale="3.2"/></filter></defs><g filter="url(#ck)" fill="none" stroke-linecap="round">
<path d="M40 150C140 92 230 128 300 96S450 118 520 168 610 250 566 322 470 420 392 470 270 540 250 560" stroke="#7fa3b5" stroke-width="5"/><path d="M930 0C880 70 838 130 826 208S862 330 846 392 900 500 960 560" stroke="#7fa3b5" stroke-width="8"/>
<path d="M60 178C150 122 230 156 306 124S440 142 506 190 600 176 700 168 800 200 806 226 800 330 790 372 772 440 742 482 706 540 700 560" stroke="#d8d2c2" stroke-width="3" stroke-dasharray="2 9"/>
<path d="M0 330C160 340 330 352 566 322S740 300 792 296" stroke="#8d8676" stroke-width="2.500" stroke-dasharray="12 7"/>
<path d="M772 236h34v96h-34z" stroke="#d8d2c2" stroke-width="2"/><path d="M780 250h18M780 268h18M780 286h18M780 304h18M780 320h18" stroke="#d8d2c2" stroke-width="2"/></g>
<g font-size="22" style="opacity:.75"><text x="878" y="300">Volga</text><text x="70" y="112">Don</text><text x="330" y="378">railway</text></g>${extra}</svg>`;
const ring=(id,x,y,t,sub,r=34)=>`<g class="hit" tabindex="0" role="button" data-k="${id}" aria-label="${t}"><circle cx="${x}" cy="${y}" r="${r+10}" fill="transparent"/><circle class="ring" cx="${x}" cy="${y}" r="${r}" fill="rgba(236,230,216,.05)" stroke="#dcd6c6" stroke-width="1.800" stroke-dasharray="5 4"/><text x="${x}" y="${y+r+24}" text-anchor="middle" font-size="25">${t}</text><text x="${x}" y="${y+r+45}" text-anchor="middle" font-size="18" fill="#a89f8d" style="fill:#a89f8d">${sub}</text></g>`;
P.map=function(){return new Promise(done=>{
 const spots=ring('n',300,122,'Northern flank','thin, borrowed, cold',30)+ring('c',789,284,'The city','sixty days',38)+ring('s',738,456,'Southern flank','open steppe, no guns',28)+ring('k',566,322,'Kalach','the bridge',28)+ring('r',150,336,'Railhead','far behind the line',26);
 const b=open(`<div class="board"><div class="q" id="mQ"></div>${MAP(spots)}<div class="fb" id="mF">Everyone in the room is staring at the city.</div></div>`);
 let st=0,got=new Set;const q=$('#mQ'),f=$('#mF');q.textContent='Where will the line break? Mark the two weakest places.';
 const mark=(el,c)=>{const r=el.querySelector('.ring');r.setAttribute('stroke',c);r.style.stroke=c;r.setAttribute('stroke-dasharray','none');r.setAttribute('stroke-width','4')};
 const pick=async el=>{const k=el.dataset.k;Sound.sfx('tick');
  if(st===0){if(k==='n'||k==='s'){if(got.has(k))return;got.add(k);mark(el,'#e2703a');f.textContent=k==='n'?'Allied divisions with a front three times too long, and hardly a gun that can stop a tank.':'The same again, on ground as flat as this table.';if(got.size===2){st=1;await wait(1700);q.textContent='Two hands. What are they reaching for?';f.textContent='One place feeds everything east of it.'}}else f.textContent=k==='c'?'No. That is where everyone is looking, which is why it won\u2019t be there.':k==='k'?'Not weak. Important. Remember it.':'Too far west. They won\u2019t need to go that far.'}
  else if(st===1){if(k==='k'){st=2;mark(el,'#e2703a');Sound.sfx('boom');View.fx('shake',1);const s=b.querySelector('svg');s.insertAdjacentHTML('beforeend','<g class="fade" fill="none" stroke="#e2703a" stroke-width="7" stroke-linecap="round" filter="url(#ck)"><path d="M308 60C360 170 440 230 532 300M532 300l-30 -8M532 300l-14 -28"/><path d="M790 520C740 430 680 372 602 334M602 334l32 -2M602 334l16 28"/></g>');q.textContent='The bridge at Kalach.';f.textContent='Close it, and three hundred thousand men are standing on an island.';await wait(3600);close();done()}else f.textContent=k==='r'?'Close. But the railway has to cross the river first.':'What does the bread cross to get there?'}};
 b.querySelectorAll('.hit').forEach(el=>{el.addEventListener('click',()=>pick(el));el.addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();e.stopPropagation();pick(el)}})});
 P._skip=()=>{close();done()}})};
/* ---------- the strike: winning is easy. that's the horror of it ---------- */
P.strike=function(){return new Promise(done=>{
 const L=[["M300 20C330 120 420 210 548 306"],["M430 30C450 150 520 220 560 300"],["M180 40C230 170 400 290 540 326"],["M860 540C780 440 690 380 590 332"],["M700 556C690 460 640 400 584 336"],["M940 470C840 420 700 350 594 324"]].map(a=>a[0]);
 const b=open(`<div class="board"><div class="q" id="sQ">They are coming out of the fog. Tap each arrow before it reaches the bridge.</div>${MAP(`<circle cx="566" cy="322" r="16" fill="none" stroke="#ece6d8" stroke-width="3"/><text x="566" y="372" text-anchor="middle" font-size="24">the bridge</text><g id="sG"></g>`)}<div class="fb"><span id="sL">Stopped</span>: <b id="sN" style="color:#ece6d8;font-size:1.5em">0</b></div></div>`);
 const G=$('#sG'),N=$('#sN');let tot=0,shown=0,alive=L.length,over=false,last=performance.now(),easy=Game.set.easy;const men=[41800,63200,57400,72900,38600,66300];
 const A=L.map((d,i)=>{const g=document.createElementNS('http://www.w3.org/2000/svg','g');g.setAttribute('class','hit');g.setAttribute('tabindex','0');g.setAttribute('role','button');g.setAttribute('aria-label','Soviet spearhead '+(i+1));g.innerHTML=`<path d="${d}" fill="none" stroke="#c8392b" stroke-width="9" stroke-linecap="round" filter="url(#ck)"/><circle r="54" fill="transparent"/><circle class="ring" r="20" fill="#c8392b" stroke="#ece6d8" stroke-width="2"/>`;G.append(g);const p=g.querySelector('path'),len=p.getTotalLength();p.style.strokeDasharray=len;const o={g,p,len,x:-i*.42,cs:g.querySelectorAll('circle'),dead:false};
  const kill=()=>{if(o.dead||o.x<0)return;o.dead=true;alive--;tot+=men[i];Sound.sfx('far');View.fx('shake',1.3);p.style.stroke='#5b5a55';o.cs[1].setAttribute('fill','#2a2a28');g.style.pointerEvents='none';if(!alive)finish()};g.addEventListener('pointerdown',e=>{e.preventDefault();kill()});g.addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();kill()}});return o});
 async function finish(){if(over)return;over=true;Sound.sfx('boom');$('#sQ').textContent='You stopped all of them.';await wait(1500);N.textContent=tot.toLocaleString('en');$('#sL').textContent='Killed';Sound.mus('void');await wait(3400);close();Sound.mus('victory');done()}
 function tick(now){const dt=Math.min(.05,(now-last)/1000);last=now;if(!G.isConnected)return;if(!$('#dlg').open&&!document.hidden)for(const o of A){if(!o.dead)o.x=Math.min(.94,o.x+dt*(easy?.055:.085));const v=Math.max(0,o.x);o.p.style.strokeDashoffset=o.len*(1-v);const q=o.p.getPointAtLength(o.len*v);o.cs.forEach(c=>{c.setAttribute('cx',q.x);c.setAttribute('cy',q.y)});o.g.style.opacity=o.x<0?0:1}
  shown+=(tot-shown)*.12;if(!over)N.textContent=Math.round(shown).toLocaleString('en');requestAnimationFrame(tick)}
 requestAnimationFrame(tick);P._skip=()=>{over=true;close();done()}})};
/* ---------- the short wave ---------- */
P.radio=function(){return new Promise(done=>{
 const b=open(`<div class="hud"><b id="rT">Find Bengal.</b><small>Drag the dial, or use the arrow keys. Listen for the tone inside the noise.</small></div><div class="dial"><div class="sc"><span>9</span><span>11</span><span>13</span><span>15</span><span>17</span><span>19 MHz</span></div><input id="rD" type="range" min="0" max="100" step=".25" value="12" aria-label="Radio dial"><div class="sig"><i id="rS"></i></div></div>`);
 const D=$('#rD');D.focus();let hold=0,over=false,last=performance.now(),t=0;const lines=['Marches.','A man reading out railway times.','Somebody crying, or static.','A dance band in Lisbon.','Nothing. Then something under the nothing.'];
 const fin=()=>{over=true;Sound.tune(null);close();done()};
 function tick(now){if(over)return;if(!D.isConnected){over=true;Sound.tune(null);return}const dt=Math.min(.05,(now-last)/1000);last=now;t+=dt;const goal=68+3.2*Math.sin(t*.33),d=Math.abs(D.value-goal),q=Math.exp(-Math.pow(d/(Game.set.easy?6:3.6),2));Sound.tune(q);$('#rS').style.width=(q*100)+'%';
  if(q>.62){hold+=dt;$('#rT').textContent=hold>1.1?'There. Hold it there.':'Wait. Go back. There was something.'}else{hold=Math.max(0,hold-dt*1.5);$('#rT').textContent=d>40?lines[0]:d>28?lines[1]:d>18?lines[3]:d>9?lines[2]:lines[4]}
  if(hold>2.8){$('#rT').textContent='বরিশাল। Barisal.';over=true;Sound.tune(null);Sound.sfx('watch');setTimeout(()=>{close();done()},1500);return}requestAnimationFrame(tick)}
 requestAnimationFrame(tick);P._skip=fin})};
P.song=async function(){const b=open('<div class="lyric" id="ly"></div>');const T=Sound.sing(),per=Math.max(3.2,(T||22)/SONG.length)*1000;let stop=false;P._skip=()=>{stop=true};for(const[a,c]of SONG){if(stop)break;$('#ly').innerHTML=`<b class="fade">${a}</b><span class="fade">${c}</span>`;for(let i=0;i<per/100&&!stop;i++)await wait(100)}close()};
})();
