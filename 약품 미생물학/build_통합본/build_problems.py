# -*- coding: utf-8 -*-
"""문제만 통합본: 각 편의 세트 문제 페이지를 그대로 모아 '문제 → (뒤에) 해설' 순으로 묶는다.
- 문항 내용은 각 편 모듈에서 그대로 가져옴(새로 쓰지 않음)
- MUST: 교수님이 녹취에서 시험·국시 출제를 직접 말한 문항만 '꼭' 배지 + 맨 앞 목록
사용: python3 build_problems.py  → out.html → node render.js <pdf>"""
import os, re, importlib
import core
from hidecount import hide_counts

MODS = [("f_virus", "바이러스"), ("f_abx1", "항생제 1편"), ("f_abx2", "항생제 2편"), ("f_abx3", "항생제 3편"),
        ("f_abx4", "항생제 4편"), ("f_abx5", "항생제 5편"), ("f_euk", "진핵 미생물")]
SHORT = {"f_virus": "바이러스", "f_abx1": "1편", "f_abx2": "2편", "f_abx3": "3편", "f_abx4": "4편", "f_abx5": "5편", "f_euk": "진핵"}

# (모듈, 세트, 문항): (이유, 근거)
MUST = {
    ("f_virus", 4, 1): ("타미플루 = NA 억제(방출 차단) — \"국시 빈출\"", "수업3 31:36~"),
    ("f_virus", 4, 2): ("항바이러스제 작용 기전 — \"국시 핵심\"", "수업4 35:16~"),
    ("f_virus", 6, 3): ("HIV+HBV 겸용 = 라미부딘·테노포비어('라테')", "수업5~6"),
    ("f_abx1", 4, 1): ("항포도상구균 페니실린 5개 — \"국시에도 나온다\"", "수업7"),
    ("f_abx1", 5, 1): ("항녹농균 페니실린 — 기말에 구조+보기 20개로 낸다고 예고", "수업8 15:34"),
    ("f_abx1", 8, 1): ("★ 예고 그대로: 구조 ~20개 중 항녹농균 페니실린 고르기", "수업8 15:34"),
    ("f_abx2", 3, 1): ("세파마이신 — 기말·국시 모두 출제 가능", "수업9 19:57"),
    ("f_abx2", 3, 2): ("옥사세펨 — \"기억해야\" 할 멤버", "수업9 23:52"),
    ("f_abx2", 3, 3): ("4세대 = 세피롬·세페핌 — \"4세대부터는 기억\"", "수업9 29:58"),
    ("f_abx2", 3, 4): ("5세대 = 세프타롤린·세프토비프롤", "수업9 32:24"),
    ("f_abx2", 4, 1): ("구조 보고 세파마이신 고르기", "수업9 19:57"),
    ("f_abx2", 7, 1): ("★ 예고 그대로: 구조 ~20개 중 세파마이신 고르기", "수업9 19:57"),
    ("f_abx3", 1, 6): ("국시 지시문에 '어디서 분리했는지'(속 이름)가 나옴", "수업9 39:39 · 수업10 29:13"),
    ("f_abx3", 2, 3): ("생산균 속 이름 (국시 지시문)", "수업10 29:13"),
    ("f_abx3", 4, 7): ("생산균 속 이름 (국시 지시문)", "수업10 29:13"),
    ("f_abx4", 4, 1): ("★ 정균 STT LCM + 스펙티노마이신 — 국시 키워드, 박스에서 골라내기", "수업12 34:00·38:15"),
    ("f_abx5", 1, 3): ("결핵 1차 HRZE — \"국가고시 볼 때도 나올 수 있다\"", "수업14 29:55"),
    ("f_abx5", 1, 4): ("결핵 2차 약 — 결핵 치료 국시 가능", "수업14 29:15·29:55"),
    ("f_abx5", 3, 1): ("★ 인터컬레이션 — \"국시에 굉장히 잘 나오는 아이템\"", "수업14 1:03:20"),
    ("f_abx5", 6, 9): ("★ 플루사이토신 구조 — \"요런 거는 잘 나오겠죠\"", "수업15 48:07"),
    ("f_abx5", 7, 1): ("★ 폴리엔 구조 — \"이게 폴리엔이구나 이거는 아셔야 돼요\"", "수업15 42:42"),
    ("f_abx5", 7, 2): ("★ 플루사이토신 구조", "수업15 48:07"),
}
for q in range(1, 10):
    MUST[("f_euk", 3, q)] = ("★ 말라리아 — \"국시에 나올 가능성도 없지 않아 있는 파트\"", "수업16 41:34")

