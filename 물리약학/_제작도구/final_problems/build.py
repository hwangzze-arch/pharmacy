"""물리약학 기말 범위 — 최종 요약본 4권의 문제·예제 + 조별 출제 문제를 한 권으로 (의약품분석학 II 모의고사 해설 형식).
실행: python3 build.py && node render.js "$PWD/book.html" "$PWD/out.pdf" "$PWD/paginate.js"
"""
import os, re, sys, html as H
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
from xd import *
import extract
from group import GROUP

TOPIC.clear()
TOPIC.update({'kin': ('반응속도론 · 안정성', '#4954d1'), 'surf': ('계면현상', '#0f8b78'), 'rheo': ('유동학', '#c4501f'), 'col': ('콜로이드', '#8a3ab9')})
FLOW['검토'] = ('🧐', '#e6f5f1', '#0a6355')
EXANS = {  # 마지막 풀이 줄만으로는 답이 반쪽인 예제
    '반응 속도의 정의': '전체 속도 0.1/t (N₂O₅ 소멸 0.2/t · NO₂ 생성 0.4/t · O₂ 생성 0.1/t)',
    '삼투압으로 분자량': 'M ≈ 67,500 g/mol · B ≈ 7.36×10⁻⁸',
}
BOOK = {'kin': '반응속도론', 'surf': '계면현상', 'rheo': '유동학', 'col': '콜로이드'}

LBL_CALC = re.compile(r'(=\s*[−\d(]|[\d)]\s*[×÷/]\s*[\d(]|\d\s*[−+]\s*\d)')
TRAP = ('✗', '함정', '잊', '빼먹', '주의', '반대', '아니', 'X ', '→ X', '바꿔치기', '틀림', '착각')


def clean(t):
    """최종 요약본 전용 클래스(mark 등)를 가볍게 정리"""
    t = re.sub(r'<mark>(.*?)</mark>', r'<b>\1</b>', t, flags=re.S)
    return t


def strip_box(html):
    html = re.sub(r'<span class="t">(.*?)</span>', r'<b>\1</b> ', html)
    html = re.sub(r'<b>(⚠️[^<]*)</b>', r'<b>\1</b> ', html)
    html = re.sub(r'<svg.*?</svg>', '', html, flags=re.S)
    html = re.sub(r'</?(div|span)[^>]*>', ' ', html)
    return re.sub(r'\s+', ' ', html).strip()


def conv_steps(st):
    fl = []
    for i, s in enumerate(st):
        if isinstance(s, (tuple, list)):
            main, why = s[0], (s[1] if len(s) > 1 else '')
        else:
            main, why = s, ''
        t = re.sub('<[^>]+>', '', main)
        if any(k in t for k in TRAP): lab = '함정 체크'
        elif LBL_CALC.search(t): lab = '계산'
        elif i == 0: lab = '단서'
        else: lab = '연결'
        fl.append((lab, clean(main), clean(why)))
    return fl


def src_of(s):
    s = re.sub('<[^>]+>', '', s or '').strip()
    return s.split(' · ')[0].strip()


items = []
for key, its, parts in extract.all_books():
    for it in its:
        part = f'{BOOK[key]} · {parts[it["part"]]}'
        if it['kind'] == 'e':
            fl = conv_steps(it['st'])
            last = it['st'][-1][0] if isinstance(it['st'][-1], (tuple, list)) else it['st'][-1]
            last = EXANS.get(it['ctitle'].split('—')[0].strip(), last)
            items.append(dict(t=key, part=part, src='예제', title=it['ctitle'].split('—')[0].strip() + ' 예제', q=clean(it['q']), opts=None,
                              a=clean(last), flow=fl, one=it['ctitle'].split('—')[-1].strip(), kind='ex'))
            continue
        fl = conv_steps(it['st'])
        for ok, m, t in it['rows']:
            fl.append(('보기', f'{m} {"O" if ok else "X"} — {clean(t)}'))
        for e in it.get('exs', []):
            fl.append(('연결', '<b>예)</b> ' + clean(e['q']) + ' → ' + ' · '.join(clean(x[0]) for x in e['st'])))
        if it['extra']:
            figs = re.findall(r'<svg.*?</svg>', it['extra'], flags=re.S)
            txt = clean(strip_box(it['extra']))
            if txt:
                fl.append(('연결', txt))
            for f in figs:   # 최종 요약본 해설 속 그림(CMC 그래프 · DLVO 곡선 등)은 바로 위 줄 아래에 붙여 살림
                lab, tx, *w = fl[-1]
                fl[-1] = (lab, tx + f'<div style="text-align:center;margin-top:3px">{f}</div>', *w)
        items.append(dict(t=key, part=part, src=src_of(it['src']) or '문제', title=it['title'], q=clean(it['q']), opts=[clean(c) for c in (it['chs'] or [])] or None,
                          a=clean(it['ans']), flow=fl, one=clean(it['brain'] or it['ans']), kind='p'))

nbook = len(items)
for g in GROUP:
    items.append(dict(g, kind='g'))


def chip_src(it):
    s = it['src']
    if it['kind'] == 'g':
        col, s = '#b45309', ('조별 · 토론방' if s == '조별' else f'조별 · {s}')
    elif it['kind'] == 'ex':
        col = '#7048b8'
    elif re.match(r'20\d\d', s):
        col = '#c4571b'
    else:
        col = '#127a76'
    return f'<span class="chip" style="color:{col};border-color:{col}">{H.escape(s)}</span>'


