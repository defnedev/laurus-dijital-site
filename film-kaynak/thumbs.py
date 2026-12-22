import json,sys,io,urllib.request,concurrent.futures as cf
from PIL import Image,ImageDraw
def get(u):
    r=urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0 film-asset-fetch'}); return urllib.request.urlopen(r,timeout=40).read()
def th(n):
    try: return n,Image.open(io.BytesIO(get(f"https://cdn.polyhaven.com/asset_img/thumbs/{n}.png?width=200&height=200"))).convert('RGBA')
    except Exception as e: return n,None
out,names=sys.argv[1],sys.argv[2:]
with cf.ThreadPoolExecutor(8) as ex: R=list(ex.map(th,names))
C=8;S=190;W=Image.new('RGB',(C*S,((len(R)+C-1)//C)*S),(70,75,80));d=ImageDraw.Draw(W)
for i,(n,im) in enumerate(R):
    x,y=i%C*S,i//C*S
    if im: im.thumbnail((S,S-14)); W.paste(im,(x,y),im)
    d.text((x+2,y+S-13),n[:30],fill=(255,255,120))
W.save(out)
