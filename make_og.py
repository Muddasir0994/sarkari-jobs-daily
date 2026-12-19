#!/usr/bin/env python3
"""Per-job share images 1200x630: our wide logo header + org logo + title. WhatsApp/Facebook/Twitter preview."""
import json,pathlib,textwrap
from PIL import Image,ImageDraw,ImageFont
ROOT=pathlib.Path(__file__).parent; OUT=ROOT/"assets"/"og"; OUT.mkdir(parents=True,exist_ok=True)
B="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"; R="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
jobs=json.loads((ROOT/"jobs.json").read_text())
logos=json.loads((ROOT/"assets"/"logos.json").read_text()) if (ROOT/"assets"/"logos.json").exists() else {}
brand=Image.open(ROOT/"logo.png").convert("RGBA")
for j in jobs:
 im=Image.new("RGB",(1200,630),(255,255,255)); d=ImageDraw.Draw(im)
 d.rectangle([0,0,1200,14],fill=(0,100,0)); d.rectangle([0,560,1200,630],fill=(0,100,0))
 bl=brand.copy(); bl.thumbnail((520,170),Image.LANCZOS); im.paste(bl,(48,34),bl)
 f=logos.get(j["org"])
 if f and (ROOT/"assets"/"logos"/f).exists():
  ol=Image.open(ROOT/"assets"/"logos"/f).convert("RGBA"); ol.thumbnail((150,150),Image.LANCZOS)
  d.rounded_rectangle([1000,34,1152,186],radius=24,fill=(242,242,247),outline=(210,215,210),width=2)
  im.paste(ol,(1000+(152-ol.width)//2,34+(152-ol.height)//2),ol)
 y=225
 for line in textwrap.wrap(j["title"],width=34)[:3]:
  d.text((52,y),line,font=ImageFont.truetype(B,52),fill=(29,29,31)); y+=64
 d.text((52,y+8),j["org"][:64],font=ImageFont.truetype(B,34),fill=(0,100,0))
 d.text((52,y+58),f"{j['posts'] or 'Multiple'} Posts  |  Last Date: {j['lastDate']}  |  {j['city']}, {j['province']}",font=ImageFont.truetype(R,32),fill=(70,70,74))
 d.text((52,578),"sarkarijobsdaily.live",font=ImageFont.truetype(B,34),fill=(255,255,255))
 d.text((760,578),"Sarkari Jobs Daily",font=ImageFont.truetype(B,34),fill=(255,215,90))
 im.save(OUT/f"{j['slug']}.png",optimize=True)
print("og images",len(jobs))
