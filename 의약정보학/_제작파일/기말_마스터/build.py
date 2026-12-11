# -*- coding: utf-8 -*-
"""의약정보학 기말 통합 마스터 노트 빌드 — 중간고사 마스터와 같은 디자인
(297×186mm, Pretendard, 본문 9.5pt·표 8.9pt·카드 제목 10.1pt·머리글 13.9pt·풀이 8.1pt·바닥글 6.8pt).
python3 build.py → index.html, node render.js out.pdf"""
import importlib
import os
import re
import sys

D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, D)
FONT = os.environ.get("PRET_DIR", "")

import gloss  # noqa: E402

MODS = ["c00_front", "c10_pubmed", "c20_endnote", "c30_dle", "c90_final"]
PAGES = []
for m in MODS:
    PAGES += importlib.import_module(m).P
import json  # noqa: E402
SPLIT = set(json.load(open(os.path.join(D, "split.json"), encoding="utf-8"))) if os.path.exists(os.path.join(D, "split.json")) else set()


def _w(c):
    t = c[2]
    return len(re.sub(r"<[^>]+>", "", t)) + 45 * t.count("<tr") + 40 * t.count("<li") + 60


def _cols(cards, k, extra=0):
    tot = sum(_w(c) for c in cards) + extra; out = [[]]; acc = extra
    for c in cards:
        left = len(cards) - sum(len(o) for o in out)
        if out[-1] and len(out) < k and (acc >= tot * len(out) / k or left <= k - len(out)):
            out.append([])
        out[-1].append(c); acc += _w(c)
    return out


def _split(pg):
    cards = [c for col in pg["cols"] for c in col]
    if len(cards) < 2:
        return [pg]
    k = len(pg["cols"])
    ex = _w(("", "", pg["sum"])) * 1.25 if pg.get("sum") else 0
    tot = sum(_w(c) for c in cards) + ex; acc = ex; cut = 1
    for n, c in enumerate(cards):
        acc += _w(c)
        if acc >= tot * 0.5:
            cut = max(1, n + (1 if acc - _w(c) / 2 < tot * 0.52 else 0)); break
    cut = min(cut, len(cards) - 1)
    A, B = cards[:cut], cards[cut:]
    ka, kb = min(k, len(A)), min(k, len(B))
    g = {1: "g1", 2: "g2", 3: "g3", 4: "g4"}
    ca, cb = _cols(A, ka, ex), _cols(B, kb)
    p1 = dict(pg, cols=ca, g=g[len(ca)], _sp=True)
    p2 = dict(pg, cols=cb, g=g[len(cb)], title=pg["title"] + " (계속)", sum=None, chev=None, _cont=True, _sp=True)
    return [p1, p2]


_np = []
for pg in PAGES:
    if pg["t"] == "s" and pg["title"] in SPLIT:
        _np += _split(pg)
    else:
        _np.append(pg)
PAGES = _np

FOOTS = {"c0": "의약정보학 · 기말고사 통합 마스터 노트", "c1": "의약정보학 · 1장 PubMed 결과 보기·보관하기",
         "c2": "의약정보학 · 2장 EndNote 사용하기", "c3": "의약정보학 · 3장 Drug Literature Evaluation",
         "c9": "의약정보학 · 기말고사 통합 마스터 노트"}

