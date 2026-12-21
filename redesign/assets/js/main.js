(()=>{
const d=document,b=d.body,rm=matchMedia('(prefers-reduced-motion:reduce)').matches;
const hd=d.querySelector('.hd'),bar=d.querySelector('.bar'),par=d.querySelector('[data-par]');
let tk=false;
const on=()=>{const y=scrollY,h=d.documentElement.scrollHeight-innerHeight;
hd.classList.toggle('sc',y>30);if(bar)bar.style.transform='scaleX('+(h>0?y/h:0)+')';
if(par&&!rm&&y<innerHeight*1.3)par.style.transform='translate3d(0,'+y*.22+'px,0)';tk=false};
addEventListener('scroll',()=>{if(!tk){tk=true;requestAnimationFrame(on)}},{passive:true});on();
/* mobile nav */
const bg=d.querySelector('.burger'),nv=d.querySelector('.nav');
const tog=o=>{nv.classList.toggle('open',o);bg.setAttribute('aria-expanded',o);b.classList.toggle('nolock',o)};
bg.addEventListener('click',()=>tog(!nv.classList.contains('open')));
d.addEventListener('keydown',e=>{if(e.key==='Escape')tog(false)});
nv.querySelectorAll('a').forEach(a=>a.addEventListener('click',()=>tog(false)));
addEventListener('resize',()=>{if(innerWidth>960)tog(false)});
/* scroll reveal (class removed afterwards so hover effects stay intact) */
d.querySelectorAll('.stg').forEach(g=>[...g.children].forEach((c,i)=>{c.classList.add('rv');c.style.setProperty('--d',(i%4)*.1+'s')}));
const io=new IntersectionObserver(es=>es.forEach(e=>{if(!e.isIntersecting)return;const t=e.target;io.unobserve(t);t.classList.add('in');
setTimeout(()=>{t.classList.remove('rv','in');t.style.removeProperty('--d')},1700)}),{threshold:.1,rootMargin:'0px 0px -5% 0px'});
d.querySelectorAll('.rv').forEach(el=>io.observe(el));
/* counters */
const co=new IntersectionObserver(es=>es.forEach(e=>{if(!e.isIntersecting)return;co.unobserve(e.target);
const el=e.target,to=+el.dataset.count,dec=+(el.dataset.dec||0),s=el.dataset.suf||'';
if(rm){el.textContent=to.toFixed(dec)+s;return}
const t0=performance.now();(function f(t){const p=Math.min((t-t0)/1600,1);el.textContent=(to*(1-Math.pow(1-p,3))).toFixed(dec)+s;if(p<1)requestAnimationFrame(f)})(t0)}),{threshold:.6});
d.querySelectorAll('[data-count]').forEach(el=>co.observe(el));
/* page transitions */
d.addEventListener('click',e=>{const a=e.target.closest('a');
if(!a||e.defaultPrevented||e.metaKey||e.ctrlKey||e.shiftKey||a.target||a.hasAttribute('download'))return;
const u=new URL(a.href,location.href);if(u.origin!==location.origin||(u.pathname===location.pathname&&u.hash))return;
e.preventDefault();b.classList.add('leaving');setTimeout(()=>{location.href=u.href},320)});
addEventListener('pageshow',e=>{if(e.persisted)b.classList.remove('leaving')});
/* portfolio filter */
const ch=d.querySelectorAll('.chip');
ch.forEach(c=>c.addEventListener('click',()=>{ch.forEach(x=>x.classList.remove('on'));c.classList.add('on');
d.querySelectorAll('[data-cat]').forEach(i=>{const s=c.dataset.f==='all'||i.dataset.cat===c.dataset.f;i.hidden=!s;
if(s){i.style.animation='none';void i.offsetWidth;i.style.animation='up .7s var(--ease) both'}})}));
/* WhatsApp enquiry form */
const fm=d.getElementById('wa-form');
if(fm)fm.addEventListener('submit',e=>{e.preventDefault();const g=n=>fm.elements[n].value.trim();
const t='Hello Angel Eyes! I am '+g('name')+'.\nEvent: '+g('type')+'\nDate: '+(g('date')||'Not decided')+'\nPhone: '+g('phone')+'\n'+g('msg');
window.open('https://wa.me/'+b.dataset.wa+'?text='+encodeURIComponent(t),'_blank','noopener')});
})();
