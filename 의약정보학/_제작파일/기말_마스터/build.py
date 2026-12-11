# -*- coding: utf-8 -*-
"""의약정보학 기말 통합 마스터 노트 빌드. python3 build.py → index.html, node render.js out.pdf"""
import importlib
import os
import re
import sys

D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, D)
FONT = os.environ.get("PRET_DIR", "")  # Pretendard woff2 폴더 (없으면 시스템 글꼴)

import gloss  # noqa: E402

MODS = ["c00_front", "c10_pubmed", "c20_endnote", "c30_dle", "c90_final"]
PAGES = []
for m in MODS:
    PAGES += importlib.import_module(m).P

FOOT = "의약정보학 · 기말고사 통합 마스터 노트 (PubMed 결과 관리 · EndNote · Drug Literature Evaluation)"

CSS = r"""
@page{size:297mm 210mm;margin:0}
*{box-sizing:border-box}
html,body{margin:0;padding:0;background:#fff}
body{font-family:'Pret','Noto Sans KR',sans-serif;color:#262a33;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.page{width:297mm;height:210mm;padding:9mm 11mm 13mm;position:relative;overflow:hidden;page-break-after:always;display:flex;flex-direction:column;font-size:var(--fs,11.6px);line-height:1.58}
.hd{display:flex;align-items:center;gap:10px;border-bottom:2px solid var(--c,#4c5fd5);padding-bottom:5px;flex:none}
.hd .ch{background:var(--c,#4c5fd5);color:#fff;font-weight:800;font-size:12px;border-radius:6px;padding:3px 9px}
.hd .pt{color:var(--c,#4c5fd5);font-weight:800;font-size:11px;letter-spacing:.06em}
.hd h1{margin:0;font-size:17.5px;font-weight:800;flex:1;color:#1f2433}
.hd .sl{font-size:10.5px;color:#7a8090}
.c1{--c:#e8590c}.c2{--c:#4c5fd5}.c3{--c:#0f8a7e}.c9{--c:#c2255c}.c0{--c:#5f3dc4}
.grid{display:grid;gap:9px;margin-top:9px;flex:1;min-height:0;align-content:start}
.g2{grid-template-columns:1fr 1fr}.g3{grid-template-columns:1fr 1fr 1fr}.g4{grid-template-columns:repeat(4,1fr)}
.g12{grid-template-columns:1fr 2fr}.g21{grid-template-columns:2fr 1fr}.g13{grid-template-columns:1fr 1.6fr}
.col{display:flex;flex-direction:column;gap:9px;min-width:0}
.card{background:#fff;border:1px solid #dfe3ec;border-radius:9px;padding:7px 11px;min-width:0}
.card .ct{font-weight:800;color:#2b3150;margin-bottom:3px;font-size:1.04em}
.card.y{background:#fff8dc;border-color:#f0d877}.card.y .ct{color:#7a5a00}
.card.p{background:#fff0f4;border-color:#f5b5c8}.card.p .ct{color:#b02455}
.card.g{background:#ecf8ef;border-color:#a9dbb5}.card.g .ct{color:#1f7a3f}
.card.b{background:#eef4ff;border-color:#b5cbf2}.card.b .ct{color:#2a55a8}
.card.v{background:#f4efff;border-color:#cdbdf2}.card.v .ct{color:#5f3dc4}
.sum{margin-top:8px;background:#fff8dc;border:1px solid #f0d877;border-left:5px solid #f0b400;border-radius:8px;padding:6px 12px;flex:none}
.sum b.l{color:#7a5a00;margin-right:6px}
p{margin:0 0 4px}ul,ol{margin:0 0 4px;padding-left:1.25em}li{margin:0 0 2px}
table.t{border-collapse:collapse;width:100%;margin:2px 0 5px;font-size:.94em;background:#fff}
table.t th{background:#eef1f8;color:#2b3150;text-align:left;font-weight:800}
table.t th,table.t td{border:1px solid #d9dee8;padding:2px 6px;vertical-align:top}
y{background:#ffe98a;padding:0 2px;border-radius:2px}g{background:#bff0c8;padding:0 2px;border-radius:2px}pk{background:#ffd3e0;padding:0 2px;border-radius:2px}
.gl{color:#6b5fb5;font-size:.88em;font-weight:400}
.tg{display:inline-block;font-size:.78em;font-weight:800;border-radius:5px;padding:0 6px;margin-right:3px;vertical-align:1px}
.tg.j{background:#ffd3e0;color:#9a1d48}.tg.h{background:#d9ecff;color:#1d5a95}.tg.s{background:#e3f6e1;color:#2a6b22}.tg.n{background:#fff0c2;color:#7a5a00}
.bx{display:inline-block;min-width:4.6em;height:1.45em;border:1.6px solid #5f3dc4;border-radius:4px;vertical-align:-.35em;margin:0 2px;background:#fff}
.bx.s{min-width:2.6em}.bx.l{min-width:8em}
/* 문제 페이지 */
.qgrid{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin-top:9px;flex:1;min-height:0}
.q{display:flex;flex-direction:column;border:1px solid #dfe3ec;border-radius:10px;padding:7px 10px;min-height:0;overflow:hidden;background:#fff}
.q .qh{display:flex;align-items:center;gap:5px;flex-wrap:wrap}
.q .qn{background:#262a33;color:#fff;font-weight:800;border-radius:6px;padding:0 7px;font-size:.92em}
.q .st{margin-left:auto;color:#e8a400;font-size:.9em;letter-spacing:-1px}
.q .qt{margin:4px 0 3px;font-weight:600}
.q ol.op{list-style:none;padding:0;margin:0 0 3px}.q ol.op li{margin:1px 0}
.q .work{border:1.5px dashed #c8c3b6;border-radius:8px;min-height:42px;flex:1 1 42px;margin:3px 0 5px;background:#fffdf7;position:relative}
.q .work::before{content:'✎ 내 풀이';position:absolute;top:2px;left:7px;font-size:.78em;color:#9a9486;font-weight:700}
.q .an{background:#effaf4;border:1px solid #b9e3c9;border-radius:8px;padding:5px 9px;font-size:.93em;flex:none}
.q .an .a{color:#0f6b52;font-weight:800;margin-bottom:2px}
.q .an .x{color:#a3264f}
.ft{position:absolute;left:11mm;right:11mm;bottom:5mm;display:flex;justify-content:space-between;font-size:9px;color:#9a9486;border-top:1px solid #e6e2d8;padding-top:3px}
/* 표지 */
.cover{background:#fff;padding:14mm 16mm}
.cover .bg{position:absolute;inset:0;background:radial-gradient(circle at 85% 15%,#ffe0ef 0,transparent 38%),radial-gradient(circle at 10% 90%,#dff7ef 0,transparent 40%),radial-gradient(circle at 70% 85%,#e3e9ff 0,transparent 35%);z-index:0}
.cover>*{position:relative;z-index:1}.cover .ft{position:absolute}
.cover .k{letter-spacing:.2em;font-size:11px;font-weight:800;color:#6c7280}
.cover h1{font-size:46px;line-height:1.18;margin:14px 0 10px;font-weight:900;background:linear-gradient(90deg,#e8590c,#c2255c 35%,#5f3dc4 65%,#0f8a7e);-webkit-background-clip:text;background-clip:text;color:transparent;display:inline-block}
.cover .s{font-size:15px;color:#3b4050;font-weight:600}
.cover .pills{display:flex;gap:8px;margin-top:16px;flex-wrap:wrap}
.cover .pill{border:1.5px solid #c9cde0;border-radius:16px;padding:3px 12px;font-size:12px;font-weight:700;color:#3b4050;background:#fff}
.cover .stat{display:flex;gap:12px;margin-top:20px}
.cover .stat div{background:#fff;border:1px solid #e3e6ef;border-radius:12px;padding:8px 14px;box-shadow:0 2px 8px rgba(40,40,80,.06)}
.cover .stat b{display:block;font-size:26px;font-weight:900;color:#5f3dc4;line-height:1.1}
.cover .stat span{font-size:11px;color:#6c7280}
.cover .toc{position:absolute;right:16mm;top:16mm;width:105mm;background:#fff;border:1px solid #e3e6ef;border-radius:12px;padding:10px 14px;box-shadow:0 2px 10px rgba(40,40,80,.07);font-size:12px}
.cover .toc .h{font-size:10px;letter-spacing:.2em;font-weight:800;color:#6c7280;margin-bottom:5px}
.cover .toc div.r{display:flex;gap:8px;padding:3px 0;border-bottom:1px dashed #e3e6ef}
.cover .toc div.r i{font-style:normal;color:#9a9486;width:22px}.cover .toc div.r span{flex:1}
.cover .chs{position:absolute;left:16mm;right:16mm;bottom:16mm;display:grid;grid-template-columns:repeat(4,1fr);gap:10px}
.cover .chs div{background:#fff;border:1px solid #e3e6ef;border-top:4px solid var(--c);border-radius:10px;padding:8px 11px;font-size:11px;color:#4a4f60}
.cover .chs b{display:block;font-size:13px;color:#1f2433;margin-bottom:2px}
"""

