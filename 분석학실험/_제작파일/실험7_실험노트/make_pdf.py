# -*- coding: utf-8 -*-
"""실험7 실험노트: 오려 붙이는 Table I–V + 크로마토그램 + 손으로 옮겨 적을 초안 → note.html
Ⅰ 나프록센나트륨 = 분석 1조, Ⅱ 아세트아미노펜 = 합성 4조. 데이터: LMS 「HPLC_분석_결과_2026.pptx」"""
import os
import statistics as st

D = os.path.dirname(os.path.abspath(__file__))
# 실험 6 칭량값 (1조)
W2, T, S, LABEL = 0.8941, 0.4490, 0.2749, 275.0
AVG = W2 / 2
LO, HI = 90.0, 110.0
L = 250.0  # 칼럼 길이 mm
UV = 92.1  # 실험 6 결과(332 nm)

# 시스템적합성 (표준액 6회): (tR, area, W½) 나프록센, 부티로페논
SST = [((3.62, 970.37, 0.117), (5.43, 708.11, 0.150)), ((3.63, 953.55, 0.117), (5.43, 702.86, 0.150)),
       ((3.65, 978.60, 0.133), (5.48, 713.62, 0.167)), ((3.65, 990.44, 0.117), (5.47, 718.34, 0.150)),
       ((3.62, 960.02, 0.133), (5.42, 710.51, 0.150)), ((3.65, 969.87, 0.117), (5.47, 695.56, 0.133))]
# 1조 표준액·검액
STD = dict(n=(3.63, 474.83, 0.100), b=(5.40, 793.19, 0.117))
TST = dict(n=(3.62, 471.40, 0.100), b=(5.38, 1350.40, 0.117))
# 다른 조 IS 면적 (표준액, 검액) — 고찰용
IS_OTHER = {2: (755.97, 772.11), 3: (805.20, 789.49), 4: (1387.73, 1383.75), 5: (795.30, 763.78), 6: (1328.43, 1336.71), 7: (786.13, 781.90), 8: (1370.65, 1111.40)}
# 아세트아미노펜: 표준액, 합성 4조
AP_S = (8.76, 6458.92, 0.247)
AP_T = (8.31, 7155.74, 0.228)


def rs(a, b):
    return 1.18 * (b[0] - a[0]) / (a[2] + b[2])


ratios = [n[1] / b[1] for n, b in SST]
RSs = [rs(n, b) for n, b in SST]
r_m, r_sd = st.mean(ratios), st.stdev(ratios)
RSD = r_sd / r_m * 100
RS_M = st.mean(RSs)
col = lambda k, i: [x[k][i] for x in SST]
stat = lambda v: (st.mean(v), st.stdev(v), st.stdev(v) / st.mean(v) * 100)

QS = STD["n"][1] / STD["b"][1]
QT = TST["n"][1] / TST["b"][1]
A_ = S * 1000 * QT / QS
B_ = LABEL * T / AVG
PCT = A_ / B_ * 100
OK = LO <= round(PCT, 1) <= HI
EXT = S * 1000 * TST["n"][1] / STD["n"][1] / B_ * 100   # 참고: 나프록센 면적만 비교
IS_RATIO = TST["b"][1] / STD["b"][1]
RS1 = rs(STD["n"], STD["b"])
N1 = 5.54 * (STD["n"][0] / STD["n"][2]) ** 2
H1 = L / N1
AP_PUR = 100.0
AP_CON = AP_T[1] / AP_S[1] * 100

FONTS = "".join(f'<link rel="stylesheet" href="file://{p}">' for p in (os.path.expanduser(f"~/.fonts/nskr/package/{w}.css") for w in (400, 700)) if os.path.exists(p))
TAG = '<div class="tag">분석학실험 노트 <b>1권</b> · 부착 p.____ · <span class="sig">간인(노트와 겹치게)</span></div>'


def tbl(head, rows, left=(0,)):
    out = "<table><tr>" + "".join(f"<th>{h}</th>" for h in head) + "</tr>"
    for r in rows:
        out += "<tr>" + "".join(f"<td class='l'>{c}</td>" if i in left else f"<td>{c}</td>" for i, c in enumerate(r)) + "</tr>"
    return out + "</table>"


