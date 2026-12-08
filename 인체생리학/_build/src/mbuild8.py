"""기말 통합모의고사(8–16장) 빌드. mbuild.py(중간)와 같은 방식, 유형은 실제 시험 형식(T/F · 2개 고르기 · 그림 각주 · 단어 박스 · 서술형).
사용: python3 mbuild8.py && node pdf.js $PWD/mout8.html 출력.pdf  (그림은 ../cropm.py)"""
import sys, os, json, base64
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
import annotate
from mdata8 import Q
from lib import COLORS

ACC = '#d9622b'
NUM = '①②③④⑤'
TAG = {'tf': ('T / F', '#0b8f84'), 'mc2': ('객관식 · 2개', '#5f3dc4'), 'fig': ('그림 각주', '#1971c2'), 'box': ('단어 박스', '#e8590c'), 'es': ('서술', '#c92a2a')}
for i, q in enumerate(Q):
    q['no'] = i + 1
def nos(grp):
    return f'{grp[0]["no"]}번' if len(grp) == 1 else f'{grp[0]["no"]}~{grp[-1]["no"]}번'
def by(kind):
    return [q for q in Q if q['kind'] == kind]
def rng(kind):
    qs = by(kind); return f'{qs[0]["no"]}–{qs[-1]["no"]}'
PART = {'tf': ('PART I', 'True / False', '각 1점'), 'mc2': ('PART II', '객관식 — 2개 고르기', '각 3점'), 'fig': ('PART III', '그림 각주', '각 4점'),
        'box': ('PART IV', '단어 박스 빈칸', '각 3점'), 'es': ('PART V', '서술형', '각 7.5점')}
CHS = [8, 9, 10, 11, 13, 14, 16]

def chs(ch):
    return [int(c) for c in ch.split('·')]
def chtag(ch):
    c = COLORS[chs(ch)[0]]
    return f'<span class="mch" style="border-color:{c};color:{c}">{ch}장</span>'

PAGES = []
def page(part, title, body, note='', cls=''):
    p = f'<span class="part">{part}</span>' if part else ''
    PAGES.append(dict(title=title, html=f'<div class="ph"><span class="chip">모의고사</span>{p}<span class="pt">{title}</span><span class="pl"></span><span class="pn">{note}</span></div><div class="pb {cls}">{body}</div>'))

def qhead(q):
    lab, c = TAG[q['kind']]
    return f'<div class="qh"><b>{q["no"]}</b><span class="qt" style="background:{c}">{lab}</span>{chtag(q["ch"])}<span class="st">{q["pts"]:g}점</span></div>'

def img(name, h):
    with open(os.path.join(D, '..', 'fig', name + '.jpg'), 'rb') as f:
        b = base64.b64encode(f.read()).decode()
    return f'<div class="figq"><img src="data:image/jpeg;base64,{b}" style="max-height:{h}"></div>'

def qcard(q, work=0):
    k = q['kind']
    body = f'<div class="e">{q["en"]}</div>'
    if k == 'mc2':
        body += '<ol class="chs">' + ''.join(f'<li><span class="n">{NUM[i]}</span><div><span class="e">{e}</span></div></li>' for i, (e, _) in enumerate(q['choices'])) + '</ol>'
    if k == 'fig':
        body += img(q['img'], q['h'])
        body += '<div class="lblg">' + ''.join(f'<div><b>{a}</b><span></span></div>' for a, _ in q['labels']) + '</div>'
    if k == 'box':
        body += '<div class="wbox">' + ''.join(f'<span>{w}</span>' for w in q['words']) + f'</div><div class="e btxt">{q["text"]}</div>'
        body += '<div class="lblg">' + ''.join(f'<div><b>({i + 1})</b><span></span></div>' for i in range(len(q['blanks']))) + '</div>'
    wk = f'<div class="work" style="min-height:{work}mm"><span>✎ 답안</span></div>' if work else ''
    ab = '<div class="ansbox">답 <span></span></div>' if k == 'mc2' else ''
    return f'<div class="q mq">{qhead(q)}<div class="qb">{body}</div>{wk}{ab}</div>'