CSS = r"""
@page{size:297mm 186mm;margin:0}
*{box-sizing:border-box}
html,body{margin:0;padding:0;background:#fff}
body{font-family:'Pret',sans-serif;color:#1f2333;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.page{width:297mm;height:186mm;padding:8.5mm 10.5mm 9mm;position:relative;overflow:hidden;page-break-after:always;display:flex;flex-direction:column;font-size:var(--fs,12.7px);line-height:1.62;background:#fff}
.c0{--c:#4f46e5;--c2:#a5b4fc}.c1{--c:#ea580c;--c2:#fdba74}.c2{--c:#4f46e5;--c2:#a5b4fc}.c3{--c:#0f766e;--c2:#5eead4}.c9{--c:#db2777;--c2:#f9a8d4}
.hd{display:flex;align-items:center;gap:9px;flex:none;height:22px}
.hd .ch{background:#1e1b4b;color:#fff;font-weight:700;font-size:10.5px;border-radius:11px;padding:2px 10px;line-height:16px}
.hd .pt{color:var(--c);font-weight:800;font-size:10.5px;letter-spacing:.04em}
.hd h1{margin:0;font-size:18.5px;font-weight:800;color:#1a1f36;white-space:nowrap}
.hd .ln{flex:1;height:2px;background:linear-gradient(90deg,var(--c),var(--c2) 40%,rgba(255,255,255,0));border-radius:2px;margin:0 6px}
.hd .sl{font-size:9.5px;color:#9aa0ad;white-space:nowrap}
.chev{display:flex;margin-top:9px;flex:none}
.chev div{flex:1;color:#fff;text-align:center;padding:5px 14px 5px 22px;margin-right:-8px;clip-path:polygon(0 0,calc(100% - 14px) 0,100% 50%,calc(100% - 14px) 100%,0 100%,14px 50%);font-weight:800;font-size:12.5px;line-height:1.3}
.chev div:first-child{clip-path:polygon(0 0,calc(100% - 14px) 0,100% 50%,calc(100% - 14px) 100%,0 100%);padding-left:14px}
.chev div span{display:block;font-weight:400;font-size:10px;opacity:.9}
.grid{display:grid;gap:11px;margin-top:11px;flex:1;min-height:0}
.g1{grid-template-columns:1fr}.g2{grid-template-columns:1fr 1fr}.g3{grid-template-columns:1fr 1fr 1fr}.g4{grid-template-columns:repeat(4,1fr)}
.g12{grid-template-columns:1fr 2fr}.g21{grid-template-columns:2fr 1fr}
.col{display:flex;flex-direction:column;gap:11px;min-width:0;min-height:0}
.col>.card:last-child{flex:1}
.card{background:#fff;border:1px solid #e3e6ef;border-radius:12px;padding:10px 14px;min-width:0;overflow:hidden}
.card .ct{font-weight:800;color:#1a1f36;margin-bottom:5px;font-size:1.06em}
.card.v{background:#eef0fb;border-color:#dfe2f6;border-left:5px solid #4f46e5}.card.v .ct{color:#3a3f6b}
.card.p{background:#fdf1f3;border-color:#f7d3da}.card.p .ct{color:#c62839}
.card.y{background:#fffbea;border-color:#f5e6ad}.card.y .ct{color:#9a5b00}
.card.g{background:#edf7ef;border-color:#c9e8cf}.card.g .ct{color:#1f7a3f}
.card.b{background:#eef4ff;border-color:#d2e0fb}.card.b .ct{color:#1d4ed8}
.card.sum .tx{font-weight:700;font-size:1.04em;line-height:1.75}
p{margin:0 0 4px}ul,ol{margin:0 0 4px;padding-left:1.3em}li{margin:0 0 2px}
table.t{border-collapse:collapse;width:100%;margin:2px 0 6px;font-size:.937em}
table.t th{background:#f3f4f8;color:#2a2f4f;text-align:left;font-weight:700;padding:3px 7px;border:none}
table.t td{border:none;border-bottom:1px solid #e8eaf1;padding:4px 7px;vertical-align:top}
table.t tr:last-child td{border-bottom:none}
y{background:#fff3b0;border:1px solid #e8cf62;border-radius:4px;padding:0 4px;font-weight:700;-webkit-box-decoration-break:clone;box-decoration-break:clone}
g{background:#d3f3da;border:1px solid #9fd8ac;border-radius:4px;padding:0 4px;-webkit-box-decoration-break:clone;box-decoration-break:clone}
pk{background:#ffdbe5;border:1px solid #f4a5bb;border-radius:4px;padding:0 4px;font-weight:700;-webkit-box-decoration-break:clone;box-decoration-break:clone}
.gl{color:#7a6fc0;font-size:.85em;font-weight:400}
.tg{display:inline-block;font-size:.78em;font-weight:700;color:#fff;border-radius:5px;padding:0 7px;margin-right:4px;vertical-align:1px;line-height:1.6}
.tg.j{background:#db2777}.tg.h{background:#1d4ed8}.tg.n{background:#7c3aed}
.tg.bl{background:#c2410c}.tg.sa{background:#ea580c}.tg.es{background:#dc2626}.tg.ca{background:#0f766e}.tg.mt{background:#2563eb}.tg.tf{background:#0d9488}
.bx{display:inline-block;min-width:5.4em;height:1.5em;border:1.4px solid #8b85c9;border-radius:6px;vertical-align:-.4em;margin:0 3px;background:#fff;position:relative}
.bx::before{counter-increment:bx;content:counter(bx);position:absolute;left:4px;top:50%;transform:translateY(-50%);width:1.15em;height:1.15em;border:1px solid #b9b4e3;border-radius:50%;font-size:.62em;line-height:1.1em;text-align:center;color:#8b85c9}
/* 문제 */
.qgrid{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin-top:11px;flex:1;min-height:0}
.q{display:flex;flex-direction:column;border:1px solid #e3e6ef;border-radius:12px;min-height:0;overflow:hidden;background:#fff;counter-reset:bx}
.q .top{padding:9px 13px 0;display:flex;flex-direction:column;flex:1;min-height:0}
.q .qh{display:flex;align-items:center;gap:4px;margin-bottom:4px}
.q .qn{font-weight:800;font-size:1.3em;color:#1a1f36;margin-right:6px}
.q .st{margin-left:auto;color:#3a3f6b;font-size:.95em;letter-spacing:1px}
.q .qt{margin:0 0 4px}
.q ol.op{list-style:none;padding:0;margin:0 0 4px;font-size:.96em}.q ol.op li{margin:1px 0}
.q .work{border:1px solid #e3e6ef;border-radius:9px;min-height:40px;flex:1 1 40px;margin:4px 0 10px;background:#fff;position:relative}
.q .work::before{content:'✎ 내 풀이';position:absolute;top:5px;left:9px;font-size:.78em;color:#a0a5b1}
.q .an{background:#e9f5ec;border-top:1px solid #cfe8d6;padding:8px 13px 9px;font-size:.92em;flex:none}
.q .an .a{font-weight:800;color:#1b6b3a;margin-bottom:3px;font-size:1.05em}
.q .an .a b.l{display:inline-block;background:#1b6b3a;color:#fff;border-radius:5px;padding:0 7px;font-size:.8em;margin-right:6px;vertical-align:1px}
.q .an .x{color:#4a4f60}
.ft{position:absolute;left:10.5mm;right:10.5mm;bottom:4mm;display:flex;justify-content:space-between;font-size:9px;color:#a0a5b1}
/* 표지 */
.cover{padding:11mm 13mm;background:radial-gradient(ellipse at 0% 0%,#fde2ef 0,rgba(253,226,239,0) 45%),radial-gradient(ellipse at 100% 0%,#e4e1fb 0,rgba(228,225,251,0) 50%),radial-gradient(ellipse at 100% 100%,#d9f5ea 0,rgba(217,245,234,0) 50%),radial-gradient(ellipse at 40% 60%,#eef0fd 0,rgba(238,240,253,0) 60%),#f7f6fd}
.cover .k{letter-spacing:.24em;font-size:10px;font-weight:700;color:#6b5fb5}
.cover h1{font-size:44px;line-height:1.16;margin:12px 0 10px;font-weight:900;background:linear-gradient(135deg,#3730a3,#5b3fd1 60%,#7c3aed);-webkit-background-clip:text;background-clip:text;color:transparent;display:inline-block}
.cover .s{font-size:15px;color:#343a5a;font-weight:500}
.cover .pills{display:flex;gap:7px;margin-top:13px;flex-wrap:wrap}
.cover .pill{border:1px solid #d9d6f1;border-radius:14px;padding:2px 11px;font-size:11px;font-weight:700;color:#3b3470;background:rgba(255,255,255,.85)}
.cover .note{margin-top:12px;font-size:12px;color:#3d4363;line-height:1.75}
.cover .note b{color:#1e1b4b}.cover .note .r{color:#db2777;font-weight:800}
.cover .stat{display:flex;gap:12px;margin-top:16px}
.cover .stat div{display:flex;align-items:center;gap:9px;background:rgba(255,255,255,.7);border:1px solid #e3e1f5;border-radius:12px;padding:9px 14px;min-width:136px}
.cover .stat b{font-size:28px;font-weight:900;line-height:1;background:linear-gradient(135deg,#4338ca,#0f766e);-webkit-background-clip:text;background-clip:text;color:transparent;border-left:3px solid #6d5fd8;padding-left:7px}
.cover .stat span{font-size:10px;color:#4b5175;line-height:1.4}
.cover .toc{position:absolute;right:13mm;top:11mm;width:98mm;background:rgba(255,255,255,.82);border:1px solid #e3e1f5;border-radius:14px;padding:11px 16px;box-shadow:0 6px 22px rgba(80,70,180,.08)}
.cover .toc .h{font-size:10px;letter-spacing:.22em;font-weight:800;color:#6b5fb5;margin-bottom:6px}
.cover .toc .r{display:flex;gap:10px;align-items:baseline;padding:6px 0;border-bottom:1px solid #ecebf6;font-size:11.5px}
.cover .toc .r:last-child{border-bottom:none}
.cover .toc .r i{font-style:normal;font-weight:800;color:#6b5fb5;width:20px}.cover .toc .r span{flex:1;font-weight:600;color:#2a2f4f}
.cover .toc .r em{font-style:normal;font-weight:400;color:#8a8fb0;font-size:10px;margin-left:4px}.cover .toc .r b{font-weight:400;color:#8a8fb0}
.cover .chs{position:absolute;left:13mm;right:13mm;bottom:15mm;display:grid;grid-template-columns:repeat(4,1fr);gap:12px}
.cover .chs div{background:rgba(255,255,255,.8);border:1px solid #e3e1f5;border-top:4px solid var(--c);border-radius:11px;padding:9px 12px;font-size:10.5px;color:#5d6386}
.cover .chs b{display:block;font-size:14px;color:#1e1b4b;margin-bottom:3px}
.cover .src{position:absolute;left:13mm;bottom:7mm;font-size:9.5px;color:#8a8fb0}
"""