T1 = tbl(("항목", "Ⅰ 나프록센나트륨 정", "Ⅱ 아세트아미노펜 합성시료"), [
    ("HPLC 시스템", "YL9100 Plus HPLC system", "YL9100 Plus HPLC system"),
    ("검출기", "자외부흡광광도계 254 nm", "자외부흡광광도계 243 nm"),
    ("칼럼", "Agilent ZORBAX Eclipse XDB-C18 (4.6 × 250 mm, 5 μm)", "좌동"),
    ("칼럼온도 · 유량 · 주입량", "40 °C · 1.2 mL/분 · 20 μL", "40 °C · 1.2 mL/분 · 20 μL"),
    ("이동상", "아세토니트릴 · 물 · TFA (50 : 50 : 0.1)", "메탄올 · 물 · TFA (5 : 95 : 0.1)"),
    ("내부표준물질", "부티로페논 (내부표준액 0.1 mL)", "— (외부표준법)")])

rows2 = []
for i, ((n, b), q, r) in enumerate(zip(SST, ratios, RSs), 1):
    rows2.append((str(i), f"{n[0]:.2f}", f"{n[1]:.2f}", f"{n[2]:.3f}", f"{b[0]:.2f}", f"{b[1]:.2f}", f"{b[2]:.3f}", f"{q:.4f}", f"{r:.2f}"))
for lab, f in (("평균", 0), ("표준편차", 1), ("RSD (%)", 2)):
    vals = [stat(col(0, 0))[f], stat(col(0, 1))[f], stat(col(0, 2))[f], stat(col(1, 0))[f], stat(col(1, 1))[f], stat(col(1, 2))[f], stat(ratios)[f], stat(RSs)[f]]
    fm = ["{:.3f}", "{:.2f}", "{:.4f}", "{:.3f}", "{:.2f}", "{:.4f}", "{:.4f}", "{:.2f}"] if f < 2 else ["{:.2f}"] * 8
    rows2.append((f"<b>{lab}</b>",) + tuple(f"<b>{x.format(v)}</b>" for x, v in zip(fm, vals)))
T2 = tbl(("No.", "t<sub>R</sub>", "Area", "W<sub>½</sub>", "t<sub>R</sub>", "Area", "W<sub>½</sub>", "면적비<br>(N/IS)", "분리도<br>R<sub>s</sub>"), rows2)
T2h = '<div class="mini">왼쪽 3열 = 나프록센나트륨, 가운데 3열 = 부티로페논(IS), 단위 min · R<sub>s</sub> = 1.18(t<sub>R,IS</sub> − t<sub>R,N</sub>)/(W<sub>½,N</sub> + W<sub>½,IS</sub>) · SD는 n − 1</div>'
T2j = tbl(("시스템적합성 항목", "기준 (대한약전)", "결과", "판정"), [
    ("시스템의 성능 — 용출 순서", "나프록센나트륨 → 내부표준물질", "3.6분 → 5.4분", "<b>적합</b>"),
    ("시스템의 성능 — 분리도", "11.5 이상", f"평균 {RS_M:.2f} (최소 {min(RSs):.2f})", "<b>부적합</b>"),
    ("시스템의 재현성 — 면적비 RSD", "1.5% 이하 (6회)", f"{RSD:.2f}%", "<b>적합</b>")])

T3 = tbl(("1조", "t<sub>R</sub> (min)", "Area", "W<sub>½</sub> (min)", "Q = 나프록센/IS"), [
    ("표준액 — 나프록센", f"{STD['n'][0]:.2f}", f"{STD['n'][1]:.2f}", f"{STD['n'][2]:.3f}", f"<b>Q<sub>S</sub> = {QS:.4f}</b>"),
    ("표준액 — 부티로페논", f"{STD['b'][0]:.2f}", f"{STD['b'][1]:.2f}", f"{STD['b'][2]:.3f}", ""),
    ("검액 — 나프록센", f"{TST['n'][0]:.2f}", f"{TST['n'][1]:.2f}", f"{TST['n'][2]:.3f}", f"<b>Q<sub>T</sub> = {QT:.4f}</b>"),
    ("검액 — 부티로페논", f"{TST['b'][0]:.2f}", f"{TST['b'][1]:.2f}", f"{TST['b'][2]:.3f}", "")])
