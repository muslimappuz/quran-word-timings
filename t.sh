curl -sL -m 60 -A "Mozilla/5.0" "https://mp3quran.net/api/v3/reciters?language=eng" -o r.json
python3 - <<'PY'
import json
for r in json.load(open('r.json'))['reciters']:
  for m in r['moshaf']:print('MS|%s|%s|%s|%s|%s'%(r['id'],r['name'],m['name'],m['server'],m['surah_total']))
PY
