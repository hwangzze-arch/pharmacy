# -*- coding: utf-8 -*-
"""칠판 문제 풀이집 쪽 틀 (11/27 칠판1 풀이집과 같은 모양): 표지 · 지도 · 문제 쪽 · 단계 카드 쪽 · 정답 정리."""
import os
D = os.path.dirname(os.path.abspath(__file__))
FONTDIR = os.path.join(D, "..", "강의번역24", "fonts")
FOOT = "약품유기화학 2 · 칠판 문제 풀이집 2 (12/11)"

FONT = "".join(
    f"@font-face{{font-family:'NotoKR';font-weight:{w};src:url(file://{FONTDIR}/noto-sans-kr-{s}-{w}-normal.woff2) format('woff2');}}"
    for s in ("korean", "latin", "latin-ext") for w in (400, 500, 700))

CSS = FONT + """
@page{size:1372px 872px;margin:0}
*{box-sizing:border-box}
html,body{margin:0;padding:0}
body{font-family:'NotoKR',sans-serif;color:#221f3d;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.pg{width:1372px;height:872px;position:relative;overflow:hidden;background:#f1eeff;padding:30px 52px 0;display:flex;flex-direction:column;page-break-after:always}
.pg:last-child{page-break-after:auto}
.dc1{position:absolute;right:-120px;bottom:-150px;width:420px;height:420px;border-radius:50%;background:#e6e1fb;z-index:0}
.dc2{position:absolute;right:150px;bottom:-60px;width:180px;height:180px;border-radius:50%;background:#ebe7fc;z-index:0}
.pg>:not(.dc1):not(.dc2){position:relative;z-index:1}
.hd{display:flex;align-items:center;gap:22px;height:62px;flex:none}
.pill{background:#5f4bdb;color:#fff;font-weight:700;font-size:29px;padding:6px 26px 8px;border-radius:40px;white-space:nowrap}
.ttl{font-size:35px;font-weight:700;color:#221f3d;letter-spacing:-0.5px;white-space:nowrap}
.tag{margin-left:auto;background:#dee8ff;color:#2f5ee0;font-size:16px;padding:7px 18px;border-radius:24px;font-weight:500;white-space:nowrap}
.stars{font-size:27px;letter-spacing:1px;color:#f59f00;white-space:nowrap}
.stars i{font-style:normal;color:#d6d2e6}
.main{flex:1;display:flex;flex-direction:column;gap:9px;min-height:0;margin-top:10px}
.card{background:#fff;border:1px solid #e1dcf6;border-radius:14px;padding:10px 18px}
.sc{flex:1;display:flex;flex-direction:column;min-height:0}
.sh{display:flex;align-items:center;gap:10px;font-weight:700;font-size:18.5px;color:#221f3d;flex:none}
.num{width:23px;height:23px;border-radius:50%;background:#5f4bdb;color:#fff;font-size:13px;display:inline-flex;align-items:center;justify-content:center;flex:none}
.fit{flex:1;min-height:0;display:flex;align-items:center;justify-content:center;overflow:hidden;padding:2px 0}
.fit>.in{display:inline-block}
.in>.mol,.in>.tx{vertical-align:middle}
.sx{border-top:1px solid #ebe8f4;padding-top:5px;font-size:13px;color:#555;line-height:1.5;flex:none}
.sx b{color:#5f4bdb}
.bar{display:flex;gap:14px;height:50px;margin-top:9px;flex:none}
.b1{flex:1;background:#6b56e8;border-radius:30px;display:flex;align-items:center;padding:0 16px;color:#fff;font-weight:500;font-size:17px;gap:16px;white-space:nowrap;overflow:hidden}
.b1 .k{background:#fff;color:#5f4bdb;border-radius:20px;padding:4px 16px;font-size:14px;font-weight:500}
.b2{background:#1fbf75;color:#fff;border-radius:30px;font-weight:700;font-size:23px;padding:0 30px;display:flex;align-items:center;white-space:nowrap}
.ft{height:34px;display:flex;align-items:center;justify-content:space-between;font-size:11px;color:#8d89a6;flex:none}
/* 반응식 */
.rx{display:flex;align-items:center;gap:6px;flex-wrap:nowrap;justify-content:center}
.rx+.rx{margin-top:4px}
.mol{display:inline-block;flex:none}
.mol svg{display:block}
.tx{font-size:14px;color:#333;white-space:nowrap;flex:none}
.arw,.stp{display:inline-flex;flex-direction:column;align-items:center;min-width:76px;font-size:11.5px;line-height:1.2;color:#5f4bdb;padding:0 6px;flex:none;text-align:center;white-space:nowrap}
.arw .al,.stp .al{display:block;width:100%;height:0;border-top:1.2px solid #2b2f6b;position:relative;margin:3px 0}
.arw .al::after,.stp .al::after{content:'';position:absolute;right:-1px;top:-4.4px;border-left:8px solid #2b2f6b;border-top:3.6px solid transparent;border-bottom:3.6px solid transparent}
.stp.rev .al::before{content:'';position:absolute;left:-1px;top:-4.4px;border-right:8px solid #2b2f6b;border-top:3.6px solid transparent;border-bottom:3.6px solid transparent}
.at,.ab{min-height:13px}
.mrow{display:flex;align-items:center;justify-content:center;flex-wrap:nowrap}
.mrow+.mrow{margin-top:4px}
.pnl{display:inline-flex;flex-direction:column;align-items:center;flex:none}
.pnl svg{display:block}
.pnl .pn{font-size:11px;color:#5f4bdb;margin-top:-4px;white-space:nowrap}
.plus{font-size:24px;color:#9a96b5;padding:0 8px;flex:none}
.qm{color:#e03131;font-size:38px;font-weight:700;padding:0 6px}
.mid{outline:2px dashed #e8590c;outline-offset:-2px;border-radius:10px}
/* 문제 쪽 */
.pb{display:flex;gap:16px;flex:1;min-height:0}
.pl{flex:1.42;display:flex;flex-direction:column;min-height:0;padding:14px 18px}
.pr{flex:1;display:flex;flex-direction:column;min-height:0;padding:14px 16px;gap:7px}
.qh{font-size:21px;font-weight:700;color:#221f3d}
.qe{font-size:11px;color:#9a96b5;margin:2px 0 8px}
.sub{flex:1;min-height:0;border:1px solid #e1dcf6;border-radius:12px;padding:6px 14px;display:flex;flex-direction:column;margin-top:8px}
.sub .sl{font-size:17px;color:#5f4bdb;font-weight:500;flex:none}
.bkt{font-size:23px;color:#5f4bdb;font-weight:700;margin-bottom:2px}
.bk{background:#f3f0ff;border:1px solid #e3ddfb;border-radius:10px;padding:6px 12px}
.bk .bt{font-size:13.5px;color:#4c3ccf;font-weight:700}
.bk .bd{font-size:11.5px;color:#555;line-height:1.5;margin-top:1px}
.ans{background:#ebfbf2;border:1.5px solid #6fd8a4;border-radius:10px;padding:6px 12px;flex:1;min-height:0;display:flex;flex-direction:column}
.ans .at2{font-size:14px;color:#2b8a3e;font-weight:700;flex:none}
.ag{flex:1;min-height:0;display:grid;gap:4px 10px}
.ai{display:flex;flex-direction:column;align-items:center;min-height:0}
.ai .al2{align-self:flex-start;font-size:11px;color:#2b8a3e}
.ai .fit{width:100%}
.ai .an{font-size:11px;color:#333;text-align:center;line-height:1.3;flex:none}
/* 표지 */
.cv{display:flex;gap:40px;flex:1;min-height:0;padding-top:12px}
.cvl{flex:1;display:flex;flex-direction:column}
.cvr{flex:1.08;display:flex;flex-direction:column}
.cpill{align-self:flex-start;background:#5f4bdb;color:#fff;border-radius:30px;padding:8px 34px;font-size:16px;font-weight:500}
.cbig{font-size:56px;font-weight:700;line-height:1.24;margin-top:68px;letter-spacing:-1px}
.cbig span{color:#5f4bdb}
.csub{font-size:17px;color:#444;margin-top:30px}
.use{margin-top:auto;margin-bottom:60px;background:#fff;border:1px solid #e1dcf6;border-radius:14px;padding:18px 20px}
.use .ut{font-size:19px;color:#5f4bdb;font-weight:700}
.use .ub{font-size:13.5px;color:#333;line-height:1.75;margin-top:6px}
.use .ug{font-size:12px;color:#888;line-height:1.7;margin-top:14px}
.lt{font-size:21px;font-weight:700;margin-bottom:10px}
.lg{display:grid;grid-template-columns:1fr 1fr 1fr;gap:9px;flex:none}
.lc{background:#fff;border:1px solid #e1dcf6;border-radius:12px;padding:9px 13px;height:96px}
.lc .lp{display:inline-block;background:#5f4bdb;color:#fff;border-radius:16px;font-size:13.5px;padding:2px 11px;font-weight:500}
.lc .lt2{font-size:14.5px;font-weight:700;margin-top:6px;line-height:1.3}
.lc .ls{font-size:11.5px;color:#8a86a3;margin-top:5px}
.lnote{font-size:11.5px;color:#8a86a3;margin-top:10px}
/* 정답 정리 */
.sg{flex:1;min-height:0;display:grid;gap:9px}
.sc2{background:#fff;border:1px solid #e1dcf6;border-radius:14px;padding:9px 12px;display:flex;flex-direction:column;min-height:0}
.sc2 .lp{align-self:flex-start;background:#5f4bdb;color:#fff;border-radius:16px;font-size:14px;padding:2px 12px}
.sc2 .an{font-size:12px;color:#333;text-align:center;line-height:1.35;flex:none}
"""


