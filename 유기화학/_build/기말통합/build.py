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
*{box-sizing:border-box} body{margin:0;font-family:'NotoKR',sans-serif;color:#1e1b4b;-webkit-print-color-adjust:exact;print-color-adjust:exact;background:#f3f0ff}
.page{width:363mm;height:231mm;padding:7mm 10mm 9mm 10mm;page-break-after:always;overflow:hidden;display:flex;flex-direction:column;background:#f3f0ff;position:relative;--c:#5f3dc4;--cs:#e5dbff}
.hd{display:flex;align-items:center;gap:10px;flex:none;height:13mm}
.ch{color:#fff;font-weight:700;border-radius:9px;padding:4px 11px;font-size:13px;background:#4c3dd6}
.no{color:#fff;font-weight:800;font-size:21px;line-height:1;background:linear-gradient(90deg,#5f3dc4,#7048e8);border-radius:22px;padding:9px 20px;white-space:nowrap}
.hd h1{font-size:28px;margin:0 0 0 4px;font-weight:800;flex:1;min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;color:#1e1b4b;letter-spacing:-.5px}
.tag{font-size:13px;border-radius:18px;padding:6px 16px;background:#e7f0ff;border:1px solid #c5d8ff;color:#1c4fd8;font-weight:700;white-space:nowrap}
.src{font-size:12px;font-weight:700;border-radius:18px;padding:5px 12px;color:#5f3dc4;background:#fff;border:1px solid #d0bfff;white-space:nowrap}
.pr{font-size:13px;font-weight:800;color:#fff;background:#e8590c;border-radius:18px;padding:6px 14px;white-space:nowrap}
.pr.p2{background:#f08c00} .pr.p3{background:#adb5bd}
.body{flex:1;min-height:0;display:grid;grid-template-columns:1fr 1fr;gap:18px;margin-top:6px}
.card{background:#fff;border-radius:18px;padding:12px 16px 14px;display:flex;flex-direction:column;min-height:0;overflow:hidden;border:2px solid #d0bfff}
.card.a{border-color:#8ce99a}
.cl{display:flex;align-items:center;justify-content:space-between;flex:none;padding-bottom:7px;border-bottom:1px solid #f1f3f5;margin-bottom:9px}
.lb{font-size:13px;font-weight:700;border-radius:14px;padding:4px 13px;background:#e5dbff;color:#5f3dc4}
.card.a .lb{background:#d3f9d8;color:#2b8a3e}
.meta{font-size:11.5px;color:#868e96;font-weight:500}
.qt{font-size:16.5px;font-weight:700;line-height:1.55;margin:0 0 9px 0;color:#1e1b4b;flex:none}
.parts{flex:1;min-height:0;display:flex;flex-direction:column;gap:9px}
.pc{flex:1;min-height:0;position:relative;border:1.5px solid #e5dbff;border-radius:13px;padding:8px 10px;display:flex;align-items:center;justify-content:center;overflow:hidden}
.card.a .pc{border-color:#c3fae8;background:#fbfffd}
.pl{position:absolute;left:9px;top:8px;font-size:12px;font-weight:800;color:#fff;background:#4c3dd6;border-radius:11px;padding:2px 9px;z-index:2}
.card.a .pl{background:#0ca678}
.pz{width:100%;height:100%;display:flex;align-items:center;justify-content:center;overflow:hidden}
.mz{display:inline-block}
.my{flex:none;margin-top:8px;border-top:1.5px dashed #d0bfff;padding-top:6px;font-size:12.5px;color:#9775fa;height:32px}
.ans{flex:none;background:#0ca678;color:#fff;font-weight:700;border-radius:11px;padding:8px 14px;font-size:15px;line-height:1.5;text-align:center;margin-bottom:9px}
.ans b{color:#fff}
.ex{flex:none;margin-top:9px;background:#f8f6ff;border:1px solid #e5dbff;border-radius:12px;padding:8px 12px 7px}
.st{margin:0;padding:0;list-style:none;counter-reset:s;font-size:13.5px;line-height:1.55;color:#343a40}
.st li{counter-increment:s;position:relative;padding-left:26px;margin-bottom:3px}
.st li::before{content:counter(s);position:absolute;left:0;top:2px;width:18px;height:18px;border-radius:50%;background:#5f3dc4;color:#fff;font-size:11px;font-weight:700;display:flex;align-items:center;justify-content:center}
.st b{color:#c2255c}
.sim{margin-top:5px;padding-top:5px;border-top:1px solid #e5dbff;font-size:12px;color:#5c5f66;line-height:1.5} .sim b{color:#343a40}
.ft{position:absolute;left:10mm;right:10mm;bottom:3mm;display:flex;justify-content:space-between;font-size:10.5px;color:#868e96;font-weight:500}
.rx{display:flex;align-items:center;justify-content:center;flex-wrap:nowrap;gap:6px;margin:5px 0}
.rx .mol svg{display:block} .rx .tx{font-size:13px;padding:0 4px;white-space:nowrap;font-weight:700;color:#1e1b4b}
.rx .tx b{font-size:14px}
.qm{color:#e03131;font-size:26px !important;font-weight:800}
.blank{display:inline-block;color:#e03131;font-size:14px;border:1.5px dashed #e03131;border-radius:6px;padding:0 8px}
.arw{display:inline-flex;flex-direction:column;align-items:center;min-width:62px;font-size:11px;line-height:1.3;color:#1e1b4b;font-weight:700;padding:0 4px;white-space:nowrap}
.arw .al{display:block;width:100%;height:0;border-top:1.6px solid #5f3dc4;position:relative;margin:2px 0}
.arw .al::after{content:'';position:absolute;right:-1px;top:-4.8px;border-left:8px solid #5f3dc4;border-top:4px solid transparent;border-bottom:4px solid transparent}
.pc{counter-reset:mi}
.mol.mid{counter-increment:mi;position:relative;border:1.8px solid #20c997;border-radius:10px;background:#f3fdf8;padding:8px 6px 16px;margin:0 2px}
.mol.mid::after{content:'중간체 ' counter(mi);position:absolute;left:50%;bottom:2px;transform:translateX(-50%);font-size:9.5px;font-weight:700;color:#087f5b;white-space:nowrap}
.molrow{display:flex;align-items:flex-end;gap:12px}
.mol{display:inline-block;vertical-align:middle}
.cv .top{display:flex;align-items:flex-end;gap:24px}
.cv .lt{font-size:14px;color:#fff;font-weight:700;background:#5f3dc4;border-radius:9px;padding:5px 14px;display:inline-block;align-self:flex-start}
.cv h1{font-size:46px;line-height:1.15;margin:10px 0 6px 0;font-weight:800;letter-spacing:-1px;color:#1e1b4b}
.cv h1 em{font-style:normal;color:#5f3dc4}
.cv .sb{font-size:15px;color:#495057;font-weight:600}
.cv .chips{display:flex;gap:8px;margin-left:auto;margin-bottom:6px}
.cv .chip{border-radius:14px;padding:10px 14px;color:#fff;text-align:center;font-weight:700;font-size:13px;min-width:88px;background:#5f3dc4}
.cv .chip b{display:block;font-size:26px}
.cv .grid{display:grid;grid-template-columns:1fr 1.5fr;gap:16px;flex:1;min-height:0;margin-top:14px}
.box{border:2px solid #d0bfff;border-radius:18px;padding:13px 17px;font-size:13.5px;line-height:1.65;overflow:hidden;background:#fff}
.box h3{margin:0 0 6px 0;font-size:15px;color:#5f3dc4}
.toc{columns:2;column-gap:16px;font-size:11.8px;line-height:1.55}
.toc div{break-inside:avoid;display:flex;gap:6px;border-bottom:1px solid #f1eefc;padding:1px 0}
.toc .n{font-weight:800;width:22px;flex:none} .toc .t{flex:1;min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis} .toc .p{color:#868e96;width:24px;text-align:right;flex:none}
.toc .h{font-weight:700;color:#fff;border-radius:8px;padding:2px 9px;margin:6px 0 3px 0;border:none}
.sumt{width:100%;border-collapse:collapse;font-size:12px}
.sumt td,.sumt th{border-bottom:1px solid #ece8fb;padding:4px 7px;vertical-align:top;text-align:left}
.sumt th{background:#f3f0ff;color:#5f3dc4}
.sumt td.n{font-weight:800;white-space:nowrap}
"""

INK = "#1e1b4b"
import re as _re
_LAB = _re.compile(r'^(<div class="rx">)<span class="tx">(\([a-z0-9]\)|[①-⑩]|[^<]{1,6}:)</span>')


def ink(h):
    """구조식 색을 남색 한 가지로 (RDKit 검정 · 피셔/하스/의자형 #222 · 회색 캡션)."""
    return h.replace("#000000", INK).replace('"#222"', '"' + INK + '"').replace("#495057", INK)


def parts(rows):
    """반응식 줄들을 소문항 칸으로: 줄 맨 앞 라벨((a)·(1)·①·'스토크:')이 있으면 새 칸, 없으면 앞 칸에 이어 붙임."""
    out = []
    for r in rows:
        m = _LAB.match(r)
        if m:
            out.append([m.group(2), [m.group(1) + r[m.end():]]])
        elif out:
            out[-1][1].append(r)
        else:
            out.append(["", [r]])
    h = ""
    for l, rs in out:
        lab = f'<span class="pl">{l.rstrip(":")}</span>' if l else ""
        h += f'<div class="pc">{lab}<div class="pz"><div class="mz">{ink("".join(rs))}</div></div></div>'
    return h


def qcard(p, extra=""):
    return (f'<div class="card q"><div class="cl"><span class="lb">문제 (Problem)</span><span class="meta">{CHN[p["ch"]]}</span></div>'
            f'<div class="qt">{p["q"]}</div><div class="parts">{parts(p["qr"])}</div>{extra}</div>')


def head(i, p, label="문제"):
    return (f'<div class="hd"><span class="ch">CH{p["ch"]}</span><span class="no">{label} {i:02d}</span><h1>{p["title"]}</h1>'
            + "".join(srcb(s) for s in p["src"]) + f'<span class="tag">{p["tags"]}</span><span class="pr p{p["prio"]}">{PRI[p["prio"]]}</span></div>')


def srcb(s):
    return f'<span class="src {SRC.get(s, "")}">{html.escape(s)}</span>'


def page(i, p, total):
    steps = "".join(f"<li>{x}</li>" for x in p["steps"])
    sim = ""
    if p["sim"]:
        sim = f'<div class="sim">🔗 {p["sim"]}' + (f'<br>📘 <b>칠판1 풀이집 통합본</b> {p["ub"]}' if p.get("ub") else "") + '</div>'
    ans = (f'<div class="card a"><div class="cl"><span class="lb">정답 (Answer)</span><span class="meta">구조식 · 시약 · 핵심 풀이</span></div>'
           f'<div class="ans">정답 : {p["ans"]}</div><div class="parts">{parts(p["ar"])}</div><div class="ex"><ol class="st">{steps}</ol>{sim}</div></div>')
    return (f'<section class="page qpage">{head(i, p)}<div class="body">{qcard(p, "<div class=my>✎ 나의 답</div>")}{ans}</div>'
            f'<div class="ft"><span>약품유기화학 2 · 기말 대비 칠판·유사·예상 문제 통합 정답집 · {CHN[p["ch"]]}</span><span>{i + 1} / {total}</span></div></section>')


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
    per = 23
    for k in range(0, len(L), per):
        tr = "".join(f'<tr><td class="n" style="color:{CHC[p["ch"]]}">{i:02d}</td><td>CH{p["ch"]}</td><td>{p["title"]}</td><td>{p["ans"]}</td></tr>' for i, p in enumerate(L[k:k + per], k + 1))
        pages.append(f'''<section class="page"><div class="hd"><span class="no">정답 한눈에</span><h1>시험 직전 마지막 확인 ({k // per + 1})</h1></div>
<div class="box" style="margin-top:9px;flex:1;background:#fff"><table class="sumt"><tr><th>#</th><th>장</th><th>문제</th><th>정답</th></tr>{tr}</table></div>
<div class="ft"><span>약품유기화학 2 · 기말 대비 칠판·유사·예상 문제 통합 정답집</span><span>{start + len(pages)} / {total}</span></div></section>''')
    return pages


def main():
    nsum = -(-len(L) // 23)
    global total
    total = 1 + len(L) + nsum
    body = cover(total) + "".join(page(i, p, total) for i, p in enumerate(L, 1)) + "".join(summary(len(L) + 2, total))
    open(os.path.join(D, "index.html"), "w").write(f'<!doctype html><html lang="ko"><head><meta charset="utf-8"><title>기말 통합 문제정답집</title><style>{CSS}</style></head><body>{body}</body></html>')
    print("problems", len(L), "pages", total)


if __name__ == "__main__":
    main()
