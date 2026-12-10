# -*- coding: utf-8 -*-
"""기말 통합모의고사 PDF: 표지 → 문제 6쪽 → 정답표 → 정답·해설 6쪽 → out.html"""
import os, re, importlib
import core
from hidecount import hide_counts

m = importlib.import_module("f_mock_final")
_raw = [h for k, h in core.PAGES if re.search(r'class="kicker">세트 \d+</div>', h)]
# 실제 시험처럼 약 15%(45문항 중 7개)만 정답 개수를 알려줌 — 세트마다 1개 이상, 단답·다답 섞어서
KEEP_KEYS = ["MMR 백신", "잠복기가 길어", "보조수용체", "항녹농균", "엽산 경로를", "폴리엔 항진균제", "진균을"]
KEEP = {}
for _si, _s in enumerate(m.SETS):
    for _qi, _q in enumerate(_s["qs"], 1):
        if any(k in _q["q"] for k in KEEP_KEYS):
            KEEP.setdefault(_si, set()).add(_qi)
assert sum(len(v) for v in KEEP.values()) == 7, KEEP
probs = [hide_counts(h, {qi: len(q["ans"]) for qi, q in enumerate(s["qs"], 1)}, KEEP.get(si, set()))
         for si, (h, s) in enumerate(zip(_raw, m.SETS))]
anss = [h for k, h in core.PAGES if re.search(r'class="kicker">세트 \d+ 해설</div>', h)]
assert len(probs) == len(anss) == len(m.SETS) == 6
nq = sum(len(s["qs"]) for s in m.SETS)
_starts, _c = [], 1
for _s in m.SETS:
    _starts.append(_c); _c += len(_s["qs"])
grid = "".join(
    f'<tr><td><b>{s["title"].split(" · ")[0]}</b></td><td>{s["title"].split(" · ", 1)[1]}</td>' +
    f'<td>{st}~{st + len(s["qs"]) - 1}</td></tr>'
    for st, s in zip(_starts, m.SETS))
CIR = core.MARKS["circle"]
key = "".join(
    f'<tr><td><b>{s["title"].split(" · ")[0]}</b></td>' +
    "".join(f'<td>{" ".join(CIR[a] for a in q["ans"])}</td>' for q in s["qs"]) +
    "".join("<td></td>" for _ in range(8 - len(s["qs"]))) + "</tr>"
    for s in m.SETS)
extra = """.bookcover{display:flex;flex-direction:column;justify-content:center;padding:16mm 22mm;background:#fbf8fd}
.bookcover .k{color:#7a1fb0;font-weight:700;font-size:13px;letter-spacing:.08em}
.bookcover h1{font-size:58px;color:#7a1fb0;margin:2mm 0 2mm;line-height:1.1}.bookcover h1 span{color:#d61f7a}
.bookcover .sub{font-size:16px;color:#333;margin-bottom:4mm}.bookcover .t th{background:#7a1fb0;color:#fff}
.bookcover .t td,.bookcover .t th{font-size:13px;padding:1.3mm 2mm;text-align:center}
.kicker{white-space:nowrap}
.bookcover .t.key{table-layout:fixed;width:100%}.bookcover .t.key td:first-child,.bookcover .t.key th:first-child{width:9%}
.isbody.b20 .setbox.img li img{max-height:calc(17.5mm * var(--s,1))}
.boxmap{font-size:.78em;line-height:1.45;background:#f6effb;border:1px solid #e5d3f2;border-radius:1.4mm;padding:1mm 2mm;margin-bottom:1.6mm;grid-column:1/-1}
.boxmap b{color:#7a1fb0;margin-right:1.5mm}"""
from bookcover import cover2v
_t = [s["title"] for s in m.SETS]
pages = [cover2v(
    "기말 대비", "통합모의고사", "바이러스 16 · 항생물질 24 · 진핵 5",
    "바이러스 ① → 바이러스 ② → β-락탐 구조 → 정균 → 구조(3~5편) → 진핵 미생물",
    [f"6세트 · {nq}문항", "바이러스 16", "항생물질 24", "진핵 미생물 5", "20지선다 3세트", "부정형 없음"],
    ['<span class="r">시험 구성 = 바이러스 16 + 항생물질 24 + 진핵 미생물 5 = 45문항</span> · <b>12/11(금) 17시, 217호</b>.',
     "교수님 예고: <b>구조 + 보기 ~20개</b>(항녹농균 · 세파마이신) · <b>정균</b>은 박스에서 골라내기 · 부정형 X.",
     "각 편 <b>사실 목록·요약에 있는 것만</b> 출제 · 시간 재고 한 번에 → 정답표로 채점.",
     "★ = 교수님이 시험·국시 출제를 직접 말한 것."],
    [("A", "바이러스 ① 파라믹소·랍도·번야·인플루엔자", "8문항", "2"),
     ("B", "바이러스 ② 항바이러스제·레트로·HBV", "8문항", "3"),
     ("C", "★ β-락탐 구조 · 보기 20", "8문항", "4"),
     ("D", "★ 정균 · 작용 위치 · 보기 20", "8문항", "5"),
     ("E", "★ 단백질·핵산·항진균 구조 · 보기 20", "8문항", "6"),
     ("F", "진핵 미생물 · 보기 11", "5문항", "7"),
     ("✓", "정답표 · 해설", "Answer key", "8")],
    [("16", "바이러스<br>2세트"), ("24", "항생물질<br>20지선다 3세트"), ("5", "진핵 미생물<br>1세트"), ("12/11", "시험<br>금 17시")],
    [("바이러스 16", "광견병 · 홍역 · 한타 · 인플루엔자 약 · '라테' · HBsAg"),
     ("구조 20지선다", "항녹농균 · 세파마이신 · 카바페넴 · 폴리엔 · 플루사이토신"),
     ("정균 20지선다", "STT LCM + 스펙티노마이신 · 30S/50S · 작용 위치"),
     ("진핵 미생물 5", "말라리아 · 톡소플라즈마 · 칸디다 · 크립토코커스")],
    "근거: 기말_사실목록_항생제1~5 · 진핵미생물 · 바이러스 편 요약 · 녹취록 수업1~17", t2_size=80)]
