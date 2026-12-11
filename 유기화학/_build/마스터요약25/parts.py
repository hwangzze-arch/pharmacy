# -*- coding: utf-8 -*-
"""25장 마스터 요약본 설정 + 구조식 도우미 (23장 형식, 24장 엔진 복사)."""
import os, sys
D = os.path.dirname(os.path.abspath(__file__))
LEC = os.path.join(D, "..", "강의번역25_2")
sys.path.insert(0, LEC)
from fig import svg as _svg, row as _row  # noqa: E402
from mech import panel, step, mrow, MECH_CSS  # noqa: E402
import mslides25  # noqa: E402
from ch25_2pick import MAP as _MAP  # CH25_2 슬라이드 번호 → CH25_1 번호  # noqa: E402

CH = 25
TITLE = "약품유기화학2 제25장 마스터 요약본"
FOOT = "약품유기화학 2 · 기말 대비 마스터 요약본 · 제25장 생체분자: 탄수화물"
MODS = ["c00_front", "c10_p1", "c20_p2", "c30_p3", "c40_p4", "c90_final"]
IMG = "../강의번역25_2/img/"
COLOR = "#c2255c"      # 23장 색
COLOR_SOFT = "#fff0f6"

P1 = "PART 1 · 피셔 투영과 D/L"
P2 = "PART 2 · 고리 구조와 아노머"
P3 = "PART 3 · 단당류의 반응"
P4 = "PART 4 · 필수 단당류 · 칠판 그리기"
P0 = "읽기 전에"

FONT = "".join(
    f"@font-face{{font-family:'NotoKR';font-weight:{w};src:url(../강의번역/fonts/noto-sans-kr-{s}-{w}-normal.woff2) format('woff2');}}"
    for s in ("korean", "latin", "latin-ext") for w in (400, 500, 700))

CSS_EXTRA = FONT + MECH_CSS + f"""
:root{{--indigo:{COLOR};--indigo-soft:{COLOR_SOFT};}}
.sec{{color:{COLOR};}}
table.t th{{background:{COLOR_SOFT};color:{COLOR};}}
.card.rec{{background:#fff0f6;border-color:#f3a6cf;}} .card.rec .ct{{color:#a61e4d;}}
.card.my{{background:#fff5f5;border:1.5px dashed #f08c8c;}} .card.my .ct{{color:#c92a2a;}}
.mband{{flex:none;margin-top:7px;background:#fff;border:1px solid var(--line);border-radius:9px;padding:3px 8px 2px 8px;overflow:hidden;position:relative;}}
.mband .mbl{{position:absolute;top:4px;right:8px;font-size:10px;font-weight:700;color:{COLOR};background:{COLOR_SOFT};border-radius:6px;padding:0 7px;}}
.mfull .mband.big{{flex:1;min-height:0;margin-top:9px;padding:14px 12px 6px 12px;}}
.mz{{display:inline-block;transform-origin:0 0;}}
.fig.mfig{{text-align:left;overflow:hidden;}}
.afig{{background:#fff;border:1px solid #cfe5d8;border-radius:9px;padding:3px 6px;margin-top:6px;overflow:hidden;}}
.qk.draw{{background:#2b8a3e;}} .qk.reag{{background:#1971c2;}} .qk.ord{{background:#9a4a12;}} .qk.mech{{background:#a61e4d;}}
.qk.ex{{background:#c2255c;}} .qk.prod{{background:#5f3dc4;}} .qk.int{{background:#0b7285;}} .qk.sa{{background:#495057;}} .qk.bl{{background:#6a3d9a;}}
.mol{{display:inline-block;vertical-align:middle;}} .mol svg{{display:block;}}
.molrow{{display:flex;align-items:center;flex-wrap:wrap;gap:4px 14px;margin:3px 0;}}
.molrow .c{{display:inline-flex;flex-direction:column;align-items:center;font-size:.85em;}}
.rx{{display:flex;align-items:center;flex-wrap:nowrap;gap:2px;margin:3px 0;}}
.rx .rl{{font-weight:700;color:{COLOR};width:24px;flex:none;}}
.rx .mol svg{{display:block;}} .rx .tx{{font-size:.85em;padding:0 3px;}}
.arw{{display:inline-flex;flex-direction:column;align-items:center;min-width:60px;font-size:.78em;line-height:1.2;color:#1f3f66;padding:0 3px;}}
.arw .al{{display:block;width:100%;height:0;border-top:1.1px solid #333;position:relative;margin:2px 0;background:none !important;padding:0 !important;border-radius:0 !important;}}
.arw .al::after{{content:'';position:absolute;right:-1px;top:-4.6px;border-left:7px solid #333;border-top:4px solid transparent;border-bottom:4px solid transparent;}}
.cap2{{display:inline-flex;flex-direction:column;align-items:center;font-size:.82em;color:#333;}}
"""