def stars(n):
    return f'<span class="stars">{"★" * n}<i>{"★" * (5 - n)}</i></span>' if n else ''


def fit(html, cap=1.6, cls=""):
    return f'<div class="fit {cls}" data-cap="{cap}"><div class="in">{html}</div></div>'


def page(pill, title, body, tag="", n=0, bar=None):
    h = (f'<div class="hd"><span class="pill">{pill}</span><span class="ttl">{title}</span>'
         + (f'<span class="tag">{tag}</span>' if tag else '<span class="tag" style="visibility:hidden"></span>') + stars(n) + '</div>')
    b = ''
    if bar:
        b = f'<div class="bar"><div class="b1"><span class="k">1타 한마디</span><span>{bar[0]}</span></div><div class="b2"><span>{bar[1]}</span></div></div>'
    return h + f'<div class="main">{body}</div>' + b


def steps(*cards):
    """cards = (제목, 그림 html, 설명[, cap])"""
    out = []
    for i, c in enumerate(cards, 1):
        t, f, x = c[:3]
        cap = c[3] if len(c) > 3 else 1.6
        out.append(f'<div class="card sc"><div class="sh"><span class="num">{i}</span><span>{t}</span></div>{fit(f, cap)}'
                   + (f'<div class="sx">{x}</div>' if x else '') + '</div>')
    return "".join(out)


