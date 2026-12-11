# -*- coding: utf-8 -*-
"""의자형 피라노스 SVG (3D 의자 좌표를 투영). 인자는 HW와 같다: cN = (위 치환기, 아래 치환기).
위/아래는 하스와 같은 뜻 → '위' 원자면 위=액시얼, 아니면 위=에쿼토리얼. 오른쪽 끝 C1(아래), 왼쪽 끝 C4(위), 고리 O 오른쪽 뒤."""
import math

# 2D 의자형 꼭짓점 (마주 보는 결합끼리 평행). C4 왼쪽 위 끝, C1 오른쪽 아래 끝.
BASE = {1: (142.8, 69.3), 2: (99.7, 50.5), 3: (30.4, 88.4), 4: (4.2, 19.1), 5: (47.3, 37.9), 'O': (116.6, 0.0)}
SG = {1: -1, 2: 1, 3: -1, 4: 1, 5: -1, "O": 1}  # +1 = 위 원자 (액시얼이 위)
RING = [1, 2, 3, 4, 5, "O"]
NB = {1: (2, "O"), 2: (1, 3), 3: (2, 4), 4: (3, 5), 5: (4, "O")}


def CHR(c1, c2, c3, c4, c5=("CH₂OH", ""), cap="", w=240, h=186, col="#222", nums=False):
    S, ox0, oy0 = 1.0, 48, 40
    P = {k: (ox0 + x * S, oy0 + y * S) for k, (x, y) in BASE.items()}
    t = lambda x, y, s, a="middle": f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{a}" font-size="12" fill="{col}" stroke="#fff" stroke-width="3" paint-order="stroke" font-family="NotoKR,sans-serif">{s}</text>'
    ln = lambda x1, y1, x2, y2: f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="1.1" stroke-linecap="round"/>'
    out = [ln(*P[a], *P[b]) for a, b in zip(RING, RING[1:] + RING[:1])]
    ox, oy = P["O"]
    out.append(f'<rect x="{ox-7:.1f}" y="{oy-9:.1f}" width="14" height="15" fill="#fff"/>' + t(ox, oy + 4, "O"))
    L = 26
    for k, (u, d) in zip([1, 2, 3, 4, 5], [c1, c2, c3, c4, c5]):
        x, y = P[k]
        n1, n2 = NB[k]  # 에쿼토리얼 = 이웃의 바깥 결합과 평행
        o1 = [r for r in (RING[(RING.index(n1) + 1) % 6], RING[RING.index(n1) - 1]) if r != k][0]
        ex, ey = P[n1][0] - P[o1][0], P[n1][1] - P[o1][1]
        cx = sum(p[0] for p in P.values()) / 6; cy = sum(p[1] for p in P.values()) / 6
        if ex * (x - cx) + ey * (y - cy) < 0:
            ex, ey = -ex, -ey
        n = math.hypot(ex, ey); ex, ey = ex / n * L, ey / n * L
        for s, up in ((u, 1), (d, -1)):
            if not s:
                continue
            if up == SG[k]:  # 액시얼 (수직)
                top = min(p[1] for p in P.values()); bot = max(p[1] for p in P.values())
                Y = min(y - L, top - 16) if up > 0 else max(y + L, bot + 14)  # 고리 선·O 글자와 안 겹치게
                out.append(ln(x, y, x, Y) + t(x, Y + (-4 if up > 0 else 12), s))
            else:  # 에쿼토리얼
                X, Y = x + ex, y + ey
                if abs(ex) < abs(ey) * 0.7:  # 거의 수직인 에쿼토리얼 → 글자를 끝 위/아래 가운데
                    out.append(ln(x, y, X, Y) + t(X, Y + (-4 if ey < 0 else 12), s))
                else:
                    out.append(ln(x, y, X, Y) + t(X + (2 if ex > 0 else -2), Y + 4 + (3 if ey > 3 else -2 if ey < -3 else 0), s, "start" if ex > 0 else "end"))
    if nums:  # 탄소 번호 (고리 안쪽, 보라 동그라미)
        cx = sum(p[0] for p in P.values()) / 6; cy = sum(p[1] for p in P.values()) / 6
        for k in [1, 2, 3, 4, 5, "O"]:
            x, y = P[k]; dx, dy = cx - x, cy - y; n = math.hypot(dx, dy) or 1
            X, Y = x + dx / n * 15, y + dy / n * 11
            lab = "O5" if k == "O" else str(k)
            r = 8 if k != "O" else 10
            out.append(f'<circle cx="{X:.1f}" cy="{Y:.1f}" r="{r}" fill="#5f4bdb"/><text x="{X:.1f}" y="{Y+3.6:.1f}" text-anchor="middle" font-size="10" font-weight="700" fill="#fff" font-family="NotoKR,sans-serif">{lab}</text>')
    if cap:
        out.append(t(w / 2, h - 3, cap))
    return f'<span class="mol"><svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">' + "".join(out) + '</svg></span>'
