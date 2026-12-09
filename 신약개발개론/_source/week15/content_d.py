# (D) HED · 최적 동물종 · BSA · Km (슬라이드 16~20)
KM = """<table class="t"><tr><th>종</th><th>체중(kg)</th><th>BSA(m²)</th><th><b>Km</b></th><th>동물 용량 ÷</th><th>동물 용량 ×</th></tr>
<tr><td><b>사람</b></td><td>60</td><td>1.62</td><td><b>37</b></td><td>–</td><td>–</td></tr>
<tr><td>생쥐</td><td>0.02</td><td>0.007</td><td><b>3</b></td><td>12.3</td><td>0.081</td></tr>
<tr><td>랫드</td><td>0.15</td><td>0.025</td><td><b>6</b></td><td>6.2</td><td>0.162</td></tr>
<tr><td>토끼</td><td>1.8</td><td>0.15</td><td><b>12</b></td><td>3.1</td><td>0.324</td></tr>
<tr><td>개</td><td>10</td><td>0.50</td><td><b>20</b></td><td>1.8</td><td>0.541</td></tr>
<tr><td>원숭이(rhesus)</td><td>3</td><td>0.25</td><td><b>12</b></td><td>3.1</td><td>0.324</td></tr></table>"""

PAGES = [
dict(title="HED — 인간등가용량 · 체표면 환산표", slide="16", img="s16.jpg", style=["--toph:185pt", "--fs:9pt"],
     sub="Human Equivalent Dose: body-surface-area conversion",
     kw=["mg/kg → mg/kg HED", "체표면 상수(Km)로 환산", "사람 60 kg 가정", "Km 사람 37"],
     sum="<b>HED</b> = 동물 mg/kg 용량을 <b>체표면적 기준</b>으로 사람 mg/kg 용량으로 바꾼 값. 사람 체중은 <b>60 kg</b>으로 가정. 표의 <b>“동물 용량 ÷” 값으로 나누거나 “×” 값을 곱하면</b> HED — 예: 개 NOAEL 15 mg/kg ÷ 1.8 ≈ <b>8 mg/kg</b>.",
     lab="슬라이드 내용",
     tr="""<p><b>인간등가용량(Human Equivalent Dose, HED)</b></p>
<ul><li>체표면에 근거한 전환: <g>mg/kg의 동물용량을 mg/kg의 HED로 전환</g></li>
<li>→ 동물 NOAEL을 체표면 상수로 나누어 사람 NOAEL로 전환</li>
<li>HED에 계산되는 체중은 <g>60 kg 성인으로 가정</g>함</li></ul>
""" + KM + """
<p><b>예</b>: 개 15 mg/kg ÷ 1.8 ≈ 8 mg/kg · 랫드 50 mg/kg ÷ 6.2 ≈ 8 mg/kg · 원숭이 50 mg/kg ÷ 3.1 ≈ 16 mg/kg</p>
<p class="note">표의 일부(햄스터·페럿·기니픽·마모셋·다람쥐원숭이·개코원숭이·마이크로/미니 피그)는 생략 — FDA draft guideline 수치</p>""",
     ex="""<p>“÷” 값의 정체 = <b>사람 Km ÷ 동물 Km</b>. 예: 랫드 37 ÷ 6 = 6.2, 개 37 ÷ 20 = 1.85 ≈ 1.8.</p>
<p>그래서 결국 <b>HED = 동물 용량 × 동물 Km / 37</b> 하나만 외우면 돼(20쪽).</p>
<p class="box"><span class="tag">계산</span>교수님: “<b>Km 값은 시험에서 드릴 예정</b>” → 공식만 외우기. 참고 Km: <pk>사람 37 · 생쥐 3 · 랫드 6 · 토끼 12 · 원숭이 12 · 개 20</pk>.</p>"""),

dict(title="최적 동물종 선택 — 가장 작은 HED", slide="17", img="s17.jpg",
     sub="Selecting the most appropriate species",
     kw=["가장 민감한 종", "= 가장 작은 HED", "예외 ① 종간 ADME 차이", "예외 ② 사람 독성을 더 잘 보여주는 종"],
     sum="여러 종의 HED 중 MRSD를 구할 종은 보통 <b>가장 민감한 종 = 가장 작은 HED를 가진 종</b>. 다만 ① 동물종 사이에 <b>ADME 차이</b>가 있거나 ② 특정 동물 모델이 <b>사람 독성을 더 잘 보여준다</b>는 근거가 있으면(예: 원숭이에서 독성 O, 쥐에서 X) 가장 작은 HED를 고르지 않을 수 있어.",
     lab="슬라이드 내용",
     tr="""<p><b>최적 동물종 선택</b></p>
<ul><li>HED 값들에서 MRSD를 도출하기 위한 가장 적절한 동물종은 일반적으로 <g>가장 민감한 종, 즉 가장 작은 HED를 가진 동물종</g>임</li>
<li>다만, 아래의 경우, 가장 작은 HED를 가진 동물종을 선택하지 않을 수 있음
  <ol><li>동물종 사이에 치료의 흡수, 분배, 대사, 배설(<b>ADME</b>)의 차이가 있는 경우</li>
  <li>기존에 보고된 다양한 연구에서 특정한 동물모델이 사람의 독성을 더 잘 보여줄 수 있는 경우(예: 원숭이에서 독성 O, 쥐에서 X)</li></ol></li></ul>
<p class="note">아래 환산표(Km)는 16과 같아 — 앞 쪽 표 참고.</p>""",
     ex="""<p>8번 Q&amp;A와 같은 내용: 근거가 없으면 <b>가장 낮은 환산값</b>(가장 안전한 쪽)에서 출발.</p>
<p>예: 생쥐 HED 1.0, 개 HED 1.6 mg/kg → 기본 선택 = <b>생쥐(1.0)</b>.</p>
<p class="box"><span class="tag">함정</span>“가장 큰 HED를 고른다” ✗ · “NOAEL 숫자가 가장 작은 종” ✗ → 비교는 반드시 <pk>HED로 환산한 뒤</pk>.</p>"""),

dict(title="HED와 체표면적(BSA) — 지수 방법 · BSA 공식", slide="18·19", img=["s18.jpg", "s19.jpg"],
     sub="Body surface area scaling: exponent 0.67 · Du Bois formula",
     kw=["체표면적으로 정규화(mg/m²)", "Freireich 1966", "지수 0.67", "(1 − 0.67) = 0.33", "BSA 공식"],
     sum="전신 투여 약의 독성은 <b>체표면적(mg/m²)으로 맞추면 종간에 잘 맞는다</b>고 가정해(Freireich 1966). 대사율 차이를 반영하려고 <b>체표면적 지수 0.67</b>을 써서 <b>HED = 동물 NOAEL × (동물 체중 / 사람 체중)<sup>0.33</sup></b>. 예: 랫드 10 mg/kg → 10 × (0.15/60)<sup>0.33</sup> ≈ <b>1.38 mg/kg</b>.",
     lab="슬라이드 내용",
     tr="""<p><b>18</b></p>
<ul><li>Toxic endpoints for therapeutics administered systemically to animals are usually <g>assumed to scale well between species when doses are normalized to body surface area</g> (i.e., mg/m²) — 전신 투여 약의 독성 종말점은 체표면적으로 정규화하면 종간에 잘 맞는다고 가정</li>
<li>근거: Freireich et al. (1966), Schein et al. (1970)</li>
<li>The dose by factor method applies an <g>exponent for body surface area (0.67)</g>, which account for difference in metabolic rate — 대사율 차이를 반영하는 체표면적 지수 0.67</li>
<li><b>BSA</b> = Du Bois formula (m²) = 체중(kg)<sup>0.425</sup> × 키(cm)<sup>0.7</sup></li>
<li><b>HED (mg/kg) = Animal NOAEL (mg/kg) × (Weight animal / Weight human)<sup>(1−0.67)</sup></b></li>
<li>Ex) 랫드 NOAEL 10 mg/kg × (0.15 kg / 60 kg)<sup>0.33</sup> = 10 × (0.0025)<sup>0.33</sup> = <b>1.3845 mg/kg</b></li></ul>
<p><b>19 BSA</b> = 체중(kg)<sup>0.425</sup> × 키(cm)<sup>0.7</sup> = √(체중(kg) × 키(cm) / 3600) · 지방·근육·수분 비율과 약의 지용성에 따라 분포가 달라짐 · 소아는 나이에 따라 신체 부위별 체표면 비율이 다름</p>""",
     ex="""<p>왜 체중(mg/kg)이 아니라 체표면적? 작은 동물일수록 <b>대사가 빨라</b> 같은 mg/kg를 견뎌 → mg/kg 그대로 사람에 쓰면 <b>과량</b>이 돼.</p>
<p>지수 방법(1.38)과 Km 방법(10 × 6/37 = 1.62)은 조금 다르지만 같은 원리야. 시험에선 <b>Km 방법</b>이 계산하기 쉬워.</p>
<p class="note">BSA 식은 두 가지가 섞여 있어: Du Bois(0.007184 × 체중<sup>0.425</sup> × 키<sup>0.725</sup>)와 Mosteller(√(체중×키/3600)). 슬라이드는 상수를 뺀 형태.</p>
<p class="box"><span class="tag">기말</span><pk>지수 0.67 → 체중비의 0.33제곱</pk> · 사람 체중 60 kg.</p>"""),

dict(title="HED 공식 (Km 방법) — 시험용 공식", slide="20", img="s20.jpg",
     sub="HED = animal dose × (animal Km / human Km)",
     kw=["Km = 체중 / BSA", "사람 Km = 37", "생쥐 Km = 3", "HED = 동물 용량 × 동물 Km / 37"],
     sum="<b>HED (mg/kg) = 동물 용량 (mg/kg) × 동물 Km / 사람 Km</b>. Km = 체중 ÷ 체표면적(kg/m²) — 사람 60/1.62 = 37.04 → <b>37</b>, 생쥐 0.02/0.007 = 2.86 → <b>3</b>. 예: 생쥐 NOAEL 12.3 mg/kg → 12.3 × 3/37 = <b>1 mg/kg</b>.",
     lab="슬라이드 내용",
     tr="""<p><b>HED (mg/kg) = Animal dose (mg/kg) × Animal Km (mg/m²) / Human Km (mg/m²)</b></p>
<ul><li>Ex) mouse에서 NOAEL 값이 12.3 mg/kg이 나왔다면,
  <ul><li>사람의 Km = 60 kg / 1.62 (m²) = 37.037 → 반올림 <b>37</b></li>
  <li>Mouse Km = 0.02 kg / 0.007 (m²) = 2.857 → 반올림 <b>3</b></li></ul></li>
<li>HED = mouse에서의 NOAEL 값 (12.3 mg/kg) × Mouse Km (3 kg/m²) / Human Km (37 kg/m²) = <g>1 mg/kg</g></li></ul>""",
     ex="""<p><b>계산 순서 (시험 답안 쓰는 법)</b></p>
<ol><li>각 종 HED = NOAEL × 동물 Km / 37</li>
<li>가장 작은 HED 선택(근거 있으면 예외)</li>
<li>MRSD = 선택한 HED ÷ 10 (mg/kg)</li>
<li>필요하면 × 60 kg → mg 단위</li></ol>
<p>12.3 × 3 = 36.9 → ÷ 37 ≈ 0.997 ≈ <b>1</b>. 12.3이 “생쥐 ÷ 값(12.3)”과 같아서 딱 1이 나오게 만든 예제야.</p>
<p class="box"><span class="tag">계산</span><pk>HED = NOAEL × Km(동물) / Km(사람 37)</pk> — Km는 체중 ÷ 체표면적.</p>"""),
]
