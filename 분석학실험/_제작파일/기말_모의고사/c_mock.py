# -*- coding: utf-8 -*-
"""약학실험II(의약품분석학 실험) 기말 모의고사 — 20문항, 60분, 계산기 없이.
마스터요약 문제와 겹치지 않게 새로 만든 문항. 숫자는 손계산용."""
from svgs import STYLE

MOCK_CSS = """<style>
.mq{background:#fff;border:1px solid var(--line);border-radius:10px;padding:8px 12px 6px 12px;margin:0 0 9px 0;break-inside:avoid;}
.mq .no{display:inline-block;background:#4651c8;color:#fff;font-weight:800;border-radius:6px;padding:0 8px;margin-right:6px;}
.mq .tg{font-size:.78em;color:#6c7280;margin-left:4px;}
.mq .ms{font-size:.8em;font-weight:700;color:#d6336c;margin-left:4px;}
.mq ol.op{margin:4px 0 2px 0;padding-left:0;list-style:none;}
.mq ol.op li{margin:1px 0;}
.mq .an{margin-top:4px;text-align:right;color:#8b8fa0;font-size:.85em;}
.key{width:100%;border-collapse:collapse;font-size:1.05em;}
.key td,.key th{border:1px solid #d9d4c7;text-align:center;padding:6px 4px;}
.key th{background:#eef0fd;color:#3d2a73;}
.ex{background:#fff;border:1px solid var(--line);border-radius:9px;padding:5px 11px;margin:0 0 6px 0;break-inside:avoid;}
.ex b.n{color:#4651c8;} .ex .a{color:#0f6b52;font-weight:700;}
</style>"""

U = "실험 1 뷰렛", "실험 2 중화", "실험 3 침전", "실험 4 킬레이트", "실험 5 요오드", "실험 6 UV", "실험 7 HPLC"

