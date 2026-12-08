curl -sL -m 60 -A "Mozilla/5.0" "https://quranicaudio.com/api/qaris" -o q.json; echo "QSZ $(wc -c < q.json)"
python3 -c "
import json
for q in json.load(open('q.json')):print('QA|%s|%s|%s|%s'%(q.get('id'),q.get('name'),q.get('relative_path'),q.get('section_id')))"
