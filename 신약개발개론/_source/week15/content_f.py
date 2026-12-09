# (F) 안전계수 · 증가요인 · MABEL · NOAEL vs MABEL (슬라이드 26~30)
PAGES = [
dict(title="안전계수(Safety Factor) — 기본 10", slide="26", img="s26.jpg",
     sub="Safety factor: protecting the first humans who receive the drug",
     kw=["기본 10", "MRSD = HED ÷ 10", "적용 근거 5가지", "임상 성공률"],
     sum="적절한 종의 HED를 정한 뒤, 최초 임상약물을 받는 <b>“사람”을 보호</b>하려고 안전마진으로 <b>안전계수(일반적으로 10)</b>를 적용해 → <b>MRSD = HED ÷ 10</b>. 근거: 사람의 약리 민감도 불확실성 · 동물에서 탐지하기 어려운 독성 · 수용체 밀도/친화성 차이 · 예기치 못한 독성 · 종간 ADME 차이.",
     lab="슬라이드 내용",
     tr="""<ul><li>적절한 종의 NOAEL에 HED를 결정한 후에 <g>최초임상약물을 투여받는 “사람”을 보호하기 위하여 안전마진으로 안전계수를 (일반적으로 10) 적용</g>함</li>
<li>MRSD = (NOAEL × HED) / 안전계수(10) <span class="note">— 슬라이드 표기. 실제 계산은 “NOAEL에서 구한 HED ÷ 10”</span></li>
<li><b>안전계수 적용근거</b>
  <ol><li>인간 대 동물에서 약리학적 활동에 향상된 민감도에 기인한 불확실성</li>
  <li>동물에서 특정 독성을 탐지하는 데의 어려움</li>
  <li>수용체 밀도 혹은 유연성(친화성)에서의 차이</li>
  <li>예기치 못한 독성</li>
  <li>치료의 ADME에서 종간 차이</li></ol></li></ul>
<p class="note">그림: 전임상 → 임상 1·2·3상 → 허가 단계별 성공률(약 50% → 35% → 59% → 85%) · 동물 모델의 처리량 vs 사람과의 유전적 유사성</p>""",
     ex="""<p>12주차 “처방은 Emax가 아니라 80~90%”와 같은 철학 — <b>안전 여유</b>를 둔다.</p>
<p class="note">슬라이드의 “MRSD = (NOAEL × HED) / 10”은 NOAEL과 HED를 곱하라는 뜻이 아니라, “NOAEL을 HED로 바꾼 값 ÷ 10”을 줄여 쓴 것으로 보여. 예제 계산도 HED ÷ 10으로 해야 숫자가 맞아.</p>
<p class="box"><span class="tag">계산</span><pk>MRSD = HED ÷ 안전계수(기본 10)</pk>. 위험 요인이 있으면 10보다 크게(다음 쪽).</p>"""),

dict(title="안전계수 증가요인 12가지", slide="27·28", img=["s27.jpg", "s28.jpg"], style=["--fs:9.2pt"],
     sub="Factors that call for a safety factor larger than 10",
     kw=["가파른 용량-반응 곡선", "심각·되돌릴 수 없는 독성", "모니터링 불가 · 전조 없음", "비선형 약동학", "신종 표적"],
     sum="위험이 클수록 안전계수를 10보다 <b>크게</b> 잡아. 12가지: ① 가파른 용량-반응 곡선 ② 심각한 독성 ③ 모니터링할 수 없는 독성 ④ 전조 증상 없는 독성 ⑤ 가변적인 생체이용률 ⑥ 되돌릴 수 없는 독성 ⑦ 설명 불가한 사망 ⑧ 용량·혈중 농도의 큰 가변성 ⑨ 비선형 약동학 ⑩ 부적절한 용량-반응 데이터 ⑪ 신종 치료표적 ⑫ 제한된 유용성의 동물모형.",
     lab="슬라이드 내용",
     tr="""<ol><li><b>가파른 용량-반응 곡선</b>: 용량→반응 변화 폭이 크면 사람에게 더 큰 리스크</li>
<li><b>심각한 독성</b></li>
<li><b>모니터링할 수 없는 독성</b>: 임상병리 마커로 쉽게 모니터링되지 않는 조직병리학적 변화</li>
<li><b>전조 증상 없는 독성</b>: 독성 시작이 전조 증상과 상관되지 않으면 언제 독성 용량에 가까워지는지 알기 어려움</li>
<li><b>가변적인 생체이용률</b>: 여러 종에서 광범위한 확산/낮은 생체이용률 → 사람 독성 과소평가 가능</li>
<li><b>되돌릴 수 없는 독성</b>: 임상 대상자에게 영구적 상처 가능</li>
<li><b>설명 불가한 사망</b>: 예측되지 않은 사망 → 위험성 증가</li>
<li><b>효과를 내는 용량·혈청 수준의 큰 가변성</b>: 종에 따라 또는 같은 종 개체 사이에 크게 다를 때 → 사람 독성용량 예측성 감소</li>
<li><b>비선형적 약동학</b>: 혈장 수준이 용량에 비례해 증가하지 않을 때</li>
<li><b>부적절한 용량-반응 데이터</b>: 미비한 연구설계 또는 같은 용량 집단 내 동물 사이 큰 차이</li>
<li><b>신종 치료표적</b>: 이전에 임상적으로 평가되지 않은 치료 표적</li>
<li><b>제한된 유용성을 가진 동물모형</b>: 종간 교차반응 제한, 현저한 면역원성, 동물과 사람 사이 알려지지 않은 약물 메커니즘</li></ol>""",
     ex="""<p>묶어서 외우기:</p>
<table class="t"><tr><th>묶음</th><th>요인</th></tr>
<tr><td>독성 자체가 위험</td><td>심각 · 되돌릴 수 없음 · 설명 불가 사망</td></tr>
<tr><td>알아채기 어려움</td><td>모니터링 불가 · 전조 없음</td></tr>
<tr><td>예측이 불확실</td><td>가파른 곡선 · 가변 F · 큰 가변성 · 비선형 PK · 부적절 데이터</td></tr>
<tr><td>처음 가는 길</td><td>신종 표적 · 제한된 동물모형</td></tr></table>
<p class="box"><span class="tag">함정</span>“독성이 되돌릴 수 있으면 안전계수를 키운다” ✗ → <pk>되돌릴 수 <b>없을</b> 때</pk> 키움.</p>"""),

dict(title="MABEL — 효과추정최소용량", slide="29", img="s29.jpg",
     sub="Minimal Anticipated Biological Effect Level",
     kw=["생물학적 효과가 시작되는 용량", "수용체 포화 · 신호전달 · 세포 활성화", "사람 세포 · in vitro", "NOAEL + MABEL"],
     sum="<b>MABEL</b> = 사람에서 <b>생물학적 효과가 처음 나타날 것으로 예상되는 최소 용량</b>. 생물학적 효과 = 약물 전달 메커니즘의 포화, 세포 신호전달 경로 자극, 특정 세포 활성화. 필요한 혈중 농도는 <b>사람·동물 배양세포 실험</b>으로 측정 가능. MRSD는 <b>독성 중심 NOAEL + 약리 중심 MABEL</b>을 함께 보고 정해.",
     lab="슬라이드 내용",
     tr="""<ul><li><b>효과추정최소용량(Minimal Anticipated Biological Effect Level, MABEL)</b></li>
<li><g>MABEL 방법은 생물학적인 효과가 있을 용량수준을 제공</g></li>
<li>생물학적인 효과: 약물전달 메커니즘의 포화, Cell signaling pathway의 자극, 특정 세포의 활성화</li>
<li>실제 질병치료 동안에 환자의 혈액 속에 도달할 필요가 있는 약물 농도는 <g>인간 배양세포 혹은 동물 배양세포를 이용한 연구로 측정</g>될 수 있음</li>
<li><b>최대추천시작용량(MRSD)의 결정</b>: 독성학을 위주로 한 NOAEL 개념 + 생물학/약리학 효과와 영향을 나타내는 용량수준(MABEL)</li></ul>
<p class="note">그림: 독성학(NOAEL 결정 → HED 전환 → 안전계수 10배보다 크게 적용) + 약리학(MABEL 측정 → 사람 적용 용량 조정) → “최대추천시작용량” · 용량-반응 그래프에서 MABEL(0.5) &lt; 치료범위 &lt; NOAEL(50 mg/kg)</p>""",
     ex="""<p>그래프 위치로 기억: <b>MABEL(가장 낮음) → 치료 범위 → NOAEL → 독성</b>. MABEL은 “효과가 막 시작”, NOAEL은 “해롭기 직전”.</p>
<p>11주차 PD 용어와 연결: 수용체 결합(Kd)·점유율(RO)·EC10~EC20 같은 <b>약리 지표</b>로 구해.</p>
<p class="box"><span class="tag">기말</span><pk>MABEL = Minimal Anticipated Biological Effect Level</pk> · 고위험 약에 사용.</p>"""),

dict(title="NOAEL vs MABEL 비교", slide="30", img="s30.jpg", style=["--fs:8.3pt", "--trw:520pt", "--toph:190pt"],
     sub="NOAEL (toxicity-based) vs MABEL (pharmacology-based)",
     kw=["NOAEL = 어디까지 해롭지 않은가", "MABEL = 어디서부터 작용하나", "FDA 2005 vs EMA 2007·2017", "TGN1412", "MABEL이 훨씬 낮음"],
     sum="<b>NOAEL</b> = 독성(안전성) 중심 “어디까지 해롭지 않은가”, 동물 독성 데이터 → HED → 안전계수(FDA 2005), 저위험 약에 적합, 용량이 상대적으로 높음. <b>MABEL</b> = 약리(활성) 중심 “어디서부터 작용이 시작되는가”, 수용체 결합·in vitro 효력·PK/PD 모델(EMA 2007·2017), <b>고위험 약</b>(면역 활성화제·신규 기전·종 특이 생물의약품)에 적합, 용량이 <b>훨씬 낮음</b>.",
     lab="슬라이드 내용",
     tr="""<table class="t"><tr><th>구분</th><th>NOAEL</th><th>MABEL</th></tr>
<tr><td>정의</td><td>동물 독성시험에서 유해 반응이 관찰되지 않은 최고 용량</td><td>사람에게서 최소한의 생물학적 효과가 예상되는 용량</td></tr>
<tr><td>기본 관점</td><td>독성(안전성) 중심: “어디까지 해롭지 않은가”</td><td>약리(활성) 중심: “어디서부터 작용이 시작되는가”</td></tr>
<tr><td>근거 자료</td><td>반복투여 독성시험 등 in vivo 동물 독성 데이터</td><td>수용체 결합(Kd), 수용체 점유율(RO), in vitro 효력(EC10–EC20), PK/PD 모델링, 사람 세포 데이터</td></tr>
<tr><td>사람 용량 환산</td><td>체표면적 기반 HED → 가장 민감한 종 → 안전계수(기본 10배) → MRSD</td><td>PK/PD 모델로 목표 RO나 효과 수준의 노출을 예측해 바로 시작용량 산출</td></tr>
<tr><td>가이드라인</td><td><b>FDA (2005)</b> MRSD Guidance</td><td><b>EMA</b> FIH Guideline (2007, 2017 개정)</td></tr>
<tr><td>적합한 약물</td><td>독성 기전이 알려진 저분자 약물, 저위험 기전</td><td><b>고위험 약물</b>: 면역 활성화 작용제, 신규 기전, 가파른 용량-반응, 종 특이성이 큰 생물의약품(항체·이중항체·CAR-T 등)</td></tr>
<tr><td>장점</td><td>표준화, 규제 경험 많음, 계산 단순</td><td>사람 타깃 약리를 직접 반영, 종 간 차이 위험을 줄임</td></tr>
<tr><td>한계</td><td>동물에서 타깃 교차반응이 없거나 약리가 다르면 위험을 과소평가함(<b>TGN1412</b>)</td><td>시작용량이 매우 낮아 치료 용량까지 증량 단계가 많음, in vitro→in vivo 외삽·모델 가정에 의존</td></tr>
<tr><td>산출 용량</td><td>상대적으로 높음</td><td>일반적으로 훨씬 낮음</td></tr></table>""",
     ex="""<p><b>TGN1412</b>(2006): 면역 활성화 항체. NOAEL 기준 첫 임상에서 자원자들에게 심각한 사이토카인 폭풍 → 고위험 약은 <b>MABEL</b>로(EMA 2007).</p>
<p class="box"><span class="tag">함정</span>“MABEL이 NOAEL보다 높은 용량을 준다” ✗ → <pk>MABEL이 훨씬 낮음</pk> · NOAEL = FDA 2005 / MABEL = EMA 2007.</p>"""),
]