FIT = r"""
<script>
document.fonts.ready.then(()=>{
 const rep=[];
 document.querySelectorAll('.page:not(.cover)').forEach((pg,i)=>{
  let fs=12.7, g=0;
  const over=()=>{
    if(pg.scrollHeight>pg.clientHeight+1) return true;
    for(const e of pg.querySelectorAll('.grid,.qgrid,.q,.card,.q .top')) if(e.scrollHeight>e.clientHeight+1) return true;
    for(const w of pg.querySelectorAll('.q .work')) if(w.clientHeight<38) return true;
    return false;};
  const mn=parseFloat(pg.dataset.min||'12.05');
  while(over() && fs>mn && g++<60){fs-=0.15;pg.style.setProperty('--fs',fs+'px');}
  if(over()) rep.push(pg.dataset.t||('#'+(i+2)));
 });
 document.body.dataset.rep=JSON.stringify(rep);
 document.body.dataset.ready='1';
});
</script>
"""


def fonts():
    if not FONT:
        return ""
    m = {400: "Regular", 500: "Medium", 600: "SemiBold", 700: "Bold", 800: "ExtraBold", 900: "Black"}
    return "".join(f"@font-face{{font-family:'Pret';font-weight:{w};src:url('file://{FONT}/Pretendard-{n}.woff2') format('woff2')}}" for w, n in m.items())


