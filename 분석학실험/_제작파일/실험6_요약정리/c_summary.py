# -*- coding: utf-8 -*-
"""실험6 자외가시부흡광도측정법에 의한 나프록센나트륨 정 중 나프록센나트륨의 정량 — 실험1~5와 같은 양식 (유인물 2쪽 + 녹취록 2026-12-03)"""
from svgs import STYLE


def card(kind, title, body):
    return f'<div class="card {kind}"><div class="ct">{title}</div>{body}</div>'


def prof(body):
    return card("prof", "🎙 교수님 말씀", body)


def fig(name, cap, h=150):
    return f'<div class="fig" style="--imgh:{h}px"><img src="img/{name}.jpg"><div class="cap">{cap}</div></div>'


def pg(pid, bd, title, sub, part, main, side="", core=""):
    core = f'<div class="core"><span class="lb">💡 핵심</span>{core}</div>' if core else ""
    body = f'<div class="main{"" if side else " full"}">{main}</div>' + (f'<div class="side">{side}</div>' if side else "")
    return dict(t="r", id=pid, html=f'''<div class="hd"><span class="bd">{bd}</span><div class="tt"><h1>{title}</h1><div class="sb">{sub}</div></div><span class="pt">{part}</span></div>
{core}<div class="body">{body}</div>''')


K0, K1, K2, K3 = "공지 · 한눈에", "목적 · 원리", "방법 · 조작", "계산 · 고찰"

FLOW = """<svg viewBox="0 0 680 200" class="svgf">
<g class="box"><rect x="4" y="10" width="150" height="62" rx="8"/><rect x="190" y="10" width="150" height="62" rx="8"/>
<rect x="376" y="10" width="140" height="62" rx="8"/><rect x="552" y="10" width="124" height="62" rx="8" class="hl"/>
<rect x="4" y="112" width="150" height="62" rx="8"/><rect x="190" y="112" width="150" height="62" rx="8"/>
<rect x="552" y="112" width="124" height="62" rx="8" class="hl"/></g>
<g class="bt"><text x="79" y="36">정 2개 무게 → 평균</text><text x="79" y="56">유발에서 분쇄</text>
<text x="265" y="36">약 0.275 g 상당(T)</text><text x="265" y="56">메탄올 75 → 100 mL, 10분</text>
<text x="446" y="36">5 mL syringe filter</text><text x="446" y="56">여액 2 mL → 100 mL</text>
<text x="614" y="36">검액</text><text x="614" y="56">A_T (332 nm)</text>
<text x="79" y="138">표준품 약 0.275 g(S)</text><text x="79" y="158">메탄올 → 100 mL</text>
<text x="265" y="138">2 mL → 100 mL</text><text x="265" y="158">(50배 희석)</text>
<text x="614" y="138">표준액</text><text x="614" y="158">A_S (332 nm)</text></g>
<g class="ar"><path d="M156 41 h30"/><path d="M342 41 h30"/><path d="M518 41 h30"/>
<path d="M156 143 h30"/><path d="M342 143 h206"/></g>
<text x="4" y="104" class="sm okt">검액 (시험약 T)</text>
<text x="4" y="192" class="sm okt">표준액 (표준품 S) → 함량(%) = S × A_T/A_S ÷ T × 100 · 기준 90.0~110.0%</text>
</svg>"""

