# -*- coding: utf-8 -*-
"""기말 통합 문제·정답집 (CH22-25_약품유기화학2_전체_문제정답집 형식: 왼쪽 문제 / 오른쪽 정답·풀이). python3 build.py → index.html → node render.js out.pdf"""
import os, html
from data import L

D = os.path.dirname(os.path.abspath(__file__))
FONTS = "../강의번역/fonts"
FONT = "".join(f"@font-face{{font-family:'NotoKR';font-weight:{w};src:url({FONTS}/noto-sans-kr-{s}-{w}-normal.woff2) format('woff2');}}"
               for s in ("korean", "latin", "latin-ext") for w in (400, 500, 700))
CHN = {22: "22장 · 카보닐 α-치환 반응", 23: "23장 · 카보닐 축합 반응", 24: "24장 · 아민", 25: "25장 · 탄수화물"}
CHC = {22: "#7048e8", 23: "#e64980", 24: "#f76707", 25: "#0ca678"}
SRC = {"칠판1": "s1", "칠판2": "s2", "11/27 칠판": "s1", "예상": "sx"}
PRI = {1: "★★★ 꼭", 2: "★★ 중요", 3: "★ 여유"}

CSS = FONT + """
@page{size:363mm 231mm;margin:0}
*{box-sizing:border-box} body{margin:0;font-family:'NotoKR',sans-serif;color:#1e2330;-webkit-print-color-adjust:exact;print-color-adjust:exact;background:#fff}
.page{width:363mm;height:231mm;padding:9mm 11mm 9mm 11mm;page-break-after:always;overflow:hidden;display:flex;flex-direction:column;background:#f6f4ff;position:relative}
.hd{display:flex;align-items:center;gap:9px;flex:none}
.ch{color:#fff;font-weight:700;border-radius:14px;padding:3px 11px;font-size:12px}
.no{background:#3b2bb3;color:#fff;font-weight:700;border-radius:16px;padding:5px 15px;font-size:17px}
.hd h1{font-size:23px;margin:0;font-weight:700;flex:1;min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.tag{font-size:11px;border-radius:12px;padding:3px 10px;background:#e7e3ff;color:#4c3bcf;white-space:nowrap}
.src{font-size:11px;font-weight:700;border-radius:12px;padding:3px 9px;color:#fff;background:#495057;white-space:nowrap}
.src.s1{background:#f76707} .src.s2{background:#d6336c} .src.sx{background:#1971c2}
.pr{font-size:11px;font-weight:700;color:#e67700;white-space:nowrap}
.body{flex:1;min-height:0;display:grid;grid-template-columns:1fr 1.3fr;gap:12px;margin-top:9px}
.card{background:#fff;border:1.5px solid #ddd6ff;border-radius:12px;padding:10px 13px;display:flex;flex-direction:column;min-height:0;overflow:hidden}
.card.a{border-color:#b2f2bb}
.ct{display:flex;justify-content:space-between;align-items:center;margin-bottom:6px;flex:none}
.ct b{font-size:12px;border-radius:10px;padding:2px 10px;background:#ede9ff;color:#4c3bcf}
.card.a .ct b{background:#d3f9d8;color:#2b8a3e}
.ct span{font-size:10.5px;color:#868e96}
.qt{font-size:17px;font-weight:600;line-height:1.55;margin:2px 0 8px 0}
.zone{flex:1;min-height:0;display:flex;flex-direction:column;justify-content:center;align-items:center;border:1px dashed #e3defa;border-radius:10px;padding:6px;overflow:hidden}
.zone .mz,.az .mz{display:inline-block;transform-origin:center}
.my{flex:none;margin-top:8px;border:1.5px dashed #c5bdf5;border-radius:9px;padding:6px 10px;font-size:12px;color:#7048e8;height:34px}
.ans{flex:none;background:#2f9e44;color:#fff;font-weight:700;border-radius:9px;padding:7px 13px;font-size:15.5px;line-height:1.45}
.az{flex:1;min-height:0;display:flex;align-items:center;justify-content:center;overflow:hidden;padding:4px 0}
.st{flex:none;margin:4px 0 0 0;padding-left:1.3em;font-size:14.5px;line-height:1.55}
.st li{margin-bottom:2px}
.sim{flex:none;margin-top:6px;background:#fff9db;border-left:4px solid #fab005;border-radius:6px;padding:4px 9px;font-size:13px;color:#5c4400}
.ft{position:absolute;left:11mm;right:11mm;bottom:3.5mm;display:flex;justify-content:space-between;font-size:9.5px;color:#9aa0ad}
.rx{display:flex;align-items:center;flex-wrap:nowrap;gap:3px;margin:3px 0}
.rx .mol svg{display:block} .rx .tx{font-size:13px;padding:0 3px;white-space:nowrap}
.rx .tx b{font-size:15px}
.qm{color:#e03131;font-size:26px !important;font-weight:800}
.arw{display:inline-flex;flex-direction:column;align-items:center;min-width:64px;font-size:11px;line-height:1.25;color:#4c3bcf;padding:0 4px;white-space:nowrap}
.arw .al{display:block;width:100%;height:0;border-top:1.3px solid #3b2bb3;position:relative;margin:2px 0}
.arw .al::after{content:'';position:absolute;right:-1px;top:-4.6px;border-left:7px solid #3b2bb3;border-top:4px solid transparent;border-bottom:4px solid transparent}
.molrow{display:flex;align-items:flex-end;gap:12px}
.mol{display:inline-block;vertical-align:middle}
/* cover */
.cv{background:#fff}
.cv .lt{font-size:13px;color:#7048e8;font-weight:700;background:#ede9ff;border-radius:14px;padding:4px 14px;display:inline-block}
.cv h1{font-size:46px;line-height:1.15;margin:10px 0 6px 0}
.cv h1 em{font-style:normal;color:#7048e8}
.cv .sb{font-size:15px;color:#4c3bcf;font-weight:600}
.cv .grid{display:grid;grid-template-columns:1fr 1.45fr;gap:16px;flex:1;min-height:0;margin-top:12px}
.box{border:1.5px solid #ddd6ff;border-radius:12px;padding:10px 14px;font-size:12.5px;line-height:1.6;overflow:hidden}
.box h3{margin:0 0 5px 0;font-size:14px;color:#3b2bb3}
.toc{columns:2;column-gap:14px;font-size:11px;line-height:1.5}
.toc div{break-inside:avoid;display:flex;gap:5px;border-bottom:1px solid #f1eefc;padding:1px 0}
.toc .n{font-weight:700;color:#3b2bb3;width:22px;flex:none} .toc .t{flex:1;min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis} .toc .p{color:#868e96;width:22px;text-align:right;flex:none}
.toc .h{font-weight:700;color:#fff;border-radius:8px;padding:1px 8px;margin:5px 0 2px 0;border:none}
.sumt{width:100%;border-collapse:collapse;font-size:10.8px}
.sumt td,.sumt th{border-bottom:1px solid #ece8fb;padding:3px 6px;vertical-align:top;text-align:left}
.sumt th{background:#ede9ff;color:#3b2bb3}
.sumt td.n{font-weight:700;color:#3b2bb3;white-space:nowrap}
"""


