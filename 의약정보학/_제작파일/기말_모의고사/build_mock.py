# -*- coding: utf-8 -*-
"""의약정보학 기말 모의고사 빌드 — 중간고사 모의고사와 같은 양식(A4 가로, 2단 문제지 → 빠른 정답표 → 해설).
PRET_DIR=... python3 build_mock.py → index.html, node render.js out.pdf"""
import os
import re
import sys

D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, D)
sys.path.insert(0, os.path.join(D, "..", "기말_마스터"))
import gloss  # noqa: E402
from mock_data import MC, SA, ES, O, X  # noqa: E402

FONT = os.environ.get("PRET_DIR", "")
CIR = "①②③④⑤⑥⑦⑧⑨"
TITLE = "의약정보학 기말고사 모의고사"
RANGE = "제한시간 60분 · PubMed(2) + EndNote + DLE · 100점"
FOOT = "의약정보학 기말고사 모의고사 · 객관식 30 · 단답형 6 · 서술형 4"

CSS = r"""
@page{size:297mm 210mm;margin:0}
*{box-sizing:border-box}
html,body{margin:0;padding:0;background:#fff}
body{font-family:'Pret',sans-serif;color:#1f2333;-webkit-print-color-adjust:exact;print-color-adjust:exact}
#src{position:absolute;left:-9999px;top:0;width:130mm}
.page{width:297mm;height:210mm;padding:9mm 11mm 12mm;position:relative;overflow:hidden;page-break-after:always;display:flex;flex-direction:column;background:#fff}
.hd{display:flex;align-items:center;gap:10px;border-bottom:2px solid #134e4a;padding-bottom:6px;flex:none}
.hd .bd{color:#fff;font-weight:800;font-size:10.5px;border-radius:5px;padding:2px 8px}
.hd .bd.p{background:#0f766e}.hd .bd.k{background:#2563eb}.hd .bd.e{background:#7c3aed}
.hd h1{margin:0;font-size:15px;font-weight:800;color:#134e4a;flex:1}
.hd .r{font-size:10px;color:#6b7280}
.ft{position:absolute;left:11mm;right:11mm;bottom:5mm;display:flex;justify-content:space-between;font-size:9px;color:#9ca3af}
/* 문제지 */
.cols{display:flex;gap:0;flex:1;min-height:0;margin-top:8px}
.col{flex:1;min-width:0;padding:0 14px;overflow:hidden}
.col+.col{border-left:1px solid #e5e7eb}
.sec{background:#e6f4f1;border-left:4px solid #0f766e;color:#134e4a;font-weight:800;font-size:12.5px;padding:6px 10px;margin:4px 0 10px}
.qb{padding:0 0 10px;margin-bottom:10px;border-bottom:1px solid #eef0f3;break-inside:avoid}
.qh{display:flex;align-items:center;gap:6px;margin-bottom:4px}
.no{background:#0f766e;color:#fff;font-weight:800;font-size:12px;border-radius:5px;min-width:22px;text-align:center;padding:1px 6px}
.tp{background:#eef2ff;color:#4338ca;font-weight:700;font-size:9.5px;border-radius:4px;padding:1px 7px}
.jb{background:#db2777;color:#fff;font-weight:700;font-size:9.5px;border-radius:4px;padding:1px 7px}
.pt{margin-left:auto;font-size:9.5px;color:#9ca3af}
.qt{font-size:12.4px;line-height:1.6;margin-bottom:4px}
.box{border:1px solid #d1d5db;border-radius:6px;padding:5px 9px;margin:3px 0 5px;display:grid;grid-template-columns:1fr 1fr;gap:2px 12px;font-size:11.6px;line-height:1.5}
ol.op{list-style:none;margin:0;padding:0;font-size:11.9px;line-height:1.6}
ol.op li span.c{color:#4b5563;margin-right:5px}
ol.op.g2{display:grid;grid-template-columns:1fr 1fr;column-gap:12px}
.bx{display:inline-block;min-width:96px;height:20px;border:1px solid #9ca3af;border-radius:5px;vertical-align:-5px;margin:0 3px;position:relative;background:#fff}
.bx::before{content:attr(data-n);position:absolute;left:4px;top:3px;font-size:9px;color:#9ca3af}
.ans{border:1px solid #d1d5db;border-radius:7px;height:118px;margin-top:4px;position:relative}
.ans::before{content:'답안';position:absolute;left:8px;top:5px;font-size:9px;color:#9ca3af}
/* 정답표 */
.kg{display:grid;grid-template-columns:repeat(10,1fr);gap:6px;margin:5px 0 8px}
.kc{border:1px solid #d1d5db;border-radius:6px;padding:4px 6px;font-size:9.5px;line-height:1.35;color:#4b5563}
.kc b{font-size:12px;color:#1f2333;margin-right:4px}.kc i{font-style:normal;color:#b91c1c;font-weight:800;font-size:12px}
.kh{font-weight:800;color:#134e4a;font-size:12px;margin:6px 0 3px}
.kt{width:100%;border-collapse:collapse;font-size:10.5px}
.kt td{border-bottom:1px solid #eef0f3;padding:3px 6px;vertical-align:top}.kt td.n{font-weight:800;color:#0f766e;width:28px}
.k2{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.ban{border-radius:7px;color:#fff;font-size:10.5px;padding:6px 11px;margin-top:6px}
.ban.b{background:#2563eb}.ban.r{background:#dc2626}
.ban b{background:rgba(255,255,255,.2);border-radius:4px;padding:0 6px;margin-right:6px}
/* 해설 */
.rows{display:flex;flex-direction:column;gap:9px;flex:1;min-height:0;margin-top:9px;overflow:hidden}
.row{display:grid;grid-template-columns:1fr 1fr;gap:12px;flex:none}
.lc{border:1px solid #e5e7eb;border-radius:10px;padding:8px 11px;font-size:11px}
.lc .qt{font-size:11.6px}.lc ol.op{font-size:11px}
.lc .work{border:1px dashed #d1d5db;border-radius:7px;height:46px;margin-top:5px;position:relative}
.lc .work::before{content:'✏️ 내 풀이';position:absolute;left:7px;top:3px;font-size:9px;color:#9ca3af}
.lc.es .work{height:110px}
.rc{background:#f0faf3;border:1px solid #cdebd6;border-radius:10px;padding:8px 11px;font-size:10.9px;line-height:1.55}
.rc .a{font-weight:700;color:#14532d;font-size:12px;margin-bottom:4px}
.rc .a .l{background:#15803d;color:#fff;border-radius:4px;font-size:9.5px;padding:1px 6px;margin-right:6px;vertical-align:1px}
.rc .h{font-weight:800;color:#374151;font-size:10.5px;margin:3px 0 1px}
.rc .fl .tg{background:#ede9fe;color:#6d28d9;font-weight:700;font-size:9px;border-radius:4px;padding:0 5px;margin-right:6px}
.rc .ck div{display:flex;gap:6px}.rc .ck .m{flex:none;width:30px;font-weight:700}
.rc .ck .m.o{color:#15803d}.rc .ck .m.x{color:#b91c1c}
.rc .one{background:#15803d;color:#fff;border-radius:6px;padding:4px 10px;font-weight:700;margin-top:5px}
.rc .one .l{background:rgba(255,255,255,.2);border-radius:4px;font-size:9.5px;padding:0 6px;margin-right:6px}
.rc .chips span{display:inline-block;border:1px solid #86c79a;background:#fff;border-radius:10px;padding:0 8px;margin:1px 3px 2px 0;font-size:10px}
.gl{color:#7a6fc0;font-size:.85em}
"""