cover = dict(t="r", cls="cover2", html=STYLE + """
<style>
.cover2{background:radial-gradient(ellipse at 0% 0%,#ffd9e8 0%,rgba(255,217,232,0) 45%),radial-gradient(ellipse at 100% 0%,#dcd6ff 0%,rgba(220,214,255,0) 50%),radial-gradient(ellipse at 100% 100%,#d4f5e6 0%,rgba(212,245,230,0) 50%),radial-gradient(ellipse at 40% 60%,#dfe6ff 0%,rgba(223,230,255,0) 60%),#f4f1fb !important;}
.cv-k{letter-spacing:.32em;font-size:11px;font-weight:700;color:#7d74c9;margin-top:6mm;}
.cv-h{font-size:32px;line-height:1.22;font-weight:800;margin:10px 0 12px 0;background:linear-gradient(120deg,#5b3fd6,#3f57d8);-webkit-background-clip:text;background-clip:text;color:transparent;}
.cv-flow{font-size:14.5px;color:#2c3038;margin-bottom:12px;}
.cv-txt{font-size:12.6px;line-height:1.75;color:#3a3f4b;}
.cv-eq{display:inline-block;margin-top:10px;background:#fff;border:1px solid #e3def3;border-radius:12px;padding:8px 16px;font-weight:700;font-size:13.5px;color:#3d2a73;box-shadow:0 1px 3px rgba(80,60,160,.08);line-height:1.7;}
.cv-toc{position:absolute;right:13mm;top:12mm;width:105mm;background:rgba(255,255,255,.82);border:1px solid #e6e1f5;border-radius:14px;padding:12px 18px 8px 18px;box-shadow:0 4px 18px rgba(90,70,170,.12);}
.cv-toc .t{letter-spacing:.25em;font-size:10px;font-weight:700;color:#5b4fc0;margin-bottom:4px;}
.cv-toc .row{display:flex;align-items:baseline;gap:12px;border-bottom:1px solid #ece8f6;padding:4px 0;font-size:11.8px;}
.cv-toc .row:last-child{border-bottom:none;}
.cv-toc .n{width:20px;color:#8a83c9;font-weight:700;}
.cv-toc .nm{flex:1;font-weight:700;color:#2c3038;}
.cv-toc .pg{color:#8b8fa0;}
.cv-left{width:163mm;}
.cv-src{position:absolute;left:13mm;right:13mm;bottom:7mm;font-size:9.5px;color:#9a9486;}
.cover2 .ft{display:none;}
</style>
<div class="cv-left"><div class="cv-k">의약품분석학 실험 · 실험 6 · 기기분석 ① 분광분석</div>
<div class="cv-h">실험 6.<br>자외가시부흡광도측정법에 의한<br>나프록센나트륨 정 중<br>나프록센나트륨의 정량</div>
<div class="cv-flow">자료: 실험6 유인물 1–2쪽 + 수업 녹취록(2026-12-03, 약 94분) 요약</div>
<div class="cv-txt"><b>한 줄 요약</b> — 약국에서 산 <b>아나프록스정</b>(종근당, 나프록센나트륨 275 mg/정)을 갈아 추출한 <b>검액</b>과 표준품으로 만든 <b>표준액</b>의
흡광도를 <b>332 nm</b>에서 비교해 함량을 구하고, <b>대한약전 기준(90.0~110.0%)</b>을 만족하는지 판정한 실험.</div>
<div class="cv-eq">T 중 나프록센나트륨(mg) = S(mg) × A<sub>T</sub> / A<sub>S</sub><br>
함량(%) = T 중 나프록센나트륨(mg) / T(mg) × 100 → 정 1개(표시량 275 mg) 기준으로 환산</div></div>
<div class="cv-toc"><div class="t">CONTENTS</div>
<div class="row"><span class="n">0</span><span class="nm">공지 · 지난주 리뷰 · 남은 일정</span><span class="pg">{PAGE:p-notice}</span></div>
<div class="row"><span class="n">0</span><span class="nm">오늘 한 일 한눈에</span><span class="pg">{PAGE:p-over}</span></div>
<div class="row"><span class="n">1</span><span class="nm">목적 · 시료 · 약전 기준</span><span class="pg">{PAGE:p-purpose}</span></div>
<div class="row"><span class="n">2</span><span class="nm">원리 ① 표준품 비교법 · 농도가 중요</span><span class="pg">{PAGE:p-beer}</span></div>
<div class="row"><span class="n">2</span><span class="nm">원리 ② 측정 파장 332 nm · 큐벳</span><span class="pg">{PAGE:p-wave}</span></div>
<div class="row"><span class="n">2</span><span class="nm">원리 ③ 함량 계산식 · T와 평균 정중</span><span class="pg">{PAGE:p-calcf}</span></div>
<div class="row"><span class="n">3</span><span class="nm">실험방법 — 검액 / 표준액 / 측정</span><span class="pg">{PAGE:p-meth}</span></div>
<div class="row"><span class="n">4</span><span class="nm">조작 요령 · 다음 주 HPLC</span><span class="pg">{PAGE:p-tips}</span></div>
<div class="row"><span class="n">5</span><span class="nm">고찰 · 결론 포인트</span><span class="pg">{PAGE:p-disc}</span></div>
<div class="row"><span class="n">6</span><span class="nm">기말 대비 Q&amp;A · 노트 체크리스트</span><span class="pg">{PAGE:p-qa}</span></div></div>
<div class="cv-src">의약품분석학 실험 「실험 6: 자외가시부흡광도측정법에 의한 나프록센나트륨 정 중 나프록센나트륨의 정량」 유인물 1–2쪽 · 수업 녹취록</div>
""")

