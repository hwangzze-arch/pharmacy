# -*- coding: utf-8 -*-
"""기말 통합 문제·정답집 (CH22-25_약품유기화학2_전체_문제정답집 형식: 왼쪽 문제 / 오른쪽 정답·풀이). python3 build.py → index.html → node render.js out.pdf"""
import os, html
from data import L
from ub import UB
for _p, _u in zip(L, UB):
    _p['ub'] = _u
assert len(UB) == len(L)

D = os.path.dirname(os.path.abspath(__file__))
FONTS = "../강의번역/fonts"
FONT = "".join(f"@font-face{{font-family:'NotoKR';font-weight:{w};src:url({FONTS}/noto-sans-kr-{s}-{w}-normal.woff2) format('woff2');}}"
               for s in ("korean", "latin", "latin-ext") for w in (400, 500, 700))
CHN = {22: "22장 · 카보닐 α-치환 반응", 23: "23장 · 카보닐 축합 반응", 24: "24장 · 아민", 25: "25장 · 탄수화물"}
CHC = {c: "#5f3dc4" for c in (22, 23, 24, 25)}  # 전체_문제정답집처럼 보라 한 가지
CHS = {c: "#f3f0ff" for c in (22, 23, 24, 25)}
SRC = {"칠판1": "s1", "칠판2": "s2", "11/27 칠판": "s1", "예상": "sx", "시약": "s2"}
PRI = {1: "★★★ 꼭", 2: "★★ 중요", 3: "★ 여유"}

