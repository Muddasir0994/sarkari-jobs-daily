const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
// PPSC style menu: desktop dropdown, mobile accordion, smooth open/close
(function(){
 var nav=document.getElementById('mainNav'),btn=document.getElementById('menuBtn');
 if(!nav)return;
 var drops=[...nav.querySelectorAll('.hasdrop')];
 function setDrop(d,on){d.classList.toggle('open',on);d.querySelector('.navdropbtn')?.setAttribute('aria-expanded',on?'true':'false')}
 function closeDrops(except){drops.forEach(d=>{if(d!==except)setDrop(d,false)})}
 btn?.addEventListener('click',function(){
  var open=nav.classList.toggle('open');
  btn.setAttribute('aria-expanded',open?'true':'false');
  var lab=btn.querySelector('.menu-label');if(lab)lab.textContent=open?'Close':'Menu';
  if(!open)closeDrops();
 });
 drops.forEach(function(d){
  d.querySelector('.navdropbtn')?.addEventListener('click',function(e){
   e.stopPropagation();
   var willOpen=!d.classList.contains('open');
   closeDrops(d);setDrop(d,willOpen);if(!willOpen)this.blur();
  });
 });
 document.addEventListener('click',function(e){
  if(window.innerWidth>1024&&!e.target.closest('#mainNav'))closeDrops();
 });
 document.addEventListener('keydown',function(e){
  if(e.key==='Escape'){closeDrops();if(nav.classList.contains('open'))btn?.click()}
 });
 window.addEventListener('resize',function(){
  if(window.innerWidth>1024){nav.classList.remove('open');btn?.setAttribute('aria-expanded','false');
   var lab=btn?.querySelector('.menu-label');if(lab)lab.textContent='Menu'}
 });
 // active page highlight, parent group bhi rang jata hai
 var path=location.pathname.replace(/\/index\.html$/,'/');
 nav.querySelectorAll('a[href]').forEach(function(a){
  var h=a.getAttribute('href');
  if(h===path||(path!=='/'&&h!=='/'&&path.startsWith(h.replace(/\.html$/,'')))){
   a.classList.add('active');
   a.closest('.hasdrop')?.querySelector('.navdropbtn')?.classList.add('active');
  }
 });
})();
let saved=JSON.parse(localStorage.savedJobs||'[]');
function paintSave(){$$('[data-save]').forEach(b=>b.textContent=saved.includes(b.dataset.save)?'Saved':'Save')}
document.addEventListener('click',e=>{let b=e.target.closest('[data-save]');if(!b)return;let s=b.dataset.save;saved=saved.includes(s)?saved.filter(x=>x!==s):[...saved,s];localStorage.savedJobs=JSON.stringify(saved);paintSave();filter()});
function filter(){let grid=$('#jobGrid');if(!grid)return;let q=($('#q')?.value||'').toLowerCase(),cat=$('#fCat')?.value,prov=$('#fProv')?.value,edu=$('#fEdu')?.value,scale=$('#fScale')?.value,soon=$('#fSoon')?.checked,onlySaved=$('#fSaved')?.checked;let cards=$$('#jobGrid .card');let shown=0;cards.forEach(c=>{let ok=(!q||c.dataset.search.includes(q))&&(!cat||c.dataset.cat===cat)&&(!prov||c.dataset.prov===prov)&&(!edu||c.dataset.edu===edu)&&(!scale||c.dataset.scale===scale)&&(!soon||+c.dataset.days<=7)&&(!onlySaved||saved.includes(c.querySelector('[data-save]')?.dataset.save));c.style.display=ok?'':'none';if(ok)shown++});let sort=$('#sort')?.value;cards.sort((a,b)=>sort==='new'?b.dataset.posted.localeCompare(a.dataset.posted):sort==='posts'?0:+a.dataset.days-+b.dataset.days).forEach(c=>grid.appendChild(c));$('#count').textContent=shown+' jobs mili';$('#empty').hidden=shown>0}
['q','fCat','fProv','fEdu','fScale','fSoon','fSaved','sort'].forEach(id=>document.getElementById(id)?.addEventListener('input',filter));paintSave();filter();
if('serviceWorker' in navigator)navigator.serviceWorker.register('/sw.js').catch(()=>{});
// Urdu toggle
const urduMap={};document.querySelectorAll('[data-ur]').forEach(e=>urduMap[e.textContent]=e.dataset.ur);
function setUrdu(on){document.body.classList.toggle('urdu-mode',on);document.querySelectorAll('[data-ur]').forEach(e=>{if(!e.dataset.en)e.dataset.en=e.textContent;e.textContent=on?e.dataset.ur:e.dataset.en;if(on){e.setAttribute('lang','ur');e.setAttribute('dir','rtl')}else{e.removeAttribute('lang');e.removeAttribute('dir')}});let b=document.getElementById('urduBtn');if(b){b.textContent=on?'English':'اردو';b.setAttribute('aria-pressed',on);if(on){b.removeAttribute('lang');b.removeAttribute('dir')}else{b.setAttribute('lang','ur');b.setAttribute('dir','rtl')}}try{localStorage.urduMode=on?'1':'0'}catch(e){}}
document.getElementById('urduBtn')?.addEventListener('click',function(){setUrdu(!document.body.classList.contains('urdu-mode'))});
try{if(localStorage.urduMode==='1')setUrdu(true)}catch(e){}
// list view
document.getElementById('viewBtn')?.addEventListener('click',function(){let g=document.getElementById('jobGrid');g.classList.toggle('compact');this.textContent=g.classList.contains('compact')?'Full View':'Compact View'});
// city filter hook into existing filter via search override
document.getElementById('fCity')?.addEventListener('input',function(){let v=this.value;document.querySelectorAll('#jobGrid .card').forEach(c=>{if(v&&c.dataset.city!==v)c.style.display='none'});let n=[...document.querySelectorAll('#jobGrid .card')].filter(c=>c.style.display!=='none').length;let el=document.getElementById('count');if(el)el.textContent=n+' jobs mili'});
// subscribe local + mailto
document.getElementById('subForm')?.addEventListener('submit',function(e){e.preventDefault();let em=document.getElementById('subEmail').value;localStorage.jobAlertEmail=em;document.getElementById('subMsg').textContent='Shukriya, alerts ke liye email save ho gaya: '+em;location.href='mailto:hameedmuddasir0786@gmail.com?subject=Job Alerts Subscribe&body='+encodeURIComponent(em)});
// notifications
document.getElementById('notifyBtn')?.addEventListener('click',async function(){if(!('Notification' in window)){alert('Browser notifications support nahi karta');return}let p=await Notification.requestPermission();if(p==='granted'){new Notification('Sarkari Jobs Daily',{body:'Job alerts on ho gaye, rozana nayi jobs check karein.'});this.textContent='Notifications On Ho Gaye'}else alert('Notification permission nahi mili')});
// banner canvas
(function(){let c=document.getElementById('adBanner');if(!c||!window.JOB)return;let x=c.getContext('2d');x.fillStyle='#ffffff';x.fillRect(0,0,1200,420);x.strokeStyle='#0b6b3a';x.lineWidth=10;x.strokeRect(5,5,1190,410);x.fillStyle='#0b6b3a';x.fillRect(0,360,1200,60);x.fillStyle='#123d24';x.font='bold 34px Arial';x.fillText('Sarkari Jobs Daily',50,70);x.font='bold 52px Arial';let words=JOB.title.split(' '),line='',y=150;words.forEach(w=>{if((line+' '+w).length>34){x.fillText(line,50,y);y+=62;line=w}else line=line?line+' '+w:w});x.fillText(line,50,y);x.font='32px Arial';x.fillText(JOB.org,50,y+58);x.fillStyle='#ffffff';x.font='bold 30px Arial';x.fillText('Last Date: '+JOB.last+'   ·   sarkarijobsdaily.live',50,400);
document.getElementById('dlBanner')?.addEventListener('click',()=>{let a=document.createElement('a');a.download='job-banner.png';a.href=c.toDataURL('image/png');a.click()});
document.getElementById('shareBanner')?.addEventListener('click',async()=>{c.toBlob(async b=>{let f=new File([b],'job-banner.png',{type:'image/png'});if(navigator.canShare&&navigator.canShare({files:[f]}))await navigator.share({files:[f],title:JOB.title});else alert('Share support nahi, banner download kar ke WhatsApp par bhejein')})});})();
// age calculator
document.getElementById('ageBtn')?.addEventListener('click',()=>{let d=new Date(document.getElementById('dob').value),o=new Date(document.getElementById('onDate').value);if(isNaN(d)||isNaN(o)){alert('Date select karein');return}let y=o.getFullYear()-d.getFullYear(),m=o.getMonth()-d.getMonth(),dd=o.getDate()-d.getDate();if(dd<0){m--;dd+=30}if(m<0){y--;m+=12}document.getElementById('ageOut').textContent=`Aap ki age: ${y} saal, ${m} mahine, ${dd} din`});
// eligibility
document.getElementById('eBtn')?.addEventListener('click',()=>{let edu=document.getElementById('eEdu').value,prov=document.getElementById('eProv').value,order=['Matric','Inter','Bachelor','Master'],lvl=order.indexOf(edu);let cat=document.getElementById('eCat')?.value||'',age=+document.getElementById('eAge').value;let hits=window.JOBS.filter(j=>order.indexOf(j.eduLevel)<=lvl&&(!prov||j.province===prov)&&(!cat||j.category===cat));document.getElementById('eOut').innerHTML='<p class="result">'+hits.length+' jobs aap ke liye match hui</p>'+hits.slice(0,30).map(j=>`<p> <a href="/job/${j.slug}.html">${j.title}</a> · ${j.city} · Last ${j.lastDate}</p>`).join('')});
// MCQ
(function(){let q=document.getElementById('quiz');if(!q)return;let QS=[["Pakistan ka capital kya hai?",["Karachi","Islamabad","Lahore","Quetta"],1],["2 + 2 x 3 = ?",["12","8","10","6"],1],["Choose correct: He ___ to school daily.",["go","goes","gone","going"],1],["Pakistan ki sab se bari province area mein?",["Punjab","Sindh","Balochistan","KPK"],2],["15% of 200 = ?",["20","25","30","35"],2],["Synonym of Rapid?",["Slow","Fast","Weak","Late"],1],["PPSC kis province ki commission hai?",["Sindh","Punjab","KPK","Balochistan"],1],["Square root of 144?",["11","12","13","14"],1],["Past tense of Teach?",["Teached","Taught","Teaching","Teaches"],1],["Pakistan ka qomi phool?",["Gulab","Chameli","Kanwal","Surajmukhi"],1]];
q.innerHTML=QS.map((x,i)=>`<div class="quizq"><b>Q${i+1}. ${x[0]}</b>${x[1].map((o,j)=>`<label><input type="radio" name="q${i}" value="${j}"> ${o}</label>`).join('')}</div>`).join('');
document.getElementById('quizBtn').addEventListener('click',()=>{let s=0;QS.forEach((x,i)=>{let v=document.querySelector(`input[name=q${i}]:checked`);if(v&&+v.value===x[2])s++});document.getElementById('quizOut').textContent=`Score: ${s} / ${QS.length} ${s>=8?'Bohat acha!':s>=5?'Acha, mazeed practice karein':'Practice jari rakhein'}`})})();
// CV maker
document.getElementById('cvBtn')?.addEventListener('click',()=>{let v=id=>document.getElementById(id).value;document.getElementById('cvOut').innerHTML=`<h2>${v('cvName')||'Your Name'}</h2><p><b>${v('cvTitle')}</b><br>${v('cvPhone')} · ${v('cvEmail')} · ${v('cvCity')}</p><h3>Education</h3><p>${v('cvEdu').replace(/\n/g,'<br>')}</p><h3>Experience</h3><p>${v('cvExp').replace(/\n/g,'<br>')}</p><h3>Skills</h3><p>${v('cvSkills')}</p><button class="btn" onclick="window.print()">Print / PDF Save</button>`});
// admin
document.getElementById('adminBtn')?.addEventListener('click',()=>{if(document.getElementById('adminPass').value==='sarkari-admin'){document.getElementById('adminGate').hidden=true;document.getElementById('adminForm').hidden=false}else alert('Ghalat password')});
document.getElementById('aGen')?.addEventListener('click',()=>{let v=id=>document.getElementById(id).value;let slug=v('aTitle').toLowerCase().replace(/[^a-z0-9]+/g,'-');document.getElementById('aOut').value=JSON.stringify({slug,title:v('aTitle'),org:v('aOrg'),category:v('aCat'),posts:+v('aPosts')||0,lastDate:v('aLast'),apply:v('aApply'),scale:"As per ad",location:v('aCity'),city:v('aCity'),province:"Punjab",education:"Bachelor",eduLevel:"Bachelor",source:"Official Portal",type:"Govt",desc:v('aDesc'),posted:"2026-12-19"},null,1)});
document.getElementById('aCopy')?.addEventListener('click',()=>{navigator.clipboard.writeText(document.getElementById('aOut').value);alert('Copy ho gaya')});

