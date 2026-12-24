/* Puts the film unit in front of the older picture renderer. If a computer can't run it, the pictures stay. */
import {Film} from './film.js';
const FALL={title:'ruins_snow',after:'volga',dugout2:'dugout'};
const V=window.View,old={show:V.show,fx:V.fx,push:V.push,project:V.project,scene:V.scene,load:V.load};
let F=null,on=false,by=false;const cv=document.createElement('canvas');cv.id='film';cv.setAttribute('aria-hidden','true');document.querySelector('#view').after(cv);
const wait=document.createElement('div');wait.id='fwait';wait.innerHTML='<i></i>';document.body.append(wait);
try{if(!/[?&]simple/.test(location.search)){F=new Film(cv);F.size()}}catch(e){console.warn('3D film view is not available',e);F=null}
const set=x=>{on=x;V.paused=x;cv.classList.toggle('on',x)};
V.show=async(n,m,d)=>{if(F&&F.has(n)){const t=setTimeout(()=>wait.classList.add('on'),600);try{await F.show(n,m,d);set(true);return}catch(e){console.warn('falling back to the picture for',n,e)}finally{clearTimeout(t);wait.classList.remove('on')}}by=true;try{await old.show(FALL[n]||n,m,d)}finally{by=false}set(false)};
V.fx=(k,v)=>{old.fx(k,v);if(F){if(k==='dim'||k==='heart')F.fx['t'+k]=v;else if(k in F.fx)F.fx[k]=v}};
V.push=v=>old.push(v);V.scene=()=>on?F.n:old.scene();V.project=(x,y)=>on?F.pointAt(x,y):old.project(x,y);
V.load=n=>!by&&F&&F.has(n)?F.load(n):old.load(FALL[n]||n);
V.speak=(w,t,d)=>{if(on){F.vo=d||0;F.speak(w,t)}};V.hush=()=>{if(on)F.hush()};V.live=()=>on;V.steady=x=>{if(on&&x)F.home('hold')};
V.ahead=l=>{if(F)for(const n of l)if(F.has(n))F.load(n).catch(()=>{})};
if(F){addEventListener('resize',()=>F.size());(function loop(n){requestAnimationFrame(loop);if(!on||document.hidden||document.body.classList.contains('in-war')||window.Film_manual)return F.last=n;F.reduce=V.reduce;F.frame(n)})(performance.now())}
window.FilmUnit=F;window.stageReady=true;dispatchEvent(new Event('stageready'));