CSS = FONT + """
@page{size:363mm 231mm;margin:0}
*{box-sizing:border-box} body{margin:0;font-family:'NotoKR',sans-serif;color:#1f2433;-webkit-print-color-adjust:exact;print-color-adjust:exact;background:#fff}
.page{width:363mm;height:231mm;padding:8mm 11mm 10mm 11mm;page-break-after:always;overflow:hidden;display:flex;flex-direction:column;background:#fbfaff;position:relative;--c:#7048e8;--cs:#f3f0ff}
.page::before{content:'';position:absolute;left:0;top:0;bottom:0;width:7px;background:var(--c)}
.hd{display:flex;align-items:center;gap:10px;flex:none;padding-bottom:7px;border-bottom:2.5px solid var(--c)}
.ch{color:#fff;font-weight:700;border-radius:8px;padding:4px 10px;font-size:13px;background:var(--c)}
.no{color:var(--c);font-weight:800;font-size:30px;line-height:1;letter-spacing:-1px}
.hd h1{font-size:25px;margin:0;font-weight:800;flex:1;min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;color:#1f2433}
.tag{font-size:12px;border-radius:12px;padding:3px 11px;background:var(--cs);color:var(--c);font-weight:600;white-space:nowrap}
.src{font-size:12px;font-weight:600;border-radius:12px;padding:2px 10px;color:#495057;background:#fff;border:1px solid #ced4da;white-space:nowrap}
.pr{font-size:13px;font-weight:700;color:#868e96;white-space:nowrap}
.body{flex:1;min-height:0;display:grid;grid-template-columns:1fr 1.25fr;gap:14px;margin-top:10px}
.card{background:#fff;border-radius:14px;padding:12px 15px;display:flex;flex-direction:column;min-height:0;overflow:hidden;box-shadow:0 1px 4px rgba(60,40,140,.10);border:1px solid #ebe7fb}
.lb{display:inline-block;font-size:13px;font-weight:800;border-radius:8px;padding:3px 11px;margin-bottom:8px;align-self:flex-start}
.card.q .lb{background:var(--cs);color:var(--c)} .card.a .lb{background:#e6fcf5;color:#087f5b}
.qt{font-size:18px;font-weight:600;line-height:1.6;margin:0 0 8px 0;color:#212529}
.zone{flex:1;min-height:0;display:flex;align-items:center;justify-content:center;background:#fafaff;border-radius:12px;padding:8px;overflow:hidden}
.zone .mz,.az .mz{display:inline-block}
.my{flex:none;margin-top:9px;border-top:1.5px dashed #d0c8f5;padding-top:7px;font-size:13px;color:#9775fa;height:40px}
.ans{flex:none;background:#f4fbf7;color:#1f2433;font-weight:700;border-radius:8px;border-left:4px solid #0ca678;padding:8px 14px;font-size:16.5px;line-height:1.5}
.ans b{color:#1f2433}
.az{flex:1;min-height:0;display:flex;align-items:center;justify-content:center;overflow:hidden;padding:6px 0}
.st{flex:none;margin:2px 0 0 0;padding:0;list-style:none;counter-reset:s;font-size:15.5px;line-height:1.6}
.st li{counter-increment:s;position:relative;padding-left:30px;margin-bottom:4px}
.st li::before{content:counter(s);position:absolute;left:0;top:2px;width:21px;height:21px;border-radius:50%;background:var(--c);color:#fff;font-size:12px;font-weight:700;display:flex;align-items:center;justify-content:center}
.st b{color:#1f2433}
.sim{flex:none;margin-top:7px;background:#f8f9fa;border-radius:8px;padding:5px 11px;font-size:13.5px;color:#495057;line-height:1.55} .sim b{color:#343a40}
.ft{position:absolute;left:11mm;right:11mm;bottom:3.5mm;display:flex;justify-content:space-between;font-size:10px;color:#adb5bd}
.rx{display:flex;align-items:center;flex-wrap:nowrap;gap:4px;margin:4px 0}
.rx .mol svg{display:block} .rx .tx{font-size:14px;padding:0 4px;white-space:nowrap;font-weight:600;color:#343a40}
.rx .tx b{font-size:15px}
.qm{color:#5f3dc4;font-size:28px !important;font-weight:800}
.blank{display:inline-block;color:#5f3dc4;font-size:15px;border:1.5px solid #5f3dc4;border-radius:5px;padding:0 7px}
.arw{display:inline-flex;flex-direction:column;align-items:center;min-width:66px;font-size:12px;line-height:1.25;color:#343a40;font-weight:500;padding:0 4px;white-space:nowrap}
.arw .al{display:block;width:100%;height:0;border-top:1.4px solid #343a40;position:relative;margin:2px 0}
.arw .al::after{content:'';position:absolute;right:-1px;top:-4.6px;border-left:7px solid #343a40;border-top:4px solid transparent;border-bottom:4px solid transparent}
.molrow{display:flex;align-items:flex-end;gap:12px}
.mol{display:inline-block;vertical-align:middle}
/* cover */
.cv{background:#fff}
.cv .top{display:flex;align-items:flex-end;gap:24px}
.cv .lt{font-size:14px;color:#fff;font-weight:700;background:#7048e8;border-radius:8px;padding:4px 14px;display:inline-block}
.cv h1{font-size:50px;line-height:1.12;margin:10px 0 6px 0;font-weight:800;letter-spacing:-1px}
.cv h1 em{font-style:normal;color:#7048e8}
.cv .sb{font-size:16px;color:#495057;font-weight:600}
.cv .chips{display:flex;gap:8px;margin-left:auto;margin-bottom:6px}
.cv .chip{border-radius:12px;padding:10px 14px;color:#fff;text-align:center;font-weight:700;font-size:13px;min-width:92px}
.cv .chip b{display:block;font-size:26px}
.cv .grid{display:grid;grid-template-columns:1fr 1.5fr;gap:16px;flex:1;min-height:0;margin-top:14px}
.box{border:1px solid #ebe7fb;border-radius:14px;padding:12px 16px;font-size:13.5px;line-height:1.65;overflow:hidden;background:#fff;box-shadow:0 1px 4px rgba(60,40,140,.08)}
.box h3{margin:0 0 6px 0;font-size:15px;color:#5f3dc4}
.toc{columns:2;column-gap:16px;font-size:11.8px;line-height:1.55}
.toc div{break-inside:avoid;display:flex;gap:6px;border-bottom:1px solid #f1eefc;padding:1px 0}
.toc .n{font-weight:800;width:22px;flex:none} .toc .t{flex:1;min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis} .toc .p{color:#868e96;width:24px;text-align:right;flex:none}
.toc .h{font-weight:700;color:#fff;border-radius:7px;padding:2px 9px;margin:6px 0 3px 0;border:none}
.sumt{width:100%;border-collapse:collapse;font-size:12px}
.sumt td,.sumt th{border-bottom:1px solid #ece8fb;padding:4px 7px;vertical-align:top;text-align:left}
.sumt th{background:#f3f0ff;color:#5f3dc4}
.sumt td.n{font-weight:800;white-space:nowrap}
"""


def srcb(s):
    return f'<span class="src {SRC.get(s, "")}">{html.escape(s)}</span>'


def page(i, p, total):
    qr = "".join(p["qr"])
    ar = "".join(p["ar"])
    steps = "".join(f"<li>{s}</li>" for s in p["steps"])
    return f'''<section class="page qpage" style="--c:{CHC[p["ch"]]};--cs:{CHS[p["ch"]]}"><div class="hd"><span class="ch">CH{p["ch"]}</span><span class="no">{i:02d}</span><h1>{p["title"]}</h1>
{"".join(srcb(s) for s in p["src"])}<span class="tag">{p["tags"]}</span><span class="pr">{PRI[p["prio"]]}</span></div>
<div class="body"><div class="card q"><span class="lb">문제</span><div class="qt">{p["q"]}</div>
<div class="zone"><div class="mz">{qr}</div></div><div class="my">✎ 나의 답</div></div>
<div class="card a"><span class="lb">정답 · 풀이</span><div class="ans">{p["ans"]}</div>
<div class="az"><div class="mz">{ar}</div></div><ol class="st">{steps}</ol>{f'<div class="sim">🔗 {p["sim"]}' + (f'<br>📘 <b>칠판1 풀이집 통합본</b> {p["ub"]}' if p.get("ub") else "") + '</div>' if p["sim"] else ""}</div></div>
<div class="ft"><span>약품유기화학 2 · 기말 대비 칠판·유사·예상 문제 통합 정답집 · {CHN[p["ch"]]}</span><span>{i + 1} / {total}</span></div></section>'''


