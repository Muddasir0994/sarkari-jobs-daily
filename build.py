#!/usr/bin/env python3
import json, pathlib, html, datetime
ROOT=pathlib.Path(__file__).parent
BASE="https://sarkarijobsdaily.live"
jobs=json.loads((ROOT/"jobs.json").read_text())
# add fields defaults
for j in jobs:
 j.setdefault("posted","2026-12-19"); j.setdefault("city",j.get("location","Pakistan")); j.setdefault("province",j.get("location","Pakistan")); j.setdefault("salary","As per govt scale"); j.setdefault("featured",j.get("posts",0)>=60)
cats=sorted(set(j["category"] for j in jobs))
def esc(s): return html.escape(str(s))
def initials(o): return "".join(w[0] for w in o.replace("/"," ").split()[:2]).upper()
def days(j):
 try: return (datetime.date.fromisoformat(j["lastDate"])-datetime.date(2026,12,19)).days
 except: return 999
def badge(j):
 d=days(j)
 if d<0: return '<span class="badge closed">Closed</span>'
 if d<=5: return f'<span class="badge urgent">{d} din baqi</span>'
 if d<=15: return f'<span class="badge soon">{d} din baqi</span>'
 return f'<span class="badge">{j["lastDate"]}</span>'
NAV='''<header class="top"><div class="wrap nav"><a class="brand" href="/"><img src="/logo.svg" alt="Sarkari Jobs Daily logo" width="42" height="42"><span>Sarkari Jobs <b>Daily</b></span></a><nav><a href="/">Jobs</a><a href="/categories.html">Categories</a><a href="/results.html">Results</a><a href="/roll-number-slip.html">Roll No Slip</a><a href="/past-papers.html">Past Papers</a><a href="/about.html">About</a></nav><button id="darkBtn" aria-label="Dark mode">🌙</button><button id="menuBtn" aria-label="Menu">☰</button></div></header>'''
FOOT='''<footer><div class="wrap foot"><div><b>Sarkari Jobs Daily</b><p>Rozana sarkari nokriyan, results aur roll number slips. Ye official website nahi, apply hamesha official link se karein.</p></div><div><a href="/categories.html">Categories</a><a href="/results.html">Results</a><a href="/date-sheet.html">Date Sheet</a><a href="/syllabus.html">Syllabus</a></div><div><a href="/about.html">About</a><a href="/contact.html">Contact</a><a href="/privacy.html">Privacy</a><a href="/disclaimer.html">Disclaimer</a></div></div><p class="copy">© 2026 Sarkari Jobs Daily</p></footer><script src="/assets/app.js" defer></script>'''
def page(title,desc,body,path="/",schema=""):
 return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{esc(title)}</title><meta name="description" content="{esc(desc)}"><link rel="canonical" href="{BASE}{path}"><meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:type" content="website"><meta property="og:image" content="{BASE}/og.svg"><link rel="icon" href="/logo.svg"><link rel="manifest" href="/manifest.webmanifest"><link rel="stylesheet" href="/assets/style.css">{schema}</head><body>{NAV}<main>{body}</main>{FOOT}</body></html>'''
def card(j):
 return f'''<article class="card" data-cat="{esc(j['category'])}" data-city="{esc(j['city'])}" data-prov="{esc(j['province'])}" data-edu="{esc(j['education'])}" data-scale="{esc(j['scale'])}" data-days="{days(j)}" data-posted="{j['posted']}" data-search="{esc((j['title']+' '+j['org']+' '+j['category']+' '+j['location']).lower())}"><div class="cardtop"><div class="avatar">{initials(j['org'])}</div><div><span class="cat">{esc(j['category'])}</span>{badge(j)}</div><button class="save" data-save="{j['slug']}" aria-label="Save job">♡</button></div><h3><a href="/job/{j['slug']}.html">{esc(j['title'])}</a></h3><p class="org">{esc(j['org'])}</p><ul class="meta"><li>📍 {esc(j['location'])}</li><li>🎓 {esc(j['education'])}</li><li>💼 {esc(j['scale'])} · {esc(j['salary'])}</li><li>👥 {j['posts'] or 'Multiple'} posts</li><li>📅 Last date: {j['lastDate']}</li></ul><div class="actions"><a class="btn" href="/job/{j['slug']}.html">Details</a><a class="btn wa" target="_blank" rel="noopener" href="https://wa.me/?text={esc(j['title'])}%20{BASE}/job/{j['slug']}.html">WhatsApp Share</a></div></article>'''
