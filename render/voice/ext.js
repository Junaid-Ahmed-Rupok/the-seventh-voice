const fs=require('fs');const D='/home/claude/the-seventh-voice/js/';global.window=global;require(D+'story.js');
const out=[],seen=new Set;const h=(w,t)=>{let x=0x811c9dc5;const s=w+'|'+t;for(let i=0;i<s.length;i++){x^=s.charCodeAt(i);x=Math.imul(x,0x01000193)>>>0}return x.toString(36)};
const add=(w,t,ctx)=>{const k=h(w,t);if(seen.has(k))return;seen.add(k);out.push({k,w,t,ctx})};
const q=t=>{const m=t.match(/^"(.*)"$/s);return m?m[1]:null};
(function f(o,ch){if(Array.isArray(o))return o.forEach(x=>f(x,ch));if(!o||typeof o!=='object')return;if(o.n)add('n',o.n,ch);if(o.s)add(o.s,o.t,ch);if(o.c)for(const c of o.c){const z=q(c.t);if(z&&!(c.r||[]).some(x=>x.s==='junaid'&&x.t.includes(z.slice(0,12))))add('junaid',z,ch);f(c.r,ch)}if(o.look)for(const l of o.look)l.d.forEach(d=>add('n',d,ch));if(o.watch){add('sys',o.intro,ch);add('sys',o.a,ch)}f(o.then,ch);f(o.else,ch)}).call(0,Object.values(STORY));
add('n','One of the seven marks goes dark. It feels less like learning something than like closing a door.');add('n','I turn my wrist over. Not knowing is heavier than I expected. It is also warmer.');
const m=fs.readFileSync(D+'war-missions.js','utf8');for(const x of m.matchAll(/g\.say\('([^']+)','((?:[^'\\]|\\.)*)'/g))add('b:'+x[1],JSON.parse('"'+x[2].replace(/"/g,'\\"')+'"'),'battle');
fs.writeFileSync('lines.json',JSON.stringify(out,null,0));const c={};out.forEach(o=>c[o.w]=(c[o.w]||0)+1);console.log(out.length,out.reduce((a,o)=>a+o.t.length,0),c);out.filter(o=>/[\u0400-\u09ff]/.test(o.t)||/kills/.test(o.t)).forEach(o=>console.log(o.k,o.w,o.t));
