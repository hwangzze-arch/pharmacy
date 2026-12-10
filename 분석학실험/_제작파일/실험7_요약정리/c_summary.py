# -*- coding: utf-8 -*-
"""실험7 HPLC를 이용한 정량분석 및 순도분석 — 실험1~6과 같은 양식 (유인물 3쪽 + 녹취록 2026-12-10)"""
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


K0, K1, K2, K3, K4 = "공지 · 한눈에", "Ⅰ 원리", "Ⅰ 방법 · 계산", "Ⅱ 아세트아미노펜", "고찰 · Q&A"

FLOW = """<svg viewBox="0 0 680 210" class="svgf">
<g class="box"><rect x="4" y="10" width="150" height="62" rx="8"/><rect x="190" y="10" width="150" height="62" rx="8"/>
<rect x="376" y="10" width="140" height="62" rx="8"/><rect x="552" y="10" width="124" height="62" rx="8" class="hl"/>
<rect x="4" y="118" width="150" height="62" rx="8"/><rect x="190" y="118" width="150" height="62" rx="8"/>
<rect x="552" y="118" width="124" height="62" rx="8" class="hl"/></g>
<g class="bt"><text x="79" y="36">실험 6 검액·표준액</text><text x="79" y="56">(조작 1~4 생략)</text>
<text x="265" y="36">각 5 mL + 탈이온수 5 mL</text><text x="265" y="56">+ 내부표준액 0.1 mL</text>
<text x="446" y="36">20 μL 주입</text><text x="446" y="56">254 nm · 약 10분</text>
<text x="614" y="36">Q_T, Q_S</text><text x="614" y="56">(나프록센/IS 면적비)</text>
<text x="79" y="144">합성 APAP 시료·표준품</text><text x="79" y="164">1 mg/mL → 10배 희석</text>
<text x="265" y="144">조교가 미리 조제</text><text x="265" y="164">(노트엔 직접 한 것처럼)</text>
<text x="614" y="144">순도 · 함량</text><text x="614" y="164">(243 nm)</text></g>
<g class="ar"><path d="M156 41 h30"/><path d="M342 41 h30"/><path d="M518 41 h30"/>
<path d="M156 149 h30"/><path d="M342 149 h206"/></g>
<text x="4" y="108" class="sm okt">Ⅰ. 나프록센나트륨 정 정량 (분석 조별 검액 1 + 표준액 1 → 16개, 조교가 분석 후 LMS)</text>
<text x="4" y="202" class="sm okt">Ⅱ. 아세트아미노펜 합성시료 순도·함량 (합성 조 4개 + 표준액 1 → 오늘 직접 주입)</text>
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
<div class="cv-left"><div class="cv-k">의약품분석학 실험 · 실험 7 · 기기분석 ② 분리분석 (마지막 실험)</div>
<div class="cv-h">실험 7.<br>HPLC를 이용한<br>정량분석 및 순도분석</div>
<div class="cv-flow">자료: 실험7 유인물 1–3쪽 + 수업 녹취록(2026-12-10, 약 120분) 요약</div>
<div class="cv-txt"><b>한 줄 요약</b> — Ⅰ. 지난주 만든 나프록센나트륨 <b>검액·표준액</b>에 <b>내부표준물질(부티로페논)</b>을 같은 양 넣어 HPLC로 분석하고
<b>피크면적비 Q<sub>T</sub>/Q<sub>S</sub></b>로 함량을 구해 UV 결과와 비교. Ⅱ. 직접 합성한 <b>아세트아미노펜</b>의 <b>순도·함량</b>을 HPLC로 확인.</div>
<div class="cv-eq">(A) T 중 나프록센나트륨(mg) = S(mg) × Q<sub>T</sub> / Q<sub>S</sub> · (B) 표시량(mg) = 275 × T(g) / 알약 1정 무게(g)<br>
표시량에 대한 함량(%) = (A)/(B) × 100 · 순도(%) = A<sub>APAP</sub>/A<sub>all</sub> × 100 · 함량(%) = A<sub>T</sub>/A<sub>S</sub> × 100</div></div>
<div class="cv-toc"><div class="t">CONTENTS</div>
<div class="row"><span class="n">0</span><span class="nm">공지 · 지난주 리뷰 · 노트 마감</span><span class="pg">{PAGE:p-notice}</span></div>
<div class="row"><span class="n">0</span><span class="nm">오늘 한 일 한눈에</span><span class="pg">{PAGE:p-over}</span></div>
<div class="row"><span class="n">1</span><span class="nm">Ⅰ 원리 ① 왜 HPLC · 내부표준법</span><span class="pg">{PAGE:p-is}</span></div>
<div class="row"><span class="n">1</span><span class="nm">Ⅰ 원리 ② HPLC 장치 구성</span><span class="pg">{PAGE:p-inst}</span></div>
<div class="row"><span class="n">1</span><span class="nm">Ⅰ 원리 ③ 분석 조건의 의미</span><span class="pg">{PAGE:p-cond}</span></div>
<div class="row"><span class="n">2</span><span class="nm">Ⅰ 실험방법 · 주입 조작</span><span class="pg">{PAGE:p-meth}</span></div>
<div class="row"><span class="n">2</span><span class="nm">Ⅰ 시스템적합성 (분리도 · RSD)</span><span class="pg">{PAGE:p-sst}</span></div>
<div class="row"><span class="n">2</span><span class="nm">Ⅰ 함량 계산 (A)/(B) · 과제 Rs·N·H</span><span class="pg">{PAGE:p-calc}</span></div>
<div class="row"><span class="n">3</span><span class="nm">Ⅱ 아세트아미노펜 순도 · 함량</span><span class="pg">{PAGE:p-apap}</span></div>
<div class="row"><span class="n">4</span><span class="nm">고찰 · 결론 포인트</span><span class="pg">{PAGE:p-disc}</span></div>
<div class="row"><span class="n">5</span><span class="nm">기말 대비 Q&amp;A · 노트 체크리스트</span><span class="pg">{PAGE:p-qa}</span></div></div>
<div class="cv-src">의약품분석학 실험 「실험 7: HPLC를 이용한 정량분석 및 순도분석」 유인물 1–3쪽 · 수업 녹취록</div>
""")