notice = pg("p-notice", "공지", "지난주(실험 5) 리뷰 · 남은 일정", "수업 시작 전 교수님 말씀", K0,
main=card("tip", "📊 지난주 요오드 적정 결과", """<ul style="margin:0">
<li><b>포비돈요오드액</b>: 외용제라 약전 기준이 넓어서 <b>모든 조가 통과</b>.</li>
<li><b>아스코르브산</b>: 원료의약품이라 매우 순수하게 정제돼 있어 기준이 아주 좁다 → <b>한두 조만</b> 적합.<br>
<span class="ko">(녹취에서 \"99에서 100.5\"로 들림 — 노트에는 대한약전 원문 기준을 그대로)</span></li>
<li>실험을 잘못했다기보다 그 좁은 기준을 맞추기엔 우리 실험이 완벽하지 않았던 것. 원인은 디스커션에 대부분 잘 씀:
 사용한 표준물질이 1차 표준물질이 아님, 건조를 제대로 안 함, 약전대로 정확히 따르지 않음, 아스코르브산 순도 미확인.</li>
<li>\"그럼에도 그 정도 비슷하게 나온 게 놀라운 거예요. 그만큼 적정 자체가 정확한 거고.\"</li></ul>""")
 + card("", "🗓 남은 일정 — 기기분석 2주", "오늘: <b>분광분석</b>(UV-Vis) · 다음 주(마지막): <b>HPLC 분리분석</b> — <b>오늘 만든 용액을 그대로</b> 다시 씀 → 두 방법의 결과 비교."),
side=card("trap", "⚠️ 오늘 꼭 할 것", """<ul style="margin:0"><li>시료 포장(아나프록스정, 종근당, 275 mg)을 <b>사진 찍거나 적어 두기</b> — 노트에 어떤 의약품인지 정확히</li>
<li>오늘 만든 용액은 <b>절대 버리지 말 것</b>, <b>라벨</b> 잘 붙이기 (다음 주 HPLC)</li>
<li>실험노트 안 가져온 사람 있었음</li></ul>""")
 + prof("여러분이 종근당 제조 공장의 QC팀이라고 생각하시고 실제 이게 맞는지 맞춰야 되겠죠."))

over = pg("p-over", "한눈에", "오늘 한 일 — 용액 2개 만들고 흡광도 2개 재기", "Overview", K0,
core="만들 용액은 <b>검액</b>(알약)과 <b>표준액</b>(표준품) 2개. <b>같은 농도</b>가 되도록 만들어 332 nm 흡광도를 비교하면 바로 함량이 나온다.",
main=FLOW + """<ul><li>오늘은 적정과 달리 <b>농도</b>를 잰다 → 흡광도는 <b>양이 아니라 농도에 비례</b>하므로 <b>부피를 아주 정확하게</b> (용량플라스크, transfer pipet).</li>
<li>모든 게 완벽하고 함량이 100%면 두 용액의 농도가 같아 <b>A<sub>T</sub> = A<sub>S</sub></b> → 함량 100%.</li>
<li>용매는 <b>메탄올</b> (나프록센나트륨이 물보다 메탄올에 잘 녹음).</li></ul>""",
side=card("tip", "🧮 미리 알아 둘 숫자", """<ul style="margin:0"><li>원액: 0.275 g / 100 mL = 2.75 mg/mL</li>
<li>2 mL → 100 mL (50배): <b>약 55 μg/mL</b></li>
<li>표시량: 1정에 나프록센나트륨 <b>275 mg</b></li>
<li>기준: <b>90.0~110.0%</b></li></ul>""")
 + prof("오늘은 우리가 다루는 용액의 부피를 아주 정확하게 맞춰야 돼요. 거기서 틀리면 결과가 정확하게 안 나와요."))

