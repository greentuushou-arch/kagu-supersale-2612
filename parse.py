import re,sys,glob,json,html
out={}
for f in sorted(glob.glob(sys.argv[1]+'/*.html')):
    b=open(f,'rb').read()
    t=b.decode('euc-jp','replace')
    import os; id=os.path.basename(f)[:-5]
    g=lambda p:(re.search(p,t) or [None,None])[1]
    out[id]=dict(title=html.unescape(g(r'og:title" content="([^"]*)') or ''),img=g(r'og:image" content="([^"]*)'),price=g(r'itemprop="price" content="([^"]*)'),
      soldout=('売り切れ' in t or 'SOLD OUT' in t.upper() and '在庫切れ' in t), stock=bool(re.search(r'在庫切れ|売り切れました|品切れ',t)))
open("items.json","w",encoding="utf-8").write(json.dumps(out,ensure_ascii=False,indent=1))