total_posts=sum(j['posts'] for j in jobs)
closing=[j for j in jobs if 0<=days(j)<=7]
featured=[j for j in jobs if j.get('featured')][:6]
cat_icons={"PPSC":"🏛️","FPSC":"🇵🇰","Punjab Police":"👮","Army":"🎖️","Bank":"🏦","Health":"🏥","Education":"🎓","WAPDA":"⚡","Rescue 1122":"🚑","National Job Portal":"💼","Railways":"🚆","IT":"💻","Engineering":"⚙️","Judiciary":"⚖️"}
cat_html="".join(f'<a class="catcard" href="/category/{c.lower().replace(" ","-")}.html"><span>{cat_icons.get(c,"💼")}</span><b>{esc(c)}</b><small>{sum(1 for j in jobs if j["category"]==c)} jobs</small></a>' for c in cats)
options=lambda vals: "".join(f'<option>{esc(v)}</option>' for v in sorted(set(vals)))
body=f'''
<section class="hero"><div class="wrap"><p class="urdu">روزانہ سرکاری نوکریاں، نتائج اور رول نمبر سلپس</p><h1>Latest Sarkari Jobs in Pakistan</h1><p>PPSC, FPSC, Police, Army, Bank, Health aur Education jobs rozana update. Official apply link ke sath.</p>
<form class="search" onsubmit="return false"><input id="q" type="search" placeholder="Job, department ya city search karein..." aria-label="Search jobs"><button>Search</button></form>
<div class="stats"><div><b>{len(jobs)}</b><span>Active listings</span></div><div><b>{total_posts}+</b><span>Total posts</span></div><div><b>{len(cats)}</b><span>Categories</span></div><div><b>{len(closing)}</b><span>Closing soon</span></div></div></div></section>
<section class="wrap"><h2>Categories</h2><div class="cats">{cat_html}</div></section>
<section class="wrap"><h2>🔥 Closing Soon</h2><div class="grid">{''.join(card(j) for j in sorted(closing,key=days)[:6]) or '<p>Abhi koi job closing soon nahi.</p>'}</div></section>
<section class="wrap" id="jobs"><h2>Featured Jobs</h2><div class="grid">{''.join(card(j) for j in featured)}</div></section>
<section class="wrap"><h2>All Latest Jobs</h2>
<div class="filters"><select id="fCat"><option value="">All Categories</option>{options(cats)}</select><select id="fProv"><option value="">All Provinces</option>{options([j['province'] for j in jobs])}</select><select id="fEdu"><option value="">Education</option>{options([j['education'] for j in jobs])}</select><select id="fScale"><option value="">Scale</option>{options([j['scale'] for j in jobs])}</select><label><input type="checkbox" id="fSoon"> Closing soon</label><label><input type="checkbox" id="fSaved"> Saved only</label><select id="sort"><option value="date">Sort: Last date</option><option value="new">Sort: Newest</option><option value="posts">Sort: Most posts</option></select></div>
<p id="count"></p><div class="grid" id="jobGrid">{''.join(card(j) for j in sorted(jobs,key=days))}</div><p id="empty" hidden>Koi job nahi mili, filter change karein.</p></section>
<section class="wrap faq"><h2>FAQs</h2><details><summary>Sarkari job apply kaise karein?</summary><p>Job detail page par official apply button hai, wahi se apply karein. Fee sirf official challan se dein.</p></details><details><summary>Kya ye official website hai?</summary><p>Nahi, ye information website hai. Final tasdeeq official advertisement se karein.</p></details><details><summary>Rozana updates kaise milen gi?</summary><p>Site bookmark karein aur WhatsApp share se doston ko bhejein.</p></details></section>
'''
schema='<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@type":"WebSite","name":"Sarkari Jobs Daily","url":BASE,"potentialAction":{"@type":"SearchAction","target":BASE+"/?q={query}","query-input":"required name=query"}})+'</script>'
(ROOT/"index.html").write_text(page("Sarkari Jobs Daily, Latest Government Jobs in Pakistan 2026","Daily sarkari jobs Pakistan: PPSC, FPSC, Police, Army, Bank, Health, Education. Official apply links, last dates, results.",body,"/",schema))
# job pages
(ROOT/"job").mkdir(exist_ok=True)
for j in jobs:
 related=[x for x in jobs if x["category"]==j["category"] and x["slug"]!=j["slug"]][:3]
 jschema='<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@type":"JobPosting","title":j["title"],"description":j["desc"],"datePosted":j["posted"],"validThrough":j["lastDate"],"employmentType":"FULL_TIME","hiringOrganization":{"@type":"Organization","name":j["org"]},"jobLocation":{"@type":"Place","address":{"@type":"PostalAddress","addressLocality":j["location"],"addressCountry":"PK"}}})+'</script>'
 b=f'''<section class="wrap detail"><a href="/">← All Jobs</a><div class="detailhead"><div class="avatar big">{initials(j['org'])}</div><div><span class="cat">{esc(j['category'])}</span>{badge(j)}<h1>{esc(j['title'])}</h1><p>{esc(j['org'])}</p></div></div>
 <table class="table"><tr><th>Organization</th><td>{esc(j['org'])}</td></tr><tr><th>Total Posts</th><td>{j['posts'] or 'Multiple'}</td></tr><tr><th>Scale / Salary</th><td>{esc(j['scale'])} · {esc(j['salary'])}</td></tr><tr><th>Location</th><td>{esc(j['location'])}</td></tr><tr><th>Education</th><td>{esc(j['education'])}</td></tr><tr><th>Posted</th><td>{j['posted']}</td></tr><tr><th>Last Date</th><td><b>{j['lastDate']}</b> ({days(j)} din baqi)</td></tr></table>
 <h2>Overview</h2><p>{esc(j['desc'])}</p><h2>Eligibility</h2><ul><li>Education: {esc(j['education'])}</li><li>Domicile/location: {esc(j['location'])}, advertisement ke mutabiq</li><li>Age limit aur quota official advertisement mein check karein</li></ul>
 <h2>Vacancies</h2><p>{j['posts'] or 'Multiple'} posts. Post-wise breakdown official advertisement mein hai.</p>
 <h2>How to Apply</h2><ol><li>Official link kholein</li><li>Account banayein / login karein</li><li>Form sahi maloomat se bharein</li><li>Fee challan official tareeqay se jama karein agar laagu ho</li><li>Last date {j['lastDate']} se pehle submit kar ke slip save karein</li></ol>
 <div class="actions"><a class="btn big" target="_blank" rel="noopener" href="{j['apply']}">Official Apply Online</a><a class="btn wa" target="_blank" rel="noopener" href="https://wa.me/?text={esc(j['title'])}%20{BASE}/job/{j['slug']}.html">WhatsApp Share</a><button class="save btn" data-save="{j['slug']}">♡ Save</button></div>
 <p class="note">Note: Ye information hai, official advertisement lazmi parhein. Kisi ko job ke liye paisay na dein.</p>
 <h2>Related Jobs</h2><div class="grid">{''.join(card(x) for x in related)}</div></section>'''
 (ROOT/"job"/f"{j['slug']}.html").write_text(page(j["title"]+" | Sarkari Jobs Daily",j["desc"],b,f"/job/{j['slug']}.html",jschema))