purpose = pg("p-purpose", "1", "목적 · 시료 · 대한약전 함량기준", "유인물 1쪽 1. 원리 · 2. 대한약전 함량기준", K1,
core="<b>원리</b>(유인물): 나프록센나트륨 정 및 나프록센나트륨 표준품을 가지고 자외가시부흡광도측정법에 따라 흡광도를 측정하여 이 약 중 나프록센나트륨의 함량을 측정한다.",
main="""<div class="sec">시료 — 완제의약품</div>
<ul><li><b>아나프록스정</b> (종근당, 약국에서 구매한 OTC 일반의약품, 소염진통제)</li>
<li>주성분: <b>나프록센나트륨</b> Sodium (S)-2-(6-methoxynaphthalen-2-yl)propanoate, C₁₄H₁₃NaO₃, FM 252.25</li>
<li>표시량: <b>1정 중 나프록센나트륨 275 mg</b></li>
<li>나프록센은 원래 카복실산 → 물에 잘 녹게 NaOH와 반응시킨 <b>나트륨염</b>. 함량은 나프록센이 아니라 <b>나프록센나트륨으로서</b> 계산.</li></ul>
<div class="fbox"><div class="sec f">📐 대한약전 함량기준 (유인물)</div>
이 약은 정량할 때 <b>표시량의 90.0~110.0%</b>에 해당하는 나프록센나트륨(C₁₄H₁₃NaO₃, FM 252.25)을 함유한다.</div>
<p>원료의약품 \"나프록센나트륨\"과 완제의약품 \"나프록센나트륨 정\"의 기준은 따로 있다 → 오늘은 <b>정</b>의 기준. 완제의약품이라 원료(아스코르브산)보다 기준이 훨씬 느슨하다.</p>""",
side=prof("종근당이라는 큰 대기업에서 이 OTC 일반의약품을 만들어서 판매를 하고 있는데 275 mg이 매 알당 들어 있다고 표시를 해 놨거든요. 그걸 여러분들이 확인하는 거예요.")
 + card("trap", "⚠️ 결론", "최종 결과 = <b>아나프록스정이 나프록센나트륨 정의 대한약전 함량기준(90.0~110.0%)에 적합한지</b> 한 줄. (\"안 맞으면 식약처에 신고?\")"))

beer = pg("p-beer", "2-①", "표준품 비교법 — 흡광계수를 몰라도 된다", "Beer-Lambert law · 비례식", K1,
core="A = εbc에서 우리 실험실 조건의 <b>ε를 모르므로</b>, 같은 농도로 만든 <b>표준액</b>과 흡광도를 비교한다: <b>A<sub>T</sub> / A<sub>S</sub> = C<sub>T</sub> / C<sub>S</sub></b>.",
main="""<ul><li>흡광도를 재면 Beer-Lambert 법칙으로 농도를 알 수 있지만, 그러려면 <b>흡광계수</b>를 알아야 한다 — 우리 실험실 조건에서 정확히 쓸 수 있는 값을 모른다.</li>
<li>→ 기준이 되는 <b>표준품</b>으로 같은 방법·같은 농도의 표준액을 만들어 비교 (같은 ε, 같은 셀 b가 약분됨).</li>
<li>두 용액 농도가 <b>비슷해야</b> 검량선 없이도 비례식이 성립한다. 그렇다고 0.275 g을 정확히 맞출 필요는 없다 — 실제 칭량값만 정확히 기록.</li>
<li>표준품 라벨 순도 <b>98~102%</b> → 중간값 <b>100%로 가정</b> (진짜 약전 표준품은 비싸서).</li></ul>
<div class="fbox"><div class="sec f">📐 왜 S × A<sub>T</sub> / A<sub>S</sub>인가</div>
검액과 표준액은 <b>같은 희석 과정</b>(100 mL → 2 mL → 100 mL)을 거치므로<br>
<span class="fx">A<sub>T</sub> / A<sub>S</sub> = (T 중 나프록센나트륨 mg) / S(mg)</span> → <span class="fx">T 중 나프록센나트륨(mg) = S × A<sub>T</sub> / A<sub>S</sub></span></div>
<div class="ebox"><div class="sec e">적정과 다른 점</div>적정은 <b>양</b>을 재서 용매 부피가 대충이어도 됐지만, 흡광도는 <b>농도</b>에 비례 → 표선 맞추기·피펫 분취가 결과에 그대로 반영.</div>""",
side=prof("비슷한 농도의 두 용액을 만들어야지 캘리브레이션 커브가 없다 하더라도 비어-람베르트 법칙이 적용되기 때문에 비례식이 성립이 되는 거죠.")
 + card("tip", "📌 표준품", "라벨 순도 98~102% → 100%로 가정 (실험 3 NaCl 99%와 같은 논리, 고찰 거리)."))