BADGE = '<span class="must">꼭</span>'
CSS_EXTRA = """
.must{display:inline-block;background:#d61f7a;color:#fff;font-weight:800;border-radius:1.2mm;
  padding:0 1.4mm;margin-right:1.2mm;font-size:.82em;line-height:1.5;vertical-align:.08em}
.setitem.mustq{background:#fdeaf3;border-radius:1.5mm;outline:.5mm solid #f3b6d3}
.ansitem.mustq{background:#fdeaf3;border-radius:1.5mm}
.bookcover{display:flex;flex-direction:column;justify-content:center;padding:18mm 22mm;background:#fbf8fd}
.bookcover .k{color:#7a1fb0;font-weight:700;font-size:13px;letter-spacing:.08em}
.bookcover h1{font-size:64px;color:#7a1fb0;margin:3mm 0 2mm;line-height:1.1}
.bookcover h1 span{color:#d61f7a}
.bookcover .sub{font-size:20px;color:#333;margin-bottom:6mm}
.bookcover table{font-size:13px}
.bookcover .t th{background:#7a1fb0;color:#fff}
.mustlist td,.mustlist th{font-size:14px;padding:1.6mm 2mm;line-height:1.35}
"""

all_q, all_a, info = [], [], []
_GQ = [0]
for mod, label in MODS:
    del core.PAGES[:]
    del core.TOC[:]
    m = importlib.import_module(mod)
    sets = m.SETS
    probs = [h for k, h in core.PAGES if re.search(r'class="kicker">세트 \d+</div>', h)]
    anss = [h for k, h in core.PAGES if re.search(r'class="kicker">세트 \d+ 해설</div>', h)]
    assert len(probs) == len(anss) == len(sets), (mod, len(probs), len(anss), len(sets))
    for si, (hp, ha, s) in enumerate(zip(probs, anss, sets), 1):
        musts = [qi for qi in range(1, len(s["qs"]) + 1) if (mod, si, qi) in MUST]
        sh = SHORT[mod]
        hp = hp.replace(f'class="kicker">세트 {si}</div>', f'class="kicker">{sh}·{si}</div>', 1)
        ha = ha.replace(f'class="kicker">세트 {si} 해설</div>', f'class="kicker">{sh}·{si} 해설</div>', 1)
        if musts:
            hp = re.sub(r'(<h2>)(.*?)(</h2>)', lambda mm: f'{mm.group(1)}{mm.group(2)} <span class="must">꼭 {len(musts)}</span>{mm.group(3)}', hp, 1)
        for qi in musts:
            a = f'<div class="setitem"><div class="setq"><span class="num">{qi}.</span>'
            assert hp.count(a) == 1, (mod, si, qi)
            hp = hp.replace(a, f'<div class="setitem mustq"><div class="setq"><span class="num">{qi}.</span>{BADGE}', 1)
            b = f'<div class="ansitem"><div class="ansrow"><span class="num">{qi}.</span>'
            assert ha.count(b) == 1, (mod, si, qi)
            ha = ha.replace(b, f'<div class="ansitem mustq"><div class="ansrow"><span class="num">{qi}.</span>{BADGE}', 1)
        # 실제 시험처럼 약 15%만 개수 표시 (전체 문항 번호 기준 7개 중 1개꼴, 고정)
        _keep = {qi for qi in range(1, len(s["qs"]) + 1) if (_GQ[0] + qi) % 7 == 0}
        all_q.append(hide_counts(hp, {qi: len(q["ans"]) for qi, q in enumerate(s["qs"], 1)}, _keep))
        _GQ[0] += len(s["qs"])
        all_a.append(ha)
        info.append((mod, label, si, s))

# ---- 쪽 번호 계산: 표지 1 + 목록 N + 문제 + 해설 구분 1 + 해설
must_rows = []
for idx, (mod, label, si, s) in enumerate(info):
    for qi, q in enumerate(s["qs"], 1):
        if (mod, si, qi) in MUST:
            why, src = MUST[(mod, si, qi)]
            qt = re.sub(r"<[^>]+>", "", q["q"]).replace("★ ", "")
            qt = re.sub(r"\s*\(\d+개\)", "", re.sub(r"\d+개 고르시오", "모두 고르시오", qt))
            must_rows.append((idx, label, f"세트 {si}-{qi}", qt, why, src))
PER = 8
chunks = [must_rows[i:i + PER] for i in range(0, len(must_rows), PER)]
n_front = 1 + len(chunks)
q_start = n_front + 1
a_start = None  # 해설은 세트마다 문제 바로 뒤