def fonts():
    if not FONT:
        return ""
    m = {400: "Regular", 700: "Bold", 800: "ExtraBold"}
    return "".join(f"@font-face{{font-family:'Pret';font-weight:{w};src:url('file://{FONT}/Pretendard-{n}.woff2') format('woff2')}}" for w, n in m.items())


def boxes(s):
    k = [0]

    def f(_):
        k[0] += 1
        return f'<span class="bx" data-n="{CIR[k[0]-1]}"></span>'
    return re.sub(r"\[ \]", f, s)


def qhead(n, it, pts):
    jb = '<span class="jb">기출</span>' if it.get("jb") else ""
    return f'<div class="qh"><span class="no">{n}</span><span class="tp">{it["t"]}</span>{jb}<span class="pt">{pts}점</span></div>'


def opts(it):
    if not it.get("op"):
        return ""
    short = all(len(o) <= 18 for o in it["op"])
    return f'<ol class="op{" g2" if short else ""}">' + "".join(f'<li><span class="c">{CIR[k]}</span>{o}</li>' for k, o in enumerate(it["op"])) + "</ol>"


def qbody(it):
    box = '<div class="box">' + "".join(f"<div>{b}</div>" for b in it["box"]) + "</div>" if it.get("box") else ""
    return f'<div class="qt">{boxes(it["q"])}</div>{box}{opts(it)}'


