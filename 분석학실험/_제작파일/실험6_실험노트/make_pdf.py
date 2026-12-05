# -*- coding: utf-8 -*-
"""실험6 실험노트: 오려 붙이는 Table I–IV + 손으로 옮겨 적을 초안 → note.html (1조)
흡광도: 1번 = 표준액, 2번 = 검액 (3·4번 줄은 용도 불명 → 제외), A1 = 332 nm, A2 = 270 nm"""
import os

D = os.path.dirname(os.path.abspath(__file__))
W2, T, S, LABEL = 0.8941, 0.4490, 0.2749, 275.0
LO, HI = 90.0, 110.0
WL = [("332", 0.967, 0.895), ("270", 0.364, 0.338)]   # (파장, A_S, A_T)

AVG = W2 / 2
R = {}
for nm, AS, AT in WL:
    r = AT / AS
    mg = S * 1000 * r
    one = mg * AVG / T
    R[nm] = dict(AS=AS, AT=AT, r=r, mg=mg, pw=round(mg / (T * 1000) * 100, 2), one=one, pct=round(one / LABEL * 100, 1))
M = R["332"]
OK = LO <= M["pct"] <= HI
EXP = (T * LABEL / AVG) / (S * 1000)   # 100%일 때 기대 A_T/A_S

FONTS = "".join(f'<link rel="stylesheet" href="file://{p}">' for p in (os.path.expanduser(f"~/.fonts/nskr/package/{w}.css") for w in (400, 700)) if os.path.exists(p))
TAG = '<div class="tag">분석학실험 노트 <b>1권</b> · 부착 p.____ · <span class="sig">간인(노트와 겹치게)</span></div>'


def tbl(head, rows):
    return "<table><tr>" + "".join(f"<th>{h}</th>" for h in head) + "</tr>" + "".join(
        "<tr>" + "".join(f"<td class='l'>{c}</td>" if i in (0, len(r) - 1) else f"<td><b>{c}</b></td>" for i, c in enumerate(r)) + "</tr>" for r in rows) + "</table>"


T1 = tbl(("항목", "값", "비고"), [
    ("시료", "아나프록스정 (종근당)", "1정 중 나프록센나트륨 275 mg"),
    ("2정 질량", f"{W2:.4f} g", "평균 정중 = ÷ 2"),
    ("평균 정중", f"{AVG:.4f} g", f"{W2:.4f} ÷ 2"),
    ("검액에 사용한 가루 T", f"{T:.4f} g", "메탄올 100 mL → 여과 → 2 mL를 100 mL"),
    ("표준품 S", f"{S:.4f} g", "순도 98~102% → 100% 가정, 메탄올 100 mL → 2 mL를 100 mL")])
T2 = tbl(("파장", "A<sub>S</sub> (표준액)", "A<sub>T</sub> (검액)", "비고"), [
    ("332 nm", f"{R['332']['AS']:.3f}", f"{R['332']['AT']:.3f}", "약전 측정 파장 (판정)"),
    ("270 nm", f"{R['270']['AS']:.3f}", f"{R['270']['AT']:.3f}", "비교"),])
T3 = tbl(("항목", "332 nm", "270 nm", "계산"), [
    ("A<sub>T</sub> / A<sub>S</sub>", f"{R['332']['r']:.4f}", f"{R['270']['r']:.4f}", "A<sub>T</sub> ÷ A<sub>S</sub>"),
    ("T 중 나프록센나트륨", f"{R['332']['mg']:.2f} mg", f"{R['270']['mg']:.2f} mg", f"S({S * 1000:.1f} mg) × A<sub>T</sub>/A<sub>S</sub>"),
    ("가루 대비 함량", f"{R['332']['pw']:.2f} %", f"{R['270']['pw']:.2f} %", f"÷ T({T * 1000:.1f} mg) × 100"),
    ("1정 중 나프록센나트륨", f"{R['332']['one']:.2f} mg", f"{R['270']['one']:.2f} mg", f"× 평균 정중({AVG * 1000:.2f} mg) ÷ T"),
    ("표시량 대비", f"{R['332']['pct']:.1f} %", f"{R['270']['pct']:.1f} %", "÷ 275 mg × 100")])
