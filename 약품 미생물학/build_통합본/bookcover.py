# -*- coding: utf-8 -*-
"""통합 자료(통합본·문제만 통합본·통합모의고사) 표지 — 각 편과 같은 대시보드형 cover2v"""


def cover2v(t1, t2, t3, flow, chips, txt_lines, toc, stats, parts, src, t2_size=None):
    """toc: [(번호, 이름, 영문, 쪽)] 최대 9줄 / stats: [(큰 숫자, 설명 html)] 4개 / parts: [(제목, 설명)] 4개"""
    rows = "".join(f'<div class="row"><span class="n">{n}</span><span class="nm">{nm}<span>{en}</span></span>'
                   f'<span class="pg">{pg}</span></div>' for n, nm, en, pg in toc)
    chip = "".join(f'<span class="cv-chip">{c}</span>' for c in chips)
    st = "".join(f'<div class="cv-st"><b>{b}</b><span>{s}</span></div>' for b, s in stats)
    cols = ["#7a1fb0", "#d61f7a", "#a62ac8", "#c2185b"]
    pt = "".join(f'<div class="cv-p" style="border-top-color:{c}"><div class="a">{a}</div><div class="b">{b}</div></div>'
                 for c, (a, b) in zip(cols, parts))
    size = f' style="font-size:{t2_size}px"' if t2_size else ""
    return f'''<section class="page cover2v">
<div class="cv-left"><div class="cv-k">PHAR · MEDICAL MICROBIOLOGY · 기말고사 대비 노트</div>
<div class="cv-h"><span class="t1">{t1}</span><span class="t2"{size}>{t2}</span><span class="t3">{t3}</span></div>
<div class="cv-flow">{flow}</div>
<div class="cv-chips">{chip}</div>
<div class="cv-txt">{"<br>".join(txt_lines)}</div></div>
<div class="cv-toc"><div class="t">CONTENTS</div>{rows}</div>
<div class="cv-stats">{st}</div>
<div class="cv-parts">{pt}</div>
<div class="cv-src">{src}</div>
</section>'''
