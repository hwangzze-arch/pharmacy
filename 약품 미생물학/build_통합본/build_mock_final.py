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
pages = [f'''<section class="page bookcover"><div class="k">PHAR · MEDICAL MICROBIOLOGY · 기말고사 12/11(금) 17시 · 217호</div>
<h1>기말 <span>통합모의고사</span></h1>
<div class="sub">5세트 × 9문항 = <b>{nq}문항</b> · 세트마다 보기 ①~⑪ · 문항마다 지정 개수 고르기 · 부정형 없음(교수님 "원래 부정으로 안 내지")</div>
<ul style="font-size:14px;line-height:1.7;margin:0 0 3mm 5mm">
<li>범위 = 바이러스 뒤 부분 · 항생제 1~5편 · 진핵 미생물 — 각 편 <b>사실 목록에 있는 것만</b> 출제</li>
<li>각 편 세트에 없던 것 보충: <b>광견병(물린 뒤 백신) · HTLV-1 · 인플루엔자 신약 · 리토나비어</b>, 국시형 <b>"구조를 말로 쓴"</b> 세파마이신 문항</li>
<li>시간을 재고 한 번에 풀기 → 뒤쪽 정답표로 채점 → 틀린 문항은 해당 편 요약으로</li></ul>
<table class="t"><thead><tr><th>세트</th><th>범위</th><th colspan="9">문항 번호</th></tr></thead><tbody>{grid}</tbody></table>
</section>''']
pages += [p.replace('class="kicker">세트 ', 'class="kicker">모의고사 세트 ', 1) for p in probs]
pages.append(f'''<section class="page bookcover"><div class="k">여기부터 채점</div><h1>정답표 · <span>해설</span></h1>
<table class="t"><thead><tr><th>세트</th>{"".join(f"<th>{i}</th>" for i in range(1, 10))}</tr></thead><tbody>{key}</tbody></table>
<div class="sub" style="margin-top:3mm">자세한 해설은 다음 쪽부터 (세트 순서 동일)</div></section>''')
pages += [p.replace('class="kicker">세트 ', 'class="kicker">모의고사 세트 ', 1) for p in anss]
css = open(os.path.join(os.path.dirname(__file__), "style.css"), encoding="utf-8").read()
body = "\n".join(p.replace('<section class="page', f'<section data-pn="{i + 1}" class="page', 1) for i, p in enumerate(pages))
open(os.path.join(os.path.dirname(__file__), "out.html"), "w", encoding="utf-8").write(
    f'<!doctype html><html lang="ko"><head><meta charset="utf-8"><title>약품미생물학 기말 통합모의고사</title>'
    f'<style>{css}{extra}</style></head><body>{body}</body></html>')
print("pages", len(pages), "questions", nq)