# ---------------- 문제지 ----------------
tfs = by('tf')
for s in range(0, len(tfs), 8):
    grp = tfs[s:s + 8]
    rows = ''.join(f'<div class="tfrow"><b>{q["no"]}</b>{chtag(q["ch"])}<div class="tfx"><div class="e">{q["en"]}</div></div><div class="tfbox">T &nbsp;/&nbsp; F</div></div>' for q in grp)
    page('PART I', f'True / False — {nos(grp)} (각 1점)', f'<div class="tfgrid">{rows}</div>', '맞으면 T, 틀리면 F에 동그라미')
for kind, per, work in [('mc2', 4, 0), ('fig', 2, 0), ('box', 2, 0), ('es', 2, 92)]:
    qs = by(kind); pt = PART[kind]
    for s in range(0, len(qs), per):
        grp = qs[s:s + per]
        wide = kind == 'fig' and len(grp) == 1  # MAP 총정리 그림은 한 페이지 전체 폭
        note = 'Choose TWO — 두 개 모두 맞아야 점수' if kind == 'mc2' else ('답은 한글(또는 영어) 이름으로' if kind in ('fig', 'box') else '답은 한글로')
        page(pt[0], f'{pt[1]} — {nos(grp)} ({pt[2]})',
             f'<div class="qg mg" style="grid-template-columns:repeat({1 if wide else 2},1fr)">' + ''.join(qcard(q, work) for q in grp) + '</div>', note, cls='qp')

# ---------------- 정답표 ----------------
def short(q):
    if q['kind'] in ('tf', 'mc2'):
        return q['ans']
    return {'fig': '그림', 'box': '빈칸', 'es': '서술'}[q['kind']]
cells = ''.join(f'<div class="ak"><span class="akn">{q["no"]}</span><span class="aka">{short(q)}</span><span class="akp" style="color:{COLORS[chs(q["ch"])[0]]}">{q["ch"]}장 · {q["pts"]:g}</span></div>' for q in Q)
cnt = {}
for q in Q:
    for c in chs(q['ch']):
        cnt.setdefault(c, []).append(q['no'])
diag = ''.join(f'<tr><td style="color:{COLORS[c]}"><b>{c}장</b></td><td>{", ".join(map(str, cnt[c]))}</td><td>{len(cnt[c])}</td><td class="blank"></td></tr>' for c in CHS)
tot = {k: (len(by(k)), by(k)[0]['pts']) for k in TAG}
rows = ''.join(f'<tr><td>{PART[k][1]}</td><td>{rng(k)}</td><td>{n} × {p:g} = {n * p:g}</td><td class="blank"></td></tr>' for k, (n, p) in tot.items())
page('ANSWER KEY', '정답표 · 채점 · 약점 진단', f'''<div class="grid" style="grid-template-columns:1.5fr 1fr">
<div class="card"><div class="ct">✅ 빠른 정답표 (그림·빈칸·서술은 해설 페이지에서 채점)</div><div class="akg" style="grid-template-columns:repeat(8,1fr)">{cells}</div></div>
<div class="col"><div class="card tip"><div class="ct">🧮 배점 (총 {sum(n * p for n, p in tot.values()):g}점)</div><table><tr><th>영역</th><th>번호</th><th>배점</th><th>내 점수</th></tr>{rows}
<tr><td><b>합계</b></td><td></td><td><b>{sum(n * p for n, p in tot.values()):g}</b></td><td class="blank"></td></tr></table>
<p class="sm" style="margin-top:1mm">2개 고르기는 <b>두 개 모두</b> 맞아야 점수(3점) · 그림 각주는 칸당 0.5점, 단어 박스는 칸마다 같은 점수로 나눠 부분점수 · 서술형은 🔑 핵심어마다 부분점수.</p></div>
<div class="card"><div class="ct">🩺 장별 약점 진단 — 틀린 개수를 적고 마스터 노트의 해당 장으로</div><table><tr><th>장</th><th>문항 번호</th><th>수</th><th>틀린 수</th></tr>{diag}</table></div></div></div>''')

