P0 = "읽기 전에"
P1 = "PART 1 · 23.1 호르몬 — 신호 체계 · 작용 · 측정"
P2 = "PART 2 · 23.1 호르몬의 종류 8가지"
P3 = "PART 3 · 23.2 조직별 대사 — 분업"
P4 = "PART 4 · 23.3 연료 대사의 호르몬 조절"
P5 = "PART 5 · 23.4 비만과 체중 조절"
P6 = "PART 6 · 23.5 대사 증후군 · 2형 당뇨"
PF = "FINAL"

NUM = "①②③④⑤⑥⑦⑧"
ALPHA = "ABCDE"


def opts(*xs):
    """한글 보기 ①–⑤"""
    return '<ul class="opts">' + "".join(f"<li>{NUM[i]} {x}</li>" for i, x in enumerate(xs)) + "</ul>"


def eopts(*xs):
    """영어 원문 보기 A–E"""
    return '<ul class="opts">' + "".join(f"<li>{ALPHA[i]}. {x}</li>" for i, x in enumerate(xs)) + "</ul>"


def ox(*rows):
    """보기별 O/X 해설: ox(("①", True, "설명"), ...)"""
    return "".join(f'<div><b>{n}</b> {"⭕" if ok else "❌"} {t}</div>' for n, ok, t in rows)


def _stars(d):
    return "★" * d + "☆" * (3 - d)


def _warn(w):
    return f'<div class="card trap" style="margin-top:5px"><div class="ct">⚠️ 테스트뱅크 정답 확인</div>{w}</div>' if w else ""


def tbm(ch, n, part, diff, title, en, eo, ko, ko_o, ans, aen, ako, steps, opx=None, one="", warn=None):
    """테스트뱅크 객관식: 원문(영어) + 번역, 정답(영어 + 한글), 쉬운 풀이"""
    return dict(t="q", id=f"tb{ch}-{n}", part=part, kind=["tb", "mc"], badge=f"기출 {ch}-{n}", title=title,
                src=f"교수님 테스트뱅크 Ch.{ch} Q{n} · 난이도 {_stars(diff)}",
                en=en + eopts(*eo), q=ko + eopts(*ko_o), a=f"{ans} — {ako}", aen=f"{ans.split()[0]}) {aen}",
                steps=steps, opx=ox(*opx) if opx else "", extra=_warn(warn), one=one)


def tbs(ch, n, part, diff, title, en, ko, aen, ako, steps, one="", warn=None, extra=""):
    """테스트뱅크 주관식(Short Answer)"""
    return dict(t="q", id=f"tb{ch}-{n}", part=part, kind=["tb", "sa"], badge=f"기출 {ch}-{n}", title=title,
                src=f"교수님 테스트뱅크 Ch.{ch} Q{n} (Short Answer) · 난이도 {_stars(diff)}",
                en=en, q=ko, a=ako, aen=aen, steps=steps, extra=extra + _warn(warn), one=one)
