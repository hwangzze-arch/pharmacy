# 기말 통합 모의고사 — 문제지(정답 없음) + 정답·해설 분리
#   python3 gen.py && NODE_PATH=$(npm root -g) node build.js
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from q_mc1 import MC1
from q_mc2 import MC2
from q_mc3 import MC3
from q_mc4 import MC4
from q_mc5 import MC5
from q_sa import SA
from q_calc import CALC

MC = MC1 + MC2 + MC3 + MC4 + MC5
assert len(MC) == 25 and len(SA) == 15
# 정답 위치를 ①~⑤ 각 5개로 고르게: 정답 보기만 목표 위치로 옮기고 나머지 순서는 유지
import random
_t = [1, 2, 3, 4, 5] * 5
random.Random(1209).shuffle(_t)
_mc = []
for (w, stem, opts, ans, why), tgt in zip(MC, _t):
    right = opts[ans - 1]
    rest = [o for k, o in enumerate(opts) if k != ans - 1]
    rest.insert(tgt - 1, right)
    _mc.append((w, stem, rest, tgt, why))
MC = _mc
CIR = "①②③④⑤"
# 수업답변 합본(12/12 공지: 5~8문제 출제)과 연결되는 문항 → 합본 쪽
QA = {1: 1, 11: 7, 14: 12, 19: 16, 21: 18, 23: 17, 24: 21, 33: 12}
qa = lambda i: f'<br><span style="color:#c2185b;font-weight:700">합본 p.{QA[i]}</span>' if i in QA else ''
TITLE = "신약개발개론 기말 통합 모의고사"
pages = []


def page(body, head=None):
    h = f'<div class="hd"><span class="tg">{head[0]}</span><span class="tt">{head[1]}</span><span class="sp"></span><span class="pt">{head[2]}</span></div>' if head else ''
    pages.append(f'<section class="page">{h}<div class="bd">{body}</div><div class="ft"><span>{TITLE}</span><span>{{pn}}</span></div></section>')


# 표지·안내
page(f'''<div class="cover">
<div class="k">PHAR278 · NEW DRUG DEVELOPMENT · FINAL MOCK EXAM</div>
<h1>신약개발개론<br><span>기말 통합 모의고사</span></h1>
<div class="sub">9~15주차 · 객관식 25 + 단답 15 + 계산 서술 1 = <b>41문항 · 45점</b> · 권장 60분</div>
<table class="t" style="max-width:150mm">
<tr><th>구분</th><th>문항</th><th>배점</th></tr>
<tr><td>객관식 (5지선다)</td><td>1~25</td><td>각 1점 · 25점</td></tr>
<tr><td>단답형</td><td>26~40</td><td>각 1점 · 15점</td></tr>
<tr><td>계산 서술 (NOAEL → HED → MRSD)</td><td>41</td><td>5점</td></tr></table>
<div class="note">· 실제 기말 공지 반영: 45점 · 객관식 + 단답 · <b>계산 문제(Km 값만 제공 — HED 공식은 외워서)</b> · 중간 범위 미출제 · Q&amp;A도 범위<br>
· 족보 메모대로 <b>보기를 한 단어씩 바꾼</b> 함정이 많아요. 계산기 없이 종이로 풀어 보세요.<br>
· <b>12/12 공지: 수업답변 합본에서 5~8문제</b> → 이 모의고사엔 합본 연결 문항 8개(정답표에 <span style="color:#c2185b">합본 p.N</span> 표시).<br>
· 문제지에는 정답이 없어요. 다 푼 뒤 뒤쪽 <b>정답·해설</b>로 채점 → 틀린 문항의 주차 노트로 복습.</div></div>''')

# 객관식 6문항/쪽
for s in range(0, 25, 5):
    cards = ''
    for i, (w, stem, opts, ans, why) in enumerate(MC[s:s + 5], s + 1):
        o = ''.join(f'<li><b>{CIR[k]}</b> {x}</li>' for k, x in enumerate(opts))
        cards += f'<div class="q"><div class="qh"><span class="no">{i}</span><span class="w">{w}</span></div><div class="st">{stem}</div><ul class="op">{o}</ul></div>'
    cards += '<div class="q memo"><div class="qh"><span class="w">풀이 메모</span></div></div>'
    page(f'<div class="g2">{cards}</div>', ('객관식', f'{s + 1}~{s + 5}번 · 각 1점', '옳은 / 옳지 않은 것에 주의'))