rows = []
for i, it in enumerate(items, 1):
    it['num'] = i
    rows.append(prob_row(it, '문제' if it['kind'] != 'ex' else '예제', chip_src(it)))

# ---------------- 1쪽: 구성 + 조별 문제 검토표 ----------------
cnt = {}
for it in items:
    k = (it['t'], it['kind']); cnt[k] = cnt.get(k, 0) + 1
rng = {}
for it in items:
    k = (it['t'], it['kind'] == 'g'); rng.setdefault(k, []).append(it['num'])
crow = ''.join(
    f'<tr><td style="color:{TOPIC[t][1]};font-weight:700">{TOPIC[t][0]}</td><td>{cnt.get((t, "p"), 0)}</td><td>{cnt.get((t, "ex"), 0)}</td><td>{cnt.get((t, "g"), 0)}</td>'
    f'<td>{min(rng[(t, False)]):02d}–{max(rng[(t, False)]):02d} · 조별 {min(rng[(t, True)]):02d}–{max(rng[(t, True)]):02d}</td></tr>' for t in TOPIC)
REV = [
    ('반응속도론 · 안정성 · 촉매 12문항', '정답 오류 <b>없음</b>. 해설 수식도 맞음(2차 역수 표 → t½ 8 min, Q₁₀ = 3 등). 8조·4조 안정성 문항은 선지 4개. 촉매 3문항(6조·5조·3조)은 거의 같은 내용.'),
    ('계면현상 7문항', '정답 · 해설 오류 <b>없음</b>. 4조 OX 2번 “물과의 반발력”은 12주차 계면현상 (1) 녹취(“클로로포름과 물은… 리펄전(반발력)이 있습니다”)와 일치, 5조 ⑤ RHLB는 계면현상 (2) 슬라이드 6과 일치. 3조 모세관 문제는 기말 6번(cosθ 포함)과 같은 유형.'),
    ('유동학 4문항', '정답 오류 <b>없음</b>. 7조 문항 하나로 기울기·항복값·이력·부풀림/스퍼·부틱소/딜레이턴트를 모두 점검 가능.'),
    ('콜로이드 4문항', '정답 · 해설 오류 <b>없음</b>. 8조 ④ “반대 이온의 이동에 따라 전단면의 위치가 변할 수 있다”는 계면현상 (2) 슬라이드 18 원문 그대로. 7조 분류 문제는 이번 기말엔 “안 냄”(12/8).'),
]
rev = ''.join(f'<tr><td style="font-weight:700;white-space:nowrap">{a}</td><td>{b}</td></tr>' for a, b in REV)
TAB = 'border-collapse:collapse;width:100%;font-size:.95em'
summary = f'''<div data-kind="안내" data-title="물리약학 기말 범위 — 문제 모음 (최종 요약본 4권 + 조별 출제)" data-meta="총 {len(items)}문항 · 사고의 흐름 풀이" data-mode="raw">
<style>.tb td,.tb th{{border-bottom:1px solid #dde0e6;padding:4px 8px;text-align:left;vertical-align:top}}.tb th{{background:#f1f3f7}}</style>
<div style="display:grid;grid-template-columns:1fr 1.25fr;gap:14px;flex:1;min-height:0">
<div><div class="sec">구성 <span>최종 요약본 순서 그대로 → 끝에 조별 출제 문제</span></div>
<table class="tb" style="{TAB}"><tr><th>단원</th><th>문제</th><th>예제</th><th>조별</th><th>번호</th></tr>{crow}</table>
<div class="sec" style="margin-top:10px">읽는 법</div>
<ul style="margin:0;padding-left:18px">
<li>왼쪽 문제를 먼저 풀고(✏️ 내 풀이 칸) 오른쪽 해설을 봐. 해설은 👀 단서 → 🧮 계산 → 🔍 함정 체크 → 🔎 보기 순.</li>
<li>칩 색: <b style="color:#c4571b">기출 연도</b> · <b style="color:#127a76">수업·교재 문제</b> · <b style="color:#7048b8">개념 예제</b> · <b style="color:#b45309">조별 출제</b>.</li>
<li>최종 요약본(반응속도론 · 계면현상 · 유동학 · 콜로이드)의 문제와 ✍️ 예제를 <b>하나도 빼지 않고</b> 옮겼어.</li>
<li>조별 문제는 학생 이름을 빼고 조 번호만 남겼고, 🧐 검토 줄에 강의 자료와 대조한 결과를 적었어.</li></ul>
<div class="bar" style="background:#b42318"><span class="lb">⚠️ 기말</span>12/15(화) 16:00 · 계산기 금지 · 객관식 20 + OX 20(맞 +1 · 틀 −1 · 비움 0)</div></div>
<div><div class="sec">조별 출제 문제 검토 결과 <span>27문항 모두 강의 녹취 · 슬라이드와 대조 — 정답 · 해설 오류 없음</span></div>
<table class="tb" style="{TAB}">{rev}</table></div></div></div>'''

stage = summary + f'<div data-kind="문제" data-mode="rows" data-per="3">{"".join(rows)}</div>'
DOC = '물리약학 기말 범위 · 문제 모음 (최종 요약본 + 조별 출제)'
open(os.path.join(D, 'book.html'), 'w').write(document(DOC, stage))
open(os.path.join(D, 'paginate.js'), 'w').write('(' + PAGINATE_JS + ')()')
open(os.path.join(D, 'render.js'), 'w').write(RENDER_JS)
print('items', len(items), 'book', nbook, 'group', len(GROUP))