T3b = tbl(("과제 (표준액 나프록센 피크)", "계산", "결과"), [
    ("분리도 R<sub>s</sub>", f"1.18 × ({STD['b'][0]:.2f} − {STD['n'][0]:.2f}) / ({STD['n'][2]:.3f} + {STD['b'][2]:.3f})", f"<b>{RS1:.2f}</b>"),
    ("이론단수 N (plates/column)", f"5.54 × ({STD['n'][0]:.2f} / {STD['n'][2]:.3f})²", f"<b>{N1:.0f}</b>"),
    ("이론단 높이 H", f"L / N = {L:.0f} mm / {N1:.0f}", f"<b>{H1:.4f} mm ({H1 * 1000:.1f} μm)</b>")])

T4 = tbl(("항목", "계산", "결과"), [
    ("평균 정중", f"{W2:.4f} g ÷ 2 (실험 6)", f"{AVG:.5f} g"),
    ("(A) T 중 나프록센나트륨", f"S × Q<sub>T</sub>/Q<sub>S</sub> = {S * 1000:.1f} × {QT:.4f}/{QS:.4f}", f"<b>{A_:.2f} mg</b>"),
    ("(B) T 중 표시량", f"275 × T/1정 무게 = 275 × {T:.4f}/{AVG:.5f}", f"<b>{B_:.2f} mg</b>"),
    ("표시량에 대한 함량", "(A)/(B) × 100", f"<b>{PCT:.1f}%</b>"),
    ("대한약전 판정", f"기준 {LO:.1f}~{HI:.1f}%", f"<b>{'적합' if OK else '부적합'}</b>"),
    ("참고: IS 면적비 (검액/표준액)", f"{TST['b'][1]:.2f} / {STD['b'][1]:.2f}", f"{IS_RATIO:.2f} (같으면 1)"),
    ("참고: 나프록센 면적만 비교", f"{S * 1000:.1f} × {TST['n'][1]:.2f}/{STD['n'][1]:.2f} ÷ (B) × 100", f"{EXT:.1f}%"),
    ("참고: 실험 6 UV (332 nm)", "같은 용액", f"{UV:.1f}%")])

T5 = tbl(("합성 4조", "t<sub>R</sub> (min)", "Area", "W<sub>½</sub> (min)", "계산", "결과"), [
    ("표준액 (0.1 mg/mL)", f"{AP_S[0]:.2f}", f"{AP_S[1]:.2f}", f"{AP_S[2]:.3f}", "피크 1개", "기준 100%"),
    ("4조 검액 (0.1 mg/mL)", f"{AP_T[0]:.2f}", f"{AP_T[1]:.2f}", f"{AP_T[2]:.3f}", "", ""),
    ("순도", "", "", "", f"A<sub>APAP</sub>/A<sub>all</sub> = {AP_T[1]:.2f}/{AP_T[1]:.2f}", f"<b>{AP_PUR:.1f}%</b>"),
    ("함량", "", "", "", f"A<sub>T</sub>/A<sub>S</sub> = {AP_T[1]:.2f}/{AP_S[1]:.2f}", f"<b>{AP_CON:.1f}%</b>")])


def fig(name, cap):
    return f'<div class="fg"><img src="img/{name}.png"><div class="fc">{cap}</div></div>'


