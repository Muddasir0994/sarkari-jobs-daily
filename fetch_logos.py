#!/usr/bin/env python3
"""Download organization logos from their official domains (favicon / apple-touch-icon / homepage icon link).
Nominative use: small identification logos on job cards. Fallback = initials avatar in build.py."""
import json, pathlib, re, io, urllib.request, urllib.error
from urllib.parse import urljoin, urlparse
ROOT=pathlib.Path(__file__).parent; OUT=ROOT/"assets"/"logos"; OUT.mkdir(parents=True,exist_ok=True)
UA={"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/124 Safari/537.36"}

# org -> official domain (None = generic, use initials fallback)
DOMAINS={
"Punjab Public Service Commission":"ppsc.gop.pk","PPSC / Home Department":"ppsc.gop.pk",
"PPSC / Board of Revenue, DC Offices":"ppsc.gop.pk","PPSC / Specialized Healthcare":"ppsc.gop.pk",
"PPSC Agriculture Department":"ppsc.gop.pk","PPSC Crop Reporting Service":"ppsc.gop.pk",
"Emergency Services Punjab":"rescue.gov.pk","Pakistan Navy":"joinpaknavy.gov.pk",
"AJK Government / NTS":"nts.org.pk","National Testing Service":"nts.org.pk",
"Sindh Public Service Commission":"spsc.gov.pk","Khyber Pakhtunkhwa Police":"kppolice.gov.pk",
"Pakistan Army":"joinpakarmy.gov.pk","Punjab Municipal Development Fund Company":"pmdfc.org.pk",
"EP&CCD Punjab":"epd.punjab.gov.pk","Government of Pakistan":"pakistan.gov.pk",
"Federal Public Service Commission":"fpsc.gov.pk","Punjab Police":"punjabpolice.gov.pk",
"WAPDA":"wapda.gov.pk","State Bank and Commercial Banks":"sbp.org.pk",
"Punjab Public Private Partnership Authority":"pppa.punjab.gov.pk",
"Pakistan Kidney and Liver Institute":"pkli.org.pk",
"Health and Population Department Punjab":"pshealthpunjab.gov.pk",
"Health Department Punjab":"health.punjab.gov.pk",
"Peshawar Electric Supply Company":"pesco.gov.pk","Ministry of Railways":"railways.gov.pk",
"Pakistan Railways Land Management":"railways.gov.pk",
"National University of Modern Languages":"numl.edu.pk","P and D Board Punjab":"pndpunjab.gov.pk",
"Punjab Higher Education Department":"hed.punjab.gov.pk","Overseas Pakistanis Foundation":"opf.org.pk",
"Pakistan Cricket Board":"pcb.com.pk","Water and Sanitation Agency Lahore":"wasa.punjab.gov.pk",
"Ministry of Federal Education":"mofept.gov.pk","Pakistan Digital Authority":"pakistan.gov.pk",
"University of Engineering and Technology Lahore":"uet.edu.pk",
"Balochistan Public Service Commission":"bpsc.gob.pk","Ministry of Defence":"mod.gov.pk",
"KP Government / ETEA":"etea.edu.pk","Pakistan Ordnance Factories Hospital":"pof.gov.pk",
"Pakistan Software Export Board":"pseb.org.pk","Quetta Institute of Medical Sciences":"qims.edu.pk",
"Provincial Ombudsman Balochistan":"balochistan.gov.pk","Irrigation Department Sindh":"sindh.gov.pk",
"Directorate General of Archaeology Punjab":"punjab.gov.pk","University of Sargodha":"su.edu.pk",
"Fazaia Ruth Pfau Medical College":"frpmc.edu.pk","Medical Teaching Institution Nowshera":"mti-nowshera.edu.pk",
"MTI Nowshera":"mti-nowshera.edu.pk","Sindh Wildlife Department":"sindh.gov.pk",
"PHED Sindh":"sindh.gov.pk","Municipal Committee Sanghar":"sindh.gov.pk",
"Tribal Areas Electricity Supply Company":"tesco.gov.pk","Punjab Walled Cities Authority":"pwca.gop.pk",
"Punjab Skills Development Fund":"psdf.org.pk","Punjab Industrial Estates Company":"piedmc.org.pk",
"Bank of Azad Jammu and Kashmir":"bankajk.com","Meezan Bank":"meezanbank.com",
"National Bank of Pakistan":"nbp.com.pk","Faysal Bank":"faysalbank.com",
"United Bank Limited":"ubldigital.com","Bank Alfalah":"bankalfalah.com","HBL":"hbl.com",
"District and Sessions Judge Shaheed Benazirabad":"sindhhighcourt.gov.pk",
"National Forensics Agency":"njp.gov.pk","Ministry of Planning Development":"pc.gov.pk",
"IOM Pakistan":"pakistan.iom.int","ICMPD Pakistan":"icmpd.org","UNOPS Pakistan":"unops.org",
"FAO Pakistan":"fao.org","UNICEF Pakistan":"unicef.org","ILO Pakistan":"ilo.org",
"UNODC Pakistan":"unodc.org","Najoomi":"najoomi.ai","Mustakbil":"mustakbil.com",
"Overseas Employment Corporation":"oec.gov.pk","Bureau of Emigration Pakistan":"beoe.gov.pk",
"Rapiox":None,"Private Schools and Colleges":None,"Private Hospitals":None,"Private Companies Pakistan":None,
}
def fetch(url,timeout=6):
 req=urllib.request.Request(url,headers=UA)
 with urllib.request.urlopen(req,timeout=timeout) as r: return r.read(),r.headers.get_content_type()
