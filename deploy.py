#!/usr/bin/env python3
import json,sys,pathlib,base64,urllib.request,urllib.error
sys.path.insert(0,"/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
API="https://api.github.com";OWNER="Muddasir0994";REPO="sarkari-jobs-daily";ROOT=pathlib.Path(__file__).parent
def api(m,p,data=None):
 body=json.dumps(data).encode() if data is not None else None
 req=urllib.request.Request(API+p,data=body,method=m);req.add_header("Accept","application/vnd.github+json");req.add_header("X-GitHub-Api-Version","2022-11-28")
 if body:req.add_header("Content-Type","application/json")
 add_surrogate_to_request(req,"custom.github",allowed_hosts=["api.github.com"])
 try:
  with urllib.request.urlopen(req,timeout=180) as r:
   raw=r.read().decode();return r.status,json.loads(raw) if raw else None
 except urllib.error.HTTPError as e:return e.code,e.read().decode()[:800]
s,ref=api("GET",f"/repos/{OWNER}/{REPO}/git/ref/heads/main");print("ref",s);head=ref["object"]["sha"]
s,commit=api("GET",f"/repos/{OWNER}/{REPO}/git/commits/{head}");base=commit["tree"]["sha"]
files=[]
for p in sorted(ROOT.rglob("*")):
 if p.is_file() and p.suffix in (".png",".ico",".html",".css",".js",".json",".xml",".txt",".svg",".md",".py",".webmanifest",".yaml") and p.name not in ("build_new.py",):
  files.append(p.relative_to(ROOT).as_posix())
tree=[]
for f in files:
 if f.endswith((".png",".ico")):
  bs,blob=api("POST",f"/repos/{OWNER}/{REPO}/git/blobs",{"content":base64.b64encode((ROOT/f).read_bytes()).decode(),"encoding":"base64"});print("blob",f,bs)
  tree.append({"path":f,"mode":"100644","type":"blob","sha":blob["sha"]})
 else: tree.append({"path":f,"mode":"100644","type":"blob","content":(ROOT/f).read_text(errors="surrogateescape")})
print("files",len(tree))
s,nt=api("POST",f"/repos/{OWNER}/{REPO}/git/trees",{"base_tree":base,"tree":tree});print("tree",s,nt.get("sha","")[:8] if isinstance(nt,dict) else nt)
if s not in (200,201):sys.exit(1)
s,nc=api("POST",f"/repos/{OWNER}/{REPO}/git/commits",{"message":"Apple design repo (dickwu/apple-design-skill) tokens: semantic colors, dark mode, 44px hit areas, contrast, Liquid Glass nav only","tree":nt["sha"],"parents":[head]});print("commit",s,nc.get("sha","")[:8] if isinstance(nc,dict) else nc)
s,out=api("PATCH",f"/repos/{OWNER}/{REPO}/git/refs/heads/main",{"sha":nc["sha"]});print("update",s)