notice = pg("p-notice", "공지", "지난주(실험 6) 리뷰 · 노트 마감 · 기말", "수업 시작 전 · 중간 · 끝 공지", K0,
main=card("tip", "📊 지난주 UV 정량 결과", """<ul style="margin:0">
<li>같은 정제로 똑같이 했는데 <b>조별 결과가 많이 달랐다</b> — 100% 가까운 조, 100% 넘는 조도 있음.</li>
<li>모든 게 완벽하면 지난주(UV)와 이번 주(HPLC) 결과가 같아야 하지만 그렇지 않다. <b>이론적으로는 오늘 HPLC 결과가 더 정확</b>:
UV는 선택적이지 않아 나프록센나트륨만 검출한 게 아니었고, HPLC는 <b>나프록센나트륨만 분리해서</b> 검출한다.</li>
<li>\"둘 중에 하나를 신뢰하라면 당연히 오늘 결과를 더 신뢰.\"</li></ul>""")
 + card("trap", "⚠️ 지난주 노트에서 지적된 것", """<ul style="margin:0">
<li><b>분광광도계 브랜드명</b>을 적은 학생은 두 명뿐 — 적는 게 맞다. 지난번은 감점 안 했지만 <b>오늘은 HPLC 시스템명을 안 적으면 감점</b> → <b>YL9100 Plus HPLC system</b>.</li>
<li>함량 계산에서 시험약 중 표시량을 전부 <b>275 mg</b>으로 둔 사람이 많았다 → 사용한 가루 무게가 1정 무게와 다르면 275가 아니다. 그래서 식을 <b>(A)·(B)</b>로 나눔 (오늘은 제대로 계산).</li></ul>"""),
side=card("", "🗓 노트 제출 · 기말", """<ul style="margin:0"><li>실험노트 제출: <b>12/17(목) 실험 기말 끝나고, 18:00까지</b> (월요일 아님)</li>
<li>기말: 12/17(목) 15:00–16:00, 공공정책관 310호, 계산기 불가</li>
<li>\"모두 고르시오\" 문제 — <b>몇 개 있음, 많지 않음, 어렵지 않게</b></li>
<li>오늘이 이번 학기 <b>마지막 실험</b></li></ul>""")
 + prof("그래서 오늘은 HPLC, 여러분이 사용한 HPLC 시스템이 뭔지를 꼭 적어야 돼요. 오늘은 감점합니다."))

over = pg("p-over", "한눈에", "오늘 한 일 — 시료 만들기 + HPLC 직접 주입", "Overview", K0,
core="Ⅰ은 지난주 용액에 <b>물 5 mL + 내부표준액 0.1 mL</b>만 넣으면 끝(분석은 조교 → LMS). Ⅱ는 합성 조별로 <b>자기가 만든 아세트아미노펜</b>을 직접 HPLC에 주입해 크로마토그램을 봤다.",
main=FLOW + """<ul><li>Ⅰ 시료 16개(8조 × 검액·표준액) + 재현성 6회 → 시간상 <b>조교가 분석</b>해 t<sub>R</sub>, 피크면적, W<sub>1/2</sub>를 LMS에 올려 줌 → <b>계산·판정은 직접</b>. 노트는 <b>직접 한 것처럼</b>.</li>
<li>Ⅱ 검액·표준액은 칭량이 많아 <b>조교가 조제</b> → 노트에는 <b>조제법을 그대로, 직접 만든 것처럼</b> 쓴다. 합성 조(4조)로 다시 모여 각 조 검액 1개씩 주입 (표준액은 미리 분석됨).</li>
<li>한 번 분석에 약 <b>8~10분</b>(피크는 약 8분 뒤), 주입 사이에 정리·청소.</li></ul>""",
side=card("tip", "🧪 라벨", "지난번처럼 <b>조 번호 + S/T</b> (예: <b>1S, 1T</b>)로 구분해 제출.")
 + card("", "🏷 이번 실험 정체", "Ⅰ 실험 6에서 만든 <b>아나프록스정(종근당)</b> 검액·표준액 재사용 → 같은 시료를 <b>UV vs HPLC</b>로 비교하는 실험.")
 + prof("일단 오늘 시험은 두 종류입니다. 여러분 샘플을 두 종류를 만들어야 돼요."))