def S(smiles, w=130, h=90, scale=22):
    """구조식 SVG 한 개."""
    return f'<span class="mol">{_svg(smiles, w, h, scale)}</span>'


def C(smiles, cap, w=130, h=90):
    """밑에 이름이 붙은 구조식."""
    return f'<span class="c cap2">{_svg(smiles, w, h)}<span>{cap}</span></span>'


def MOLS(*items):
    return '<div class="molrow">' + "".join(items) + '</div>'


RX = _row  # ('m', smiles, w, h) / ('a', 위, 아래) / ('t', 글자)


def MS(key, i=None):
    """번역본 슬라이드 옆 메커니즘 그림 재사용."""
    figs = mslides25.MS[_MAP.get(key, key)]
    return figs[i] if i is not None else "".join(figs)


def MSR(key, *idx):
    """번역본 메커니즘 그림에서 원하는 줄(0부터)만."""
    rows = []
    for f in mslides25.MS[_MAP.get(key, key)]:
        rows += ['<div class="mrow' + x for x in f.split('<div class="mrow')[1:]]
    return "".join(rows[i] for i in idx)


def MPAGE(badge, title, sub, part, body, order, q=False, id=None):
    """메커니즘만 한 쪽 (개념·문제 다음 쪽)."""
    return dict(t="r", cls="mfull", id=id, html=f'''<div class="hd{' q' if q else ''}"><span class="bd">{badge}</span><div class="tt"><h1>{title}</h1><div class="sb">{sub}</div></div><span class="pt">{part}</span></div>
<div class="mband big"><span class="mbl">⚗️ 메커니즘 — 처음부터 끝까지</span><div class="mz">{body}</div></div>
<div class="one"><span class="lb">🧠 순서</span><span>{order}</span></div>''')


HLC = "#e03131"  # 피셔 강조 상자 색
CAPC = "#5f3dc4"  # 그림 아래 이름 색
FPCOL = False  # True면 피셔 OH 빨강 · HO 파랑


def _fc(x):
    return ("#e03131" if x == "OH" else "#1c7ed6" if x == "HO" else "#222") if FPCOL else "#222"


def FP(rows, top="CHO", bot="CH₂OH", hl=(), cap="", w=None):
    """피셔 투영 SVG. rows = [(왼쪽, 오른쪽), ...] 위에서 아래로. top이 리스트면 위에 여러 줄(예: ['CH₂OH', 'C=O']).
    hl = 빨간 상자로 표시할 줄 번호(0부터)."""
    tops = list(top) if isinstance(top, (list, tuple)) else [top]
    lw = max([len(a) for a, b in rows] + [2]) * 7 + 10
    rw = max([len(b) for a, b in rows] + [2]) * 7 + 10
    cx = lw + 22
    W = w or max(cx + 22 + rw, len(cap) * 12 + 8)
    dy = 24
    n = len(rows)
    y0 = 4 + 18 * len(tops)
    H = y0 + dy * (n + 1) + 18 + (14 if cap else 0)
    t = lambda x, y, s, a="middle", c="#222": f'<text x="{x}" y="{y}" text-anchor="{a}" font-size="12" fill="{c}" font-family="NotoKR,sans-serif">{s}</text>'
    out = []
    for k, tp in enumerate(tops):
        out.append(t(cx, 14 + 18 * k, tp))
        if k:
            out.append(f'<line x1="{cx}" y1="{18 * k - 2}" x2="{cx}" y2="{18 * k + 2}" stroke="#222" stroke-width="1"/>')
    out.append(f'<line x1="{cx}" y1="{y0}" x2="{cx}" y2="{y0 + dy * (n + 1) - 12}" stroke="#222" stroke-width="1"/>')
    for i, (a, b) in enumerate(rows):
        y = y0 + dy * (i + 1)
        if i in hl:
            out.append(f'<rect x="{cx - 24 - lw + 4}" y="{y - 11}" width="{48 + lw + rw - 8}" height="21" rx="3" fill="none" stroke="{HLC}" stroke-width="1.4"/>')
        out.append(f'<line x1="{cx - 20}" y1="{y}" x2="{cx + 20}" y2="{y}" stroke="#222" stroke-width="1"/>')
        out.append(t(cx - 23, y + 4, a, "end", _fc(a)))
        out.append(t(cx + 23, y + 4, b, "start", _fc(b)))
    out.append(t(cx, y0 + dy * (n + 1) + 2, bot))
    if cap:
        out.append(t(W / 2, H - 3, cap, c=CAPC))
    return f'<span class="mol"><svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">' + "".join(out) + '</svg></span>'