def marks(s):
    s = re.sub(r"==(.+?)==", r"<y>\1</y>", s)
    s = re.sub(r"\+\+(.+?)\+\+", r"<g>\1</g>", s)
    s = re.sub(r"!!(.+?)!!", r"<pk>\1</pk>", s)
    return s.replace("[ ]", '<span class="bx"></span>')


def card(c):
    kind, title, body = c[0], c[1], c[2]
    t = f'<div class="ct">{title}</div>' if title else ""
    return f'<div class="card {kind}">{t}{body}</div>'


def foot(i, cls):
    return f'<div class="ft nogl"><span>{FOOTS.get(cls, FOOTS["c0"])}</span><span>{i}</span></div>'


def head(pg):
    return (f'<div class="hd nogl"><span class="ch">{pg["ch"]}</span><span class="pt">{pg.get("pt","")}</span>'
            f'<h1>{pg["title"]}</h1><span class="ln"></span><span class="sl">{pg.get("sl","")}</span></div>')


def chev(pg):
    if not pg.get("chev"):
        return ""
    cols = ["#5b4fe0", "#5246d8", "#4a3fce", "#4237c3", "#3a30b6", "#3229a7", "#2b2496", "#252085"]
    return '<div class="chev nogl">' + "".join(
        f'<div style="background:{cols[k % 8]}">{a}<span>{b}</span></div>' for k, (a, b) in enumerate(pg["chev"])) + "</div>"