def srcb(s):
    return f'<span class="src {SRC.get(s, "")}">{html.escape(s)}</span>'


def page(i, p, total):
    c = CHC[p["ch"]]
    qr = "".join(p["qr"])
    ar = "".join(p["ar"])
    steps = "".join(f"<li>{s}</li>" for s in p["steps"])
    return f'''<section class="page qpage"><div class="hd"><span class="ch" style="background:{c}">CH{p["ch"]}</span><span class="no">{i:02d}</span><h1>{p["title"]}</h1>
{"".join(srcb(s) for s in p["src"])}<span class="tag">{p["tags"]}</span><span class="pr">{PRI[p["prio"]]}</span></div>
<div class="body"><div class="card q"><div class="ct"><b>문제 (Problem)</b><span>{CHN[p["ch"]]}</span></div><div class="qt">{p["q"]}</div>
<div class="zone"><div class="mz">{qr}</div></div><div class="my">✎ 나의 답</div></div>
<div class="card a"><div class="ct"><b>정답 · 풀이 (Answer)</b><span>구조식 · 시약 · 단계</span></div><div class="ans">정답 : {p["ans"]}</div>
<div class="az"><div class="mz">{ar}</div></div><ol class="st">{steps}</ol>{f'<div class="sim">🔗 출처·유사: {p["sim"]}</div>' if p["sim"] else ""}</div></div>
<div class="ft"><span>약품유기화학 2 · 기말 대비 칠판·유사·예상 문제 통합 정답집</span><span>{i + 1} / {total}</span></div></section>'''


