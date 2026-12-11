#!/bin/sh
# 넘치는 쪽을 split.json에 모아 두 쪽으로 나눈다 (최대 4회 반복). PRET_DIR 필요.
echo '[]' > split.json
for n in 1 2 3 4; do
  python3 build.py >/dev/null
  rep=$(NODE_PATH=$(npm root -g) node render.js /dev/null | sed -n 's/^fit report: //p')
  echo "pass $n: $rep"
  [ "$rep" = "[]" ] || [ "$rep" = "ok" ] && break
  python3 -c "import json,sys;a=set(json.load(open('split.json')));b=json.loads(sys.argv[1]);b=[x for x in b if not x.endswith('(계속)')];print(json.dumps(sorted(a|set(b)),ensure_ascii=False))" "$rep" > split.tmp && mv split.tmp split.json
done
python3 build.py
