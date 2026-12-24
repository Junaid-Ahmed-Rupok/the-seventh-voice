/* Who is in each scene, what they are doing, and where the cameras stand.
   Positions are metres. "fig" picks one of the marks saved with the set. */
export const CAST={
 veith:{},emil:{},off1:{},off2:{},him:{back:1,hands:'back'},hitler:{m:'him',back:1,hands:'back'},vera:{f:1},girl:{f:1},teacher:{m:'shama',f:1},shama:{f:1},junaid:{back:1},misha:{},karim:{},ger:{},ger2:{},sov:{},sov2:{},gerw:{},sovw:{},
};
const lie=(g,k,n,x,z,w,d,S)=>{for(let i=0;i<n;i++){const s=new S(g,k,k[0]==='g'?'kar':'mosin');const px=x+(Math.random()-.5)*w,pz=z+(Math.random()-.5)*d;s.pos.set(px,g.height(px,pz),pz);s.yaw=Math.random()*6.3;s.job=()=>{};g.men.push(s);s.step(.05);s.hurt(900,{x:Math.random()-.5,y:0,z:Math.random()-.5,dot(v){return this.x*v.x+this.z*v.z},clone(){return new v3(this.x,0,this.z)}},null)}};
import {V3 as v3f} from './war-core.js';const v3=function(x,y,z){return v3f(x,y,z)};
const forever=(g,f,a,b)=>{const k=()=>{if(!g.cam)return;f();g.after(a+Math.random()*(b-a),k)};k()};
export const FILM={
 title:{field:'ridge',cam:{p:[-7.5,1.25,-13],t:[-1,1.9,-44],fl:30,f:14},move:[2.2,.15,4],vi:.5,warm:9,montage:1,shots:[{p:[-10.4,1.45,3.1],p1:[-8.4,1.5,3.3],t:[-6,.75,-1.5],t1:[-3.5,.8,-3],fl:34,f:5.6,d:9},{p:[9.5,.7,-29],p1:[8.2,.75,-28.4],t:[3.2,1.7,-34.5],fl:30,f:6.5,d:9},{p:[-2,1.0,-24],p1:[-2.6,1.25,-20],t:[1,1.1,-50],fl:52,f:18,d:9}],
  run(g,s,{rnd}){const T=g.tank('t34',3.5,-34,null);T.yaw=2.7;T.ground(0);T.kill(null);const W=()=>g.inf(7,{x:-3,w:20,z:-66,d:9,gap:.5,path:(x,z)=>[v3(x+rnd(-4,4),0,-46),v3(x*.7+rnd(-4,4),0,-30),v3(x*.6+rnd(-5,5),0,-7)]});W();forever(g,W,8,12);forever(g,()=>g.art(rnd(-26,30),rnd(-62,-24),1.5),1.6,3.6);const roll=()=>{const t=g.tank('t34',rnd(-6,26),-150,[[rnd(4,20),-90],[rnd(6,18),-46]]);g.after(38,()=>{if(!t.dead)t.kill(null)})};roll();forever(g,roll,24,34);for(const x of[-12,-6,2,9,15])g.ally(x,1.15*Math.sin(x*.27)-.05,x%2?'mp40':'kar',(q,dt)=>{q.lift=.24;q.want='aim';q.shoot(dt)})}},
 ridge:{field:'ridge',cam:{p:[1.5,1.5,-9.5],t:[-3.2,1.35,-24],fl:32,f:4.6},eye:[1.5,1.6,-9.5],move:[.5,.05,.8],warm:4,cast:[{who:'emil',p:[-1.1,null,-13],r:.35,clip:'breathe',talk:'sad',gun:'kar',mood:2}],
  run(g,s,{Soldier}){for(const[x,z,y]of[[4,-31,2.6],[-13,-38,3.5],[17,-44,2.2]]){const T=g.tank('t34',x,z,null);T.yaw=y;T.ground(0);T.kill(null);T.t=8}lie(g,'sov',12,-1,-20,15,11,Soldier);lie(g,'ger',4,2,-9,14,5,Soldier)}},
 ruins_day:{field:'street',cam:{p:[.9,1.45,-9],t:[-1.2,1.35,-24],fl:32,f:3},eye:[.9,1.6,-9],move:[.25,.04,1.1],warm:2,cast:[{who:'emil',p:[-.6,null,-11.6],r:.5,clip:'look',talk:'talk'},{who:'ger',p:[-3.4,null,-14],r:3,clip:'idle2',gun:'kar',look:'none',keep:1},{who:'ger2',p:[3.2,null,-15.4],r:2.8,clip:'nervous',gun:'kar',look:'none',keep:1}],
  run(g,s,{rnd}){forever(g,()=>g.art(rnd(-5,5),rnd(-70,-44),1.4),2.5,5)}},
 ruins_snow:{field:'street',over:{snow:true,ground:'snow',ground2:'snow',sky:'winter',skyr:1.2,fog:[0x8d9aa8,.016],exp:.95,sun:{c:0xcfdcf2,i:1.5,d:[.42,.62,.30]},hemi:[0xa8b6cc,0x8a94a2,1.9],smokes:[{x:-16,z:-60,y:9,s:3.2,l:13,i:.7}]},cam:{p:[.9,1.45,-9],t:[-1.2,1.35,-24],fl:32,f:3},eye:[.9,1.6,-9],move:[.25,.04,1.1],warm:2,cast:[{who:'emil',p:[-.6,null,-11.6],r:.5,clip:'breathe',talk:'sad',mood:2},{who:'gerw',p:[-3.2,null,-15],r:2.6,clip:'nervous',look:'none',keep:1}]},
 steppe:{field:'armour',over:{fog:[0xb4bdc8,.016],exp:.9},cam:{p:[2.4,1.5,8],t:[-2.2,1.3,-9],fl:34,f:5.2},eye:[2.4,1.6,8],move:[.4,.05,.6],warm:1,cast:[{who:'emil',p:[-.4,null,3.6],r:.55,clip:'breathe',talk:'sad',mood:2},...Array.from({length:14},(_,i)=>({who:i%3?'gerw':'ger2',p:[-3.4+((i*7)%5)*.35,null,-34+i*2.6],r:.12+((i*3)%4)*.03,clip:i%4?'stroll':'limp',v:i%4?.84:.72,t:i*.37,look:'none',keep:1}))],
  step(s,dt){for(const a of s.actors)if(a.v&&a.root.position.z>10)a.root.position.z-=46}},
 after:{field:'street',over:{snow:true,night:true,ground:'snow',ground2:'snow',sky:'night',skyb:1.4,fog:[0x2a1c16,.014],exp:2.3,sun:{c:0xff9a55,i:1.2,d:[-.35,.4,-.5]},hemi:[0x5a4a44,0x4a2e1e,1.3],smokes:[{x:-13,z:-32,y:5,s:3,f:1,l:12,i:.3},{x:12,z:-46,y:7,s:3.4,f:1,l:12,i:.3},{x:3,z:-46,y:1,s:1.4,f:1,l:7,i:.3}]},cam:{p:[.9,1.45,-9],t:[-1.2,1.55,-24],fl:32,f:3},fill:.35,eye:[.9,1.6,-9],move:[.25,.04,1.1],warm:2,cast:[{who:'emil',p:[-.6,null,-11.6],r:.5,clip:'idle',talk:'talk2'},{who:'gerw',p:[2.8,null,-16],r:2.6,clip:'idle2',gun:'kar',look:'none',keep:1}]},

 wolf_yard:{set:'wolf_yard',guns:1,cast:[{who:'ger',fig:0,clip:'idle2',gun:'kar'},{who:'ger2',fig:1,clip:'idle',gun:'kar'},{who:'veith',fig:2,clip:'look',look:'none'}],move:[.5,.05,1.4],ex:1.05,back:[.008,.013,.024],fog:[.012,.018,.03,.018]},
 wolf_hall:{set:'wolf_hall',guns:1,cast:[{who:'ger',fig:0,clip:'idle2',gun:'kar',r:.9},{who:'ger2',fig:1,clip:'idle',gun:'kar',r:-.9},{who:'veith',p:[.42,0,-1.4],r:3.14159,clip:'walk2',v:.82,look:'none',keep:1}],move:[.05,.02,2.6],ex:1.15,shots:['home']},
 wolf_room:{set:'wolf_room',cast:[{who:'hitler',fig:0,clip:'idle2'},{who:'off1',fig:1,clip:'idle',look:'hitler'},{who:'off2',fig:2,clip:'idle2',look:'hitler'},{who:'emil',fig:3,clip:'idle'}],move:[.45,.02,.7],shots:['home']},
 wolf_shadow:{set:'wolf_shadow',cast:[{who:'hitler',fig:0,clip:'idle2'}],move:[.3,.02,.6],shots:['home']},
 office:{set:'office',cast:[{who:'veith',fig:0,clip:'idle2',listen:'nod'},{who:'off1',fig:1,clip:'wait',look:'veith'}],move:[.35,.03,.7]},
 cellar:{set:'cellar',cast:[{who:'vera',fig:0,r:.15,clip:'fbreathe',mood:1},{who:'misha',fig:1,r:2.6,h:1,clip:'idle',look:'vera'},{who:'emil',p:[1.2,0,-1.9],r:2.75,clip:'breathe',look:'vera'}],ex:1.5,fill:.55,move:[.2,.03,.6],eye:[.35,1.5,.6]},
 bunker:{set:'bunker',cast:[{who:'veith',fig:0,r:.1,clip:'think',talk:'calm'},{who:'off2',fig:1,r:.6,clip:'idle2',look:[0,1,-2.2]},{who:'off1',p:[-1.75,0,-3.1],r:-.9,clip:'wait',look:[0,1,-2.2]}],move:[.25,.03,.5]},
 train:{set:'train',cast:[{who:'emil',p:[.86,-.07,-.42],r:-1.15,clip:'sitb',talk:'sit',listen:'sitb'},{who:'ger2',p:[-.98,-.07,-.55],r:1.45,clip:'sitb',t:3,look:'none'}],move:[.12,.02,.25],ex:1.5,fill:.4,back:[.05,.022,.016]},
 dugout:{set:'dugout',cast:[{who:'emil',p:[-1.05,0,-1.05],r:.9,clip:'crouch',keep:1}],move:[.1,.02,.2]},
 dugout2:{set:'dugout',cast:[{who:'veith',p:[.42,0,-1.95],r:-.12,clip:'idle',talk:'calm',keep:1},{who:'emil',p:[-1.05,0,-1.05],r:.9,clip:'crouch',keep:1}],move:[.1,.02,.2]},
 archive:{set:'archive',cast:[{who:'veith',fig:0,p:[-.55,0,-4.2],r:.15,clip:'idle',talk:'present'}],move:[.1,.03,1.2]},
 museum:{set:'museum',cast:[{who:'girl',fig:0,h:1,clip:'fidle',look:[1,1.7,-5.9]},{who:'teacher',p:[-.95,0,-3.0],r:2.6,clip:'flisten',look:'girl'}],ex:1.25,move:[.3,.03,.6]},
 dhaka:{set:'dhaka',cast:[{who:'shama',p:[-1.5,0,-1.35],r:.6,clip:'fidle'}],eye:[.2,1.62,1.2],ex:1.25,fill:.5,move:[.2,.02,.35]},
 dhaka_dark:{set:'dhaka_dark',cast:[],ex:1.5,move:[.2,.02,.35]},
};