FIT = r"""
<script>
document.fonts.ready.then(()=>{
 const rep=[];
 document.querySelectorAll('.page:not(.cover)').forEach((pg,i)=>{
  let fs=11.6, g=0;
  const over=()=>{
    if(pg.scrollHeight>pg.clientHeight+1) return true;
    for(const e of pg.querySelectorAll('.grid,.qgrid,.q,.card')) if(e.scrollHeight>e.clientHeight+1) return true;
    for(const w of pg.querySelectorAll('.q .work')) if(w.clientHeight<34) return true;
    return false;};
  while(over() && fs>8.6 && g++<60){fs-=0.2;pg.style.setProperty('--fs',fs+'px');}
  if(over()) rep.push(i+2); else if(fs<9.6) rep.push('small:'+(i+2));
 });
 document.body.dataset.rep=rep.join(',');
 document.body.dataset.ready='1';
});
</script>
"""


def fonts():
    if not FONT:
        return ""
    m = {400: "Regular", 600: "SemiBold", 700: "Bold", 800: "ExtraBold", 900: "Black"}
    return "".join(f"@font-face{{font-family:'Pret';font-weight:{w};src:url('file://{FONT}/Pretendard-{n}.woff2') format('woff2')}}" for w, n in m.items())


def marks(s):
    s = re.sub(r"==(.+?)==", r"<y>\1</y>", s)
    s = re.sub(r"\+\+(.+?)\+\+", r"<g>\1</g>", s)
    s = re.sub(r"!!(.+?)!!", r"<pk>\1</pk>", s)
    s = s.replace("[ ]", '<span class="bx"></span>').replace("[s]", '<span class="bx s"></span>').replace("[L]", '<span class="bx l"></span>')
    return s


