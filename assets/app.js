const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
if(localStorage.theme==='dark')document.body.classList.add('dark');
$('#darkBtn')?.addEventListener('click',()=>{document.body.classList.toggle('dark');localStorage.theme=document.body.classList.contains('dark')?'dark':'light'});
$('#menuBtn')?.addEventListener('click',()=>document.querySelector('nav').classList.toggle('open'));
let saved=JSON.parse(localStorage.savedJobs||'[]');
function paintSave(){$$('[data-save]').forEach(b=>b.textContent=saved.includes(b.dataset.save)?'♥ Saved':'♡ Save')}
document.addEventListener('click',e=>{let b=e.target.closest('[data-save]');if(!b)return;let s=b.dataset.save;saved=saved.includes(s)?saved.filter(x=>x!==s):[...saved,s];localStorage.savedJobs=JSON.stringify(saved);paintSave();filter()});
function filter(){let grid=$('#jobGrid');if(!grid)return;let q=($('#q')?.value||'').toLowerCase(),cat=$('#fCat')?.value,prov=$('#fProv')?.value,edu=$('#fEdu')?.value,scale=$('#fScale')?.value,soon=$('#fSoon')?.checked,onlySaved=$('#fSaved')?.checked;let cards=$$('#jobGrid .card');let shown=0;cards.forEach(c=>{let ok=(!q||c.dataset.search.includes(q))&&(!cat||c.dataset.cat===cat)&&(!prov||c.dataset.prov===prov)&&(!edu||c.dataset.edu===edu)&&(!scale||c.dataset.scale===scale)&&(!soon||+c.dataset.days<=7)&&(!onlySaved||saved.includes(c.querySelector('[data-save]')?.dataset.save));c.style.display=ok?'':'none';if(ok)shown++});let sort=$('#sort')?.value;cards.sort((a,b)=>sort==='new'?b.dataset.posted.localeCompare(a.dataset.posted):sort==='posts'?0:+a.dataset.days-+b.dataset.days).forEach(c=>grid.appendChild(c));$('#count').textContent=shown+' jobs mili';$('#empty').hidden=shown>0}
['q','fCat','fProv','fEdu','fScale','fSoon','fSaved','sort'].forEach(id=>document.getElementById(id)?.addEventListener('input',filter));paintSave();filter();
if('serviceWorker' in navigator)navigator.serviceWorker.register('/sw.js').catch(()=>{});