def cover(total):
    rows = []
    cur = None
    for i, p in enumerate(L, 1):
        if p["ch"] != cur:
            cur = p["ch"]
            rows.append(f'<div class="h" style="background:{CHC[cur]}">{CHN[cur]} ({sum(1 for q in L if q["ch"] == cur)}문제)</div>')
        tag = "·".join(p["src"])
        rows.append(f'<div><span class="n">{i:02d}</span><span class="t">{p["title"]} <span style="color:#868e96">[{tag}]</span></span><span class="p">p.{i + 1}</span></div>')
    n1 = sum(1 for p in L if any(s in ("칠판1", "칠판2", "11/27 칠판") for s in p["src"]))
    nx = sum(1 for p in L if "예상" in p["src"])
    return f'''<section class="page cv"><span class="lt">약품유기화학 2 · CH22 – CH25 · 기말 대비 통합</span>
<h1>칠판 · 유사 · 예상 문제<br><em>통합 문제 &amp; 정답집</em></h1><div class="sb">왼쪽 문제 · 오른쪽 정답과 풀이 · 모든 구조식 수록 · 삼성노트 가로형 · 총 {len(L)}문제 · {total}쪽</div>
<div class="grid"><div class="box"><h3>이렇게 쓰세요</h3>① 오른쪽을 가리고 왼쪽 문제를 직접 풀어 보기 → ② 정답과 단계별 풀이로 확인 → ③ 🔗 출처·유사 칸의 문제로 한 번 더<br><br>
<h3>무엇이 들어 있나</h3>• <b style="color:#f76707">칠판1</b> 11/27 칠판 문제 · <b style="color:#d6336c">칠판2</b> 12/11 마지막 수업 칠판 — 교수님이 고른 반응 {n1}문제<br>
• <b>원서·과제</b> 칠판과 같은 원리의 원서 예제·본문 문제·과제<br>• <b style="color:#1971c2">예상</b> 칠판 반응을 출발물질·시약만 바꾼 변형 {nx}문제<br>• ★★★ 꼭 / ★★ 중요 / ★ 여유 — 칠판·강조 기준 우선순위<br><br>
<h3>12/11 교수님 말씀</h3>• 범위 22–25장 · <b>22·23·24장 각 3문제, 25장 2문제</b><br>• “똑같은 문제가 나온다는 건 아니고 예시” — 같은 반응, 다른 분자<br>• 24장 “NCO 중간체 기억” · 헤테로고리 “염기성 정도만” · 25장 “번호 매기기 · 이 정도만 알아도 충분”<br>• 기말 12/18(금) 10:00 과기 2관 · 맨 뒤에 정답 한눈에</div>
<div class="box"><h3>문항 총목차</h3><div class="toc">{"".join(rows)}</div></div></div>
<div class="ft"><span>약품유기화학 2 · 기말 대비 칠판·유사·예상 문제 통합 정답집</span><span>1 / {total}</span></div></section>'''


def summary(start, total):
    pages = []
    per = 23
    for k in range(0, len(L), per):
        tr = "".join(f'<tr><td class="n">{i:02d}</td><td>CH{p["ch"]}</td><td>{p["title"]}</td><td>{p["ans"]}</td></tr>' for i, p in enumerate(L[k:k + per], k + 1))
        pages.append(f'''<section class="page"><div class="hd"><span class="no">정답 한눈에</span><h1>시험 직전 마지막 확인 ({k // per + 1})</h1></div>
<div class="box" style="margin-top:9px;flex:1;background:#fff"><table class="sumt"><tr><th>#</th><th>장</th><th>문제</th><th>정답</th></tr>{tr}</table></div>
<div class="ft"><span>약품유기화학 2 · 기말 대비 칠판·유사·예상 문제 통합 정답집</span><span>{start + len(pages)} / {total}</span></div></section>''')
    return pages


nsum = -(-len(L) // 23)
total = 1 + len(L) + nsum
body = cover(total) + "".join(page(i, p, total) for i, p in enumerate(L, 1)) + "".join(summary(len(L) + 2, total))
open(os.path.join(D, "index.html"), "w").write(f'<!doctype html><html lang="ko"><head><meta charset="utf-8"><title>기말 통합 문제정답집</title><style>{CSS}</style></head><body>{body}</body></html>')
print("problems", len(L), "pages", total)