# (번호, 단원, 형식, 문제 HTML, 보기 리스트, 정답, 해설)
Q = [
(1, U[0], "계산", "수온에서 물의 밀도가 0.998 g/mL일 때, 뷰렛 0.00 mL(보정치 0.00)부터 <b>10.00 mL</b> 눈금까지 흘려보낸 물의 질량이 <b>9.93 g</b>이었다. 10.00 mL 눈금에서의 보정치는?",
 ["−0.07 mL", "−0.05 mL", "0.00 mL", "+0.05 mL", "+0.07 mL"], "②",
 "V = 9.93 ÷ 0.998 ≈ 9.93 × 1.002 = 9.95 mL → 보정치 = 9.95 − 10.00 = <b>−0.05 mL</b> (눈금보다 적게 나감)."),
(2, U[0], "모두", "뷰렛의 사용과 검정에 대한 설명으로 옳은 것을 <b>모두</b> 고르시오.",
 ["ㄱ. 피펫은 TD(출용) 기구이다.", "ㄴ. 유출 속도는 빠를수록 벽에 남는 액체가 줄어 정확하다.", "ㄷ. 뷰렛 눈금은 소수 둘째 자리(0.01 mL)까지 읽는다.",
  "ㄹ. 뷰렛 관 속의 기포는 적정 결과에 영향을 주지 않는다.", "ㅁ. 검정곡선의 x축은 뷰렛 눈금, y축은 보정치이다."], "ㄱ, ㄷ, ㅁ",
 "ㄴ ✗ 20 mL/min 이하로 한 방울씩. ㄹ ✗ 기포가 적정 중 빠지면 그만큼 눈금이 실제 유출량과 달라짐."),
(3, U[1], "단일", "NaOH 표정에 쓰는 KHP(프탈산수소칼륨) 수용액의 pH에 가장 가까운 것은? (프탈산 pK₁ = 2.9, pK₂ = 5.5)",
 ["2.2", "2.9", "3.5", "4.2", "5.5"], "④",
 "KHP는 중간형(양쪽성) → pH ≈ (pK₁ + pK₂)/2 = (2.9 + 5.5)/2 = <b>4.2</b>."),
(4, U[1], "계산", "식초 10.00 mL를 100 mL로 희석하고 그중 20.00 mL를 0.1 M NaOH(<b>f = 1.020</b>)로 적정했더니 <b>25.00 mL</b>가 소비되었다. 이 식초의 총산도(w/v%)는? (CH₃COOH 60.05)",
 ["1.53", "3.83", "7.51", "7.66", "15.3"], "④",
 "적정한 식초 = 2.000 mL. 초산 = 0.1 × 1.020 × 25.00 = 2.550 mmol × 60.05 = 153.1 mg = 0.1531 g → 0.1531/2.000 × 100 = <b>7.66 w/v%</b>. (③ 7.51은 f를 빠뜨린 값)"),
(5, U[1], "모두", "중화 적정에 대한 설명으로 옳은 것을 <b>모두</b> 고르시오.",
 ["ㄱ. 표정은 표준액의 규정도계수(f)를 구하는 조작이다.", "ㄴ. 페놀프탈레인의 종말점은 진한 분홍색이 될 때이다.", "ㄷ. KHP와 NaOH는 1 : 1로 반응한다.",
  "ㄹ. 약산–강염기 적정의 당량점은 pH 7이므로 메틸오렌지가 적합하다.", "ㅁ. 총산도는 적정 가능한 유기산을 모두 초산으로 환산한 값이다."], "ㄱ, ㄷ, ㅁ",
 "ㄴ ✗ <b>옅은</b> 분홍이 사라지지 않고 지속될 때. ㄹ ✗ 당량점은 약알칼리(≈ 8.6–9.1) → 페놀프탈레인(8.0–9.6)."),
(6, U[2], "단일", "모어법의 지시약과 종말점에서 생기는 물질의 연결로 옳은 것은?",
 ["K₂CrO₄ — Ag₂CrO₄ 적갈색 침전", "페놀프탈레인 — 분홍색", "EBT — 청색 유리형 지시약", "전분 — 청색 요오드–전분 복합체", "K₂CrO₄ — AgCl 흰색 침전"], "①",
 "Cl⁻이 다 소모되면 2Ag⁺ + CrO₄²⁻ → <b>Ag₂CrO₄↓(적갈색)</b>. AgCl(흰색)은 적정 반응의 침전."),
(7, U[2], "계산", "시판 소금 <b>0.1000 g</b>을 0.2 M AgNO₃(<b>f = 1.000</b>)로 적정했더니 <b>8.45 mL</b>, 공시험은 <b>0.05 mL</b>였다. NaCl 함량(%)은? (0.2 M AgNO₃ 1 mL ≡ NaCl 11.688 mg)",
 ["49.1", "96.8", "98.2", "98.8", "101.4"], "③",
 "(8.45 − 0.05) × 1.000 × 11.688 = 8.40 × 11.688 = 98.18 mg → 98.18/100.0 × 100 = <b>98.2%</b>. (④ 98.8은 공시험을 빼지 않은 값)"),
(8, U[2], "모두", "모어법에 대한 설명으로 옳은 것을 <b>모두</b> 고르시오.",
 ["ㄱ. 적정에 알맞은 pH는 약 6.5~10.5이다.", "ㄴ. 강알칼리에서는 은이 AgOH/Ag₂O로 침전되어 방해한다.", "ㄷ. 공시험은 시료와 같은 양의 NaCl을 넣고 적정한다.",
  "ㄹ. 적정 반응에서 생기는 AgCl은 흰색 침전이다.", "ㅁ. AgCl은 Ag₂CrO₄보다 몰 용해도가 크다."], "ㄱ, ㄴ, ㄹ",
 "ㄷ ✗ 공시험은 시료 <b>없이</b> 물 + 지시약. ㅁ ✗ AgCl의 몰 용해도가 더 <b>작아서</b> 먼저 침전."),
(9, U[3], "단일", "물의 Ca 경도를 측정하는 조건과 그 이유로 옳은 것은?",
 ["pH 10, EBT — Mg를 KCN으로 가린다", "pH 12, EBT — Ca(OH)₂가 침전된다", "pH 10, HNB — CaCO₃가 침전된다", "pH 7, EBT — 중성에서 Ca만 반응한다", "pH 12, HNB — Mg(OH)₂가 침전되어 Ca만 적정된다"], "⑤",
 "NaOH로 pH ≈ 12 → <b>Mg(OH)₂ 침전</b> → Ca만 EDTA와 반응, 지시약 HNB. 총경도는 pH 10 + EBT."),
(10, U[3], "계산", "수돗물 <b>50 mL</b>를 취해 0.01 M EDTA(f = 1.000)로 적정했다. 총경도 적정(MgCl₂ 1 mL 첨가)에서 <b>a = 4.00 mL</b>, Ca 경도 적정에서 <b>b = 2.00 mL</b>였다. Mg 경도(CaCO₃ ppm)는?",
 ["10", "20", "30", "40", "60"], "②",
 "총경도 = (4.00 − 1) × 1000/50 = 60 ppm, Ca 경도 = 2.00 × 1000/50 = 40 ppm → Mg = <b>20 ppm</b>. (④ 40은 −1을 빠뜨린 값: 80 − 40)"),
(11, U[3], "모두", "EDTA 적정에 대한 설명으로 옳은 것을 <b>모두</b> 고르시오.",
 ["ㄱ. 종말점에서 지시약은 적색에서 청색으로 변한다.", "ㄴ. CaY²⁻는 MgY²⁻보다 형성상수(log K<sub>f</sub>)가 크다.", "ㄷ. KCN은 Fe, Cu 등 방해 금속을 가리는 가리움제이다.",
  "ㄹ. 총경도 75 ppm 이하인 물은 연수로 분류한다.", "ㅁ. Ca 경도 측정에 넣는 hydroxylamine·HCl은 Mg를 침전시키는 산화제이다."], "ㄱ, ㄴ, ㄷ, ㄹ",
 "ㄴ ✓ 10.65 > 8.79. ㅁ ✗ hydroxylamine·HCl은 <b>환원제</b>로 Fe³⁺·Mn 등의 방해를 억제 (Mg를 침전시키는 것은 NaOH, pH 12)."),
(12, U[4], "단일", "포비돈요오드액 정량(아이오도메트리)에서 전분 지시약을 넣는 시점과 종말점으로 옳은 것은?",
 ["적정 시작 전 — 청색이 나타날 때", "적정 시작 전 — 청색이 사라질 때", "종말점 직전(미황색) — 청색이 사라질 때", "종말점 직전(미황색) — 청색이 나타날 때", "종말점 후 — 색 변화 없음"], "③",
 "처음부터 넣으면 I₂가 전분에 붙잡혀 종말점이 늦어짐 → <b>미황색일 때</b> 넣고 <b>청색이 사라지면</b> 끝. (아이오디메트리는 처음부터 넣고 청색이 나타나면 끝)"),
(13, U[4], "계산", "아스코르브산 <b>0.1761 g</b>을 0.05 M I₂(<b>f = 1.000</b>)로 적정했더니 <b>19.80 mL</b>였다. 함량과 판정은? (0.05 M I₂ 1 mL ≡ 아스코르브산 8.806 mg, 기준 99.0~101.0%)",
 ["98.0%, 부적합", "98.5%, 부적합", "99.0%, 부적합", "100.0%, 적합", "99.0%, 적합"], "⑤",
 "19.80 × 8.806 = 8.806 × 20 − 8.806 × 0.2 = 176.12 − 1.76 = 174.36 mg → 174.36/176.1 × 100 = <b>99.0%</b> → 기준 안 → <b>적합</b>. 암산 팁: 0.1761 g = 1 mmol → 100%면 20.00 mL → 19.80/20.00 = 99.0%."),
(14, U[4], "모두", "요오드 적정에 대한 설명으로 옳은 것을 <b>모두</b> 고르시오.",
 ["ㄱ. I₂와 Na₂S₂O₃는 1 : 2의 몰비로 반응한다.", "ㄴ. 0.05 M I₂ 용액은 0.05 N이다.", "ㄷ. 아스코르브산은 공기 산화를 막기 위해 메타인산 용액에 녹인다.",
  "ㄹ. 포비돈요오드액(완제)의 약전 기준은 아스코르브산(원료)보다 넓다.", "ㅁ. 아이오디메트리에서는 전분을 처음부터 넣는다."], "ㄱ, ㄷ, ㄹ, ㅁ",
 "ㄴ ✗ I₂ 1 mol = 2당량 → 0.05 M = <b>0.1 N</b>."),
(15, U[5], "단일", "나프록센나트륨 정 UV 정량에서 흡수가 가장 큰 230 nm 대신 332 nm에서 측정하는 이유로 가장 적절한 것은?",
 ["선택성이 높고 첨가제·플라스틱 큐벳의 흡수가 적다", "332 nm에서 흡광도가 가장 크다", "332 nm는 가시광선이라 눈으로 확인할 수 있다", "메탄올이 332 nm에서 최대 흡수를 보인다", "표준품이 332 nm에서만 흡수한다"], "①",
 "짧은 UV는 첨가제도 흡수하고 플라스틱 큐벳도 흡수 → 파장이 길수록 흡광도는 작아도 <b>선택성↑</b>. 332 nm는 자외선."),
(16, U[5], "계산", "표준품 <b>S = 0.2800 g</b>, 가루 <b>T = 0.5000 g</b>, 평균 정중 <b>0.5000 g</b>(표시량 275 mg)으로 같은 방법으로 용액을 만들어 <b>A<sub>S</sub> = 0.800</b>, <b>A<sub>T</sub> = 0.760</b>을 얻었다. 표시량 대비 함량(%)은?",
 ["92.4", "95.0", "96.7", "101.8", "103.4"], "③",
 "(A) = 280.0 × 0.760/0.800 = 280 × 0.95 = 266.0 mg, (B) = 275 × 0.5000/0.5000 = 275 mg → 266/275 = <b>96.7%</b>. (② 95.0은 흡광도비만 쓴 값)"),
(17, U[5], "모두", "UV 정량 실험에 대한 설명으로 옳은 것을 <b>모두</b> 고르시오.",
 ["ㄱ. 흡광도는 농도에 비례하므로 용량플라스크와 피펫으로 부피를 정확히 맞춘다.", "ㄴ. 비교 파장 270 nm는 332 nm보다 선택성이 높아 첨가제의 영향을 덜 받는다.", "ㄷ. 원액을 희석하지 않고 측정해야 정확하다.",
  "ㄹ. 약전에서는 보통 20정 이상의 무게로 평균 정중을 구한다.", "ㅁ. 나프록센나트륨은 400 nm 이상을 강하게 흡수해 노란색이다."], "ㄱ, ㄹ",
 "ㄴ ✗ 파장이 짧을수록 첨가제도 흡수 → <b>선택성 낮음</b> (그래서 정량은 332 nm). ㄷ ✗ 원액은 측정 범위를 넘음 → 2 mL → 100 mL. ㅁ ✗ 400 nm 이상 흡수 없음 → 무색."),
(18, U[6], "단일", "HPLC 장치의 구성을 이동상이 흐르는 순서대로 바르게 나열한 것은?",
 ["펌프 → 탈기장치 → 주입기 → 칼럼 → 검출기", "탈기장치 → 주입기 → 펌프 → 칼럼 → 검출기", "탈기장치 → 펌프 → 칼럼 → 주입기 → 검출기", "탈기장치 → 펌프 → 주입기 → 칼럼 → 검출기", "주입기 → 탈기장치 → 펌프 → 칼럼 → 검출기"], "④",
 "이동상 → 진공 탈기장치 → 듀얼 피스톤 펌프 → 주입기(6-port 2-position, 20 μL loop) → 가드칼럼·칼럼(40 °C) → UV 검출기(VWD) → 폐액."),
(19, U[6], "계산", "길이 <b>250 mm</b> 칼럼에서 나프록센 피크의 t<sub>R</sub> = <b>3.00분</b>, 반높이 폭 W<sub>½</sub> = <b>0.06분</b>이었다. 이론단수 N과 이론단 높이 H(mm)는? (N = 5.54(t<sub>R</sub>/W<sub>½</sub>)²)",
 ["2770, 0.090", "13850, 0.018", "6925, 0.036", "13850, 0.18", "27700, 0.009"], "②",
 "t<sub>R</sub>/W<sub>½</sub> = 50 → 50² = 2500 → N = 5.54 × 2500 = <b>13850</b>. H = 250/13850 ≈ <b>0.018 mm</b>."),
(20, U[6], "모두", "HPLC 실험에 대한 설명으로 옳은 것을 <b>모두</b> 고르시오.",
 ["ㄱ. 내부표준물질(부티로페논)은 검액과 표준액에 정확히 같은 양을 넣는다.", "ㄴ. C18 역상 칼럼에서 이동상의 유기용매 비율을 높이면 머무름 시간이 길어진다.",
  "ㄷ. 이동상에 넣은 TFA 0.1%는 용액을 산성으로 유지해 피크 모양 개선에 도움을 준다.", "ㄹ. 함량(%)은 검액 피크 면적 / 모든 피크 면적의 합 × 100이다.",
  "ㅁ. solvent front는 피크로 보지 않으므로 순도 계산에서 제외한다."], "ㄱ, ㄷ, ㅁ",
 "ㄴ ✗ 유기용매↑ = 강한 용매 → 빨리 나옴(머무름 시간↓). ㄷ ✓ 이온화 억제 → 머무름·피크 모양 개선. ㄹ ✗ 그건 <b>순도</b>. 함량 = A<sub>T</sub>/A<sub>S</sub> × 100 (APAP, 검액·표준액 같은 농도 기준)."),
]