# ---------------- 해설 ----------------
def xcard(q):
    lab, c = TAG[q['kind']]
    k = q['kind']
    if k == 'es':
        a = f'<div class="ab2">모범답안</div><div class="model">{q["ans"]}</div>'
    elif k == 'fig':
        a = '<div class="ab2">정답</div><div class="lbla">' + ''.join(f'<div><b>{x}</b>{y}</div>' for x, y in q['labels']) + '</div>'
    elif k == 'box':
        a = '<div class="ab2">정답</div><div class="lbla">' + ''.join(f'<div><b>({i + 1})</b>{y}</div>' for i, y in enumerate(q['blanks'])) + '</div>'
    else:
        a = f'<div><span class="ab">정답</span> <b class="big">{q["ans"]}</b></div>'
    why = ''.join(f'<div>{w}</div>' for w in q['why'])
    keys = ('<div class="keys">🔑 핵심어 ' + ''.join(f'<span>{x}</span>' for x in q['keys']) + '</div>') if q['keys'] else ''
    return f'<div class="xq"><div class="qh"><b>{q["no"]}</b><span class="qt" style="background:{c}">{lab}</span>{chtag(q["ch"])}<span class="st">{q["pts"]:g}점</span></div><div class="xk">{q["ko"]}</div>{a}<div class="why">{why}</div>{keys}</div>'

def xpages(part, title, qs, per, cols):
    for s in range(0, len(qs), per):
        grp = qs[s:s + per]
        page(part, f'{title} — {nos(grp)}', f'<div class="xg" style="column-count:{cols}">' + ''.join(xcard(q) for q in grp) + '</div>')

xpages('해설 I', '정답·해설 True / False', by('tf'), 8, 3)
xpages('해설 II', '정답·해설 객관식 2개 고르기', by('mc2'), 6, 2)
xpages('해설 III', '정답·해설 그림 각주', by('fig'), 3, 2)
xpages('해설 IV', '정답·해설 단어 박스 빈칸', by('box'), 4, 2)
xpages('해설 V', '정답·해설 서술형', by('es'), 2, 2)

ai = [i for i, p in enumerate(PAGES) if 'ANSWER KEY' in p['html'] or '해설' in p['html'].split('class="pt"')[0]]
new = annotate.annotate_chapter([PAGES[i]['html'] for i in ai], 'F8')
for i, h in zip(ai, new):
    PAGES[i]['html'] = h

# ---------------- 표지 (기말 마스터와 같은 .cover4) ----------------
LVF = os.path.join(D, 'mlevels8.json')
LV = json.load(open(LVF)) if os.path.exists(LVF) else {}
first = {}
for i, p in enumerate(PAGES):
    first.setdefault(p['html'].split('class="part">')[1].split('<')[0], i + 2)
toc = ''.join(f'<div class="row"><span class="n">{a.replace("PART ", "").replace("ANSWER KEY", "✓").replace("해설 I", "해")}</span><span class="nm">{b}<span>{c}</span></span><span class="pgn">{first.get(a, "")}</span></div>' for a, b, c in [
    ('PART I', 'True / False', f'{rng("tf")}번 · 각 1점'), ('PART II', '객관식 2개 고르기', f'{rng("mc2")}번 · 각 3점'), ('PART III', '그림 각주', f'{rng("fig")}번 · 각 4점'),
    ('PART IV', '단어 박스 빈칸', f'{rng("box")}번 · 각 3점'), ('PART V', '서술형', f'{rng("es")}번 · 각 7.5점'), ('ANSWER KEY', '정답표 · 배점 · 약점 진단', ''), ('해설 I', '정답·해설', '보기별 오답 이유 · 한글 번역')])