import re as _re
_L = "ABCDEF"
pages += [_re.sub(r'class="kicker">세트 (\d+)</div>', lambda mm: f'class="kicker">세트 {_L[int(mm.group(1))-1]}</div>', p, 1) for p in probs]
pages.append(f'''<section class="page bookcover"><div class="k">여기부터 채점</div><h1>정답표 · <span>해설</span></h1>
<table class="t key"><thead><tr><th>세트</th>{"".join(f"<th>{i}</th>" for i in range(1, 9))}</tr></thead><tbody>{key}</tbody></table>
<div class="sub" style="margin-top:3mm">자세한 해설은 다음 쪽부터 (세트 순서 동일)</div></section>''')
# 20지선다 해설 쪽 맨 위: 보기 번호 ↔ 약 이름 대응표 (그림 보기도 이름 확인 가능)
NAMES = {"piperacillin": "피페라실린", "ticarcillin": "티카실린", "carbenicillin": "카베니실린", "methicillin": "메티실린",
         "oxacillin": "옥사실린", "ampicillin": "암피실린", "amoxicillin": "아목시실린", "penG": "페니실린 G",
         "cefoxitin": "세폭시틴", "cefotetan": "세포테탄", "moxalactam": "모살락탐", "flomoxef": "플로목세프",
         "cefazolin": "세파졸린", "cefepime": "세페핌", "ceftaroline": "세프타롤린", "imipenem": "이미페넴",
         "meropenem": "메로페넴", "aztreonam": "아즈트레오남", "clavulanate": "클라불란산", "sulbactam": "설박탐",
         "amphotericinB": "암포테리신 B", "nystatin": "니스타틴", "flucytosine": "플루사이토신", "terbinafine": "터비나핀",
         "tolnaftate": "톨나프테이트", "trimethoprim": "트리메토프림", "prontosil": "프론토실", "nalidixic": "날리딕스산",
         "norfloxacin": "노르플록사신", "rifamycin": "리파마이신", "actinomycinD": "액티노마이신 D",
         "daunorubicin": "다우노루비신", "doxorubicin": "독소루비신", "mitomycinC": "마이토마이신 C", "cisplatin": "시스플라틴",
         "tetracycline": "테트라사이클린 계열 골격", "erythromycin": "에리스로마이신", "chloramphenicol": "클로람페니콜",
         "streptomycin": "스트렙토마이신", "vancomycin": "반코마이신"}
CIR20 = core.MARKS["circle"]
for _i, (_s, _a) in enumerate(zip(m.SETS, anss)):
    if len(_s["box"]) == 20:
        lab = " · ".join(f'{CIR20[k]} {NAMES.get(t[4:], t[4:]) if t.startswith("img:") else t}' for k, t in enumerate(_s["box"]))
        anss[_i] = _a.replace('<div class="sbody anspage">', f'<div class="sbody anspage"><div class="boxmap"><b>보기 대응</b> {lab}</div>', 1)
# 20지선다 오답 묶음 줄: 앞의 전체 번호(빨강)와 뒤 그룹 번호가 겹치므로 앞쪽 전체 번호는 숨김
anss = [_re.sub(r'<b class="lab">[①-⑳]+</b>(?=[①-⑳])', '', a) for a in anss]
pages += [_re.sub(r'class="kicker">세트 (\d+) 해설</div>', lambda mm: f'class="kicker">{_L[int(mm.group(1))-1]} 해설</div>', p, 1) for p in anss]
css = open(os.path.join(os.path.dirname(__file__), "style.css"), encoding="utf-8").read()
body = "\n".join(p.replace('<section class="page', f'<section data-pn="{i + 1}" class="page', 1) for i, p in enumerate(pages))
open(os.path.join(os.path.dirname(__file__), "out.html"), "w", encoding="utf-8").write(
    f'<!doctype html><html lang="ko"><head><meta charset="utf-8"><title>약품미생물학 기말 통합모의고사</title>'
    f'<style>{css}{extra}</style></head><body>{body}</body></html>')
print("pages", len(pages), "questions", nq)