core_css = open(os.path.join(os.path.dirname(__file__), "style.css"), encoding="utf-8").read()
pages = []
nq = sum(len(s["qs"]) for *_, s in info)
by_mod = []
for mod, label in MODS:
    ss = [(i, s) for i, (m2, l2, si, s) in enumerate(info) if m2 == mod]
    by_mod.append((label, len(ss), sum(len(s["qs"]) for _, s in ss),
                   sum(1 for r in must_rows if info[r[0]][0] == mod), q_start + 2 * ss[0][0], None))
toc_rows = "".join(f"<tr><td><b>{l}</b></td><td>{ns}세트 · {nqq}문항</td><td>{nm}</td><td>{p}쪽</td><td>{a}쪽</td></tr>"
                   for l, ns, nqq, nm, p, a in by_mod)
from bookcover import cover2v
_toc = [(str(i), f"{l} · {ns}세트 {nqq}문항", f"꼭 {nm}", str(p)) for i, (l, ns, nqq, nm, p, a) in enumerate(by_mod, 1)]
_toc = [("★", f"꼭 풀 문제 목록 · {len(must_rows)}문항", "Must-do", "2")] + _toc + [("✓", "세트마다 문제 → 바로 뒤 정답·해설", "Answers", "")]
pages.append(cover2v(
    "기말 대비", "문제만 통합본", "각 편 세트 그대로 · 해설은 바로 뒤",
    "바이러스 → 항생제 1~5편 → 진핵 미생물",
    [f"{len(info)}세트 · {nq}문항", f"꼭 {len(must_rows)}문항", "구조 20지선다 포함", "세트 바로 뒤 해설"],
    ['<span class="r">문항은 각 편 PDF와 똑같음</span>(새로 쓰지 않음) · 시험 <b>12/11(금) 17시, 217호</b>.',
     '<span class="must">꼭</span> = 교수님이 녹취에서 "시험·국시에 나온다/알아야 한다"고 직접 말한 문항만.',
     "1회독: 전부 풀기 → 2회독: 틀린 것 + 꼭 → 시험 직전: 꼭만.",
     "목록 쪽에 꼭 문항의 이유 · 녹취 근거 · 쪽수."],
    _toc,
    [(len(info), "세트<br>7개 편"), (nq, "문항<br>문제 먼저"), (len(must_rows), "꼭 문항<br>녹취 근거"), ("12/11", "시험<br>금 17시")],
    [("구조 20지선다", "항녹농균(1편) · 세파마이신(2편) · 카바페넴(3편) · 폴리엔(5편)"),
     ("정균 20지선다", "STT LCM + 스펙티노마이신 (4편)"),
     ("★ 국시 단골", "인터컬레이션 · 결핵 HRZE · 생산균 속 이름"),
     ("진핵 · 바이러스", "말라리아 · 타미플루 · 신규 항인플루엔자제")],
    "출처: 각 편 학습자료(f_virus · f_abx1~5 · f_euk) 세트 그대로 · 꼭 근거: 녹취록 수업3~16", t2_size=80))
for ci, ch in enumerate(chunks, 1):
    rows = "".join(f"<tr><td>{l}</td><td><b>{w}</b></td><td>{qt}</td><td>{why}</td><td>{src}</td><td>{q_start + 2 * idx}</td></tr>"
                   for idx, l, w, qt, why, src in ch)
    pages.append(f'''<section class="page spage vr"><header class="shead"><div class="kicker">꼭 풀 문제 {ci}/{len(chunks)}</div>
<h2>꼭 풀 문제 목록 — 녹취 근거 있는 것만</h2><div class="ssub">교수님이 "시험·국시에 나온다/알아야 한다"고 직접 말한 문항</div></header>
<div class="sbody"><table class="t mustlist"><thead><tr><th>편</th><th>문항</th><th>문제</th><th>왜 꼭?</th><th>녹취 근거</th><th>쪽</th></tr></thead><tbody>{rows}</tbody></table></div></section>''')
for _hq, _ha in zip(all_q, all_a):
    pages += [_hq, _ha]

body = "\n".join(p.replace('<section class="page', f'<section data-pn="{i + 1}" class="page', 1) for i, p in enumerate(pages))
doc = f'''<!doctype html><html lang="ko"><head><meta charset="utf-8"><title>약품미생물학 기말 문제만 통합본</title>
<style>{core_css}{CSS_EXTRA}</style></head><body>{body}</body></html>'''
open(os.path.join(os.path.dirname(__file__), "out.html"), "w", encoding="utf-8").write(doc)
print("pages", len(pages), "sets", len(info), "questions", nq, "must", len(must_rows), "q_start", q_start, "a_start", a_start)