def FPS(*items):
    """피셔 투영 여러 개 가로로."""
    return '<div class="molrow">' + "".join(items) + '</div>'


def HW(c1, c2, c3, c4, c5=("CH₂OH", ""), cap="", ring="O", w=200, h=172):
    """하스 투영 (6원 고리). cN = (위 치환기, 아래 치환기) — 빈 문자열이면 생략(H).
    고리 O는 오른쪽 뒤, C1 오른쪽, C2·C3 앞, C4 왼쪽, C5 왼쪽 뒤."""
    P = {"O": (128, 50), 1: (158, 76), 2: (128, 104), 3: (72, 104), 4: (42, 76), 5: (72, 50)}
    order = [5, "O", 1, 2, 3, 4, 5]
    t = lambda x, y, s, a="middle": f'<text x="{x}" y="{y}" text-anchor="{a}" font-size="12" fill="#222" font-family="NotoKR,sans-serif">{s}</text>'
    out = []
    for a, b in zip(order, order[1:]):
        (x1, y1), (x2, y2) = P[a], P[b]
        thick = {a, b} <= {1, 2, 3, 4} and (a, b) in ((1, 2), (2, 3), (3, 4))
        out.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#222" stroke-width="{4 if thick else 1.1}" stroke-linecap="round"/>')
    ox, oy = P["O"]
    out.append(f'<rect x="{ox-7}" y="{oy-9}" width="14" height="14" fill="#fff"/>' + t(ox, oy + 4, ring))
    for k, (u, d) in zip([1, 2, 3, 4, 5], [c1, c2, c3, c4, c5]):
        x, y = P[k]
        if u:
            out.append(f'<line x1="{x}" y1="{y}" x2="{x}" y2="{y-22}" stroke="#222" stroke-width="1.1"/>' + t(x, y - 25, u))
        if d and k == 5:  # 뒤쪽 C5 아래 → 고리 안쪽과 겹치지 않게 왼쪽 아래로
            out.append(f'<line x1="{x}" y1="{y}" x2="{x}" y2="{y+12}" stroke="#222" stroke-width="1.1"/>' + t(x + 2, y + 24, d, "start"))
        elif d:
            out.append(f'<line x1="{x}" y1="{y}" x2="{x}" y2="{y+22}" stroke="#222" stroke-width="1.1"/>' + t(x, y + 34, d))
    if cap:
        out.append(f'<text x="{w/2}" y="{h-3}" text-anchor="middle" font-size="12" fill="{CAPC}" font-family="NotoKR,sans-serif">{cap}</text>')
    return f'<span class="mol"><svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">' + "".join(out) + '</svg></span>'


from fig import arrow as _arrow  # noqa: E402


def ROW(*items):
    """구조식(HTML 조각)과 화살표 ('a', 위, 아래) 를 한 줄로."""
    out = []
    for it in items:
        if isinstance(it, tuple) and it[0] == 'a':
            out.append(_arrow(*it[1:]))
        elif isinstance(it, tuple) and it[0] == 't':
            out.append(f'<span class="tx">{it[1]}</span>')
        else:
            out.append(it)
    return '<div class="rx">' + "".join(out) + '</div>'


# 자주 쓰는 피셔 투영 (C2부터 아래로)
GLU = [("H", "OH"), ("HO", "H"), ("H", "OH"), ("H", "OH")]
GAL = [("H", "OH"), ("HO", "H"), ("HO", "H"), ("H", "OH")]
MAN = [("HO", "H"), ("HO", "H"), ("H", "OH"), ("H", "OH")]
XYL = [("H", "OH"), ("HO", "H"), ("H", "OH")]
LGAL = [("HO", "H"), ("H", "OH"), ("H", "OH"), ("HO", "H")]


def mirror(rows):
    """거울상: 좌우 교환. 왼쪽은 'HO', 오른쪽은 'OH'로 표기를 맞춘다."""
    fl = {"OH": "HO"}; fr = {"HO": "OH"}
    return [(fl.get(b, b), fr.get(a, a)) for a, b in rows]
