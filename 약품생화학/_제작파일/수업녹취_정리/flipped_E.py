"""12/2 Flipped class — 내 담당 E 주제 (Ch21 E ApoE4, Ch22 E 알로퓨리놀) 칠판 그림 포함 → index.html (A4 세로)
python3 flipped_E.py && NODE_PATH=$(npm root -g) node render.js "$PWD/out.pdf"
"""
import os, math
from class1 import CSS, D

EXTRA = """
.pg { break-before: page; } .pg.first { break-before: auto; }
h2 { font-size: 15pt; }
.one { background: #fff4cc; border: 1px solid #efd27a; border-left: 5px solid #f2c200; border-radius: 8px; padding: 6px 12px; font-weight: 700; margin: 6px 0; }
.fig { border: 2px solid #2f3a3a; border-radius: 10px; background: #fbfcf8; padding: 6px; margin: 8px 0; }
.fig .cap { font-weight: 800; color: #127a64; font-size: 10.5pt; margin: 2px 4px 4px 4px; }
.how { background: #eef7f2; border: 1px solid #a9dbbf; border-radius: 8px; padding: 6px 12px; margin: 6px 0; }
.how ol { margin: 2px 0; padding-left: 1.3em; }
.script { background: #f4f6ff; border: 1px solid #c9cff5; border-left: 5px solid #4651c8; border-radius: 8px; padding: 8px 12px; margin: 6px 0; }
.script table td { border: none; border-bottom: 1px dashed #c9cff5; padding: 5px 4px; }
.script td.tt { width: 15%; color: #4651c8; font-weight: 800; white-space: nowrap; }
.qa { background: #fff6f6; border: 1px solid #f2b8c6; border-radius: 8px; padding: 7px 12px; margin: 6px 0; }
.qa p { margin: 3px 0; }
.kw { display: flex; flex-wrap: wrap; gap: 6px; margin: 6px 0; }
.kw span { background: #fde9ef; color: #a3264f; border-radius: 12px; padding: 2px 10px; font-weight: 700; font-size: 9.5pt; }
.lb { font-weight: 800; display: block; margin-bottom: 3px; }
b.k { color: #a3264f; }
"""

# ---------- SVG helpers ----------
DEFS = """<defs>
<marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#2f3a3a"/></marker>
<marker id="ahr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#c92a2a"/></marker>
<marker id="tee" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="9" markerHeight="9" orient="auto"><path d="M5,0 L5,10" stroke="#c92a2a" stroke-width="3"/></marker>
</defs>"""


def box(x, y, w, h, lines, fill="#fff", stroke="#2f3a3a", fs=13, bold=True, color="#23263a", rx=8):
    s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="1.6"/>'
    n = len(lines)
    for i, t in enumerate(lines):
        ty = y + h / 2 + (i - (n - 1) / 2) * (fs + 3) + fs * 0.35
        s += f'<text x="{x + w / 2}" y="{ty:.1f}" text-anchor="middle" font-size="{fs}" font-weight="{800 if bold and i == 0 else 500}" fill="{color}">{t}</text>'
    return s


def arrow(x1, y1, x2, y2, label="", color="#2f3a3a", lx=0, ly=-6, fs=11.5, dash=False, head="ah"):
    d = ' stroke-dasharray="5 4"' if dash else ""
    s = f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="2"{d} marker-end="url(#{head})"/>'
    if label:
        s += f'<text x="{(x1 + x2) / 2 + lx}" y="{(y1 + y2) / 2 + ly}" text-anchor="middle" font-size="{fs}" font-weight="700" fill="{color}">{label}</text>'
    return s


def text(x, y, t, fs=12, color="#23263a", w=500, anchor="middle"):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{fs}" font-weight="{w}" fill="{color}">{t}</text>'


