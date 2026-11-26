(()=>{
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
/* header */
const hdr=$('[data-hdr]'),home=document.body.classList.contains('p-home');
const mbar=$('[data-mbar]'),hero=$('.hero');
function onScroll(){const y=scrollY;
 if(hdr&&home){const s=y>(innerHeight*.55);hdr.classList.toggle('solid',s);hdr.classList.toggle('over',!s)}
 if(mbar){const lim=hero?hero.offsetHeight*.7:240;mbar.classList.toggle('show',y>lim)}}
addEventListener('scroll',onScroll,{passive:true});onScroll();
/* live status, America/New_York */
const st=$('[data-status]');
function nyNow(){const p=new Intl.DateTimeFormat('en-US',{timeZone:'America/New_York',weekday:'short',hour:'numeric',minute:'numeric',hour12:false,year:'numeric',month:'2-digit',day:'2-digit'}).formatToParts(new Date());const o={};p.forEach(x=>o[x.type]=x.value);
 return{d:['Sun','Mon','Tue','Wed','Thu','Fri','Sat'].indexOf(o.weekday),m:(+o.hour%24)*60+ +o.minute,date:`${o.year}-${o.month}-${o.day}`}}
const W=d=>d===0?[[630,870],[1020,1260]]:[[1020,1320]];
const fmt=m=>{let h=Math.floor(m/60),mm=m%60,ap=h>=12?'PM':'AM';h=h%12||12;return h+(mm?':'+String(mm).padStart(2,'0'):'')+' '+ap};
const HOL={'2026-11-26':'Thanksgiving','2026-11-27':'Black Friday','2026-12-24':'Christmas Eve','2026-12-25':'Christmas Day','2026-12-31':"New Year's Eve",'2027-01-01':"New Year's Day"};
const n=nyNow();
if(st){const t=$('span',st);let cls='closed',txt='';
 if(HOL[n.date]){cls='unk';txt=`${HOL[n.date]}: hours may differ · call to confirm`}
 else{const w=W(n.d),cur=w.find(([a,b])=>n.m>=a&&n.m<b);
  if(cur){cls='open';txt=`Open now · until ${fmt(cur[1])}`}
  else{const nx=w.find(([a])=>n.m<a);
   if(nx)txt=`Closed now · opens ${fmt(nx[0])} today`;
   else{const d2=(n.d+1)%7;txt=`Closed now · opens ${['Sunday','Monday','Tuesday','Wednesday','Thursday','Friday','Saturday'][d2]} ${fmt(W(d2)[0][0])}`}}}
 st.classList.add(cls);t.textContent=txt}
$$('.hours tr[data-d]').forEach(r=>{if(+r.dataset.d===n.d)r.classList.add('today')});
/* reveals */
const rv=$$('.intro-h,.intro .lede,.creds li,.st-tx>*,.ex,.ex-ph,.pv-tx>*,.pv-ph,.rv,.rs-h,.rs-sub,.vs-tx>*,.vs-ph,.mn-sec,.mn-fmt>div');
if(!RM&&'IntersectionObserver'in window){rv.forEach(e=>e.classList.add('rv-up'));
 const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{rootMargin:'0px 0px -8% 0px'});
 rv.forEach(e=>io.observe(e));
 /* safety: anything in view at load or after a jump */
 setTimeout(()=>rv.forEach(e=>{const r=e.getBoundingClientRect();if(r.top<innerHeight)e.classList.add('in')}),1500)}
/* signature: waterline wake + gentle rise */
const disp=$('[data-disp]'),tide=$('.tide');
if(disp&&tide&&!RM){let last=scrollY,wake=0,raf=0;const base=10;
 function tick(){wake*=.93;disp.setAttribute('scale',(base+wake).toFixed(1));
  const y=Math.min(scrollY,innerHeight);tide.style.setProperty('--rise',(-y*.18).toFixed(1)+'px');
  if(wake>.3||Math.abs(scrollY-last)>0){raf=requestAnimationFrame(tick)}else{raf=0}last=scrollY}
 addEventListener('scroll',()=>{const v=Math.abs(scrollY-last);if(scrollY<innerHeight*1.2)wake=Math.min(34,wake+v*.3);if(!raf)raf=requestAnimationFrame(tick)},{passive:true})}
/* menu chips */
const chips=$$('.chip');
chips.forEach(c=>c.addEventListener('click',()=>{const f=c.dataset.f;
 chips.forEach(x=>{const on=x===c;x.classList.toggle('on',on);x.setAttribute('aria-pressed',on)});
 $$('.mn-sec').forEach(s=>{s.classList.toggle('off',f!=='all'&&s.dataset.k!==f);s.classList.add('in')})}));
/* Resy: open Resy's own booking modal when its script is ready; otherwise the plain resy.com link works */
document.addEventListener('click',e=>{const a=e.target.closest&&e.target.closest('a[data-resy]');if(!a||e.metaKey||e.ctrlKey||e.shiftKey)return;
 const R=window.resyWidget;if(!R||!R.openModal||innerWidth<700)return;
 try{const o=R.config?R.config({venueId:5795,apiKey:"uyx2gh3ZGSVNLavpGKkut7pcEuJO9aIS"}):{venueId:5795,apiKey:"uyx2gh3ZGSVNLavpGKkut7pcEuJO9aIS"};e.preventDefault();R.openModal(o)}catch(err){}});
/* demo pill */
const demo=$('.demo');
if(demo){try{if(sessionStorage.getItem('m32demo'))demo.hidden=true}catch(e){}
 $('button',demo).addEventListener('click',()=>{demo.hidden=true;try{sessionStorage.setItem('m32demo',1)}catch(e){}})}
})();