(function(){var q=new URLSearchParams(location.search).get('q');var inp=document.getElementById('q');if(q&&inp){inp.value=q;filter();document.getElementById('jobs')?.scrollIntoView()}
var top=document.getElementById('topQ');if(top&&inp){top.addEventListener('input',function(){inp.value=top.value;filter()})}})();
// Runtime expired system: static pages auto-expire after last date without rebuild
(function(){var t=new Date();var today=t.getFullYear()+'-'+String(t.getMonth()+1).padStart(2,'0')+'-'+String(t.getDate()).padStart(2,'0');
document.querySelectorAll('.card[data-last]').forEach(function(c){if(c.dataset.last<today&&!location.pathname.includes('expired-jobs')){c.style.display='none';c.classList.add('is-expired')}});
if(window.JOB&&JOB.last<today){var d=document.querySelector('.detail');if(d&&!document.querySelector('.expiredwarn')){var w=document.createElement('p');w.className='expiredwarn';w.innerHTML='<b>Expired Job:</b> Is job ki last date '+JOB.last+' guzar chuki hai. Apply na karein.';d.insertBefore(w,d.children[1]||null)}
document.querySelectorAll('.applyofficial').forEach(function(a){var s=document.createElement('span');s.className='btn big expiredbtn';s.textContent='Expired, Apply Band Hai';a.replaceWith(s)})}})();
// Personalized job alerts preference
(function(){var b=document.getElementById('alertSave');if(!b)return;try{var p=JSON.parse(localStorage.alertPref||'{}');if(p.cat)document.getElementById('alertCat').value=p.cat;if(p.city)document.getElementById('alertCity').value=p.city;if(p.edu)document.getElementById('alertEdu').value=p.edu}catch(e){}
b.addEventListener('click',function(){var p={cat:document.getElementById('alertCat').value,city:document.getElementById('alertCity').value,edu:document.getElementById('alertEdu').value};localStorage.alertPref=JSON.stringify(p);document.getElementById('alertMsg').textContent='Preference save ho gayi: '+[p.cat||'All Categories',p.city||'All Cities',p.edu||'All Qualification'].join(', ')+'. WhatsApp channel join karein taake alerts milen.'})})();
// Report incorrect job form -> email
document.getElementById('reportForm')?.addEventListener('submit',function(e){e.preventDefault();var body='Job: '+document.getElementById('rJob').value+'\nGhalti: '+document.getElementById('rWhat').value+'\nSahi maloomat: '+document.getElementById('rFix').value;location.href='mailto:hameedmuddasir0786@gmail.com?subject='+encodeURIComponent('Report Incorrect Job')+'&body='+encodeURIComponent(body)});