ITEMS = [("mc", n + 1, it) for n, it in enumerate(MC)] + [("sa", 31 + n, it) for n, it in enumerate(SA)] + [("es", 37 + n, it) for n, it in enumerate(ES)]
PTS = {"mc": 2, "sa": 4, "es": 4}
SECS = {1: "Ⅰ. 객관식 30문항 · 5지선다 · 가장 알맞은 것 하나 · 각 2점", 31: "Ⅱ. 단답형 6문항 · 빈칸은 정확한 용어로 · 각 4점", 37: "Ⅲ. 서술형 4문항 · 짧게, 그러나 핵심어는 빠짐없이 · 각 4점"}

# 문제지 블록
qsrc = []
for kind, n, it in ITEMS:
    if n in SECS:
        qsrc.append(f'<div class="sec">{SECS[n]}</div>')
    extra = '<div class="ans"></div>' if kind == "es" else ""
    qsrc.append(f'<div class="qb nogl">{qhead(n, it, PTS[kind])}{qbody(it)}{extra}</div>')

# 정답표
kg = "".join(f'<div class="kc"><b>{n+1}</b><i>{CIR[it["a"]-1]}</i><br>{it["t"].split(" · ")[-1]}</div>' for n, it in enumerate(MC))
sa_rows = "".join(f'<tr><td class="n">{31+n}</td><td>{it["a"]}</td></tr>' for n, it in enumerate(SA))
es_rows = "".join(f'<tr><td class="n">{37+n}</td><td><b>{it["t"].split(" · ")[-1]}</b> — {" · ".join(it["kw"])}</td></tr>' for n, it in enumerate(ES))
jbn = [str(n) for kind, n, it in ITEMS if it.get("jb")]
dist = [sum(1 for it in MC if it["a"] == k) for k in range(1, 6)]
key = f'''<section class="page"><div class="hd"><span class="bd k">정답</span><h1>빠른 정답표 · 채점 후 틀린 번호만 해설로!</h1><span class="r">객관식 정답 분포 {" · ".join(f"{CIR[k]} {dist[k]}개" for k in range(5))}</span></div>
<div class="kh">Ⅰ. 객관식 (1–30) · 각 2점</div><div class="kg">{kg}</div>
<div class="k2"><div><div class="kh">Ⅱ. 단답형 (31–36) · 각 4점</div><table class="kt">{sa_rows}</table></div>
<div><div class="kh">Ⅲ. 서술형 (37–40) · 각 4점 — 핵심어</div><table class="kt">{es_rows}</table></div></div>
<div class="ban b"><b>🎯 기출 매칭</b>선배 족보에 나온 주제를 다시 낸 문항: {", ".join(jbn)}번 ({len(jbn)}문항). 이 번호를 틀렸다면 마스터 노트의 「기출 복기」 문항부터 다시.</div>
<div class="ban r"><b>📊 점수 읽기</b>90점 이상: 실전 준비 완료 · 75–89점: 틀린 주제만 마스터 노트 해당 PART 다시 · 74점 이하: 마스터 노트 요약 페이지부터 복습</div>
<div class="ft"><span>{FOOT}</span><span class="pn"></span></div></section>'''

# 해설 블록
esrc = []
for kind, n, it in ITEMS:
    left = f'<div class="lc nogl{" es" if kind == "es" else ""}">{qhead(n, it, PTS[kind]).replace(f"<span class=\"no\">{n}</span>", f"<span class=\"no\">문제 {n:02d}</span>")}{qbody(it)}<div class="work"></div></div>'
    if kind == "mc":
        ck = "".join(f'<div><span class="m {"o" if k + 1 == it["a"] else "x"}">{CIR[k]} {O if k + 1 == it["a"] else X}</span><span>{c}</span></div>' for k, c in enumerate(it["ck"]))
        right = (f'<div class="rc"><div class="a"><span class="l">정답</span>{CIR[it["a"]-1]} {it["op"][it["a"]-1]}</div>'
                 f'<div class="h">🧭 사고의 흐름</div><div class="fl"><span class="tg">{it["flow"][0]}</span>{it["flow"][1]}</div>'
                 f'<div class="h">✅ 보기별 체크</div><div class="ck">{ck}</div>'
                 f'<div class="one"><span class="l">🧠 한 줄</span>{it["one"]}</div></div>')
    elif kind == "sa":
        right = (f'<div class="rc"><div class="a"><span class="l">정답</span>{it["a"]}</div>'
                 f'<div class="h">✏️ 채점 기준</div><div>{it["crit"]}</div>'
                 f'<div class="h">🔍 자주 틀리는 답</div><div>✕ {it["wrong"]}</div></div>')
    else:
        chips = "".join(f"<span>{k}</span>" for k in it["kw"])
        right = (f'<div class="rc"><div class="a"><span class="l">모범답안</span></div><div>{it["a"]}</div>'
                 f'<div class="h">🔑 핵심어 (빠지면 감점)</div><div class="chips">{chips}</div>'
                 f'<div class="h">📏 채점 기준</div><div>{it["crit"]}</div></div>')
    esrc.append(f'<div class="row" data-n="{n}" data-k="{ {"mc": "객관식", "sa": "단답형", "es": "서술형"}[kind] }">{left}{gloss.apply(right)}</div>')

