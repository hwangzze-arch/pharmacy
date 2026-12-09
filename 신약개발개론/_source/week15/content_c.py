# (C) Chapter 6 · 지난 시간 요약 · FDA 가이드라인 · NOAEL (슬라이드 10~15)
PAGES = [
dict(title="Chapter 6 · GLP to Clinic · 지난 시간 요약", slide="10·11", img="s11.jpg",
     sub="Chapter 6. GLP to Clinic · Summary of the last class",
     kw=["Non-GLP = flexibility", "Organoid vs Organ-on-a-chip", "GLP study", "CMC/CRO/CDMO", "독성실험 종류", "토끼 경구 제외"],
     sum="Chapter 6 <b>GLP to Clinic</b> = GLP 전임상 결과를 <b>임상(사람)</b>으로 넘기는 단계. 지난 시간 요약: Non-GLP의 유연성, 동물실험 대체법, GLP study, <b>CMC/CRO/CDMO</b>, <b>독성실험 종류 8가지</b>, 단회투여독성시험 세부방법, <b>토끼를 경구 투여 실험에 쓰지 않는 이유</b>, FDA non-clinical review.",
     lab="슬라이드 내용",
     tr="""<p><b>10</b> Chapter 6. GLP to Clinic</p>
<p><b>11 Summary of the Last class — 전임상연구</b></p>
<ul><li>Non GLP study의 특징: 연구 design의 <g>flexibility</g></li>
<li>동물실험 대체법: Organoid vs Organ-on-a-chip</li>
<li>GLP study의 특징 · <b>CMC/CRO/CDMO</b></li>
<li>독성실험의 종류: 단회투여, 반복투여, 생식/발생 독성, 유전 독성, 면역 독성, 발암성, 국소 독성, 흡입 독성 실험</li>
<li>단회투여독성시험 세부방법 · <g>토끼가 경구투여 실험 시 사용되지 않는 이유</g> · FDA non-clinical review</li></ul>""",
     ex="""<p>이 요약 목록이 거의 그대로 족보 출제 목록과 겹쳐: <b>독성실험 5가지 서술</b>, <b>토끼 제외 이유</b>, <b>CMC vs CDMO</b>.</p>
<p class="box"><span class="tag">기말</span>14주차 범위 1순위 = <pk>독성실험 종류 · 단회투여 조건 · 토끼</pk>.</p>"""),

dict(title="전임상시험을 통한 임상용량 도출 — FDA 가이드라인 · MRSD 5단계", slide="12·13", img=["s12.jpg", "s13.jpg"],
     sub="FDA guidance: estimating the maximum recommended starting dose (MRSD)",
     kw=["MRSD", "First-in-human dose", "NOAEL · HED · Safety factor", "5단계", "MABEL"],
     sum="FDA는 동물실험 결과로 <b>사람 첫 임상의 최대추천초기용량(MRSD)</b>을 구하는 가이드라인을 냈어. 5단계: <b>① 동물 NOAEL 결정 → ② HED로 환산 → ③ 가장 적절한 종의 HED 선택 → ④ 안전계수로 나눔 → ⑤ MRSD</b> (필요하면 약리 활성 용량 기준으로 더 낮춤).",
     lab="슬라이드 내용",
     tr="""<p><b>12</b> 미국 FDA는 동물실험의 결과를 기초로 사람대상의 임상시험 시작 전에 <g>최대추천초기용량(maximum recommended starting dose, MRSD)</g>을 유도하는 과정과 방법에 대한 가이드라인을 제시함</p>
<ol><li>초기용량에 대한 논의를 위한 일관된 용어(<b>NOAEL, HED, Safety factor</b> 등) 확립</li>
<li>인간등가용량(human equivalent dose, <b>HED</b>)을 산출하기 위한 공통된 전환계수를 제시</li>
<li>건강한 성인자원자의 MRSD 선택을 위한 전략을 수립</li></ol>
<p class="note">그림: Step 1 Determine NOAEL → Step 2 Convert NOAEL to HED → Step 3 Select HED from most appropriate species → Step 4 Divide HED by Safety Factor → MRSD (Consider lowering dose based on PAD) · MABEL–치료범위–NOAEL 그래프</p>
<p><b>13</b> 비임상 동물실험 연구자료를 근거로 사람에 투여될 용량을 측정(<b>First-in human dose</b>) · 개시투여용량 설정과 약동학을 예측 · 동물실험에서 나오지 않았더라도 <g>인체에서 나타날 수 있는 예측 불가한 면까지 고려</g>하여 초기용량 조절이 중요</p>
<p>1단계 NOAEL(mg/kg) → (동물 NOAEL에서 mg/kg 기준 인간등가로 추정하는 것이 적당한가? yes → HED = NOAEL / no → 체표면을 근거로 HED 전환) → 3단계 가장 적절한 동물종의 HED 선택 → 4단계 안전계수로 나눔 → 5단계 MRSD (다양한 요인으로 더 낮출지 고려)</p>""",
     ex="""<table class="t"><tr><th>약어</th><th>풀네임</th><th>뜻</th></tr>
<tr><td><b>NOAEL</b></td><td>No Observed Adverse Effect Level</td><td>유해 반응이 없는 최고 용량(동물)</td></tr>
<tr><td><b>HED</b></td><td>Human Equivalent Dose</td><td>사람 기준으로 환산한 용량</td></tr>
<tr><td><b>MRSD</b></td><td>Maximum Recommended Starting Dose</td><td>첫 임상 최대추천초기용량</td></tr>
<tr><td><b>MABEL</b></td><td>Minimal Anticipated Biological Effect Level</td><td>효과추정최소용량</td></tr></table>
<p class="box"><span class="tag">기말</span>5단계 순서 맞히기 · 풀네임 단답 대비: <pk>NOAEL → HED → 종 선택 → ÷ 안전계수 → MRSD</pk>.</p>"""),

dict(title="NOAEL — 최대무독성용량", slide="14·15", img=["s14.jpg", "s15.jpg"],
     sub="No Observed Adverse Effect Level · toxicity dose–response",
     kw=["MRSD 결정의 첫 단계", "대조군 대비 유의한 부작용 ✗", "독성 3형태", "NOAEL ≈ 역치", "LD50 · TD50"],
     sum="<b>NOAEL</b> = <b>대조군과 비교해 생물학적으로 현저한 부작용의 증가를 일으키지 않는 최고 용량</b>. MRSD 결정의 <b>첫 단계</b>. 판단할 독성은 세 형태 — ① 명백한 독성(임상 증상·육안·미세 손상) ② 독성의 대리표지자(예: 혈청 간효소치) ③ 비정상적인 약동학적 효과.",
     lab="슬라이드 내용",
     tr="""<p><b>14 최대무독성용량(No Adverse Effect Dose Level, NOAEL)</b></p>
<ul><li><g>최대추천초기용량(MRSD) 결정의 첫 단계</g> — 동물 데이터를 평가하고 NOAEL을 설정</li>
<li>NOAEL 방법: 시작용량을 선택하는 데 있어서 <g>대조군과 비교하여 생물학적으로 현저한 부작용의 증가를 유발해내지 않는 최고용량</g></li>
<li>NOAEL 결정에 있어 비임상 독성시험에서 연구해야 할 중요한 세 가지 형태
  <ol><li><b>명백한 독성</b>(예: 임상적 증상, 거시적, 육안으로 보이는 상처, 미세한 손상)</li>
  <li><b>독성의 대리표지자</b>(예: 혈청간효소치)</li>
  <li><b>비정상적인 약동학적 효과</b></li></ol></li></ul>
<p class="note">그림(14): 개체 → 시험 수준 → 사람 위해성 평가 단계(주목할 소견인가 · 시험물질 관련인가 · 비임상 종에서 유해한가 · 사람에서 유해한가)</p>
<p><b>15</b> NOAEL ≈ Threshold Level(독성이 나타나지 않는 최고 노출) · 독성 용량-반응 곡선: <b>LD50</b> = 50%가 죽는 용량, <b>TD50</b> = 50%에서 독성이 나타나는 용량 · True NOEL · True NOAEL · True LOAEL과 실제 측정값의 차이</p>""",
     ex="""<table class="t"><tr><th>용어</th><th>뜻</th></tr>
<tr><td>NOEL</td><td>아무 영향(effect)도 없는 최고 용량</td></tr>
<tr><td><b>NOAEL</b></td><td><b>유해한(adverse)</b> 영향이 없는 최고 용량</td></tr>
<tr><td>LOAEL</td><td>유해 영향이 처음 나타나는 최저 용량</td></tr></table>
<p>측정 용량은 띄엄띄엄이라 “측정 NOAEL”은 진짜 NOAEL보다 낮게 잡혀 — 그래서 보수적이야.</p>
<p>14주차 세마글루타이드: 생쥐는 모든 투여군에서 C세포 소견 → <b>NOAEL 설정 불가</b>(가장 낮은 용량도 유해).</p>
<p class="box"><span class="tag">기말</span>NOAEL의 세 형태 = <pk>명백한 독성 · 대리표지자(혈청 간효소) · 비정상 약동학</pk>.</p>"""),
]