wave = pg("p-wave", "2-②", "측정 파장 332 nm — 왜 λmax 230 nm가 아닌가 · 큐벳", "유인물 2쪽 스펙트럼", K1,
core="230 nm가 가장 강하지만 <b>짧은 UV는 선택성이 낮고</b>(첨가제도 흡수) <b>플라스틱 큐벳도 흡수</b>한다 → 약전은 선택성이 높은 <b>332 nm</b>. 오늘은 비교용으로 <b>270(272) nm</b>도 함께 측정.",
main="""<ul><li>스펙트럼: λmax₁ = <b>230 nm</b>(가장 강함), λmax₂ = <b>272 nm</b>, λmax₃ = <b>330 nm</b>(작은 봉우리). 400 nm 이상에서는 흡수 없음 → <b>무색</b>(표준품이 흰색).</li>
<li><b>선택성</b>: 파장이 짧을수록 그 빛을 흡수하는 물질이 너무 많다 → 녹아 있는 첨가제까지 흡수해 흡광도가 높게 나와도 나프록센 몫이 아닐 수 있다. 파장이 길수록 흡광도는 작아지지만 선택성은 높아진다.</li>
<li><b>큐벳</b>: 오늘 쓰는 <b>플라스틱(disposable UV) 큐벳</b>은 짧은 UV를 잘 흡수 → 측정한 흡광도 대부분이 큐벳 몫이 됨. 큐벳이 거의 흡수하지 않는 영역이 332 nm.</li>
<li>332 nm = <b>자외선</b> → 자외가시부흡광도측정법.</li></ul>
<div class="sec">큐벳 다루기</div>
<ul><li>위쪽 반(반투명)은 잡아도 됨, <b>빛이 지나는 아래쪽(투명)은 잡지 말 것</b> — 지문 → 흡광도↑. 잡았으면 휴지로 닦기.</li>
<li>층장(빛이 지나는 거리) = 표준 <b>1 cm</b>. 바닥이 직사각형 — 긴 쪽 1 cm 방향으로 빛이 통과.</li></ul>""",
side=fig("spectrum", "유인물 2쪽 — 나프록센의 UV-Vis 흡수 스펙트럼 (λmax 230 · 272 · 330 nm)", 210)
 + card("trap", "⚠️ 330 vs 332", "스펙트럼 그림은 330 nm, 약전 측정 파장은 <b>332 nm</b>. 비교 파장은 그림 272 nm, 교수님은 \"270\"으로 정정 → 실제 측정한 값 그대로 기록."))

calcf = pg("p-calcf", "2-③", "함량 계산식 · T와 평균 정중", "유인물 2쪽 [함량 계산]", K1,
core="<b>T</b> = 실제로 사용한 <b>알약 가루의 무게</b>, <b>S</b> = 표준품 무게. 가루에는 첨가제가 있으므로 T는 0.275 g보다 크다 → <b>평균 정중</b>으로 계산.",
main="""<div class="fbox"><div class="sec f">📐 유인물 식</div>
<span class="fx">시험약(T) 중 나프록센나트륨의 양(mg) = S(mg) × A<sub>T</sub> / A<sub>S</sub></span><br>
<span class="fx">나프록센나트륨 함량(%) = T 중 나프록센나트륨의 양(mg) / T(mg) × 100</span></div>
<div class="ebox"><div class="sec e">✍️ 표시량 대비(%)로 바꾸기 — 결론에 필요</div>
위 식은 <b>가루 무게 대비 %</b>(가루의 약 60%가 주성분). 약전 기준은 <b>표시량 대비</b>이므로<br>
<span class="fx">1정 중 나프록센나트륨(mg) = (T 중 mg) × 평균 정중 / T</span> &nbsp; <span class="fx">표시량 대비(%) = 1정 중 mg / 275 × 100</span></div>
<div class="sec">T 정하기 (평균 정중)</div>
<ul><li>원래는 <b>20정 이상</b>의 무게를 한꺼번에 달아 평균 → 오늘은 시간 관계상 <b>2정</b> (원칙적으로는 안 됨, 고찰 거리).</li>
<li>평균 정중 = 2정 무게 ÷ 2. 1정에 275 mg이 있으므로 <b>나프록센나트륨 약 0.275 g 상당 가루 = 약 평균 정중 1개분</b>.</li>
<li>예) 평균 정중 0.4604 g(녹취에서 들린 한 조의 값) → T ≈ 0.46 g을 달면 됨. 정확히 맞출 필요 없음, <b>실제 값 기록</b>.</li></ul>""",
side=prof("본인이 얼마만큼의 시료를 사용하는지를 알아야지 계산이 가능하죠. 이걸 모르면 계산이 안 돼요. 함량이 계산 자체가 될 수가 없어.")
 + fig("eq", "유인물 2쪽 — 함량 계산식", 110)
 + card("tip", "📌 QC와 표본", "수만~수십만 정을 다 잴 수 없으니 <b>무작위 표본</b>을 뽑는다. 표본 수는 통계(개체 차이, 모집단 크기)로 정하며, 약전은 보통 <b>20정 이상</b>."))

