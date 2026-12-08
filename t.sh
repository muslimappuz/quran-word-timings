curl -sL -m 60 -A "Mozilla/5.0" "https://mp3quran.net/api/v3/reciters?language=eng" -o r.json
python3 - <<'PY'
import json
d=json.load(open('r.json'))['reciters']
tot=len(d);ms=sum(len(r['moshaf']) for r in d)
full=[];
for r in d:
  for m in r['moshaf']:
    if int(m['surah_total'])==114:full.append((r['id'],r['name'],m['name'],m['server'],m.get('moshaf_type')))
hafs=[x for x in full if 'Hafs' in x[2]]
mur=[x for x in hafs if 'Murattal' in x[2] or 'murattal' in x[2].lower()]
print('STAT reciters',tot,'moshaf',ms,'full114',len(full),'full_hafs',len(hafs),'full_hafs_murattal',len(mur),'distinct_reciters_full',len({x[0] for x in full}),'distinct_hafs_mur',len({x[0] for x in mur}))
for x in mur:print('MUR|%s|%s|%s|%s'%x[:4])
PY