def cover(total):
    rows = []
    cur = None
    for i, p in enumerate(L, 1):
        if p["ch"] != cur:
            cur = p["ch"]
            rows.append(f'<div class="h" style="background:{CHC[cur]}">{CHN[cur]} ({sum(1 for q in L if q["ch"] == cur)}문제)</div>')
        tag = "·".join(p["src"])
        rows.append(f'<div><span class="n" style="color:{CHC[p["ch"]]}">{i:02d}</span><span class="t">{p["title"]} <span style="color:#868e96">[{tag}]</span></span><span class="p">p.{i + 1}</span></div>')
    n1 = sum(1 for p in L if any(s in ("칠판1", "칠판2", "11/27 칠판") for s in p["src"]))
    nx = sum(1 for p in L if "예상" in p["src"])
    return f'''<section class="page cv"><span class="lt">약품유기화학 2 · CH22 – CH25 · 기말 대비 통합</span>
<div class="top"><div><h1>칠판 · 유사 · 예상 문제<br><em>통합 문제 &amp; 정답집</em></h1><div class="sb">왼쪽 문제 · 오른쪽 정답과 풀이 · 모든 구조식 수록 · 삼성노트 가로형 · 총 {len(L)}문제 · {total}쪽</div></div>
<div class="chips">{"".join(f'<div class="chip" style="background:{CHC[c]}"><b>{sum(1 for q in L if q["ch"] == c)}</b>{c}장</div>' for c in (22, 23, 24, 25))}</div></div>
<div class="grid"><div class="box"><h3>이렇게 쓰세요</h3>① 오른쪽을 가리고 왼쪽 문제를 직접 풀어 보기 → ② 정답과 단계별 풀이로 확인 → ③ 🔗 출처·유사 칸의 문제로 한 번 더<br><br>
<h3>무엇이 들어 있나</h3>• <b>칠판1</b> 11/27 칠판 문제 · <b>칠판2</b> 12/11 마지막 수업 칠판 — 교수님이 고른 반응 {n1}문제<br>
• <b>원서·과제</b> 칠판과 같은 원리의 원서 예제·본문 문제·과제<br>• <b>예상</b> 칠판 반응을 출발물질·시약만 바꾼 변형 {nx}문제<br>• ★★★ 꼭 / ★★ 중요 / ★ 여유 — 칠판·강조 기준 우선순위<br><br>
<h3>12/11 교수님 말씀</h3>• 범위 22–25장 · <b>22·23·24장 각 3문제, 25장 2문제</b><br>• “똑같은 문제가 나온다는 건 아니고 예시” — 같은 반응, 다른 분자<br>• 24장 “NCO 중간체 기억” · 헤테로고리 “염기성 정도만” · 25장 “번호 매기기 · 이 정도만 알아도 충분”<br>• 기말 12/18(금) 10:00 과기 2관 · 맨 뒤에 정답 한눈에<br>• 여기 없는 과제(23-69 다단계 합성 · 리피토 · 크라자티)는 기존 <b>전체_문제정답집</b>으로 복습</div>
<div class="box"><h3>문항 총목차</h3><div class="toc">{"".join(rows)}</div></div></div>
<div class="ft"><span>약품유기화학 2 · 기말 대비 칠판·유사·예상 문제 통합 정답집</span><span>1 / {total}</span></div></section>'''


def summary(start, total):
    pages = []
    per = 22
    for k in range(0, len(L), per):
        tr = "".join(f'<tr><td class="n" style="color:{CHC[p["ch"]]}">{i:02d}</td><td>CH{p["ch"]}</td><td>{p["title"]}</td><td>{p["ans"]}</td></tr>' for i, p in enumerate(L[k:k + per], k + 1))
        pages.append(f'''<section class="page"><div class="hd"><span class="no">정답 한눈에</span><h1>시험 직전 마지막 확인 ({k // per + 1})</h1></div>
<div class="box" style="margin-top:9px;flex:1;background:#fff"><table class="sumt"><tr><th>#</th><th>장</th><th>문제</th><th>정답</th></tr>{tr}</table></div>
<div class="ft"><span>약품유기화학 2 · 기말 대비 칠판·유사·예상 문제 통합 정답집</span><span>{start + len(pages)} / {total}</span></div></section>''')
    return pages


def main():
    nsum = -(-len(L) // 22)
    global total
    total = 1 + len(L) + nsum
    body = cover(total) + "".join(page(i, p, total) for i, p in enumerate(L, 1)) + "".join(summary(len(L) + 2, total))
    open(os.path.join(D, "index.html"), "w").write(f'<!doctype html><html lang="ko"><head><meta charset="utf-8"><title>기말 통합 문제정답집</title><style>{CSS}</style></head><body>{body}</body></html>')
    print("problems", len(L), "pages", total)


if __name__ == "__main__":
    main()