meth = pg("p-meth", "3", "실험방법 — 검액 / 표준액 / 흡광도 측정", "유인물 1쪽 4. 실험방법 · 실제로 한 대로", K2,
main="""<div class="sec">[검액의 조제]</div>
<ol><li>이 약 <b>2정</b>의 질량을 정밀하게 단 후(평균 정중) 유발에서 분쇄하여 <b>가루</b>로 한다. (코팅이 파란색 — 잘 갈아야 추출이 잘 됨)</li>
<li>나프록센나트륨 <b>약 0.275 g에 해당하는 양(T)</b>을 정밀하게 달아 <b>100 mL 용량플라스크</b>에 넣고 메탄올 약 75 mL를 넣어 약 <b>10분간 세게 흔들어</b> 섞은 다음 메탄올을 표선까지 가하여 섞는다.</li>
<li>이 액 약 30 mL를 <b>50 mL 원심분리관</b>에 가한 후 약 5 mL를 <b>5 mL 주사기와 syringe filter</b>(0.45 μm)로 <b>15 mL 원심분리관</b>에 여과한다.</li>
<li>여액 <b>2 mL</b>를 transfer pipet으로 <b>100 mL 용량플라스크</b>에 옮기고 메탄올을 표선까지 가하여 섞는다. → <b>검액</b></li></ol>
<div class="sec">[표준액의 조제]</div>
<ol><li>나프록센나트륨 표준품 <b>약 0.275 g(S)</b>을 정밀하게 달아 100 mL 용량플라스크에 넣고 메탄올을 표선까지 가하여 섞는다.</li>
<li>이 액 <b>2 mL</b>를 정확히 취해 100 mL 용량플라스크에 넣고 메탄올을 표선까지. → <b>표준액</b></li></ol>
<div class="sec">[흡광도 측정]</div>
<p>검액 및 표준액을 자외가시부흡광도측정법에 따라 <b>파장 332 nm</b>에서 흡광도 A<sub>T</sub>, A<sub>S</sub>를 측정한다. (오늘은 비교로 270(272) nm도 측정)</p>""",
side=card("trap", "✍️ 노트에 쓸 때", """<ul style="margin:0"><li>시료 정보: <b>아나프록스정, 종근당, 1정 중 나프록센나트륨 275 mg</b> (포장 사진)</li>
<li>실제 값: 2정 무게, 평균 정중, T, S (정밀 칭량값)</li>
<li>20정이 아니라 <b>2정</b>, 표준품 순도 100% 가정</li>
<li>[검액] / [표준액] / [측정] 단락 구분</li></ul>""")
 + card("", "🧾 시약 및 기구 (유인물)", "UV/Vis spectrophotometer(Mecasys OPTIZEN POP, single beam), 분석저울, volumetric flask(100 mL), transfer pipet(2 mL), 세척병, Disposable UV cuvette, 원심분리관(15, 50 mL), 5 mL 주사기, Syringe filter, 나프록센나트륨 정(함량 275 mg), 나프록센나트륨 표준품, 메탄올")
 + prof("75 mL는 정확히 잴 필요 없이 대충. 처음부터 표선까지 채우지 말고 녹인 다음 표선까지."))

