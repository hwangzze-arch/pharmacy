B=$(cd "$(dirname "$0")" && pwd); cd $B
echo '{}' > mlevels8.json
for it in 1 2 3 4; do python3 -I mbuild8.py >/dev/null && node pdf.js $B/mout8.html > mov8.txt; python3 -I - <<'P'
import json,re
lv=json.load(open('mlevels8.json'))
for line in open('mov8.txt'):
    m=re.match(r'(?:BODY )?\S* ?p(\d+) ',line)
    if m and ('overflow' in line or 'BODY' in line): k=m.group(1); lv[k]=min(lv.get(k,-1)+1,2)
json.dump(lv,open('mlevels8.json','w'))
P
done; cat mov8.txt