def ring(cx, cy, lab, hl=(), title=""):
    """퓨린 골격: 육각형(왼쪽) + 오각형(오른쪽) — lab: 위치번호 → 표시 글자"""
    r = 42
    hexv = {6: 90, 1: 150, 2: 210, 3: 270, 4: 330, 5: 30}
    P = {k: (cx + r * math.cos(math.radians(a)), cy - r * math.sin(math.radians(a))) for k, a in hexv.items()}
    x0 = P[5][0]
    R = r / (2 * math.sin(math.radians(36)))
    cxp = x0 + r / (2 * math.tan(math.radians(36)))
    for k, a in {7: 72, 8: 0, 9: -72}.items():
        P[k] = (cxp + R * math.cos(math.radians(a)), cy - R * math.sin(math.radians(a)))
    s = ""
    for a, b in [(1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 1), (5, 7), (7, 8), (8, 9), (9, 4)]:
        s += f'<line x1="{P[a][0]:.1f}" y1="{P[a][1]:.1f}" x2="{P[b][0]:.1f}" y2="{P[b][1]:.1f}" stroke="#2f3a3a" stroke-width="2"/>'
    s += f'<line x1="{P[6][0]:.1f}" y1="{P[6][1]:.1f}" x2="{P[6][0]:.1f}" y2="{P[6][1] - 24:.1f}" stroke="#2f3a3a" stroke-width="2"/>'
    s += f'<line x1="{P[6][0] + 4:.1f}" y1="{P[6][1]:.1f}" x2="{P[6][0] + 4:.1f}" y2="{P[6][1] - 24:.1f}" stroke="#2f3a3a" stroke-width="2"/>'
    s += text(P[6][0] + 2, P[6][1] - 28, "O", 13, w=800)
    for k, (x, y) in P.items():
        t = lab.get(k, "")
        if not t:
            continue
        if k in hl:
            s += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="15" fill="#ffc4e3" stroke="#e0559c" stroke-width="1.5"/>'
        else:
            s += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="11" fill="#fbfcf8"/>'
        s += text(x, y + 4.5, t, 12.5, w=800)
        s += text(x + 9, y + 15, str(k), 8.5, color="#6c7280", w=600) if k in (7, 8, 9) else ""
    s += text(cx + 25, cy + 70, title, 13, w=800)
    return s


def svg(w, h, body):
    return f'<svg viewBox="0 0 {w} {h}" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Noto Sans KR, sans-serif">{DEFS}{body}</svg>'


# ---------- Ch21 E: ApoE4 ----------
def fig_apoe():
    b = ""
    b += text(340, 22, "① 정상: ApoE = 뇌의 콜레스테롤 배달 트럭", 14, "#127a64", 800)
    b += box(20, 38, 150, 58, ["성상세포", "ApoE 생산"], "#e7f6ec", "#2f9e44")
    b += f'<circle cx="340" cy="67" r="34" fill="#fff4cc" stroke="#e8a400" stroke-width="2"/>' + text(340, 63, "ApoE", 13, w=800) + text(340, 79, "+콜레스테롤", 10.5)
    b += box(510, 38, 150, 58, ["뉴런", "LDL 수용체 · LRP1"], "#eef0fd", "#4651c8")
    b += arrow(172, 67, 302, 67, "지질 싣기") + arrow(376, 67, 506, 67, "수용체로 전달")
    b += text(590, 112, "→ 시냅스·수초 유지", 11.5, "#4651c8", 700)
    # isoforms
    b += text(340, 140, "② 세 가지 형 (112·158번 아미노산 Cys/Arg 차이)", 14, "#127a64", 800)
    for i, (nm, d, f, st) in enumerate([("E2", "보호 쪽", "#e7f6ec", "#2f9e44"), ("E3", "가장 흔함 (정상)", "#eef0fd", "#4651c8"), ("E4", "위험 — 작고 운반 능력 ↓", "#fde9ef", "#c92a2a")]):
        b += box(40 + i * 210, 152, 190, 44, [nm, d], f, st, fs=13)
    # E4 pathway
    b += text(340, 228, "③ E4 → 알츠하이머로 가는 길", 14, "#c92a2a", 800)
    b += box(240, 240, 200, 40, ["E4: 지질 운반 ↓"], "#fde9ef", "#c92a2a")
    xs = [30, 245, 460]
    labs = [["뉴런에 지질 부족", "막·시냅스 약해짐"], ["Aβ 제거 ↓", "→ 응집 (플라크)"], ["E4 분해 조각", "→ 미토콘드리아 손상"]]
    for x, l in zip(xs, labs):
        b += arrow(340, 282, x + 95, 312, color="#c92a2a", head="ahr")
        b += box(x, 314, 190, 46, l, "#fff", "#c92a2a", fs=12)
        b += arrow(x + 95, 362, 340, 392, color="#c92a2a", head="ahr")
    b += box(205, 394, 270, 40, ["뉴런 사멸 · 신경 퇴행 → 알츠하이머"], "#c92a2a", "#c92a2a", color="#fff", fs=13)
    # risk bars
    b += text(20, 470, "④ 위험도 (E3/E3 = 1배 기준)", 13.5, "#23263a", 800, "start")
    for i, (nm, v, lab, c) in enumerate([("E3/E3", 1, "1배", "#4651c8"), ("E4 1개", 3, "약 3배", "#e8590c"), ("E4 2개", 10, "약 8–12배", "#c92a2a")]):
        y = 484 + i * 26
        b += text(85, y + 15, nm, 12, w=700, anchor="end")
        b += f'<rect x="95" y="{y}" width="{v * 30}" height="18" rx="4" fill="{c}"/>' + text(95 + v * 30 + 8, y + 14, lab, 12, c, 800, "start")
    b += text(585, 500, "※ E4는 혈중 LDL ↑", 11.5, "#6c7280", 600)
    b += text(585, 518, "→ 심혈관 위험도 ↑", 11.5, "#6c7280", 600)
    b += text(585, 540, "위험 인자일 뿐, 확정 아님", 11.5, "#6c7280", 600)
    return svg(680, 568, b)