T4 = tbl(("항목", "결과", "판정"), [
    ("나프록센나트륨 정 (332 nm)", f"표시량의 {M['pct']:.1f}%", f"기준 {LO:.1f}~{HI:.1f}% → <b>{'적합' if OK else '부적합'}</b>")])

html = f"""<!doctype html><html lang="ko"><head><meta charset="utf-8">{FONTS}<title>실험6 실험노트</title><style>
@page {{ size: A4; margin: 12mm 15mm; }}
body {{ font-family:'Noto Sans KR','Pretendard',sans-serif; color:#222; font-size:10.3pt; line-height:1.58; margin:0; }}
h1 {{ font-size:14.5pt; margin:0 0 2px; }} .sub {{ color:#666; font-size:8.8pt; margin-bottom:8px; }}
.cut {{ border:1.4px dashed #888; padding:6px 11px 4px; margin:0 auto 9px; width:160mm; position:relative; break-inside:avoid; }}
.cut::before {{ content:'✂'; position:absolute; top:-11px; left:-4px; background:#fff; color:#888; font-size:13px; }}
.cut h3 {{ font-size:10.1pt; margin:0 0 3px; }}
table {{ border-collapse:collapse; width:100%; font-size:8.9pt; }}
th, td {{ border:1px solid #666; padding:2px 6px; text-align:center; }} th {{ background:#eee; }} td.l {{ text-align:left; }}
.tag {{ font-size:8pt; color:#555; margin-top:2px; text-align:right; }} .sig {{ border-bottom:1px solid #999; padding:0 18px; }}
.brk {{ break-before:page; }}
h2 {{ font-size:12pt; border-left:4px solid #4651c8; padding-left:8px; margin:11px 0 4px; }}
h3.s {{ font-size:10.5pt; margin:7px 0 2px; color:#2f3a8f; }}
.draft p, .draft li {{ margin:2px 0; }} ol, ul {{ margin:2px 0 5px; padding-left:20px; }}
.hint {{ background:#fff4cc; border:1px solid #efd27a; border-radius:6px; padding:6px 10px; font-size:9.2pt; margin:7px 0; }}
.eq {{ background:#f4f0fb; border-radius:6px; padding:2px 9px; margin:2px 0; display:inline-block; }}
.concl {{ border:2px solid #4651c8; border-radius:8px; padding:6px 11px; margin:6px 0; background:#eef0fd; }}
</style></head><body>

<h1>실험 6. 자외가시부흡광도측정법에 의한 나프록센나트륨 정 정량 — 실험노트 부착용 (1조)</h1>
<div class="sub">점선대로 오려 <b>4면 모두</b> 붙이고, <b>노트 번호(1권)와 부착 페이지 번호</b>를 적고, 부착물과 노트 공란에 <b>겹치게</b> 서명(간인)</div>
<div class="cut"><h3>Table I. 시료 및 칭량</h3>{T1}{TAG}</div>
<div class="cut"><h3>Table II. 흡광도 (블랭크: 메탄올, 층장 1 cm)</h3>{T2}{TAG}</div>
<div class="cut"><h3>Table III. 함량 계산</h3>{T3}{TAG}</div>
<div class="cut"><h3>Table IV. 대한약전 함량기준 판정</h3>{T4}{TAG}</div>

<div class="draft brk">
<h1>실험노트 초안 — 볼펜으로 옮겨 적기</h1>
<div class="hint">머리말/꼬리말: <b>1권 · p.__(실험 5에서 이어서) · 서명</b> (매 페이지) · 실험일자 2026. 12. 03.(목) · 1조. 큰 빈 공간만 빗금 한 줄. <b>원리 최소 반 페이지 · [검액]/[표준액]/[측정] 구분 · 결론 한 줄.</b><br>
시료 포장(아나프록스정) 사진이 있으면 함께 붙이기. 오늘 만든 용액은 다음 주 HPLC에 다시 씀.</div>

<h2>제목</h2><p>실험 6. 자외가시부흡광도측정법에 의한 나프록센나트륨 정 중 나프록센나트륨의 정량</p>

<h2>1. 목적</h2>
<p>나프록센나트륨 정 및 나프록센나트륨 표준품을 가지고 자외가시부흡광도측정법에 따라 흡광도를 측정하여 이 약 중 나프록센나트륨의 함량을 측정하고, 대한약전 함량기준을 만족하는지 판정한다.</p>

<h2>2. 원리</h2>
<ul><li><b>Beer-Lambert 법칙</b>: 흡광도 A = εbc로 농도에 비례한다. 실험실 조건에서 정확한 흡광계수 ε를 알 수 없으므로, 같은 방법으로 비슷한 농도가 되도록 만든 <b>표준액</b>과 흡광도를 비교한다. 같은 ε와 층장(1 cm)이 약분되어 <span class="eq">A<sub>T</sub> / A<sub>S</sub> = C<sub>T</sub> / C<sub>S</sub></span>가 성립한다.</li>
<li>검액과 표준액은 같은 희석(100 mL → 2 mL → 100 mL)을 거치므로 <span class="eq">T 중 나프록센나트륨(mg) = S(mg) × A<sub>T</sub> / A<sub>S</sub></span>, <span class="eq">함량(%) = T 중 나프록센나트륨(mg) / T(mg) × 100</span>이다. 흡광도는 양이 아니라 농도에 비례하므로 용량플라스크와 피펫으로 부피를 정확히 맞춘다.</li>
<li><b>측정 파장</b>: 나프록센의 λmax는 230, 272, 330 nm이다. 230 nm는 흡광도가 가장 크지만 짧은 자외선은 첨가제 등 많은 물질이 흡수해 선택성이 낮고, 플라스틱 큐벳도 흡수하므로 약전은 선택성이 높은 <b>332 nm</b>에서 측정한다. 비교를 위해 270 nm에서도 측정하였다.</li>
<li><b>대한약전 함량기준</b>: 나프록센나트륨 정은 표시량의 <b>90.0~110.0%</b>에 해당하는 나프록센나트륨(C₁₄H₁₃NaO₃, FM 252.25)을 함유한다. 가루에는 부형제가 포함되므로 평균 정중으로 1정 중 함량을 구해 표시량과 비교한다.</li></ul>

<h2>3. 시약 및 기구</h2>
<p>UV/Vis spectrophotometer (Mecasys OPTIZEN POP), 분석저울, 유발, volumetric flask (100 mL), transfer pipet (2 mL), 50 mL·15 mL 원심분리관, 5 mL 주사기, syringe filter (0.45 μm), disposable UV cuvette (1 cm), 세척병, 아나프록스정(종근당, 나프록센나트륨 275 mg/정), 나프록센나트륨 표준품(순도 98~102%), 메탄올</p>

<h2>4. 실험방법</h2>
<h3 class="s">[검액의 조제]</h3>
<ol><li>아나프록스정 2정의 질량을 달고({W2:.4f} g, 평균 정중 {AVG:.4f} g) 유발에서 코팅까지 고르게 분쇄하였다. (약전은 20정 이상이나 2정 사용)</li>
<li>가루 {T:.4f} g(T)을 100 mL 용량플라스크에 넣고 메탄올 약 75 mL를 넣어 약 10분간 세게 흔들어 추출한 뒤 메탄올로 표선까지 채우고 섞었다.</li>
<li>이 액 일부를 50 mL 원심분리관에 옮기고 약 5 mL를 주사기와 syringe filter로 15 mL 원심분리관에 여과하였다.</li>
<li>여액 2 mL를 transfer pipet으로 100 mL 용량플라스크에 옮기고 메탄올로 표선까지 채워 검액으로 하였다.</li></ol>
<h3 class="s">[표준액의 조제]</h3>
<ol><li>나프록센나트륨 표준품 {S:.4f} g(S)을 100 mL 용량플라스크에 넣고 메탄올로 녹여 표선까지 채웠다.</li>
<li>이 액 2 mL를 100 mL 용량플라스크에 옮기고 메탄올로 표선까지 채워 표준액으로 하였다.</li></ol>
<h3 class="s">[흡광도 측정]</h3>
<p>메탄올을 블랭크로 하여 검액과 표준액의 흡광도를 332 nm와 270 nm에서 측정하였다 (각 1회).</p>

<h2>5. 결과 (Table I–IV 부착)</h2>
<p>332 nm: A<sub>T</sub>/A<sub>S</sub> = {M['AT']:.3f} / {M['AS']:.3f} = {M['r']:.4f} → T 중 나프록센나트륨 = {S * 1000:.1f} × {M['r']:.4f} = {M['mg']:.2f} mg (가루 대비 {M['pw']:.2f}%)<br>
1정 중 = {M['mg']:.2f} × {AVG * 1000:.2f} / {T * 1000:.1f} = {M['one']:.2f} mg → <b>표시량 대비 {M['pct']:.1f}%</b></p>
<p>270 nm (비교): A<sub>T</sub>/A<sub>S</sub> = {R['270']['r']:.4f} → 1정 중 {R['270']['one']:.2f} mg, 표시량 대비 {R['270']['pct']:.1f}%</p>

<h2>6. 고찰 및 결론</h2>
<ol><li>332 nm에서 아나프록스정 1정 중 나프록센나트륨은 {M['one']:.2f} mg으로 표시량의 {M['pct']:.1f}%였다. 기준(90.0~110.0%) 안이지만 하한에 가깝다. 함량이 100%라면 A<sub>T</sub>/A<sub>S</sub>가 약 {EXP:.3f}이어야 하나 {M['r']:.4f}로 측정되었다.</li>
<li>270 nm 결과({R['270']['pct']:.1f}%)는 332 nm와 0.3% 차이로 거의 일치하였다. 이번 검액에서는 첨가제가 두 파장에서 흡광도에 큰 영향을 주지 않은 것으로 보이며, 약전은 선택성이 더 높은 332 nm를 쓰므로 판정은 332 nm 값으로 하였다.</li>
<li>표시량보다 낮게 나온 원인으로 다음을 유추할 수 있다. ① 코팅된 정을 유발로 분쇄해 가루가 충분히 고르지 않았거나 10분 흔들기로 추출이 완전하지 않으면 검액 농도가 낮아진다(함량 과소). ② 2정만 사용해 평균 정중과 함량이 전체 제품을 대표하지 못한다(약전은 20정 이상). ③ 여과 초기 여액이 필터에 흡착되었을 수 있다. ④ 2 mL 피펫 분취와 표선 맞춤 오차는 농도에 그대로 반영된다(2 mL에서 ±0.01 mL면 ±0.5%). ⑤ 표준품 순도(98~102%)를 100%로 가정해 ±2% 범위의 오차가 있을 수 있다. ⑥ 메탄올이 휘발하면 농도가 변한다.</li>
<li>각 용액을 1회만 측정하여 재현성을 확인하지 못하였다. 다음 주 같은 용액을 HPLC로 분석해 UV 결과와 비교한다.</li>
<li>대책 및 개선 방안: 20정 이상의 평균 정중을 사용하고, 더 고르게 분쇄하며 초음파 등으로 충분히 추출한다. 초기 여액 1~2 mL는 버리고 사용한다. 용액은 마개를 닫아 휘발을 막고, 반복 측정한다.</li></ol>
<div class="concl"><b>결론</b><br>
아나프록스정(종근당)의 나프록센나트륨 함량은 표시량의 {M['pct']:.1f}%(332 nm)로 대한약전 나프록센나트륨 정 함량기준({LO:.1f}~{HI:.1f}%)에 <b>{'적합하다' if OK else '적합하지 않다'}</b>.</div>
</div>
</body></html>"""
open(os.path.join(D, "note.html"), "w", encoding="utf-8").write(html)
print({k: (round(v['r'], 4), round(v['one'], 2), v['pct']) for k, v in R.items()}, "OK", OK, "EXP", round(EXP, 4))