def card(c):
    kind, title, body = c[0], c[1], c[2]
    t = f'<div class="ct">{title}</div>' if title else ""
    return f'<div class="card {kind}">{t}{body}</div>'


def foot(i):
    return f'<div class="ft nogl"><span>{FOOT}</span><span>{i} / {{TOTAL}}</span></div>'


def head(pg):
    return (f'<div class="hd nogl"><span class="ch">{pg["ch"]}</span><span class="pt">{pg.get("pt","")}</span>'
            f'<h1>{pg["title"]}</h1><span class="sl">{pg.get("sl","")}</span></div>')


def summary_page(i, pg):
    cols = []
    for col in pg["cols"]:
        cols.append('<div class="col">' + "".join(card(c) for c in col) + "</div>")
    s = f'<div class="sum"><b class="l">한 줄 요약</b>{pg["sum"]}</div>' if pg.get("sum") else ""
    return f'<section class="page {pg["cls"]}">{head(pg)}{s}<div class="grid {pg.get("g","g3")}">{"".join(cols)}</div>{foot(i)}</section>'


QN = [0]


def qbox(q):
    QN[0] += 1
    tags = "".join(f'<span class="tg {k}">{v}</span>' for k, v in q.get("tags", []))
    ops = ""
    if q.get("op"):
        ops = '<ol class="op">' + "".join(f"<li>{'①②③④⑤⑥'[k]} {o}</li>" for k, o in enumerate(q["op"])) + "</ol>"
    star = "★" * q.get("star", 2) + "☆" * (3 - q.get("star", 2))
    return (f'<div class="q"><div class="qh"><span class="qn">Q{QN[0]}</span>{tags}<span class="st">{star}</span></div>'
            f'<div class="qt">{q["q"]}</div>{ops}<div class="work"></div>'
            f'<div class="an"><div class="a">정답 · {q["a"]}</div>{q["x"]}</div></div>')


def question_page(i, pg):
    return f'<section class="page {pg["cls"]}">{head(pg)}<div class="qgrid">{"".join(qbox(q) for q in pg["qs"])}</div>{foot(i)}</section>'


def raw_page(i, pg):
    return f'<section class="page {pg.get("cls","")}">{pg["html"]}{"" if pg.get("nofoot") else foot(i)}</section>'


out = []
for pg in PAGES:
    i = len(out) + 1
    if pg["t"] == "s":
        h = summary_page(i, pg)
    elif pg["t"] == "q":
        h = question_page(i, pg)
    else:
        h = raw_page(i, pg)
    out.append(marks(h) if "cover" in pg.get("cls", "") else gloss.apply(marks(h)))
finalp = next(k + 1 for k, pg in enumerate(PAGES) if pg.get("ch") == "FINAL")
html = "".join(out).replace("{TOTAL}", str(len(out))).replace("{NQ}", str(QN[0])).replace("{FINALP}", str(finalp))
doc = (f"<!doctype html><html lang='ko'><head><meta charset='utf-8'><title>의약정보학 기말 마스터</title>"
       f"<style>{fonts()}{CSS}</style></head><body>{html}{FIT}</body></html>")
open(os.path.join(D, "index.html"), "w", encoding="utf-8").write(doc)
print("pages", len(out), "questions", QN[0])