is_ = pg("p-is", "1-①", "왜 HPLC가 더 정확한가 · 내부표준법", "유인물 1쪽 Ⅰ. 1. 원리 · 2. 함량기준", K1,
core="두 피크(나프록센 · 내부표준물질)의 <b>면적비</b>로 정량한다 → 검액과 표준액에 <b>내부표준액을 정확히 같은 양</b> 넣는 것이 핵심.",
main="""<div class="sec">원리 (유인물)</div>
<p>나프록센나트륨 정 및 나프록센나트륨 표준품을 가지고 <b>액체크로마토그래프법</b>에 따라 시험하여 이 약 중 나프록센나트륨의 함량을 측정한다.</p>
<div class="fbox"><div class="sec f">📐 대한약전 함량기준</div>표시량의 <b>90.0 ~ 110.0%</b>에 해당하는 나프록센나트륨(C₁₄H₁₃NaO₃, FM 252.25)을 함유한다. (실험 6과 같은 기준)</div>
<div class="sec">분리분석 vs 분광분석</div>
<ul><li>UV(실험 6): 용액 전체의 흡광도 → 첨가제 등 다른 흡수 물질도 같이 측정 (<b>선택성 낮음</b>).</li>
<li>HPLC: 칼럼에서 성분을 <b>분리한 뒤</b> 나프록센 피크만 측정 → 선택적, 더 정확.</li></ul>
<div class="sec">내부표준법 (internal standard)</div>
<ul><li>내부표준물질 = <b>부티로페논(butyrophenone)</b>. 일부러 물질 하나를 더 넣는 것.</li>
<li>크로마토그램에 피크 2개 → <b>Q = 나프록센 피크면적 / 내부표준물질 피크면적</b> (분석물/IS, 거꾸로는 보통 안 함).</li>
<li>비율로 계산하므로 주입량·검출 감도의 작은 변동이 상쇄된다 <span class="ko">(일반 이론)</span>. 대신 <b>IS 양이 시료마다 같다고 가정</b> → 한쪽에 더 들어가면 그때부터 오류.</li></ul>""",
side=prof("내부표준물질을 여러분이 만든 검액과 표준액에다가 똑같은 양을, 정확히 똑같은 양을 넣는 게 중요해요.")
 + card("tip", "📌 용출 순서", "역상 C18에서 <b>나프록센나트륨 → 부티로페논</b> 순 (예: t<sub>R</sub> 3.63 → 4.65분). 시스템 성능 조건이기도 함.")
 + card("trap", "⚠️ 내부표준액 조제", "원래 부티로페논 200 mg → 메탄올 100 mL. 실제로 쓰는 건 0.2 mL뿐이라 <b>조교가 1개 만들어 공유</b> → 노트에 \"제공된 내부표준액\"."))

inst = pg("p-inst", "1-②", "HPLC 장치 구성 — 수업에서 배운 게 다 여기", "교수님이 조마다 실물로 설명", K1,
core="이동상 → <b>탈기장치</b> → <b>듀얼 피스톤 펌프</b> → <b>주입기(6-port 2-position 밸브)</b> → 가드칼럼 · <b>칼럼(40 °C)</b> → <b>UV 검출기(VWD, flow cell)</b> → 폐액.",
main="""<table class="t"><tr><th style="width:22%">부품</th><th>설명 (녹취)</th></tr>
<tr><td>이동상</td><td>용매 2개(예: 메탄올·물)를 원하는 비율로 섞어 씀 → 비율로 <b>이동상의 세기</b> 조절. 역상이므로 유기용매↑ = 강한 용매.</td></tr>
<tr><td>진공 탈기장치<br>(vacuum degasser)</td><td>용매가 튜브를 따라 진공 걸린 공간을 지나며 녹아 있던 기체가 빠져나감.</td></tr>
<tr><td>듀얼 피스톤 펌프</td><td>피스톤 2개가 번갈아 용매를 밀어내 <b>유량을 일정하게</b> 유지하는 고성능 펌프.</td></tr>
<tr><td>주입기 (Rheodyne)</td><td><b>six-port two-position valve</b>, 60° 돌려 <b>load ↔ inject</b>. 샘플 루프 <b>20 μL</b> — 많이 넣어도 20 μL만 남고 나머지는 버려짐.</td></tr>
<tr><td>가드칼럼 · 칼럼</td><td>비싼 칼럼 보호용 가드칼럼, 본 칼럼 <b>25 cm</b>. 히팅 블록으로 <b>40 °C</b> 유지(만지면 따뜻).</td></tr>
<tr><td>UV 검출기</td><td><b>VWD</b>(variable wavelength detector). 안쪽 <b>flow cell</b>을 지나는 용출액의 흡광도를 실시간 측정 → 폐액으로.</td></tr></table>
<div class="sec">압력 — 기계 상태 확인</div>
<ul><li>노란 선 = 시스템 압력. <b>일정해야</b> 정상 — 변하면 기계 문제.</li>
<li>예: <b>1913 psi</b> ≈ (÷ 약 15) <b>100 bar 이상</b> → 대기압의 백 몇십 배.</li>
<li>유량이 흔들리면 압력이 비례해서 흔들리고 피크 모양이 왜곡됨. 오늘 정도의 흔들림은 피크에 영향 없음.</li></ul>""",
side=prof("이게 HPLC 시스템인데 수업 시간에 내가 얘기했던 게 다 여기 모여 있어요.")
 + card("tip", "📌 자동 vs 수동", "원래는 <b>오토샘플러(로봇)</b>가 주입하고 시퀀스만 짜 두면 밤새 분석. 우리는 로봇이 없어 <b>수동 주입</b>."))

