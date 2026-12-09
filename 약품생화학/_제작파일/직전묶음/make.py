"""시험 직전 묶음: 장별 요약노트의 🎤 체크리스트 + FINAL 쪽을 한 PDF로.
python3 make.py → out.pdf (index.html·stamp.html은 render.js가 PDF로)"""
import re, json, subprocess, os
from pypdf import PdfReader, PdfWriter

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..", "..")
SRC = [  # (장, 원본 PDF, [(원본 쪽, 제목)], 제작 폴더, 색)
    ("Ch.19–20", "Chap19_20", [(3, "🎤 교수님 강조 체크리스트 (수업 1–5)"), (165, "헷갈리는 짝"), (166, "숫자 · 공식 카드"), (167, "약어 총정리 1"), (168, "약어 총정리 2")], "ch19_20", "#d6336c", "001–052"),
    ("Ch.21–22", "Chap21_22", [(3, "🎤 교수님 강조 체크리스트 (수업 5·6·8·9 + 플립드)"), (183, "헷갈리는 짝"), (184, "숫자 · 짝 카드"), (185, "약물 표적 총정리")], "ch21_22", "#862e9c", "053–130"),
    ("Ch.23", "Chap23", [(3, "🎤 교수님 강조 체크리스트 (수업 10·11·12)"), (96, "헷갈리는 짝"), (97, "숫자 · 짝 카드"), (98, "약물 · 질환 총정리")], "ch23", "#4a1d5e", "131–165"),
]
TOTAL = 1 + sum(len(s[2]) for s in SRC)

def pairs(folder):
    s = open(os.path.join(HERE, "..", f"{folder}_요약노트", "c90_final.py")).read()
    i = s.find('id="f-pairs"'); j = s.find('dict(t="r"', i + 10)
    return [re.sub("<[^>]+>", "", r) for r in re.findall(r"<tr><td>(.*?)</td>", s[i:j])]

CSS = """
@page{size:297mm 210mm;margin:0}
*{box-sizing:border-box}
body{margin:0;font-family:'Pretendard','Noto Sans CJK KR','Noto Sans KR',sans-serif;color:#2c3038}
.pg{width:297mm;height:210mm;page-break-after:always;position:relative;overflow:hidden}
"""
cols, stamps, n = "", "", 2
for ch, pdf, pages, folder, c, qr in SRC:
    first = n
    rows = ""
    for _, title in pages:
        rows += f'<div class="r"><b style="background:{c}">p.{n}</b><span>{title}</span></div>'
        stamps += f'<div class="pg"><div class="st" style="background:{c}">묶음 {n} / {TOTAL} · {ch} · {title.replace("🎤 ","")}</div></div>'
        n += 1
    chips = "".join(f"<i>{k}</i>" for k in pairs(folder))
    cols += f'''<div class="col" style="--c:{c}"><div class="ch">{ch}<span>165문제 파일 {qr}번</span></div>{rows}
<div class="kw">헷갈리는 짝 (p.{first+1})</div><div class="chips">{chips}</div></div>'''

