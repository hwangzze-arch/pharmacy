# 구조식 SVG (불포화도 연습용) — 골격 구조식, 라벨은 흰 테두리로 결합선 위에 얹음
import math

def _off(p, q, d):
    dx, dy = q[0] - p[0], q[1] - p[1]; L = math.hypot(dx, dy)
    return (-dy / L * d, dx / L * d)

def _line(p, q, w=1.6):
    return f'<line x1="{p[0]:.1f}" y1="{p[1]:.1f}" x2="{q[0]:.1f}" y2="{q[1]:.1f}" stroke="#222" stroke-width="{w}"/>'

def svg(atoms, bonds, w=400, h=310, rings=(), scale=1.0, hl=()):
    """atoms: {name: (x, y, label or '')}, bonds: [(a, b, order)], rings: 고리 중심(이중결합 안쪽선 방향)"""
    out = []
    for a, b, o in bonds:
        p, q = atoms[a][:2], atoms[b][:2]
        out.append(_line(p, q))
        if o == 2:
            c = None
            for rc in rings:
                if math.hypot(rc[0] - (p[0] + q[0]) / 2, rc[1] - (p[1] + q[1]) / 2) < 45: c = rc
            if c:  # 고리 안쪽 짧은 선
                ox, oy = _off(p, q, 6)
                m = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
                if math.hypot(m[0] + ox - c[0], m[1] + oy - c[1]) > math.hypot(m[0] - c[0], m[1] - c[1]): ox, oy = -ox, -oy
                s = 0.18
                p2 = (p[0] + (q[0] - p[0]) * s + ox, p[1] + (q[1] - p[1]) * s + oy)
                q2 = (q[0] - (q[0] - p[0]) * s + ox, q[1] - (q[1] - p[1]) * s + oy)
                out.append(_line(p2, q2))
            else:  # 사슬 이중결합: 평행선
                ox, oy = _off(p, q, 5)
                out.append(_line((p[0] + ox, p[1] + oy), (q[0] + ox, q[1] + oy)))
    for n, (x, y, lab) in atoms.items():
        if lab:
            col = "#c0263d" if lab.startswith(("O", "N")) else "#1f4fa0" if "N" in lab else "#222"
            if lab.startswith("N") or lab in ("N⁺",): col = "#1f4fa0"
            out.append(f'<text x="{x:.1f}" y="{y + 5:.1f}" text-anchor="middle" font-size="15" font-weight="700" fill="{col}" stroke="#fff" stroke-width="6" paint-order="stroke" font-family="Pretendard,Noto Sans KR,sans-serif">{lab}</text>')
    return f'<svg viewBox="0 0 {w} {h}" width="{w*scale:.0f}" height="{h*scale:.0f}" style="display:block;margin:6px auto">' + "".join(out) + "</svg>"

def nifedipine(scale=0.8):
    A = {
        # 1,4-다이하이드로피리딘 고리 (중심 200,230)
        "C4": (200, 190, ""), "C3": (234.6, 210, ""), "C2": (234.6, 250, ""), "N1": (200, 270, "NH"),
        "C6": (165.4, 250, ""), "C5": (165.4, 210, ""),
        # 벤젠 고리 (중심 200,100)
        "B1": (200, 140, ""), "B2": (234.6, 120, ""), "B3": (234.6, 80, ""), "B4": (200, 60, ""), "B5": (165.4, 80, ""), "B6": (165.4, 120, ""),
        # 나이트로
        "Nn": (130.7, 100, "N⁺"), "On1": (96, 80, "O"), "On2": (130.7, 60, "O⁻"),
        # 왼쪽 에스터
        "E5": (130.7, 190, ""), "Oc5": (96, 210, "O"), "Os5": (130.7, 150, "O"), "Me5": (96, 130, "CH₃"),
        # 오른쪽 에스터
        "E3": (269.3, 190, ""), "Oc3": (303.9, 210, "O"), "Os3": (269.3, 150, "O"), "Me3": (303.9, 130, "CH₃"),
        # 메틸
        "M2": (269.3, 270, "CH₃"), "M6": (130.7, 270, "H₃C"),
    }
    B = [("C4", "C3", 1), ("C3", "C2", 2), ("C2", "N1", 1), ("N1", "C6", 1), ("C6", "C5", 2), ("C5", "C4", 1),
         ("B1", "B2", 1), ("B2", "B3", 2), ("B3", "B4", 1), ("B4", "B5", 2), ("B5", "B6", 1), ("B6", "B1", 2),
         ("C4", "B1", 1), ("B6", "Nn", 1), ("Nn", "On1", 2), ("Nn", "On2", 1),
         ("C5", "E5", 1), ("E5", "Oc5", 2), ("E5", "Os5", 1), ("Os5", "Me5", 1),
         ("C3", "E3", 1), ("E3", "Oc3", 2), ("E3", "Os3", 1), ("Os3", "Me3", 1),
         ("C2", "M2", 1), ("C6", "M6", 1)]
    return svg(A, B, 400, 300, rings=[(200, 230), (200, 100)], scale=scale)

def acetaminophen(scale=0.8):
    A = {"B1": (150, 110, ""), "B2": (184.6, 130, ""), "B3": (184.6, 170, ""), "B4": (150, 190, ""), "B5": (115.4, 170, ""), "B6": (115.4, 130, ""),
         "OH": (150, 70, "HO"), "N": (150, 230, "NH"), "Cc": (184.6, 250, ""), "Oc": (219.2, 230, "O"), "Me": (184.6, 290, "CH₃")}
    B = [("B1", "B2", 2), ("B2", "B3", 1), ("B3", "B4", 2), ("B4", "B5", 1), ("B5", "B6", 2), ("B6", "B1", 1),
         ("B1", "OH", 1), ("B4", "N", 1), ("N", "Cc", 1), ("Cc", "Oc", 2), ("Cc", "Me", 1)]
    return svg(A, B, 300, 310, rings=[(150, 150)], scale=scale)

if __name__ == "__main__":
    open("/tmp/claude-0/-home-user-pharmacy/dcc2a14d-7a33-5228-b742-9c73c6d4a840/scratchpad/nife.html", "w").write(
        "<html><body>" + nifedipine(1.2) + acetaminophen(1.2) + "</body></html>")