cond = pg("p-cond", "1-③", "분석 조건의 의미 — 숫자를 설명할 수 있어야", "유인물 2쪽 [HPLC 분석]", K1,
core="<b>4.6 × 250 mm, 5 μm</b> = 칼럼 <b>내경 4.6 mm</b> × <b>길이 250 mm</b>, 충전 입자 <b>지름 5 μm</b>. C18 = <b>역상</b>(정지상 비극성, 이동상 극성).",
main="""<table class="t"><tr><th style="width:24%">항목</th><th>Ⅰ 나프록센나트륨</th><th>Ⅱ 아세트아미노펜</th></tr>
<tr><td>HPLC 시스템</td><td colspan="2"><b>YL9100 Plus HPLC system</b> (노트에 필수 — 없으면 감점)</td></tr>
<tr><td>검출기</td><td>자외부흡광광도계 <b>254 nm</b></td><td>자외부흡광광도계 <b>243 nm</b></td></tr>
<tr><td>칼럼</td><td colspan="2">Agilent ZORBAX Eclipse XDB-C18, 4.6 × 250 mm, 5 μm</td></tr>
<tr><td>칼럼온도</td><td colspan="2">40 °C</td></tr>
<tr><td>이동상</td><td>아세토니트릴 · 물 · TFA (50 : 50 : 0.1)</td><td>메탄올 · 물 · TFA (5 : 95 : 0.1)</td></tr>
<tr><td>유량</td><td colspan="2">1.2 mL/분</td></tr>
<tr><td>주입량</td><td colspan="2">20 μL</td></tr></table>
<ul><li><b>254 nm</b>: 나프록센나트륨의 흡광도가 크게 나오는 파장에 고정하고 계속 읽는다 (VWD).</li>
<li><b>시료에 물 50%</b>: 이동상(물 약 50%)과 <b>조성을 맞추려고</b> 검액 5 mL에 탈이온수 5 mL. 2배 희석되지만 검출에는 충분.</li>
<li><b>아세트아미노펜은 MeOH 5%</b>: 역상 칼럼에 잘 머무르지 못하는 극성 물질 → <b>아주 약한 용매</b>(물 95%)로 머무르게 함.</li>
<li>유량 1.2 mL/분은 특별한 의미보다 <b>크로마토그램이 적당히 나오도록</b> 잡은 값, 바꿀 수도 있음.</li>
<li>TFA(트리플루오로아세트산) 0.1% <span class="ko">(일반 이론: 산성으로 만들어 카복실산·페놀의 이온화를 억제 → 머무름·피크 모양 개선)</span></li></ul>""",
side=prof("그래서 여기에 숫자 보면 숫자의 의미를 여러분이 알아야 되는 거죠. 4.6, 250, 5마이크로미터, 뭔지 다 알죠?")
 + card("trap", "⚠️ 파장 헷갈림", "Ⅰ HPLC <b>254 nm</b> · 지난주 UV 정량 <b>332 nm</b> · Ⅱ 아세트아미노펜 <b>243 nm</b> (녹취: \"270이 아니라 243\")."))