tips = pg("p-tips", "4", "조작 요령 · 다음 주 HPLC", "교수님 설명 + 녹취록", K2,
main="""<div class="sec">① 분쇄와 추출 — \"이게 제일 중요\"</div>
<ul><li>잘게 <b>균질하게</b> 부술수록 추출 효율↑. 대충 갈면 결과가 잘 안 나온다 (파란 코팅 조각이 안 보일 때까지).</li>
<li>약 10분 충분히 흔들기. 부형제 중 녹지 않는 것이 있어 <b>뿌옇게</b> 된다 → 녹았는지 구분이 어려우니 오래 흔들기.</li></ul>
<div class="sec">② 여과 (syringe filter)</div>
<ul><li>목이 긴 용량플라스크에서 바로 빨기 어려우니 <b>50 mL 튜브</b>에 조금 부어서 주사기로 약 5 mL 뽑기.</li>
<li>주사기에 필터(0.45 μm 원반)를 끼우고 <b>천천히</b> 밀기 (막힐 수 있음). 부족하면 한 번 더.</li></ul>
<div class="sec">③ 희석 — \"꼭 희석해야 됩니다\"</div>
<ul><li>원액은 너무 진해서 흡광도가 기기 측정 범위를 훨씬 넘는다 → <b>2 mL → 100 mL (50배)</b>로 약 55 μg/mL.</li>
<li>희석하지 않고 측정한 조가 있었다 → 흡광도가 말도 안 되는 값.</li></ul>
<div class="sec">④ 측정</div>
<p>마지막으로 희석한 검액·표준액 2개만 분광광도계(교수님 자리)로 가져가 측정. 큐벳 아래쪽 잡지 말기.</p>""",
side=card("trap", "⚠️ 다음 주 HPLC", "오늘 만든 <b>모든 용액을 버리지 말 것</b>, <b>라벨</b> 붙이기. 같은 용액을 HPLC(분리분석)로 다시 정량해 UV 결과와 비교 → \"어떤 게 더 정확한지 봅시다.\"")
 + card("", "🧪 용매", "오늘은 <b>물 X, 메탄올</b>. 휘발성·독성 → 냄새 흡입 주의 (녹취: \"코에 들어갈 것 같아\")."))

disc = pg("p-disc", "5", "고찰 · 결론 포인트", "결론 = 대한약전 함량기준(90.0~110.0%) 적합 여부 한 줄", K3,
main="""<table class="t"><tr><th style="width:22%">원인</th><th>결과에 미치는 영향</th><th style="width:28%">대책 · 개선</th></tr>
<tr><td>2정만 사용 (약전 20정 이상)</td><td>평균 정중·함량이 모집단을 대표하지 못함</td><td>20정 이상</td></tr>
<tr><td>분쇄 불충분 · 추출 불완전</td><td>검액 농도↓ → A<sub>T</sub>↓ → 함량 과소</td><td>균질하게 분쇄, 충분히 흔들기(초음파)</td></tr>
<tr><td>표선·피펫(2 mL) 오차</td><td>농도에 직접 반영 (2 mL ± 0.01 mL → ±0.5%)</td><td>눈높이 맞추기, 피펫 린싱</td></tr>
<tr><td>메탄올 휘발</td><td>농도 변화 → 흡광도 오차</td><td>마개, 신속한 측정</td></tr>
<tr><td>표준품 순도 98~102%를 100%로 가정</td><td>±2% 범위의 계통오차</td><td>약전 표준품 사용</td></tr>
<tr><td>큐벳 지문·기포, 같은 큐벳 미사용</td><td>흡광도↑ 또는 오차</td><td>아래쪽 잡지 않기, 같은 큐벳·같은 방향</td></tr>
<tr><td>첨가제의 흡수 (짧은 파장)</td><td>270 nm 결과가 332 nm보다 크게 나올 수 있음</td><td>선택성 높은 332 nm 사용</td></tr>
<tr><td>여과 시 필터 흡착</td><td>초기 여액 농도↓</td><td>처음 몇 mL 버리기 <span class="ko">(일반 이론)</span></td></tr>
<tr><td>1회 측정</td><td>재현성 확인 불가</td><td>반복 측정</td></tr></table>
<div class="ebox"><div class="sec e">✍️ 결론 문장 예</div>
"아나프록스정(종근당) 1정 중 나프록센나트륨은 표시량(275 mg)의 __._%로 대한약전 나프록센나트륨 정 함량기준(90.0~110.0%)에 <b>적합하다 / 적합하지 않다</b>."<br>
+ 270 nm와 332 nm 결과 비교 한 줄.</div>""",
side=prof("파장이 길어지면 길어질수록 흡광도는 떨어질 수 있으나 선택성이 높아진다.")
 + card("tip", "📌 다음 주와 연결", "같은 용액으로 HPLC 결과가 나오면 UV(332 nm) 결과와 비교 — 분리 후 정량하는 HPLC는 첨가제 방해를 받지 않는다."))

