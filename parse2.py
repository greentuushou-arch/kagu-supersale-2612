import re,sys,glob,json,html,os
out={}
for f in sorted(glob.glob(sys.argv[1]+'/*.html')):
    t=open(f,'rb').read().decode('euc-jp','replace')
    g=lambda p:(re.search(p,t) or [None,None])[1]
    ref=re.search(r'referencePrice":([0-9.]+),"referencePricePrefix":"([^"]+)"',t)
    out[os.path.basename(f)[:-5]]=dict(title=html.unescape(g(r'og:title" content="([^"]*)') or '').replace('【楽天市場】','').replace('：家具のソムリエ',''),img=g(r'og:image" content="([^"]*)'),price=g(r'itemprop="price" content="([^"]*)'),
      ref=ref and [ref[1],ref[2]], avail=g(r'itemprop="availability" (?:content|href)="([^"]*)'), soldout=bool(re.search(r'"isSoldOut":true|売り切れました',t)), rev=g(r'"reviewCount":([0-9]+)'), rate=g(r'"reviewAverage":([0-9.]+)'))
open(sys.argv[2],'w',encoding='utf-8').write(json.dumps(out,ensure_ascii=False,indent=1))
