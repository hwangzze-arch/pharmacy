# -*- coding: utf-8 -*-
"""기말 통합모의고사 PDF: 표지 → 문제 5쪽 → (구분) → 정답·해설 5쪽 → out.html"""
import os, re, importlib
import core

m = importlib.import_module("f_mock_final")
probs = [h for k, h in core.PAGES if re.search(r'class="kicker">세트 \d+</div>', h)]
anss = [h for k, h in core.PAGES if re.search(r'class="kicker">세트 \d+ 해설</div>', h)]
assert len(probs) == len(anss) == len(m.SETS) == 5
nq = sum(len(s["qs"]) for s in m.SETS)
grid = "".join(
    f'<tr><td><b>{s["title"].split(" · ")[0]}</b></td><td>{s["title"].split(" · ", 1)[1]}</td>' +
    "".join(f'<td>{(si - 1) * 9 + qi}</td>' for qi in range(1, 10)) + "</tr>"
    for si, s in enumerate(m.SETS, 1))
CIR = core.MARKS["circle"]
key = "".join(
    f'<tr><td><b>{s["title"].split(" · ")[0]}</b></td>' +
    "".join(f'<td>{" ".join(CIR[a] for a in q["ans"])}</td>' for q in s["qs"]) + "</tr>"
    for s in m.SETS)
extra = """.bookcover{display:flex;flex-direction:column;justify-content:center;padding:16mm 22mm;background:#fbf8fd}
.bookcover .k{color:#7a1fb0;font-weight:700;font-size:13px;letter-spacing:.08em}
.bookcover h1{font-size:58px;color:#7a1fb0;margin:2mm 0 2mm;line-height:1.1}.bookcover h1 span{color:#d61f7a}
.bookcover .sub{font-size:16px;color:#333;margin-bottom:4mm}.bookcover .t th{background:#7a1fb0;color:#fff}
.bookcover .t td{font-size:13px;padding:1.3mm 2mm;text-align:center}"""
from bookcover import cover2v
_t = [s["title"] for s in m.SETS]
pages = [cover2v(
    "기말 대비", "통합모의고사", "실제 형식 그대로 — 보기 11개 · 20개 섞어서",
    "바이러스 → β-락탐 구조 → 정균 → 구조(3~5편) → 진핵 미생물",
    [f"5세트 · {nq}문항", "구조 20지선다 2세트", "정균 20지선다 1세트", "부정형 없음", "녹취록 17개 기준"],
    ['<span class="r">범위 = 바이러스 뒤 부분 + 항생제 1~5편 + 진핵 미생물</span> · 시험 <b>12/11(금) 17시, 217호</b>.',
     "교수님 예고: <b>구조 + 보기 ~20개</b>(항녹농균 · 세파마이신) · <b>정균</b>은 박스에서 골라내기 · 부정형 X.",
     "각 편 <b>사실 목록에 있는 것만</b> 출제 · 시간 재고 한 번에 → 7쪽 정답표로 채점.",
     "★ = 교수님이 시험·국시 출제를 직접 말한 것."],
    [("A", "바이러스 (뒤 부분) · 보기 11", "Virus", "2"),
     ("B", "★ β-락탐 구조 · 보기 20", "Structures", "3"),
     ("C", "★ 정균 · 작용 위치 · 보기 20", "Bacteriostatic", "4"),
     ("D", "★ 단백질·핵산·항진균 구조 · 보기 20", "Structures", "5"),
     ("E", "진핵 미생물 · 보기 11", "Eukaryotes", "6"),
     ("✓", "정답표 · 해설", "Answer key", "7")],
    [(nq, "문항<br>5세트 × 9"), ("20", "지선다<br>3세트"), ("11", "지선다<br>2세트"), ("12/11", "시험<br>금 17시")],
    [("구조 20지선다", "항녹농균 · 세파마이신 · 카바페넴 · 폴리엔 · 플루사이토신"),
     ("정균 20지선다", "STT LCM + 스펙티노마이신 · 30S/50S"),
     ("바이러스", "광견병 · HTLV-1 · 인플루엔자 신약 · 리토나비어"),
     ("진핵 미생물", "말라리아 · 수면병 · 칸디다 · 크립토코커스")],
    "근거: 기말_사실목록_항생제1~5 · 진핵미생물 · 바이러스 편 요약 · 녹취록 수업1~17", t2_size=80)]
import re as _re
_L = "ABCDE"
pages += [_re.sub(r'class="kicker">세트 (\d+)</div>', lambda mm: f'class="kicker">세트 {_L[int(mm.group(1))-1]}</div>', p, 1) for p in probs]
pages.append(f'''<section class="page bookcover"><div class="k">여기부터 채점</div><h1>정답표 · <span>해설</span></h1>
<table class="t"><thead><tr><th>세트</th>{"".join(f"<th>{i}</th>" for i in range(1, 10))}</tr></thead><tbody>{key}</tbody></table>
<div class="sub" style="margin-top:3mm">자세한 해설은 다음 쪽부터 (세트 순서 동일)</div></section>''')
pages += [_re.sub(r'class="kicker">세트 (\d+) 해설</div>', lambda mm: f'class="kicker">{_L[int(mm.group(1))-1]} 해설</div>', p, 1) for p in anss]
css = open(os.path.join(os.path.dirname(__file__), "style.css"), encoding="utf-8").read()
body = "\n".join(p.replace('<section class="page', f'<section data-pn="{i + 1}" class="page', 1) for i, p in enumerate(pages))
open(os.path.join(os.path.dirname(__file__), "out.html"), "w", encoding="utf-8").write(
    f'<!doctype html><html lang="ko"><head><meta charset="utf-8"><title>약품미생물학 기말 통합모의고사</title>'
    f'<style>{css}{extra}</style></head><body>{body}</body></html>')
print("pages", len(pages), "questions", nq)