QA = [
("Q1. 오늘 실험의 시료와 표시량은?", "아나프록스정(종근당), 1정 중 나프록센나트륨 275 mg."),
("Q2. 나프록센나트륨 정의 대한약전 함량기준은?", "표시량의 90.0~110.0%."),
("Q3. 흡광계수 없이 함량을 구하는 방법은?", "같은 조건·비슷한 농도의 표준액과 흡광도를 비교 (A_T/A_S = C_T/C_S)."),
("Q4. 함량 계산식은?", "T 중 나프록센나트륨(mg) = S × A_T / A_S, 함량(%) = (T 중 mg) / T × 100."),
("Q5. 오늘은 왜 부피를 정확히 해야 하나?", "흡광도는 양이 아니라 농도에 비례하므로."),
("Q6. 나프록센 스펙트럼의 λmax는?", "230, 272, 330 nm (400 nm 이상 흡수 없음 → 무색)."),
("Q7. 230 nm가 아닌 332 nm에서 측정하는 이유는?", "짧은 UV는 선택성이 낮아 첨가제도 흡수하고, 플라스틱 큐벳도 흡수하기 때문."),
("Q8. 파장이 길어지면 흡광도와 선택성은?", "흡광도는 작아지지만 선택성은 높아진다."),
("Q9. 큐벳 사용 시 주의점과 층장은?", "빛이 지나는 아래쪽을 잡지 않기(지문), 층장 1 cm."),
("Q10. 평균 정중을 재는 이유는?", "사용한 가루(T)가 정 몇 개분인지 알아야 1정 중 함량을 계산할 수 있으므로."),
("Q11. 약전에서 정 정량에 쓰는 정 수는?", "보통 20정 이상 (오늘은 2정)."),
("Q12. 검액을 여과하는 이유는?", "녹지 않는 부형제를 제거하기 위해 (0.45 μm syringe filter)."),
("Q13. 2 mL를 100 mL로 희석하는 이유와 최종 농도는?", "원액이 너무 진해 측정 범위를 넘으므로, 약 55 μg/mL."),
("Q14. 용매로 메탄올을 쓰는 이유는?", "나프록센나트륨이 메탄올에 잘 녹음 (물에는 잘 안 녹음)."),
("Q15. 표준품 순도는 어떻게 처리했나?", "라벨 98~102%의 중간값 100%로 가정."),
("Q16. 다음 주 실험과의 관계는?", "같은 용액을 HPLC로 분리 분석해 UV 결과와 비교."),
]


def qa(items):
    return "".join(f'<div class="qa"><div class="q">{q}</div><div class="a">{a}</div></div>' for q, a in items)


check = card("tip", "📝 실험노트 체크리스트 (실험 6)", """<ul style="list-style:none;padding-left:0;margin:0">
<li>□ 페이지 번호 실험 5에서 이어서, 1권, 서명은 머리말/꼬리말</li>
<li>□ 시료 정보 (제품명·제조사·표시량) + 포장 사진</li>
<li>□ 원리 최소 반 페이지 (Beer-Lambert, 표준품 비교, 332 nm 선택 이유)</li>
<li>□ [검액] / [표준액] / [측정] 구분, 실제 칭량값·부피</li>
<li>□ 결과: A_T, A_S (332 nm, 270 nm), 계산 과정, 표시량 대비 %</li>
<li>□ <b>결론 한 줄</b>: 대한약전 함량기준(90.0~110.0%) 적합 여부</li>
<li>□ 용액은 버리지 말고 라벨 (다음 주 HPLC)</li></ul>""")

qa1 = pg("p-qa", "6", "기말 대비 핵심 체크 (Q&amp;A) ①", "Q1–Q8", K3, main=qa(QA[:4]), side=qa(QA[4:8]))
qa2 = pg("p-qa2", "6", "기말 대비 핵심 체크 (Q&amp;A) ② · 노트 체크리스트", "Q9–Q16", K3, main=qa(QA[8:]), side=check)

E = [cover, notice, over, purpose, beer, wave, calcf, meth, tips, disc, qa1, qa2]