parts = ''.join(f'<div class="cv-p" style="border-top-color:{COLORS[c]}"><div class="a">{c}장</div><div class="b">{len(cnt[c])}문항</div></div>' for c in CHS)
cover = f'''<section class="pg cover4">
<div class="cv-left"><div class="cv-k">PHAR272 · HUMAN PHYSIOLOGY · 기말고사 실전 모의고사</div>
<div class="cv-h"><span class="t1">인체생리학 기말</span><svg class="t2" width="560" height="104" viewBox="0 0 560 104"><defs><linearGradient id="cvg" x1="0" y1="0" x2="1" y2=".35"><stop offset="0" stop-color="#c2410c"/><stop offset="1" stop-color="#5b3fd6"/></linearGradient></defs><text x="0" y="88" fill="url(#cvg)" font-family="Pretendard" font-size="92" font-weight="900" letter-spacing="-4">통합모의고사</text></svg><span class="t3">8 · 9 · 10 · 11 · 13 · 14 · 16장</span></div>
<div class="cv-chips"><span class="cv-chip">T/F {len(by("tf"))}</span><span class="cv-chip">2개 고르기 {len(by("mc2"))}</span><span class="cv-chip">그림 각주 {len(by("fig"))}</span><span class="cv-chip">단어 박스 {len(by("box"))}</span><span class="cv-chip">서술 {len(by("es"))}</span></div>
<div class="cv-txt"><span class="r">실제 시험처럼 40분 타이머를 켜고 풀기.</span> 시험 12/14(월) · 교수님 "다음 시험은 문제 수를 줄임"(10/29) → <b>40문항 · 40분</b>.<br>
문제지는 실제 시험처럼 <b>영어로만</b>, 답은 <b>한글</b>로 · 한글 번역은 해설 페이지에.<br>
다 푼 뒤 <b>정답표</b>로 채점 → <b>해설</b>에서 틀린 보기의 이유 확인 → <b>약점 진단표</b>로 마스터 노트 복습.<br>
그림 각주에 🎯 <b>MAP 결정 요인 총정리 그림</b>("그림 주고 해석") 포함 · 그림·단어 박스는 마스터에 없는 새 그림·새 과정.</div>
<div class="cv-stats">
<div class="cv-st"><b>{len(Q)}</b><span>문항<br>총 100점</span></div>
<div class="cv-st"><b>40</b><span>분<br>실전 타이머</span></div>
<div class="cv-st"><b>7</b><span>장<br>8 ~ 16장</span></div>
<div class="cv-st"><b>2</b><span>서술형<br>장 통합</span></div></div></div>
<div class="cv-toc"><div class="t">CONTENTS</div>{toc}</div>
<div class="cv-parts">{parts}</div>
<div class="cv-src">인체생리학 기말 8–16장 마스터 노트와 짝을 이루는 실전 모의고사 · 강의 슬라이드 범위 + 교수님 강조(녹취록 12개) · 그림 © Cengage Learning</div>
</section>'''
css = open(os.path.join(D, 'style.css'), encoding='utf-8').read() + open(os.path.join(D, 'mstyle.css'), encoding='utf-8').read() + '''
.lblg{display:grid;grid-template-columns:repeat(4,1fr);gap:1.4mm 2.4mm;margin-top:1.6mm}
.lblg div{display:flex;align-items:center;gap:1.2mm;font-size:8.4pt}
.lblg b{color:#1d2747;min-width:5mm}
.lblg span{flex:1;height:6.4mm;border:1.2px solid #e9b896;border-radius:1.2mm;background:#fff}
.lbla{display:grid;grid-template-columns:1fr 1fr;gap:.6mm 3mm;font-size:8.4pt;margin:.6mm 0 1mm}
.lbla b{color:#d9622b;margin-right:1.4mm}
.mq .figq img{max-width:100%}
.pb.L0 .mq ol.chs .e{font-size:8.4pt}.pb.L1 .mq ol.chs .e{font-size:8.1pt}.pb.L2 .mq ol.chs .e{font-size:7.8pt}
.pb.L1 .mq .qb .e,.pb.L2 .mq .qb .e{font-size:8.5pt}
.pb.L0 .xq .why{font-size:8.3pt}.pb.L1 .xq .why{font-size:8pt;line-height:1.45}.pb.L2 .xq .why{font-size:7.7pt;line-height:1.4}
.pb.L1 .xk,.pb.L2 .xk{font-size:7.8pt}.pb.L2 .xq{padding:2mm 2.6mm;margin-bottom:2.4mm}
'''
secs = [cover]
for i, p in enumerate(PAGES):
    h = p['html']
    if '<div class="pb ' in h:
        h = h.replace('<div class="pb ', f'<div class="pb L{LV.get(str(i + 2), -1)} ', 1)
    secs.append(f'<section class="pg" style="--c:{ACC}" data-t="{p["title"]}">{h}<div class="foot"><span>인체생리학 · 기말 8–16장 통합모의고사</span><span>{i + 2}</span></div></section>')
open(os.path.join(D, 'mout8.html'), 'w', encoding='utf-8').write(
    f'<!doctype html><html lang="ko"><head><meta charset="utf-8"><title>인체생리학 기말 통합모의고사</title><style>{css}</style></head><body>{"".join(secs)}</body></html>')
print('pages', len(secs))
