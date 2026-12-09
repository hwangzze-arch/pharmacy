# (E) 계산 예제 1·2 · 종간 ADME 차이 (슬라이드 21~25)
PAGES = [
dict(title="Example 1 — 생쥐 · 개 NOAEL로 HED와 MRSD 구하기", slide="21", img="s21.jpg",
     sub="Mouse NOAEL 12.3 mg/kg, dog NOAEL 3 mg/kg → HED and MRSD",
     kw=["HED 생쥐 = 1.0", "HED 개 = 1.62", "작은 HED = 생쥐", "MRSD = 0.1 mg/kg"],
     sum="생쥐 NOAEL 12.3 mg/kg, 개 NOAEL 3 mg/kg. HED 생쥐 = 12.3 × 3/37 ≈ <b>1.0 mg/kg</b>, 개 = 3 × 20/37 ≈ <b>1.62 mg/kg</b> → 가장 작은 HED = <b>생쥐 1.0</b> → MRSD = 1.0 ÷ 10 = <b>0.1 mg/kg</b> (60 kg 성인 = <b>6 mg</b>).",
     lab="슬라이드 문제",
     tr="""<p><b>Example 1</b>: 만약 mouse에서의 NOAEL: 12.3 mg/kg, Dog에서의 NOAEL: 3 mg/kg 일 때 HED 값과 MRSD 값은?</p>
<ul><li>HED(mg/kg) from mouse =</li><li>HED(mg/kg) from Dog =</li><li>MRSD =</li></ul>
<p class="note">슬라이드는 빈칸(수업 중 풀이). 아래 풀이는 슬라이드 20·26의 공식으로 계산한 거야.</p>""",
     ex="""<table class="t"><tr><th>단계</th><th>계산</th><th>값</th></tr>
<tr><td>HED 생쥐</td><td>12.3 × 3 / 37</td><td><b>≈ 1.0 mg/kg</b></td></tr>
<tr><td>HED 개</td><td>3 × 20 / 37</td><td><b>≈ 1.62 mg/kg</b></td></tr>
<tr><td>종 선택</td><td>가장 작은 HED</td><td><b>생쥐</b></td></tr>
<tr><td>MRSD</td><td>1.0 ÷ 10</td><td><b>0.1 mg/kg</b></td></tr>
<tr><td>(60 kg 성인)</td><td>0.1 × 60</td><td>6 mg</td></tr></table>
<p>주의: NOAEL 숫자는 개(3)가 더 작지만, <b>HED로 바꾸면 생쥐가 더 작아</b>. 그래서 반드시 환산 후 비교.</p>
<p class="box"><span class="tag">계산</span>족보 서술형 그대로의 유형. <pk>환산 → 최소 HED → ÷ 10</pk> 세 줄을 꼭 써.</p>"""),

dict(title="Example 2 — 알트레노제스트 반복투여 독성 (랫드 · 개)", slide="22·23", img=["s22.jpg", "s23.jpg"],
     sub="Repeated-dose toxicity of altrenogest: rat NOAEL 4.3 · dog NOAEL 0.04 mg/kg/day",
     kw=["글에서 NOAEL 찾기", "랫드 4.3 → HED 0.697", "개 0.04 → HED 0.0216", "작은 HED = 개"],
     sum="논문 문단에서 NOAEL을 찾아 계산하는 예제. <b>랫드 1년 시험 NOAEL 4.3</b>, <b>개 1년 시험 NOAEL 0.04 mg/kg/day</b>. HED 랫드 = 4.3 × 6/37 = <b>0.6973</b>, 개 = 0.04 × 20/37 = <b>0.0216 mg/kg</b> → 가장 작은 HED = <b>개</b> → MRSD = 0.0216 ÷ 10 ≈ <b>0.00216 mg/kg</b>.",
     lab="슬라이드 내용",
     tr="""<p><b>Repeated dose toxicity</b> — 알트레노제스트(altrenogest) 경구 반복투여 독성시험</p>
<ul><li><b>랫드</b>: 2개월 시험(0, 0.5, 2 mg/kg/day) → NOAEL 0.5 · 13주 시험(사료 0, 1, 10, 100 mg/kg) → NOAEL 0.06 · <g>1년 시험(사료 0, 2, 10, 50 mg/kg) → NOAEL 4.3 mg/kg bw/day</g></li>
<li><b>개</b>: <g>1년 시험(0, 0.04, 0.2, 1 mg/kg/day) → NOAEL 0.04 mg/kg bw/day</g></li>
<li>약리 활성과 직접 관련된 효과(호르몬 의존 장기의 무게 감소·조직병리) → 전체 경구 <b>LOAEL 0.04 mg/kg bw/day</b></li></ul>
<p><b>23 풀이</b>: HED from Rat = 4.3 mg/kg × 6 / 37 = <b>0.6973 mg/kg</b> · HED from Dog = 0.04 mg/kg × 20 / 37 = <b>0.0216 mg/kg</b></p>""",
     ex="""<table class="t"><tr><th>단계</th><th>계산</th><th>값</th></tr>
<tr><td>HED 랫드</td><td>4.3 × 6 / 37</td><td>0.6973 mg/kg</td></tr>
<tr><td>HED 개</td><td>0.04 × 20 / 37</td><td><b>0.0216 mg/kg</b></td></tr>
<tr><td>MRSD</td><td>0.0216 ÷ 10</td><td><b>≈ 0.0022 mg/kg</b> (60 kg ≈ 0.13 mg)</td></tr></table>
<p class="note">슬라이드는 HED까지만 풀었어. MRSD는 26의 안전계수(10)를 적용한 값. 랫드는 13주 시험의 NOAEL(0.06)이 더 낮지만 슬라이드는 1년 시험 값 4.3을 썼어.</p>
<p class="box"><span class="tag">계산</span>문단에서 <pk>종 · 시험 기간 · NOAEL 값</pk>을 골라내는 연습. 단위 mg/kg bw/day.</p>"""),

dict(title="종간의 ADME 차이와 HED", slide="24·25", img=["s24.jpg", "s25.jpg"],
     sub="Species differences in ADME: drug interaction · prodrug activation",
     kw=["가장 작은 HED의 예외", "일주기(주행성 vs 야행성)", "약물상호작용 AUC 차이", "프로드럭 활성화 차이"],
     sum="종마다 ADME가 달라서 가장 작은 HED를 그대로 쓰지 못할 수 있어. 예: 아토르바스타틴 + 사이클로스포린 상호작용 시 AUC 증가가 <b>랫드 9.8배 · 개 31배 · 사람 8.7배</b>로 다름, 소포스부비르(프로드럭)의 간 활성형 농도도 종마다 크게 다름(사람·개 높음, 랫드·햄스터 낮음).",
     lab="슬라이드 내용",
     tr="""<p><b>24 종간의 ADME 차이와 HED</b> — (17 최적 동물종 선택 슬라이드 재게시)</p>
<ul><li>CK1 억제 효과: <b>주행성(Diurnal)</b> 원숭이 vs <b>야행성(Nocturnal)</b> 생쥐 · 사람 PER2 발현(High/Low)에 따라 다름</li>
<li>Species differences in the drug-drug interaction(DDI) between <b>Atorvastatin(ATV) and Cyclosporine(CsA)</b>: AUC ×9.8(Rat) · ×31(Dog) · ×8.7(Human)</li></ul>
<p><b>25 종간의 ADME 차이</b></p>
<ul><li>Species differences in liver accumulation and metabolism of nucleotide prodrug — <b>Sofosbuvir</b> → 약리활성 삼인산(triphosphate)</li>
<li>사람 등가용량에서 간 삼인산 농도: Human · Dog · PXB Mouse(사람 간 이식 생쥐) 높음 / Cyno · Hamster · Rat · FVB Mouse 낮음</li></ul>""",
     ex="""<p>17쪽 예외 ①(종간 ADME 차이)의 실제 사례야.</p>
<ul><li>개는 상호작용이 사람보다 훨씬 과장(31배 vs 8.7배)</li>
<li>프로드럭은 활성화 효소가 종마다 달라 랫드에선 거의 활성형이 안 생김 → 랫드 결과로 사람 독성을 과소평가</li>
<li>PXB 생쥐(사람 간세포를 가진 생쥐) = 13주차 <b>휴머나이즈드</b> 개념과 같은 발상</li></ul>
<p class="box"><span class="tag">기말</span>가장 작은 HED를 안 쓰는 이유 = <pk>종간 ADME 차이 · 사람 독성을 더 잘 보여주는 종</pk>.</p>"""),
]