meth = pg("p-meth", "2", "Ⅰ 실험방법 — 실제로 한 것 · 주입 조작", "유인물 1–2쪽 4. 실험방법", K2,
main="""<div class="sec">[내부표준액의 조제] (생략 — 제공)</div>
<p>부티로페논 200 mg을 달아 100 mL 용량플라스크에 넣고 메탄올을 표선까지 가하여 섞는다.</p>
<div class="sec">[검액의 조제] (조작 1~4 생략 — 실험 6에서 제조된 용액 사용)</div>
<ol start="5"><li>이 액(실험 6 검액) <b>5 mL</b>를 정확히 취하여 15 mL 원심분리관에 넣고 <b>탈이온수 5 mL</b>와 <b>내부표준액 0.1 mL</b>를 가한 후 섞어준다.</li></ol>
<div class="sec">[표준액의 조제] (조작 1, 2 생략 — 실험 6에서 제조된 용액 사용)</div>
<ol start="3"><li>이 액(실험 6 표준액) 5 mL를 정확히 취하여 15 mL 원심분리관에 넣고 탈이온수 5 mL와 내부표준액 0.1 mL를 가한 후 섞어준다.</li></ol>
<div class="sec">[HPLC 분석]</div>
<p>검액 및 표준액 20 μL씩을 위 조건으로 시험하여 내부표준물질의 피크면적에 대한 나프록센나트륨의 피크면적비 <b>Q<sub>T</sub>, Q<sub>S</sub></b>를 구한다.</p>
<div class="sec">주입 조작 (직접 해 봄)</div>
<ol><li>주사기를 <b>시료로 1~2번 씻기</b>(다른 조 시료가 묻어 있음) → 충분히 뽑아 올리기 (반 이상, 20 μL 이상).</li>
<li>파일 이름 지정 (데이터 저장) → 이전 분석이 끝난 뒤 밸브를 왼쪽으로 60° 돌려 <b>load</b>.</li>
<li>바늘을 끝까지 꽂고 밀어 넣기 → 루프 20 μL만 채워지고 나머지는 버려짐 → 바늘 빼기.</li>
<li>밸브를 <b>inject</b>로 돌리면 분석 시작 → 약 8분 뒤 피크. 끝나면 주사기를 메탄올로 세척.</li></ol>""",
side=card("trap", "✍️ 노트에 쓸 때", """<ul style="margin:0"><li>검액·표준액 1~4번은 전부 다시 쓰지 말고 <b>\"실험노트 1권 p.__에서 조제된 용액을 사용\"</b> 한 줄</li>
<li>탈이온수 5 mL, 내부표준액 0.1 mL (<b>제공된</b> 내부표준액)</li>
<li>5 mL는 <b>마이크로피펫 1000 μL × 5회</b> (교수님 지시)</li>
<li>HPLC 시스템명 + 조건 전부</li>
<li>분석은 조교가 했어도 <b>직접 한 것처럼</b></li></ul>""")
 + prof("1000마이크로리터짜리 다섯 번 하는 거 그게 더 정확하니까.")
 + card("tip", "📌 부피 정확히", "\"이게 부피를 정확히 하는 게 중요하죠.\" — 내부표준액 0.1 mL가 특히 중요."))

sst = pg("p-sst", "2-②", "시스템적합성 — 이 분석법이 이 시료에 적합한가", "유인물 2쪽 [시스템적합성] · 약전 그대로", K2,
core="표준액으로 ① <b>성능</b>: 나프록센 → IS 순서로 용출, <b>분리도 ≥ 11.5</b> ② <b>재현성</b>: 6회 반복 시 <b>피크면적비 RSD ≤ 1.5%</b>. 노트에 결과와 판정을 꼭.",
main=fig("sst", "유인물 2쪽 — HPLC 분석 결과의 예 (나프록센 3.63분, 부티로페논 4.65분) · 6회 반복 표", 300)
 + """<ul><li><b>분리도 11.5</b>는 너무 엄격한 옛날 기준 — 보통 <b>2 이상이면 충분</b>. 11.5를 맞추려면 시간이 너무 오래 걸려 무시하고 분석 → 계산하면 11.5가 안 나옴 → <b>\"부적합\"이라고 판정하면 된다</b>. 그래도 분석법을 신뢰할 수 없는 것은 전혀 아님.</li>
<li><b>RSD(%) = 표준편차 / 평균 × 100</b> → 표준편차가 평균의 몇 %인가. 대상은 <b>피크면적비</b>의 6개 값. 해 보면 거의 똑같이 나옴.</li></ul>""",
side=card("tip", "📌 예시 표 읽기", """<ul style="margin:0"><li>분리도 평균 <b>6.05</b> &lt; 11.5 → 성능 <b>부적합</b>(약전 기준)</li>
<li>면적비 RSD <b>0.15%</b> ≤ 1.5% → 재현성 <b>적합</b></li>
<li>우리 데이터(t<sub>R</sub>, 면적, W<sub>1/2</sub> × 6)는 <b>LMS</b>로 → 평균·SD·RSD·분리도 직접 계산</li></ul>""")
 + prof("분리도가 11.5는 나는 좀 잘 이해가 안 돼요. … 보통 분리도는 한 2 이상이면 충분하다고 생각하는데 이건 너무나 엄청난 기준을 제시한 거죠."))