def summary_page(i, pg):
    cols = [list(c) for c in pg["cols"]]
    if pg.get("sum"):
        cols[0].insert(0, ("v sum", "한 줄 요약", f'<div class="tx">{pg["sum"]}</div>'))
    html = "".join('<div class="col">' + "".join(card(c) for c in col) + "</div>" for col in cols)
    return f'<section class="page {pg["cls"]}" data-t="{pg["title"].replace(chr(34), "&quot;")}" data-min="{11.2 if pg.get("_sp") else 12.05}">{head(pg)}{chev(pg)}<div class="grid {pg.get("g","g3")}">{html}</div>{foot(i, pg["cls"])}</section>'


QN = [0]
TAGC = {"객관식": "n", "빈칸": "bl", "단답": "sa", "서술": "es", "계산": "ca", "짝짓기": "mt", "O / X": "tf"}


def qbox(q):
    QN[0] += 1
    tags = []
    for k, v in q.get("tags", []):
        if k == "j":
            tags.append('<span class="tg j">기출 복기</span>')
        elif k == "h":
            tags.append('<span class="tg h">교수님 강조</span>')
        else:
            tags.append(f'<span class="tg {TAGC.get(v, "n")}">{v}</span>')
    tags = tags[::-1]  # 유형 먼저, 기출 뒤 (중간고사 마스터 순서)
    ops = ""
    if q.get("op"):
        ops = '<ol class="op">' + "".join(f"<li>{'①②③④⑤⑥'[k]} {o}</li>" for k, o in enumerate(q["op"])) + "</ol>"
    star = "★" * q.get("star", 2) + "☆" * (3 - q.get("star", 2))
    return (f'<div class="q"><div class="top"><div class="qh"><span class="qn">Q{QN[0]}</span>{"".join(tags)}<span class="st">{star}</span></div>'
            f'<div class="qt">{q["q"]}</div>{ops}<div class="work"></div></div>'
            f'<div class="an"><div class="a"><b class="l">정답</b>{q["a"]}</div><div class="x">{q["x"]}</div></div></div>')


def question_page(i, pg):
    return f'<section class="page {pg["cls"]}">{head(pg)}<div class="qgrid">{"".join(qbox(q) for q in pg["qs"])}</div>{foot(i, pg["cls"])}</section>'


def raw_page(i, pg):
    return f'<section class="page {pg.get("cls","")}">{pg["html"]}</section>'


out = []
for pg in PAGES:
    i = len(out) + 1
    h = summary_page(i, pg) if pg["t"] == "s" else question_page(i, pg) if pg["t"] == "q" else raw_page(i, pg)
    out.append(marks(h) if "cover" in pg.get("cls", "") else gloss.apply(marks(h)))
finalp = next(k + 1 for k, pg in enumerate(PAGES) if pg.get("ch") == "FINAL")
PIDX = {}
for k, pg in enumerate(PAGES):
    if pg.get("pt") and not pg.get("_cont"):
        PIDX.setdefault(pg["pt"], k + 1)
html = "".join(out).replace("{TOTAL}", str(len(out))).replace("{NQ}", str(QN[0])).replace("{FINALP}", str(finalp))
html = re.sub(r"\{P:([^}]+)\}", lambda m: str(PIDX.get(m.group(1), "?")), html)
doc = (f"<!doctype html><html lang='ko'><head><meta charset='utf-8'><title>의약정보학 기말 마스터</title>"
       f"<style>{fonts()}{CSS}</style></head><body>{html}{FIT}</body></html>")
open(os.path.join(D, "index.html"), "w", encoding="utf-8").write(doc)
print("pages", len(out), "questions", QN[0])