# 단답 8문항/쪽
for s in range(0, 15, 8):
    cards = ''
    for i, (w, stem, ans) in enumerate(SA[s:s + 8], s + 26):
        cards += f'<div class="q sa"><div class="qh"><span class="no">{i}</span><span class="w">{w}</span></div><div class="st">{stem}</div><div class="ln"></div></div>'
    page(f'<div class="g2">{cards}</div>', ('단답형', f'{s + 26}~{min(s + 33, 40)}번 · 각 1점', '정확한 용어·철자로'))

# 계산 서술
w, stem, steps = CALC
page(f'<div class="q calc"><div class="qh"><span class="no">41</span><span class="w">{w}</span><span class="w">5점</span></div><div class="st">{stem}</div><div class="big"></div></div>',
     ('계산 서술', '41번 · 5점', 'Km 값은 문제에 제공'))

# 정답·해설
def ans_table(rows):
    return '<table class="t at"><tr><th style="width:9mm">번</th><th style="width:20mm">정답</th><th>해설</th><th style="width:20mm">주차</th></tr>' + ''.join(rows) + '</table>'

mrows = [f'<tr><td>{i}</td><td class="c">{CIR[a - 1]}</td><td>{why}</td><td>{w}{qa(i)}</td></tr>' for i, (w, s_, o, a, why) in enumerate(MC, 1)]
page(ans_table(mrows[:13]), ('정답·해설', '객관식 1~13', ''))
page(ans_table(mrows[13:]), ('정답·해설', '객관식 14~25', ''))
srows = [f'<tr><td>{i}</td><td><b>{a}</b></td><td>{w}{qa(i)}</td></tr>' for i, (w, s_, a) in enumerate(SA, 26)]
steps_html = ''.join(f'<tr><td>{k}</td><td>{v}</td><td class="c">{p}점</td></tr>' for k, v, p in steps)
page('<table class="t at"><tr><th style="width:9mm">번</th><th>정답</th><th style="width:26mm">주차</th></tr>' + ''.join(srows) + '</table>', ('정답·해설', '단답 26~40', ''))
wk = {}
for i, it in enumerate(MC, 1): wk.setdefault(it[0], []).append(i)
for i, it in enumerate(SA, 26): wk.setdefault(it[0], []).append(i)
wk.setdefault('15주차', []).append(41)
wrows = ''.join(f'<tr><td>{k}</td><td>{", ".join(map(str, v))}</td></tr>' for k, v in sorted(wk.items(), key=lambda kv: [int(x) for x in __import__('re').findall(r'\d+', kv[0])]))
page(f'''<div class="row2"><div><h3>41번 채점 기준 (5점)</h3><table class="t"><tr><th style="width:22mm">단계</th><th>풀이</th><th style="width:13mm;white-space:nowrap">배점</th></tr>{steps_html}</table>
<div class="note">함정: NOAEL 숫자만 보면 <b>개(5.55)</b>가 가장 작지만, HED로 바꾸면 <b>랫드(1.5)</b>가 가장 작다 → 반드시 환산 후 비교. 안전계수는 <b>나누기</b>.</div></div>
<div><h3>주차별 문항 — 틀린 번호의 주차를 복습</h3><table class="t"><tr><th>주차</th><th>문항</th></tr>{wrows}</table>
<div class="note">점수 기준(참고): 중간 B컷 ≈ 25/40. 기말은 “중간보다 쉽게”라고 했으니 <b>36/45 이상</b>을 목표로.</div></div></div>''',
     ('정답·해설', '계산 채점 기준 · 주차별 복습표', ''))

CSS = open(os.path.join(HERE, 'style.css')).read()
html = ['<!doctype html><html lang="ko"><head><meta charset="utf-8"><title>' + TITLE + '</title>',
        '<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;700;900&display=swap" rel="stylesheet">',
        f'<style>{CSS}</style></head><body>']
html += [p.replace('{pn}', f'{n} / {len(pages)}') for n, p in enumerate(pages, 1)]
html.append('</body></html>')
open(os.path.join(HERE, 'mock.html'), 'w').write('\n'.join(html))
print(len(pages), 'pages', 'answers', {k: [m[3] for m in MC].count(k) for k in range(1, 6)})