calc = pg("p-calc", "2-③", "함량 계산 (A)/(B) · 과제: 분리도 · 이론단수 · 이론단 높이", "유인물 2쪽 [함량 계산] · 5. 과제", K2,
core="(A) = 실제로 측정한 양, (B) = 표시량대로라면 T에 들어 있어야 할 양 → <b>함량(%) = (A)/(B) × 100</b>. 과제는 <b>표준액의 나프록센 피크</b>로 Rs · N · H 계산.",
main=fig("eq", "유인물 2쪽 — 함량 계산식", 105) + """
<div class="fbox"><div class="sec f">📐 1조 값을 넣으면 (실험 6 칭량값)</div>
(B) = 275 × T / 평균 정중 = 275 × 0.4490 / 0.44705 = <b>276.2 mg</b> &nbsp;(T가 1정보다 조금 무거움)<br>
(A) = S × Q<sub>T</sub>/Q<sub>S</sub> = 274.9 mg × Q<sub>T</sub>/Q<sub>S</sub> → LMS 데이터 오면 계산 &nbsp;<span class="ko">(실험 6 보고서도 이미 같은 방식으로 보정함)</span></div>
<div class="fbox"><div class="sec f">📐 과제 공식 (W<sub>1/2</sub> = 반높이 폭)</div>
<span class="fx">분리도 R<sub>s</sub> = 1.18 × (t<sub>R2</sub> − t<sub>R1</sub>) / (W<sub>1/2,1</sub> + W<sub>1/2,2</sub>)</span> &nbsp;(밑변 폭이면 2(t<sub>R2</sub>−t<sub>R1</sub>)/(W<sub>1</sub>+W<sub>2</sub>))<br>
<span class="fx">이론단수 N = 5.54 × (t<sub>R</sub> / W<sub>1/2</sub>)²</span> &nbsp;(밑변 폭이면 16(t<sub>R</sub>/W)²)<br>
<span class="fx">이론단 높이 H(HETP) = L / N</span> &nbsp;(L = 칼럼 길이 250 mm)</div>
<div class="ebox"><div class="sec e">✍️ 예시 표 1번 행으로 연습</div>
R<sub>s</sub> = 1.18 × (4.643 − 3.630) / (0.09 + 0.108) = 1.18 × 1.013 / 0.198 = <b>6.04</b> (표와 일치)<br>
N = 5.54 × (3.630 / 0.09)² = 5.54 × 1626.8 ≈ <b>9.0 × 10³ plates/column</b><br>
H = 250 mm / 9012 ≈ <b>0.028 mm (28 μm)</b> — N이 클수록, H가 작을수록 칼럼 효율이 좋다.</div>""",
side=prof("인터널 스탠다드는 우리가 관심이 없잖아요. 나프록센 피크에 대해서. 표준액, 검액 말고 표준액 분석 결과를 가지고 꼭 계산하세요.")
 + card("trap", "⚠️ 지난번 실수", "(B)를 생략하고 표시량을 무조건 275 mg으로 둔 사람이 많았다. T ≠ 1정 무게이면 보정해야 함. 1정 무게 = T이면 (B) = 275.")
 + card("tip", "📌 결론", "\"표시량의 __._%로 대한약전 함량기준(90.0~110.0%)에 적합\" + <b>UV(실험 6, 332 nm) 92.1%</b>와 비교."))