def candidates(domain):
 urls=[]
 for scheme in ("https://www.","https://"):
  base=scheme+domain
  try:
   html,ct=fetch(base+"/",6); text=html.decode("utf-8","ignore")
   for m in re.finditer(r'<link[^>]+rel=["\'][^"\']*(?:apple-touch-icon|icon)[^"\']*["\'][^>]*>',text,re.I):
    tag=m.group(0); hm=re.search(r'href=["\']([^"\']+)',tag)
    if hm: urls.append(urljoin(base+"/",hm.group(1)))
   # og:image as last resort often logo
   break
  except Exception: continue
 urls += [f"https://www.{domain}/apple-touch-icon.png",f"https://{domain}/apple-touch-icon.png",
          f"https://www.{domain}/favicon.png",f"https://{domain}/favicon.png",
          f"https://www.{domain}/favicon.ico",f"https://{domain}/favicon.ico",
          f"https://www.google.com/s2/favicons?domain={domain}&sz=128"]
 seen=[]
 for u in urls:
  if u not in seen: seen.append(u)
 return seen
def save_image(data,dest):
 from PIL import Image
 im=Image.open(io.BytesIO(data)); im.load()
 if getattr(im,"n_frames",1)>1: im.seek(0)
 im=im.convert("RGBA")
 if min(im.size)<24: return None
 # trim transparent/white border a bit, fit 160x160 on transparent
 bbox=im.getbbox()
 if bbox: im=im.crop(bbox)
 im.thumbnail((160,160),Image.LANCZOS)
 canvas=Image.new("RGBA",(160,160),(0,0,0,0))
 canvas.paste(im,((160-im.width)//2,(160-im.height)//2),im)
 canvas.save(dest,"PNG",optimize=True)
 return im.size
def slug(s): return re.sub(r'[^a-z0-9]+','-',s.lower()).strip('-')
jobs=json.loads((ROOT/"jobs.json").read_text())
orgs=sorted(set(j["org"] for j in jobs))
from concurrent.futures import ThreadPoolExecutor
def fetch_domain(domain):
 fname=slug(domain)+".png"; dest=OUT/fname
 for url in candidates(domain):
  try:
   data,ct=fetch(url)
   if len(data)<300: continue
   size=save_image(data,dest)
   if size: return fname,url,size
  except Exception: continue
 return None,None,None
domains=sorted(set(d for d in DOMAINS.values() if d))
with ThreadPoolExecutor(max_workers=16) as ex:
 results=dict(zip(domains,ex.map(fetch_domain,domains)))
mapping={}; report=[]
for org in orgs:
 domain=DOMAINS.get(org)
 if not domain: report.append((org,"fallback-generic")); continue
 fname,url,size=results[domain]
 if fname: mapping[org]=fname; report.append((org,f"OK {url} {size}"))
 else: report.append((org,"fallback-notfound "+domain))
(ROOT/"assets"/"logos.json").write_text(json.dumps(mapping,indent=1,sort_keys=True))
for o,r in report: print(o,"=>",r)
print("orgs",len(orgs),"with logo",len(mapping),"fallback",len(orgs)-len(mapping))
print("jobs with logo",sum(1 for j in jobs if j["org"] in mapping),"/",len(jobs))