index = f"""<!doctype html><html><head><meta charset="utf-8"><style>{CSS}
.pg.ix{{background:#fbf9f4;padding:11mm 12mm 9mm;display:flex;flex-direction:column}}
.top{{display:flex;align-items:center;gap:12px;border-bottom:2px solid #9c36b5;padding-bottom:6px}}
.top .bd{{background:linear-gradient(120deg,#f06595,#9c36b5);color:#fff;font-weight:800;border-radius:9px;padding:4px 12px;font-size:14px}}
.top h1{{margin:0;font-size:21px;color:#4a1d5e}} .top .sb{{font-size:11.5px;color:#6b7686}}
.how{{margin:7px 0 8px;background:#fff0f6;border:1px solid #f3c4d9;border-radius:10px;padding:6px 12px;font-size:12px;line-height:1.65}}
.how b{{color:#c2255c}}
.grid{{flex:1;display:grid;grid-template-columns:1fr 1fr 1fr;gap:10px;min-height:0}}
.col{{background:#fff;border:1px solid #e6e1ea;border-top:5px solid var(--c);border-radius:12px;padding:8px 11px;display:flex;flex-direction:column}}
.ch{{font-size:19px;font-weight:800;color:var(--c);display:flex;align-items:baseline;justify-content:space-between}}
.ch span{{font-size:11px;font-weight:600;color:#6b7686}}
.r{{display:flex;align-items:center;gap:8px;font-size:12.5px;padding:4px 0;border-bottom:1px solid #f0edf3}}
.r b{{color:#fff;border-radius:7px;padding:1px 7px;font-size:11.5px;flex:none;min-width:36px;text-align:center}}
.kw{{margin-top:8px;font-size:11.5px;font-weight:800;color:var(--c)}}
.chips{{display:flex;flex-wrap:wrap;gap:4px;margin-top:4px}}
.chips i{{font-style:normal;font-size:10.8px;background:#f8f0fb;border:1px solid #ead8f2;border-radius:7px;padding:1px 6px}}
.ft{{font-size:10px;color:#8b8fa0;display:flex;justify-content:space-between;margin-top:6px}}
</style></head><body><div class="pg ix">
<div class="top"><span class="bd">시험 직전 묶음</span><div><h1>약품생화학 기말 — 🎤 교수님 강조 + FINAL 모음</h1><div class="sb">19–23장 요약노트(TB추가)에서 체크리스트 1쪽 + FINAL 쪽만 뽑음 · 165문제 풀다 막히면 여기부터</div></div></div>
<div class="how">📌 <b>쓰는 법</b>: 165문제 파일과 나란히 띄워 두고, 문제 번호로 장을 찾은 뒤 → <b>헷갈리는 짝 → 숫자 카드 → 약물</b> 순서로 확인. 여기에도 없으면 그 장 요약노트의 개념 페이지로.<br>
⚠️ 체크리스트 안의 <b>“개념 03(p.8)”</b> 같은 쪽수는 <b>원래 요약노트</b> 쪽수야 (이 묶음 쪽수는 각 쪽 오른쪽 위 「묶음 N / {TOTAL}」).</div>
<div class="grid">{cols}</div>
<div class="ft"><span>약품생화학 · Lehninger Ch.19–23 · 시험 직전 묶음</span><span>1 / {TOTAL}</span></div>
</div></body></html>"""
stamp = f"""<!doctype html><html><head><meta charset="utf-8"><style>{CSS}
html,body{{background:transparent}}
.st{{position:absolute;top:3mm;right:12mm;color:#fff;font-size:10.5px;font-weight:700;border-radius:8px;padding:2px 10px;white-space:nowrap}}
</style></head><body>{stamps}</body></html>"""
open(os.path.join(HERE, "index.html"), "w").write(index)
open(os.path.join(HERE, "stamp.html"), "w").write(stamp)
subprocess.run(["node", os.path.join(HERE, "render.js")], check=True, env={**os.environ, "NODE_PATH": subprocess.check_output(["npm", "root", "-g"], text=True).strip()})

w = PdfWriter()
w.append(PdfReader(os.path.join(HERE, "index.pdf")))
w.add_outline_item("색인", 0)
st = PdfReader(os.path.join(HERE, "stamp.pdf")).pages
k = 0
for ch, pdf, pages, *_ in SRC:
    r = PdfReader(os.path.join(ROOT, f"{pdf}_시험대비 요약노트(TB추가).pdf"))
    parent = w.add_outline_item(ch, len(w.pages))
    for p, title in pages:
        pg = r.pages[p - 1]
        pg.merge_page(st[k]); k += 1
        w.add_page(pg)
        w.add_outline_item(title, len(w.pages) - 1, parent=parent)
w.write(os.path.join(HERE, "out.pdf"))
print("pages", len(w.pages))