NUM = "①②③④⑤"


def qbox(q):
    n, u, kind, text, ops, _, _ = q
    ms = '<span class="ms">모두 고르시오</span>' if kind == "모두" else ""
    if kind == "모두":
        li = "".join(f"<li>{o}</li>" for o in ops)
    else:
        li = "".join(f"<li>{NUM[i]} {o}</li>" for i, o in enumerate(ops))
    return f'<div class="mq"><span class="no">{n}</span><span class="tg">{u}</span>{ms}<div style="margin-top:3px">{text}</div><ol class="op">{li}</ol><div class="an">답: ____________</div></div>'


def page(pid, title, sub, main, side=""):
    body = f'<div class="main{"" if side else " full"}">{main}</div>' + (f'<div class="side">{side}</div>' if side else "")
    return dict(t="r", id=pid, html=f'''<div class="hd q"><span class="bd">모의고사</span><div class="tt"><h1>{title}</h1><div class="sb">{sub}</div></div><span class="pt">60분 · 계산기 불가</span></div>
<div class="body">{body}</div>''')


cover = dict(t="r", cls="cover2", html=STYLE + MOCK_CSS + """
<style>
.cover2{background:radial-gradient(ellipse at 0% 0%,#ffd9e8 0%,rgba(255,217,232,0) 45%),radial-gradient(ellipse at 100% 0%,#dcd6ff 0%,rgba(220,214,255,0) 50%),radial-gradient(ellipse at 100% 100%,#d4f5e6 0%,rgba(212,245,230,0) 50%),#f4f1fb !important;}
.cv-k{letter-spacing:.32em;font-size:11px;font-weight:700;color:#7d74c9;margin-top:6mm;}
.cv-h{font-size:40px;line-height:1.2;font-weight:800;margin:10px 0 12px 0;background:linear-gradient(120deg,#5b3fd6,#3f57d8);-webkit-background-clip:text;background-clip:text;color:transparent;}
.cv-txt{font-size:13px;line-height:1.85;color:#3a3f4b;width:150mm;}
.cv-box{position:absolute;right:13mm;top:14mm;width:100mm;background:rgba(255,255,255,.85);border:1px solid #e6e1f5;border-radius:14px;padding:14px 18px;box-shadow:0 4px 18px rgba(90,70,170,.12);font-size:12.5px;line-height:1.9;}
.cv-box b{color:#3d2a73;}
.cover2 .ft{display:none;}
</style>
<div class="cv-k">의약품분석학 실험 · 약학실험II · 기말고사 대비</div>
<div class="cv-h">분석학실험<br>기말 모의고사</div>
<div class="cv-txt"><b>20문항 · 60분 · 계산기 없이</b><br>
· 실험 1~7에서 고르게 (단일 정답 13문항 + \"모두 고르시오\" 7문항, 그중 계산 7문항)<br>
· 문제지(p.2–6)를 먼저 시간 재고 풀고, <b>정답표(p.{PAGE:p-key})</b>로 채점 → <b>해설(p.{PAGE:p-ex1}–{PAGE:p-ex2})</b><br>
· \"모두 고르시오\"는 하나라도 틀리면 오답으로 채점<br>
· 마스터요약의 문제 15개와 겹치지 않는 새 문항·보기</div>
<div class="cv-box"><b>시험 정보</b><br>2026-12-17(목) 15:00–16:00<br>공공정책관 310호<br>전자계산기 등 전자장비 사용 불가<br>범위: 실험 1~7<br><br>
<b>내 점수</b> ________ / 20<br><b>걸린 시간</b> ________ 분<br><b>틀린 실험</b> ____________</div>
<div style="position:absolute;left:13mm;right:13mm;bottom:12mm;display:grid;grid-template-columns:1.3fr 1fr;gap:12px;font-size:12px;line-height:1.75">
<div style="background:rgba(255,255,255,.85);border:1px solid #e6e1f5;border-radius:12px;padding:10px 14px"><b style="color:#3d2a73">단원별 출제 분포</b><br>실험 1 뷰렛 (1–2) · 실험 2 중화 (3–5) · 실험 3 침전 (6–8) · 실험 4 킬레이트 (9–11)<br>실험 5 요오드 (12–14) · 실험 6 UV (15–17) · 실험 7 HPLC (18–20)<br>계산: 1 · 4 · 7 · 10 · 13 · 16 · 19 / 모두 고르시오: 2 · 5 · 8 · 11 · 14 · 17 · 20</div>
<div style="background:rgba(255,255,255,.85);border:1px solid #e6e1f5;border-radius:12px;padding:10px 14px"><b style="color:#3d2a73">손계산 체크리스트</b><br>□ 희석 배수 (실제 적정한 시료량)<br>□ f 곱했나 · 공시험 / MgCl₂ 1 mL 뺐나<br>□ 몰비 1 : 2 (I₂ : 티오황산)<br>□ 단위 mg ↔ g, 자릿수 (0.018 vs 0.18)</div></div>
""")