# ---------- Ch22 E: 알로퓨리놀 ----------
def fig_allo():
    b = ""
    b += text(340, 22, "① 퓨린 분해 → 요산 → 통풍", 14, "#127a64", 800)
    b += box(20, 36, 190, 44, ["AMP → 아데노신", "→ (ADA) 이노신"], "#fff", fs=12)
    b += box(255, 36, 190, 44, ["GMP → 구아노신", "→ 구아닌"], "#fff", fs=12)
    b += arrow(115, 82, 115, 118) + arrow(350, 82, 350, 118)
    b += box(40, 120, 150, 42, ["하이포잔틴"], "#eef0fd", "#4651c8")
    b += box(275, 120, 150, 42, ["잔틴"], "#eef0fd", "#4651c8")
    b += box(500, 120, 150, 42, ["요산"], "#fff4cc", "#e8a400")
    b += arrow(192, 141, 271, 141, "XO", lx=0, ly=-8) + arrow(427, 141, 496, 141, "XO", lx=0, ly=-8)
    b += arrow(575, 164, 575, 208)
    b += box(480, 210, 190, 46, ["요산나트륨 결정", "→ 관절 = 통풍"], "#fde9ef", "#c92a2a", fs=12.5)
    # allopurinol
    b += text(230, 222, "② 알로퓨리놀의 작용", 14, "#c92a2a", 800)
    b += box(40, 240, 150, 42, ["알로퓨리놀", "(하이포잔틴 닮음)"], "#fff", "#c92a2a", fs=12)
    b += arrow(192, 261, 271, 261, "XO가 산화", color="#c92a2a", ly=-8, head="ahr")
    b += box(275, 240, 150, 42, ["옥시퓨리놀"], "#c92a2a", "#c92a2a", color="#fff")
    b += f'<path d="M300,238 L232,152" stroke="#c92a2a" stroke-width="2.5" fill="none" marker-end="url(#tee)"/>'
    b += f'<path d="M400,238 L461,152" stroke="#c92a2a" stroke-width="2.5" fill="none" marker-end="url(#tee)"/>'
    b += text(350, 302, "Mo에 꽉 결합 → 효소 영구 정지 = 자살 억제", 12.5, "#c92a2a", 800)
    # salvage
    b += box(20, 318, 300, 42, ["하이포잔틴 + PRPP ─(HGPRT)→ IMP", "재활용 → PRPP 소모 → 새로 합성 ↓"], "#e7f6ec", "#2f9e44", fs=11.5)
    b += box(340, 318, 330, 42, ["쌓인 하이포잔틴·잔틴은 요산보다", "잘 녹아 소변으로 배설"], "#e7f6ec", "#2f9e44", fs=11.5)
    # structures
    b += text(340, 380, "XO = 잔틴 산화효소 (활성 부위 몰리브데넘 Mo) — 두 단계 모두 같은 효소", 11.5, "#6c7280", 700)
    b += text(340, 404, "③ 구조: 5각 고리의 7번·8번 원자만 자리 바꿈", 14, "#127a64", 800)
    b += ring(120, 488, {1: "HN", 2: "C", 3: "N", 4: "C", 5: "C", 6: "C", 7: "N", 8: "CH", 9: "NH"}, hl=(7, 8), title="하이포잔틴 (기질)")
    b += text(340, 494, "≈", 34, "#c92a2a", 800)
    b += ring(460, 488, {1: "HN", 2: "C", 3: "N", 4: "C", 5: "C", 6: "C", 7: "CH", 8: "N", 9: "NH"}, hl=(7, 8), title="알로퓨리놀 (약)")
    return svg(680, 580, b)


