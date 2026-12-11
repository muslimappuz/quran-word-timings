# parts/<run>/p--<kari>--<a-b>/p.json -> tim/<kari>.bin (her kari icin) + eksik raporu
import json,gzip,glob,os,re
G={}
for f in glob.glob('parts/**/p.json',recursive=True):
  m=re.search(r'p--(.+?)--x?[0-9_-]+/p\.json',f)
  if not m:continue
  d=json.load(open(f));g=G.setdefault(m.group(1).replace('~','/'),{})
  sg=d.pop('~s',None);su=d.pop('~u',None);g.update(d)
  if sg:g.setdefault('~s',{}).update(sg)
  if su:g.setdefault('~u',{}).update(su)
os.makedirs('tim',exist_ok=True)
for k,d in sorted(G.items()):
  nm=k.split('/')[-1]
  open('tim/%s.bin'%nm,'wb').write(gzip.compress(json.dumps(d,separators=(',',':')).encode(),9))
  miss=[s for s in range(1,115) if '%d:1'%s not in d];print(' seg',sorted(map(int,d.get('~s',{}))))
  print(k,'ayet',len(d),'eksik_sure',miss[:20],len(miss))