apap = pg("p-apap", "Ⅱ", "아세트아미노펜 합성시료의 순도 및 함량 분석", "유인물 3쪽 Ⅱ", K3,
core="<b>순도</b> = 불순물이 얼마나 있나 (시료 크로마토그램 내 비율), <b>함량</b> = 표준품 대비 몇 % (표준액 = 100%). 둘 다 100%면 표준품 수준으로 만든 것.",
main="""<div class="fbox"><div class="sec f">📐 계산식 (A = 흡광도가 아니라 <b>피크면적</b>)</div>
<span class="fx">순도(%) = A<sub>acetaminophen</sub> / A<sub>all</sub> × 100</span> &nbsp;— 모든 피크 면적의 합 분의 APAP 피크 면적<br>
<span class="fx">함량(%) = A<sub>T</sub> / A<sub>S</sub> × 100</span> &nbsp;— 표준액 APAP 피크 면적 분의 검액 APAP 피크 면적</div>
<div class="sec">[검액의 조제] (노트에 그대로 · 직접 만든 것처럼)</div>
<ol><li>각 조별 acetaminophen 합성시료 <b>10 mg</b>이 들어 있는 20 mL 유리 바이알에 HPLC용 이동상 <b>10 mL</b>를 가한 후 완전히 녹여 <b>1 mg/mL</b> 용액을 만든다.</li>
<li>15 mL 원심분리관에 1번 용액 <b>1 mL</b>를 가하고 HPLC용 이동상 <b>9 mL</b>를 가하여 섞는다. (→ 0.1 mg/mL)</li></ol>
<div class="sec">[표준액의 조제]</div><p>Acetaminophen 표준품 10 mg으로 위와 같이 (1 mg/mL → 10배 희석). 표준액은 1개만 분석.</p>
<div class="sec">[HPLC 분석]</div><p>검액 및 표준액 20 μL씩, 243 nm, 이동상 메탄올·물·TFA(5 : 95 : 0.1), 1.2 mL/분, 40 °C → 각 피크 면적으로 순도·함량 계산.</p>
<div class="sec">크로마토그램 해석 (녹취)</div>
<ul><li>표준품: 피크 1개 → 순도·함량 100%. 1~4조 모두 <b>불순물 피크 없이 깨끗</b>, 피크 크기도 표준품과 비슷 (\"팔아도 돼\").</li>
<li>1.1분 근처 피크 = <b>solvent front</b>(주입 용매와 이동상이 섞이며 생김, 음의 피크 포함) → <b>피크 아님</b>, 순도 계산에서 제외.</li>
<li><b>테일링</b>은 불순물이 아니라 크로마토그래피 조건 때문 → 수치화한 것이 <b>asymmetry factor</b>(대칭이면 1, 테일링 시 1보다 큼). 없애려면 이동상 조성 등 시행착오가 오래 걸림.</li>
<li>색이 진했던 조도 깨끗 — 색 성분은 <b>양이 아주 적어도 색이 진하게</b> 보이고, 가시광선을 흡수하는 물질이라 243 nm에서 피크가 거의 안 보일 수 있음.</li></ul>""",
side=fig("apap", "유인물 3쪽 — 순도 · 함량 계산식", 120)
 + card("trap", "⚠️ 노트 작성", "<b>합성 조 기준</b>으로 자기가 만든 시료 결과를 쓴다. 조교가 조제했어도 \"조교가 만들어서\"라고 쓰지 말고 <b>조제법을 그대로</b>. 레졸루션은 피크가 1개라 못 구함.")
 + prof("HPLC가 강력하잖아. 이렇게 딱 분리해서 원하는 것만 보여주니까 자신감을 가질 수 있는 거지. 흡광도하고는 차원이 다르지."))

disc = pg("p-disc", "4", "고찰 · 결론 포인트", "결론 = Ⅰ 함량기준 적합 여부 + UV와 비교 · Ⅱ 순도·함량", K4,
main="""<table class="t"><tr><th style="width:24%">원인</th><th>결과에 미치는 영향</th><th style="width:28%">대책 · 개선</th></tr>
<tr><td>내부표준액 0.1 mL 분취 오차</td><td>IS 면적 변화 → Q 변화 → 함량 오차 (0.1 mL ± 0.002 → ±2%)</td><td>같은 피펫·같은 팁, 정밀 분취</td></tr>
<tr><td>5 mL · 탈이온수 5 mL 오차</td><td>검액·표준액 농도 차이</td><td>마이크로피펫 보정, 눈금 확인</td></tr>
<tr><td>실험 6 용액 보관 (1주)</td><td>메탄올 휘발 → 농도 변화 (검액·표준액이 다르게 변하면 오차)</td><td>밀봉 보관, 당일 분석</td></tr>
<tr><td>실험 6의 오차가 그대로</td><td>2정만 사용, 추출 불완전, 표준품 순도 100% 가정</td><td>20정, 충분한 추출, 약전 표준품</td></tr>
<tr><td>분리도 &lt; 11.5</td><td>약전 시스템 성능 부적합 (실제 분리는 충분, Rs &gt; 2)</td><td>이동상 세기↓·긴 칼럼 (시간↑)</td></tr>
<tr><td>테일링</td><td>적분(면적) 오차</td><td>이동상 조건 최적화</td></tr>
<tr><td>Ⅱ 색 성분 · solvent front</td><td>243 nm에서 안 보이는 불순물은 순도에 반영 안 됨</td><td>다른 파장·검출기로 확인</td></tr></table>
<div class="ebox"><div class="sec e">✍️ 결론 문장 예</div>
Ⅰ \"아나프록스정 1정 중 나프록센나트륨은 HPLC(내부표준법)로 표시량의 __._%로 대한약전 함량기준(90.0~110.0%)에 <b>적합/부적합</b>하며, UV법(92.1%)보다 선택성이 높은 HPLC 결과가 더 신뢰할 만하다.\"<br>
Ⅱ \"합성한 아세트아미노펜의 순도는 __._%, 함량은 __._%였다.\"</div>""",
side=card("tip", "📌 UV vs HPLC 차이 고찰", """<ul style="margin:0"><li>UV는 첨가제 흡수가 섞일 수 있음 → 보통 <b>UV가 더 높게</b> 나오는 쪽으로 치우침 <span class="ko">(일반 이론)</span></li>
<li>HPLC는 분리 후 측정 + 내부표준법으로 주입량 변동 보정</li>
<li>두 값이 크게 다르면 → 희석·분취 오차, 보관 중 농도 변화 검토</li></ul>""")
 + prof("모든 게 완벽하다면 지난주하고 이번 주 실험 결과가 똑같이 나와야 되는 거죠. … 근데 이론적으로는 오늘 분석 결과가 더 정확해야 돼요."))