TOPICS = [
dict(code="Ch21 · E", title="아포지질단백질 E4 (ApoE4)에 대하여 설명하기", fig=fig_apoe,
one="ApoE는 지질단백질을 LDL 수용체로 안내하고 뇌에서 성상세포 → 뉴런으로 콜레스테롤을 나르는 단백질. E4형은 작고 지질 운반 능력이 낮아 Aβ 응집·미토콘드리아 손상을 일으켜 알츠하이머의 가장 큰 유전 위험 인자.",
how=["가운데에 <b>성상세포 → ApoE(동그라미) → 뉴런</b> 화살표부터 (정상 기능)",
     "그 아래 <b>E2 · E3 · E4</b> 상자 3개, E4에 빨간 동그라미",
     "E4에서 화살표 <b>3갈래</b>(지질 부족 · Aβ 응집 · 미토콘드리아 손상) → 한 점으로 모아 <b>알츠하이머</b>",
     "시간 남으면 오른쪽 아래에 막대 3개(1배 · 3배 · 8–12배)"],
script=[("0:00–0:30", "<b>ApoE가 뭔지</b>: 지질단백질(킬로미크론 잔여물·VLDL·HDL) 표면의 아포지질단백질이고, <b>LDL 수용체·LRP1에 붙는 리간드</b>라서 지질단백질을 세포 안으로 넣어 줘요."),
        ("0:30–1:00", "<b>뇌에서의 역할</b>: 뇌에서는 <b>성상세포</b>가 ApoE를 만들어 콜레스테롤·인지질을 실어 <b>뉴런</b>에 배달해요. 시냅스와 수초를 유지하는 재료 배달 트럭이에요."),
        ("1:00–1:30", "<b>세 가지 형</b>: 유전자에 따라 <b>E2, E3, E4</b>가 있고 112·158번 아미노산이 달라요. 가장 흔한 건 E3, E2는 보호 쪽, <b>E4가 위험형</b>이에요."),
        ("1:30–2:30", "<b>E4가 왜 문제?</b> 교수님 설명대로 E4는 <b>작고 지질 운반 능력이 낮아요</b>. 그래서 ① 뉴런에 지질이 부족해지고 ② <b>아밀로이드-β</b>가 잘 치워지지 않아 응집(플라크)이 늘고 ③ E4가 분해된 조각이 <b>미토콘드리아를 손상</b>시켜요. 결국 뉴런이 죽는 <b>신경 퇴행 → 알츠하이머</b>로 이어져요."),
        ("2:30–3:00", "<b>정리</b>: E4는 만발성 알츠하이머의 <b>가장 강력한 유전 위험 인자</b>로, 한 개면 약 3배, 두 개면 약 8–12배예요. 다만 위험 인자일 뿐 반드시 걸리는 건 아니고, E4는 LDL도 높여 심혈관 위험도 있어요.")],
qa=[("ApoE4가 있으면 반드시 알츠하이머가 되나요?", "아니요. 위험을 높이는 인자일 뿐 — 나이·환경·다른 유전자가 함께 작용."),
    ("ApoE는 지질단백질 자체인가요?", "아니요. 지질단백질 표면의 <b>단백질 부분(아포지질단백질)</b>. 지질단백질 = 지질 + 아포지질단백질."),
    ("ApoB-100과 뭐가 달라요?", "ApoB-100은 LDL의 주 단백질(혈관 쪽 콜레스테롤 운반), ApoE는 잔여물·HDL·뇌에서 일하고 LDL 수용체·LRP1에 더 잘 붙음."),
    ("아밀로이드-β와 어떻게 연결돼요?", "ApoE가 Aβ에 붙어 제거·분해를 돕는데, E4는 이 기능이 떨어져 Aβ가 뭉침.")],
kw=["성상세포 → 뉴런", "LDL 수용체 · LRP1", "E2 · E3 · E4", "작고 운반 능력 ↓", "Aβ 응집", "미토콘드리아 손상", "신경 퇴행", "약 3배 / 8–12배"],
ref="Chap21 쉬운설명 슬라이드 94 · 수업8 포인트 11"),

dict(code="Ch22 · E", title="알로퓨리놀(allopurinol)의 작용 기전", fig=fig_allo,
one="알로퓨리놀은 하이포잔틴과 5각 고리 원자 2개 자리만 바뀐 닮은꼴. 잔틴 산화효소가 기질로 착각해 옥시퓨리놀로 바꾸면, 옥시퓨리놀이 효소의 몰리브데넘(Mo)에 꽉 붙어 효소를 멈춤(자살 억제) → 요산 ↓ → 통풍 치료.",
how=["가로로 <b>하이포잔틴 → 잔틴 → 요산</b>, 화살표 2개 위에 <b>XO</b>",
     "요산 아래 <b>요산나트륨 결정 → 통풍</b>",
     "아래 줄에 <b>알로퓨리놀 → 옥시퓨리놀</b>, 옥시퓨리놀에서 XO 화살표 2개로 <b>빨간 ⊣</b>",
     "시간 남으면 고리 두 개 그려 <b>7·8번 자리 바뀜</b> 표시, 옆에 HGPRT 재활용"],
script=[("0:00–0:40", "<b>배경</b>: 퓨린(AMP, GMP)이 분해되면 <b>하이포잔틴 → 잔틴 → 요산</b>이 돼요. 이 두 단계를 모두 <b>잔틴 산화효소(XO)</b>가 하고, 활성 부위에 <b>몰리브데넘</b>이 있어요. 사람은 요산 산화효소가 없어서 요산에서 멈춰요."),
        ("0:40–1:10", "<b>통풍</b>: 요산은 물에 잘 안 녹아서 많아지면 <b>요산나트륨 결정</b>이 관절(특히 엄지발가락)에 쌓여 극심한 통증 — 이게 통풍이에요."),
        ("1:10–2:10", "<b>기전</b>: 알로퓨리놀은 <b>하이포잔틴과 거의 같은 구조</b>(5각 고리의 7·8번 원자 자리만 바뀜)라 XO가 기질로 착각해요. XO가 이걸 산화해 <b>옥시퓨리놀</b>을 만드는 순간, 옥시퓨리놀이 <b>Mo 자리에 꽉 붙어</b> 효소가 멈춰요. 효소가 스스로 만든 산물에 막히니까 <b>자살 억제</b>라고 해요. → <b>요산 생성 ↓</b>."),
        ("2:10–2:40", "<b>그 뒤</b>: 대신 쌓이는 하이포잔틴·잔틴은 요산보다 <b>잘 녹아</b> 소변으로 나가고, 하이포잔틴은 <b>HGPRT</b>로 IMP로 재활용돼서 PRPP를 쓰니까 퓨린 새로 합성도 줄어요."),
        ("2:40–3:00", "<b>약학 포인트</b>: 급성 발작 치료가 아니라 <b>예방약</b>이에요. 한국인에 흔한 <b>HLA-B*5801</b>이면 중증 피부 반응 주의, <b>6-MP·아자티오프린</b>과 함께 쓰면 독성 ↑. 덤: 요산이 더 분해된 <b>알란토인</b>은 콘트라투벡스 상처 연고 성분.")],
qa=[("왜 ‘자살 억제’라고 해요?", "효소가 약을 기질로 처리하다 만든 산물(옥시퓨리놀)이 효소 자신을 영구히 막기 때문. 5-FU도 같은 종류."),
    ("급성 통풍 발작에 먹으면?", "치료약이 아님 — 시작 초기엔 요산 변동으로 발작이 악화될 수도. 급성기엔 NSAID·콜히친."),
    ("6-MP와 같이 쓰면 왜 위험?", "6-MP도 XO로 분해 → 막히면 6-MP 농도 ↑ → 골수 억제. 6-MP 용량을 1/3–1/4로."),
    ("레쉬-니한 증후군 환자에게 쓰면?", "요산은 낮추지만 신경 증상·자해 행동은 못 고침(원인이 HGPRT 결핍).")],
kw=["하이포잔틴 → 잔틴 → 요산", "잔틴 산화효소 (Mo)", "하이포잔틴 닮은꼴", "옥시퓨리놀", "자살 억제", "통풍 예방약", "HLA-B*5801", "6-MP 상호작용"],
ref="Chap22 쉬운설명 슬라이드 70, 86–90 · 수업8 포인트 20 (“기억해 두시면 좋겠습니다”)"),
]


