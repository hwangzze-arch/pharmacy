# 12·13주차와 같은 슬라이드 → 그 주차 content의 설명을 가져와 이번 슬라이드 번호·그림으로 바꿔 씀
import os, sys, copy, importlib

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.dirname(HERE)


def _load(week):
    d = os.path.join(SRC, week)
    names = ["content", "content_a", "content_b", "content_c", "content_d"]
    saved = {n: sys.modules.pop(n) for n in names if n in sys.modules}
    sys.path.insert(0, d)
    try:
        pages = importlib.import_module("content").PAGES
    finally:
        sys.path.remove(d)
        for n in names:
            sys.modules.pop(n, None)
        sys.modules.update(saved)
    return pages


W12 = _load("week12")
W13 = _load("week13")


def reuse(pages, idx, slide, imgs, week, old, **over):
    """pages[idx-1]을 복사해 슬라이드 번호·그림을 이번 강의 기준으로 교체"""
    p = copy.deepcopy(pages[idx - 1])
    p["slide"] = slide
    p["img"] = imgs if len(imgs) > 1 else imgs[0]
    p["src"] = f"원본 슬라이드 {slide} <span style=\"font-size:7.6pt;color:#8a94a3\">({week} {old}와 같음)</span>"
    p.update(over)
    return p


import re as _re


def renum(p, mp):
    """설명 속 옛 슬라이드 번호(예: '39 그림', '(47)', '<b>44 G')를 이번 번호로"""
    keys = "|".join(sorted((str(k) for k in mp), key=len, reverse=True))
    pat = _re.compile(r"(?<![\d.,~\-/])(" + keys + r")(?=(?:</b>| 그림| 조직도| —| ?:|\)|의 |이 |번| [A-Z가-힣]))")
    for k in ("tr", "ex", "sum"):
        p[k] = pat.sub(lambda m: str(mp[int(m.group(1))]), p[k])
    return p