PAG = r"""
<script>
document.fonts.ready.then(()=>{
 const book=document.getElementById('book'), H=(cls,badge,title,right)=>{
   const s=document.createElement('section');s.className='page';
   s.innerHTML=`<div class="hd"><span class="bd ${cls}">${badge}</span><h1>${title}</h1><span class="r">${right}</span></div>`;
   book.appendChild(s);return s;};
 const FT=(s)=>{const f=document.createElement('div');f.className='ft';f.innerHTML=`<span>%FOOT%</span><span class="pn"></span>`;s.appendChild(f);};
 // 문제지
 const qs=[...document.querySelectorAll('#qsrc > div')];
 let pg=null, cols=null, ci=0;
 const newQ=()=>{pg=H('p','문제지','%TITLE%','%RANGE%');const c=document.createElement('div');c.className='cols';
   c.innerHTML='<div class="col"></div><div class="col"></div>';pg.appendChild(c);FT(pg);cols=[...c.children];ci=0;};
 newQ();
 for(const b of qs){
   cols[ci].appendChild(b);
   if(cols[ci].scrollHeight>cols[ci].clientHeight+1){
     cols[ci].removeChild(b); ci++;
     if(ci>1){newQ();}
     cols[ci].appendChild(b);
   }
 }
 // 정답표
 book.appendChild(document.getElementById('key').firstElementChild);
 // 해설
 const rs=[...document.querySelectorAll('#esrc > .row')];
 let ep=null, box=null, first=null, last=null;
 const label=()=>{if(ep){const ks=[...box.children].map(r=>r.dataset.k);const k=[...new Set(ks)].join('·');
   ep.querySelector('h1').textContent=`${first}–${last}번 · ${k}`.replace(/^(\d+)–\1번/,'$1번');}};
 const newE=()=>{label();ep=H('e','해설','','틀린 보기는 "왜 틀렸나"까지 말해 보기');box=document.createElement('div');box.className='rows';ep.appendChild(box);FT(ep);first=null;};
 newE();
 for(const r of rs){
   box.appendChild(r);
   if(box.scrollHeight>box.clientHeight+1 && box.children.length>1){box.removeChild(r);newE();box.appendChild(r);}
   if(first===null) first=r.dataset.n; last=r.dataset.n;
 }
 label();
 const ps=[...document.querySelectorAll('#book .page')];
 let over=[];
 ps.forEach((p,i)=>{p.querySelectorAll('.pn').forEach(e=>e.textContent=`${i+1} / ${ps.length}`);
   if(p.querySelector('.rows') && p.querySelector('.rows').scrollHeight>p.querySelector('.rows').clientHeight+1) over.push(i+1);});
 document.body.dataset.rep=JSON.stringify(over);
 document.body.dataset.ready='1';
});
</script>
""".replace("%FOOT%", FOOT).replace("%TITLE%", TITLE).replace("%RANGE%", RANGE)

html = (f"<!doctype html><html lang='ko'><head><meta charset='utf-8'><title>{TITLE}</title><style>{fonts()}{CSS}</style></head><body>"
        f"<div id='book'></div><div id='src'><div id='qsrc'>{''.join(qsrc)}</div><div id='key'>{key}</div>"
        f"<div id='esrc' style='width:275mm'>{''.join(esrc)}</div></div>{PAG}</body></html>")
open(os.path.join(D, "index.html"), "w", encoding="utf-8").write(html)
print("items", len(ITEMS), "answer dist", dist)