html = f"""<!doctype html><html lang="ko"><head><meta charset="utf-8">{FONTS}<title>실험7 실험노트</title><style>
@page {{ size: A4; margin: 11mm 14mm; }}
body {{ font-family:'Noto Sans KR','Pretendard',sans-serif; color:#222; font-size:10.2pt; line-height:1.56; margin:0; word-break:keep-all; }}
h1 {{ font-size:14pt; margin:0 0 2px; }} .sub {{ color:#666; font-size:8.8pt; margin-bottom:8px; }}
.cut {{ border:1.4px dashed #888; padding:6px 10px 4px; margin:0 auto 9px; width:172mm; position:relative; break-inside:avoid; }}
.cut::before {{ content:'✂'; position:absolute; top:-11px; left:-4px; background:#fff; color:#888; font-size:13px; }}
.cut h3 {{ font-size:10pt; margin:0 0 3px; }}
table {{ border-collapse:collapse; width:100%; font-size:8.5pt; }}
th, td {{ border:1px solid #666; padding:2px 4px; text-align:center; }} th {{ background:#eee; }} td.l {{ text-align:left; }}
.mini {{ font-size:7.8pt; color:#555; margin:2px 0 4px; }}
.tag {{ font-size:8pt; color:#555; margin-top:2px; text-align:right; }} .sig {{ border-bottom:1px solid #999; padding:0 18px; }}
.figs {{ display:grid; grid-template-columns:1fr 1fr; gap:6px; }}
.fg img {{ width:100%; max-height:50mm; object-fit:contain; border:1px solid #ccc; }} .fc {{ font-size:8pt; text-align:center; color:#444; }}
.brk {{ break-before:page; }}
h2 {{ font-size:12pt; border-left:4px solid #4651c8; padding-left:8px; margin:10px 0 4px; }}
h3.s {{ font-size:10.4pt; margin:6px 0 2px; color:#2f3a8f; }}
.draft p, .draft li {{ margin:2px 0; }} ol, ul {{ margin:2px 0 5px; padding-left:20px; }}
.hint {{ background:#fff4cc; border:1px solid #efd27a; border-radius:6px; padding:6px 10px; font-size:9.1pt; margin:7px 0; }}
.eq {{ background:#f4f0fb; border-radius:6px; padding:1px 8px; margin:1px 0; display:inline-block; }}
.concl {{ border:2px solid #4651c8; border-radius:8px; padding:6px 11px; margin:6px 0; background:#eef0fd; }}
</style></head><body>

<h1>실험 7. HPLC를 이용한 정량분석 및 순도분석 — 실험노트 부착용 (Ⅰ 1조 · Ⅱ 합성 4조)</h1>
<div class="sub">점선대로 오려 <b>4면 모두</b> 붙이고, <b>노트 번호(1권)와 부착 페이지 번호</b>를 적고, 부착물과 노트 공란에 <b>겹치게</b> 서명(간인). 데이터: 조교 분석 결과(LMS)</div>
<div class="cut"><h3>Table I. HPLC 시스템 및 분석 조건</h3>{T1}{TAG}</div>
<div class="cut"><h3>Table II. 시스템적합성 — 표준액 20 μL 6회 반복 (Ⅰ 나프록센나트륨)</h3>{T2}{T2h}{T2j}{TAG}</div>
<div class="cut"><h3>Table III. 1조 검액 · 표준액 분석 결과 및 과제 (분리도 · 이론단수 · 이론단 높이)</h3>{T3}<div style="height:5px"></div>{T3b}{TAG}</div>

<div class="cut brk"><h3>Table IV. 나프록센나트륨 정 함량 계산 및 판정 (1조)</h3>{T4}{TAG}</div>
<div class="cut"><h3>Table V. 아세트아미노펜 합성시료 순도 및 함량 (합성 4조)</h3>{T5}{TAG}</div>
<div class="cut"><h3>Figure 1. 크로마토그램 — Ⅰ 1조 표준액(1S) · 검액(1T), 254 nm</h3>
<div class="figs">{fig("n1_S", "1S 표준액: 나프록센 3.63분, 부티로페논 5.40분")}{fig("n1_T", "1T 검액: 나프록센 3.62분, 부티로페논 5.38분")}</div>{TAG}</div>
<div class="cut"><h3>Figure 2. 크로마토그램 — Ⅱ 아세트아미노펜 표준액 · 합성 4조(G4), 243 nm</h3>
<div class="figs">{fig("apap_S", "표준액: 8.76분, 피크 1개")}{fig("apap_4", "합성 4조: 8.31분, 피크 1개 (2.2분 부근 = solvent front)")}</div>{TAG}</div>

<div class="draft brk">
<h1>실험노트 초안 — 볼펜으로 옮겨 적기</h1>
<div class="hint">머리말/꼬리말: <b>1권 · p.__(실험 6에서 이어서) · 서명</b> (매 페이지) · 실험일자 2026. 12. 10.(목) · 1조 (아세트아미노펜은 합성 4조). 큰 빈 공간만 빗금 한 줄.<br>
<b>HPLC 시스템명(YL9100 Plus) 필수 — 빠지면 감점.</b> 분석은 조교가 했어도 <b>직접 한 것처럼</b>. 나프록센 검액·표준액 1~4번은 실험 6 페이지 인용 한 줄, 아세트아미노펜 조제법은 그대로. 원리 반 페이지 이상 · 표정/적정 대신 [검액]/[표준액]/[HPLC 분석] 구분 · 결론 한 줄. 제출: 12/17(목) 기말 후 18:00까지.</div>

<h2>제목</h2><p>실험 7. HPLC를 이용한 정량분석 및 순도분석 — Ⅰ. 나프록센나트륨 정 중 나프록센나트륨의 정량 / Ⅱ. Acetaminophen 합성시료의 순도 및 함량 분석</p>

<h2>1. 목적</h2>
<p>Ⅰ. 나프록센나트륨 정 및 표준품을 액체크로마토그래프법(내부표준법)으로 시험하여 이 약 중 나프록센나트륨의 함량을 구하고 대한약전 함량기준 적합 여부를 판정하며, 실험 6(자외가시부흡광도측정법) 결과와 비교한다. Ⅱ. 직접 합성한 acetaminophen 시료를 액체크로마토그래프법으로 시험하여 순도와 함량을 구한다.</p>

<h2>2. 원리</h2>
<ul><li><b>HPLC</b>: 이동상을 고압 펌프로 일정하게 흘려 칼럼(정지상)을 통과시키며, 각 성분이 정지상과 이동상 사이에 분배되는 정도의 차이로 분리된다. 장치는 이동상 → 진공 탈기장치 → 듀얼 피스톤 펌프 → 주입기(6-port 2-position 밸브, 20 μL 샘플 루프) → 가드칼럼·칼럼(40 °C) → UV 검출기(VWD, flow cell) → 폐액 순이다. 시스템 압력이 일정하면 유량이 일정한 것이다.</li>
<li><b>역상 크로마토그래피</b>: C18(비극성) 정지상과 극성 이동상을 쓰며, 이동상의 유기용매 비율이 높을수록 강한 용매가 되어 빨리 용출된다. 칼럼 4.6 × 250 mm, 5 μm는 내경·길이·충전 입자 지름이다. 극성인 acetaminophen은 머무름이 약해 메탄올 5%의 약한 이동상을 쓴다. 시료에 탈이온수를 넣는 것은 이동상(물 약 50%)과 조성을 맞추기 위함이다.</li>
<li><b>분광분석과의 차이</b>: UV 흡광도법은 용액 전체의 흡광도를 재므로 첨가제의 흡수도 포함될 수 있으나, HPLC는 성분을 분리한 뒤 나프록센나트륨 피크만 측정하므로 선택성이 높다.</li>
<li><b>내부표준법</b>: 검액과 표준액에 내부표준물질(부티로페논)을 <b>정확히 같은 양</b> 넣고, 내부표준물질 피크면적에 대한 나프록센나트륨 피크면적의 비 Q로 정량한다. 비율을 쓰므로 주입량 등의 변동이 보정되지만, 내부표준물질의 양이 시료마다 같다는 가정이 깨지면 그대로 오차가 된다.<br>
<span class="eq">(A) T 중 나프록센나트륨(mg) = S(mg) × Q<sub>T</sub>/Q<sub>S</sub></span> <span class="eq">(B) T 중 표시량(mg) = 275 × T(g)/알약 1정 무게(g)</span> <span class="eq">함량(%) = (A)/(B) × 100</span></li>
<li><b>시스템적합성</b>(대한약전): 성능 — 표준액에서 나프록센나트륨, 내부표준물질 순으로 용출하고 분리도 11.5 이상. 재현성 — 표준액 6회 반복 시 피크면적비의 상대표준편차(RSD = SD/평균 × 100) 1.5% 이하.<br>
<span class="eq">R<sub>s</sub> = 1.18(t<sub>R2</sub> − t<sub>R1</sub>)/(W<sub>½,1</sub> + W<sub>½,2</sub>)</span> <span class="eq">N = 5.54(t<sub>R</sub>/W<sub>½</sub>)²</span> <span class="eq">H = L/N</span> — N이 크고 H가 작을수록 칼럼 효율이 좋다.</li>
<li><b>순도 · 함량</b>: <span class="eq">순도(%) = A<sub>acetaminophen</sub>/A<sub>all</sub> × 100</span>(시료 크로마토그램의 모든 피크 면적 합 대비), <span class="eq">함량(%) = A<sub>T</sub>/A<sub>S</sub> × 100</span>(같은 농도로 만든 표준액 대비). A는 피크면적이다. solvent front는 피크가 아니며, 테일링은 불순물이 아니라 크로마토그래피 조건에 의한 것이다.</li>
<li><b>대한약전 함량기준</b>: 나프록센나트륨 정은 표시량의 90.0~110.0%에 해당하는 나프록센나트륨(C₁₄H₁₃NaO₃, FM 252.25)을 함유한다.</li></ul>

<h2>3. 시약 및 기구</h2>
<p>YL9100 Plus HPLC system(UV 검출기), Agilent ZORBAX Eclipse XDB-C18 칼럼(4.6 × 250 mm, 5 μm), 마이크로피펫(1000 μL, 100 μL), 15 mL 원심분리관, HPLC 주사기, 20 mL 유리 바이알, 실험 6의 나프록센나트륨 검액·표준액, 제공된 내부표준액(부티로페논 200 mg/메탄올 100 mL), 탈이온수, acetaminophen 합성시료(합성 4조) 및 표준품, HPLC용 아세토니트릴·메탄올·정제수·트리플루오로아세트산</p>

<h2>4. 실험방법</h2>
<h3 class="s">Ⅰ. 나프록센나트륨 정</h3>
<p>[내부표준액] 부티로페논 200 mg을 메탄올에 녹여 100 mL로 한 제공된 내부표준액을 사용하였다.<br>
[검액] 실험노트 1권 p.____(실험 6)에서 조제한 검액 5 mL를 마이크로피펫(1000 μL × 5회)으로 정확히 취하여 15 mL 원심분리관에 넣고 탈이온수 5 mL와 내부표준액 0.1 mL를 가해 섞었다(1T).<br>
[표준액] 실험노트 1권 p.____(실험 6)에서 조제한 표준액 5 mL를 같은 방법으로 취하여 탈이온수 5 mL와 내부표준액 0.1 mL를 가해 섞었다(1S).<br>
[HPLC 분석] Table I 조건에서 검액·표준액 20 μL씩 주입하여 Q<sub>T</sub>, Q<sub>S</sub>를 구하였다. 표준액 20 μL를 6회 반복 주입하여 시스템적합성을 평가하였다.</p>
<h3 class="s">Ⅱ. Acetaminophen 합성시료 (합성 4조)</h3>
<p>[검액] 합성시료 10 mg이 든 20 mL 유리 바이알에 HPLC용 이동상 10 mL를 가해 완전히 녹여 1 mg/mL로 하고, 이 액 1 mL를 15 mL 원심분리관에 넣고 이동상 9 mL를 가해 섞었다(0.1 mg/mL).<br>
[표준액] acetaminophen 표준품 10 mg으로 같은 방법으로 조제하였다(0.1 mg/mL).<br>
[HPLC 분석] 주사기를 시료로 씻은 뒤 충분히 채워, 밸브를 load로 돌려 주입하고 inject로 돌려 분석을 시작하였다(20 μL 루프). 각 피크 면적으로 순도와 함량을 계산하였다.</p>

<h2>5. 결과 (Table I–V, Figure 1–2 부착)</h2>
<p>시스템적합성: 면적비 평균 {r_m:.4f}, SD {r_sd:.4f}, <b>RSD {RSD:.2f}%</b>(≤ 1.5%, 적합). 분리도 평균 <b>{RS_M:.2f}</b>(11.5 미만, 부적합). 용출 순서 나프록센나트륨 → 부티로페논(적합).<br>
1조: Q<sub>S</sub> = {STD['n'][1]:.2f}/{STD['b'][1]:.2f} = {QS:.4f}, Q<sub>T</sub> = {TST['n'][1]:.2f}/{TST['b'][1]:.2f} = {QT:.4f}<br>
(A) = {S * 1000:.1f} × {QT:.4f}/{QS:.4f} = {A_:.2f} mg, (B) = 275 × {T:.4f}/{AVG:.5f} = {B_:.2f} mg → <b>표시량의 {PCT:.1f}%</b><br>
과제(표준액 나프록센 피크): R<sub>s</sub> = {RS1:.2f}, N = {N1:.0f} plates/column, H = {H1:.4f} mm<br>
Acetaminophen(합성 4조): 피크 1개(t<sub>R</sub> {AP_T[0]:.2f}분) → <b>순도 {AP_PUR:.1f}%</b>, 함량 = {AP_T[1]:.2f}/{AP_S[1]:.2f} × 100 = <b>{AP_CON:.1f}%</b></p>

<h2>6. 고찰</h2>
<ol><li><b>시스템적합성</b>: 피크면적비 RSD가 {RSD:.2f}%로 기준(1.5% 이하)을 만족하여 기기의 재현성은 적합하였다. 분리도는 평균 {RS_M:.2f}로 약전 기준 11.5에 미달하여 시스템 성능은 부적합으로 판정하였다. 다만 두 피크의 머무름 시간 차가 약 1.8분이고 일반적으로 분리도 1.5 이상이면 기준선까지 분리된 것으로 보고, 실험 중 설명에서도 분리도는 2 이상이면 충분하다고 하였으므로 정량에는 문제가 없다. 11.5를 만족시키려면 이동상의 유기용매 비율을 낮추거나 더 긴 칼럼을 써야 하나 분석 시간이 크게 늘어난다.</li>
<li><b>1조 함량이 {PCT:.1f}%로 낮게 나온 원인</b>: 표준액과 검액의 나프록센 피크 면적은 {STD['n'][1]:.2f}와 {TST['n'][1]:.2f}로 거의 같았으나, 같은 양(0.1 mL)을 넣었어야 할 내부표준물질의 면적이 검액에서 {TST['b'][1]:.2f}로 표준액({STD['b'][1]:.2f})의 <b>{IS_RATIO:.2f}배</b>였다. 다른 조의 검액/표준액 IS 면적비가 0.96~1.02(8조만 0.81)였던 것과 비교하면, 1조 검액에 내부표준액이 더 많이 들어간 것으로 판단된다. 또한 표준액의 IS 면적이 조마다 약 760~810(1·2·3·5·7조)과 약 1330~1390(4·6·8조)의 두 수준으로 나뉘는데, 1조 표준액은 낮은 쪽, 검액은 높은 쪽과 일치한다. 따라서 무작위 피펫 오차보다는 검액과 표준액에 서로 다른 내부표준액(다른 바이알 또는 분취 부피)이 들어갔을 가능성이 크다(그 밖에 0.1 mL 분취 오차, 팁 바깥에 묻은 액, 흡입 시 기포 등). 내부표준법은 IS 양이 같다고 가정하므로 Q<sub>T</sub>가 작아져 함량이 과소평가되었다.</li>
<li>참고로 IS를 쓰지 않고 나프록센 면적만 비교하면 {EXT:.1f}%로, 같은 용액을 UV(332 nm)로 측정한 실험 6 결과({UV:.1f}%)와 비슷하다. 따라서 제품 자체의 함량은 기준 범위 안일 가능성이 크며, 이번 결과의 부적합은 시료가 아니라 조작 오차에서 비롯된 것으로 본다. HPLC는 분리 후 측정해 UV보다 선택성이 높지만, 내부표준액 분취처럼 작은 부피의 조작이 결과에 직접 영향을 준다는 것을 확인하였다.</li>
<li><b>Acetaminophen(합성 4조)</b>: solvent front(약 2.2분)를 제외하면 피크가 1개뿐이어서 순도는 100%로, 243 nm에서 검출되는 불순물은 없었다. 함량은 {AP_CON:.1f}%로 100%를 넘었는데, 순수한 물질이 표준품보다 많을 수는 없으므로 ① 10 mg 수준의 소량 칭량 오차, ② 1 mL → 10 mL 희석 시 분취 오차, ③ 내부표준물질 없이 외부표준법으로 계산하여 주입·검출 변동이 그대로 반영된 점, ④ 표준품 순도를 100%로 가정한 점 등이 원인으로 보인다. 다른 조도 99.8~106.2%로 대부분 100%를 넘었으므로 표준액 쪽(칭량·희석·주입 시점)의 계통 오차도 일부 있었을 것이다. 또 머무름 시간이 표준액({AP_S[0]:.2f}분)보다 약간 짧았는데({AP_T[0]:.2f}분), 다른 조 시료도 8.49~8.54분으로 모두 표준액보다 짧았으므로 시료 고유의 차이가 아니라 분석 순서에 따른 칼럼 평형·이동상 상태의 차이로 생각된다. 243 nm에서 보이지 않는 불순물(색 성분 등)은 순도에 반영되지 않는다는 한계도 있다.</li>
<li><b>과제</b>: 1조 표준액 나프록센 피크의 이론단수는 {N1:.0f}, 이론단 높이는 {H1 * 1000:.1f} μm였다. 피크가 좁고(W<sub>½</sub> 0.100분) 대칭에 가까워 칼럼 효율은 양호하였다. 시스템적합성 6회 분석의 분리도(평균 7.88)가 1조(9.62)보다 낮은 것은 그때 피크 폭(W<sub>½</sub> 0.117~0.167분)이 더 넓었기 때문이다.</li>
<li><b>대책 및 개선</b>: 내부표준액은 같은 피펫·같은 팁으로 연속해서 정확히 분취하고, 팁 바깥을 닦으며, 가능하면 무게로 확인한다. 검액·표준액을 각각 2회 이상 주입해 재현성을 확인하고, acetaminophen도 내부표준법을 쓰거나 반복 주입한다. 용액은 밀봉 보관해 휘발을 막고, 소량 칭량은 정밀 저울로 한다.</li></ol>
<div class="concl"><b>결론</b><br>
Ⅰ. HPLC 내부표준법으로 구한 아나프록스정의 나프록센나트륨 함량은 표시량의 {PCT:.1f}%로 대한약전 함량기준({LO:.1f}~{HI:.1f}%)에 <b>{'적합하다' if OK else '적합하지 않다'}</b>. 다만 검액의 내부표준물질 면적이 {IS_RATIO:.2f}배로 IS 분취 오차가 의심되며, 나프록센 면적만 비교한 값({EXT:.1f}%)과 UV 결과({UV:.1f}%)는 기준을 만족한다.<br>
Ⅱ. 합성 4조 acetaminophen의 순도는 {AP_PUR:.1f}%, 함량은 {AP_CON:.1f}%였다.</div>
</div>
</body></html>"""
open(os.path.join(D, "note.html"), "w", encoding="utf-8").write(html)
print(dict(RSD=round(RSD, 2), RS_M=round(RS_M, 2), QS=round(QS, 4), QT=round(QT, 4), A=round(A_, 2), B=round(B_, 2), PCT=round(PCT, 1), OK=OK,
           EXT=round(EXT, 1), IS=round(IS_RATIO, 2), RS1=round(RS1, 2), N1=round(N1), H1=round(H1, 4), AP=round(AP_CON, 1)))