# category pages
(ROOT/"category").mkdir(exist_ok=True)
for c in cats:
 slug=c.lower().replace(" ","-"); lst=[j for j in jobs if j["category"]==c]
 b=f'<section class="wrap"><h1>{cat_icons.get(c,"")} {esc(c)} Jobs</h1><p>{len(lst)} latest listings, official apply links ke sath.</p><div class="grid">{"".join(card(j) for j in lst)}</div></section>'
 (ROOT/"category"/f"{slug}.html").write_text(page(f"{c} Jobs Pakistan | Sarkari Jobs Daily",f"Latest {c} jobs in Pakistan with last dates and official apply links.",b,f"/category/{slug}.html"))
b=f'<section class="wrap"><h1>Job Categories</h1><div class="cats">{cat_html}</div></section>'
(ROOT/"categories.html").write_text(page("Job Categories | Sarkari Jobs Daily","Browse sarkari jobs by category.",b,"/categories.html"))
sections={
"results.html":("Results","Board, PPSC, FPSC, NTS aur university results ke official links.",[("PPSC Results","https://www.ppsc.gop.pk"),("FPSC Results","https://www.fpsc.gov.pk"),("NTS Results","https://www.nts.org.pk"),("BISE Lahore","https://www.biselahore.com"),("BISE Sahiwal","https://bisesahiwal.edu.pk")]),
"roll-number-slip.html":("Roll Number Slip","Test aur exam roll number slips official portal se download karein.",[("PPSC Roll No Slip","https://www.ppsc.gop.pk"),("FPSC Admission Certificate","https://www.fpsc.gov.pk"),("NTS Roll No Slip","https://www.nts.org.pk"),("ETEA Roll No Slip","https://etea.edu.pk")]),
"date-sheet.html":("Date Sheet","Board aur university date sheets official websites par.",[("BISE Lahore Date Sheet","https://www.biselahore.com"),("BISE Sahiwal","https://bisesahiwal.edu.pk"),("Punjab Boards","https://www.pbcc.edu.pk")]),
"past-papers.html":("Past Papers","PPSC, FPSC aur board past papers ki tayyari guide.",[("PPSC Past Papers","https://www.ppsc.gop.pk"),("FPSC Past Papers","https://www.fpsc.gov.pk")]),
"syllabus.html":("Syllabus","Test syllabus aur pattern official advertisement ke mutabiq check karein.",[("PPSC Syllabus","https://www.ppsc.gop.pk"),("FPSC Syllabus","https://www.fpsc.gov.pk"),("NTS Syllabus","https://www.nts.org.pk")]),
}
for fn,(t,d,links) in sections.items():
 b=f'<section class="wrap"><h1>{t}</h1><p>{d}</p><div class="grid">'+"".join(f'<article class="card"><h3>{n}</h3><p>Official website se check karein.</p><a class="btn" target="_blank" rel="noopener" href="{u}">Official Link</a></article>' for n,u in links)+'</div></section>'
 (ROOT/fn).write_text(page(f"{t} | Sarkari Jobs Daily",d,b,"/"+fn))
# sitemap feed
urls=["/","/categories.html"]+[f"/category/{c.lower().replace(' ','-')}.html" for c in cats]+[f"/job/{j['slug']}.html" for j in jobs]+["/"+k for k in sections]+["/about.html","/contact.html","/privacy.html","/disclaimer.html"]
(ROOT/"sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{BASE}{u}</loc><lastmod>2026-12-19</lastmod></url>' for u in urls)+'</urlset>')
items=''.join(f'<item><title>{esc(j["title"])}</title><link>{BASE}/job/{j["slug"]}.html</link><guid>{BASE}/job/{j["slug"]}.html</guid></item>' for j in jobs[:30])
(ROOT/"feed.xml").write_text(f'<?xml version="1.0"?><rss version="2.0"><channel><title>Sarkari Jobs Daily</title><link>{BASE}</link><description>Latest sarkari jobs</description>{items}</channel></rss>')
print(len(jobs),"jobs",len(cats),"cats",len(urls),"urls")