def build():
    pages = []
    for i, t in enumerate(TOPICS):
        how = "".join(f"<li>{h}</li>" for h in t["how"])
        sc = "".join(f'<tr><td class="tt">{a}</td><td>{b}</td></tr>' for a, b in t["script"])
        qa = "".join(f"<p><b>Q.</b> {q}<br><b>A.</b> {a}</p>" for q, a in t["qa"])
        kw = "".join(f"<span>{k}</span>" for k in t["kw"])
        head = ('<h1>내 담당: E 주제 — Flipped class (12/2)</h1><div class="sub">조에서 학번 5번째 → Ch21 E · Ch22 E · 각 주제 2쪽: ① 칠판 그림 ② 3분 대본 · 예상 질문</div>' if i == 0 else "")
        pages.append(f"""<section class="pg{' first' if i == 0 else ''}">{head}
<h2{' class="g"' if i else ''}>{t["code"]}. {t["title"]}</h2>
<div class="one">🧠 한 줄 답: {t["one"]}</div>
<div class="fig"><div class="cap">✏️ 칠판 그림 (완성본)</div>{t["fig"]()}</div>
<div class="how"><span class="lb" style="color:#127a64">🖍 칠판에 그리는 순서 (설명하면서 하나씩)</span><ol>{how}</ol></div>
</section>
<section class="pg">
<h2{' class="g"' if i else ''}>{t["code"]}. 3분 설명 대본</h2>
<div class="script"><span class="lb" style="color:#4651c8">🎤 시간 맞춰 말하기 (그림을 가리키며)</span><table>{sc}</table></div>
<div class="qa"><span class="lb" style="color:#a3264f">❓ 예상 질문 (전문가 그룹 · 자원자 발표 대비)</span>{qa}</div>
<div class="lb" style="margin-top:8px">🔑 꼭 들어갈 키워드</div><div class="kw">{kw}</div>
<div class="small">📘 {t["ref"]}</div>
</section>""")
    html = f'<!doctype html><html lang="ko"><head><meta charset="utf-8"><title>Flipped class 내 담당 E</title><style>{CSS}{EXTRA}</style></head><body>{"".join(pages)}</body></html>'
    open(os.path.join(D, "index.html"), "w").write(html)


if __name__ == "__main__":
    build()