def prob(subs, bk, ans, cols=2, q="다음 반응의 생성물을 예측하고 메커니즘을 쓰시오.",
         en="Predict the product(s) and provide the mechanisms for the following reactions. (칠판 사진 기준)"):
    """subs = [(라벨, 그림)], bk = [(제목, 글)], ans = [(라벨, 그림, 이름)]"""
    L = f'<div class="card pl"><div class="qh">{q}</div><div class="qe">{en}</div>' + "".join(
        f'<div class="sub"><div class="sl">{l}</div>{fit(f, 1.5)}</div>' for l, f in subs) + '</div>'
    R = '<div class="card pr"><div class="bkt">배경지식 미리 보기</div>' + "".join(
        f'<div class="bk"><div class="bt">{t}</div><div class="bd">{d}</div></div>' for t, d in bk)
    rows = (len(ans) + cols - 1) // cols
    R += (f'<div class="ans"><div class="at2">정답 (풀고 나서 확인하세요)</div><div class="ag" style="grid-template-columns:repeat({cols},1fr);grid-template-rows:repeat({rows},1fr)">'
          + "".join(f'<div class="ai"><span class="al2">{l}</span>{fit(f, 1.4)}<div class="an">{nm}</div></div>' for l, f, nm in ans)
          + '</div></div></div>')
    return f'<div class="pb">{L}{R}</div>'


def doc(pages):
    out = []
    for i, p in enumerate(pages, 1):
        out.append(f'<section class="pg"><div class="dc1"></div><div class="dc2"></div>{p}'
                   f'<div class="ft"><span>{FOOT}</span><span>{i}</span></div></section>')
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{"".join(out)}</body></html>'