E = [cover]
for k in range(5):
    qs = Q[k * 4:(k + 1) * 4]
    E.append(page(f"p-q{k+1}", f"문제 {qs[0][0]}–{qs[-1][0]}", " · ".join(sorted({q[1] for q in qs}, key=lambda s: s)),
                  "".join(qbox(q) for q in qs[:2]), "".join(qbox(q) for q in qs[2:])))

rows = "".join(f"<tr><th>{q[0]}</th><td>{q[1]}</td><td>{q[2]}</td><td><b>{q[5]}</b></td><td></td></tr>" for q in Q[:10])
rows2 = "".join(f"<tr><th>{q[0]}</th><td>{q[1]}</td><td>{q[2]}</td><td><b>{q[5]}</b></td><td></td></tr>" for q in Q[10:])
hdr = "<tr><th>번호</th><th>단원</th><th>형식</th><th>정답</th><th>O/X</th></tr>"
E.append(page("p-key", "정답표", "채점 후 틀린 단원은 마스터요약의 해당 개념 페이지로",
              f'<table class="key">{hdr}{rows}</table>', f'<table class="key">{hdr}{rows2}</table>'))


def exbox(q):
    return f'<div class="ex"><b class="n">{q[0]}.</b> <span class="a">{q[5]}</span> <span class="ko">({q[1]})</span><br>{q[6]}</div>'


E.append(page("p-ex1", "해설 ① (1–10)", "계산 과정은 손으로 따라가 보기", "".join(exbox(q) for q in Q[:5]), "".join(exbox(q) for q in Q[5:10])))
E.append(page("p-ex2", "해설 ② (11–20)", "계산 과정은 손으로 따라가 보기", "".join(exbox(q) for q in Q[10:15]), "".join(exbox(q) for q in Q[15:])))