QA = [
("Q1. HPLC 결과가 UV보다 더 정확한 이유는?", "UV는 선택적이지 않아 다른 흡수 물질도 측정하지만, HPLC는 나프록센나트륨만 분리해서 검출하기 때문."),
("Q2. 내부표준물질과 그 역할은?", "부티로페논. 검액·표준액에 같은 양을 넣고 피크면적비(분석물/IS)로 정량 → 주입량 등 변동 보정."),
("Q3. Q_T, Q_S는?", "검액·표준액에서 내부표준물질 피크면적에 대한 나프록센나트륨 피크면적의 비."),
("Q4. 함량 계산식 (A), (B)는?", "(A) = S × Q_T/Q_S, (B) = 275 × T / 알약 1정 무게, 함량(%) = (A)/(B) × 100."),
("Q5. 칼럼 4.6 × 250 mm, 5 μm의 의미는?", "내경 4.6 mm, 길이 250 mm, 충전 입자 지름 5 μm. C18 = 역상."),
("Q6. 역상에서 이동상 세기를 높이려면?", "유기용매(메탄올·아세토니트릴) 비율을 높인다."),
("Q7. 아세트아미노펜 이동상이 MeOH 5%인 이유는?", "역상 칼럼에 잘 머무르지 못해 아주 약한 용매가 필요."),
("Q8. 시료에 탈이온수 5 mL를 넣는 이유는?", "이동상(물 약 50%)과 시료 조성을 맞추기 위해."),
("Q9. 시스템적합성 기준 2가지는?", "성능: 나프록센→IS 순 용출, 분리도 11.5 이상 / 재현성: 6회 반복 시 피크면적비 RSD 1.5% 이하."),
("Q10. RSD 계산법은?", "표준편차 / 평균 × 100 (%)."),
("Q11. 반높이 폭으로 분리도·이론단수 공식은?", "Rs = 1.18(t₂−t₁)/(W½₁+W½₂), N = 5.54(t_R/W½)², H = L/N."),
("Q12. HPLC 구성 순서는?", "이동상 → 진공 탈기장치 → 듀얼 피스톤 펌프 → 주입기(6-port 2-position, 20 μL loop) → 가드칼럼·칼럼(40 °C) → UV 검출기(VWD, flow cell) → 폐액."),
("Q13. 샘플 루프가 20 μL일 때 주입량은?", "아무리 많이 넣어도 20 μL만 남고 나머지는 버려짐 (load → inject)."),
("Q14. 압력을 보는 이유는?", "유량이 일정한지(기계 이상 여부) 확인. 유량이 흔들리면 압력이 비례해서 흔들림."),
("Q15. 순도와 함량 식은?", "순도 = A_APAP / A_all × 100, 함량 = A_T / A_S × 100 (A = 피크면적)."),
("Q16. solvent front와 테일링은 불순물인가?", "아니다. solvent front는 주입 용매와 이동상이 섞이며 생기는 현상, 테일링은 크로마토그래피 조건 때문 (asymmetry factor > 1)."),
]


def qa(items):
    return "".join(f'<div class="qa"><div class="q">{q}</div><div class="a">{a}</div></div>' for q, a in items)


check = card("tip", "📝 실험노트 체크리스트 (실험 7)", """<ul style="list-style:none;padding-left:0;margin:0">
<li>□ 페이지 번호 실험 6에서 이어서, 1권, 서명은 머리말/꼬리말</li>
<li>□ <b>HPLC 시스템명 YL9100 Plus</b> + 검출기·칼럼·온도·이동상·유량 (빠지면 감점)</li>
<li>□ 원리 최소 반 페이지 (분리 원리, 역상, 내부표준법, 시스템적합성)</li>
<li>□ Ⅰ 검액·표준액 1~4번은 \"1권 p.__ 용액 사용\" 한 줄, 5번 조작은 실제대로</li>
<li>□ Ⅱ 아세트아미노펜 조제법은 그대로, 직접 한 것처럼</li>
<li>□ 시스템적합성: 6회 평균·SD·RSD, 분리도 → <b>적합/부적합 판정</b></li>
<li>□ 과제: 표준액 나프록센 피크의 Rs · N · H</li>
<li>□ 함량 (A)/(B), <b>결론 한 줄</b> + UV(92.1%)와 비교 / Ⅱ 순도·함량</li>
<li>□ 제출: 12/17(목) 기말 후 18:00까지</li></ul>""")

qa1 = pg("p-qa", "5", "기말 대비 핵심 체크 (Q&amp;A) ①", "Q1–Q8", K4, main=qa(QA[:4]), side=qa(QA[4:8]))
qa2 = pg("p-qa2", "5", "기말 대비 핵심 체크 (Q&amp;A) ② · 노트 체크리스트", "Q9–Q16", K4, main=qa(QA[8:12]), side=qa(QA[12:]) + check)

E = [cover, notice, over, is_, inst, cond, meth, sst, calc, apap, disc, qa1, qa2]
