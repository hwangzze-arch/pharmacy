# (A) 표지 · Q&A 3개 · Chapter 5 · 지난 시간 요약 (슬라이드 1~7)
PAGES = [
dict(title="강의 표지 · 이번 강의 로드맵", src="표지", img="s01.jpg",
     sub="신약개발개론 — 전임상연구 (Non-GLP/GLP preclinical study) · 2026. 12. 02",
     kw=["Q&amp;A 3개", "동물실험 대체법 복습", "탐색적 vs 규제적 · GLP", "CMC · CRO · CDMO", "독성실험의 종류", "FDA 비임상 리뷰 (세마글루타이드)"],
     sum="앞부분은 지난 시간 질문 3개(이눌린·동맥 투여·장벽 우회)와 <b>12·13주차 전임상 내용 복습</b>. 새로 나오는 건 <b>CMC·CRO·CDMO</b>(누가 전임상을 맡나), <b>독성실험의 종류</b>와 <b>단회투여독성시험 세부방법</b>, 그리고 <b>FDA 비임상 리뷰 실제 예시(세마글루타이드)</b>야.",
     lab="표지 내용",
     tr="""<h3>신약개발개론</h3><ul>
<li>전임상연구 (Non-GLP/GLP preclinical study)</li>
<li>Han-Jun Kim (김한준), D.V.M., Ph.D. — Associate Professor, College of Pharmacy, Korea University</li>
<li>2026. 12. 02</li></ul>
<p class="note">마지막 “Questions?”(53)는 내용이 없어 뺐어.</p>""",
     ex="""<table class="t"><tr><th>파트</th><th>슬라이드</th><th>이 노트</th></tr>
<tr><td>Q&amp;A (이눌린 · 동맥 투여 · 장벽 우회)</td><td>2~4</td><td>2~4쪽</td></tr>
<tr><td>Chapter 5 · 지난 시간 요약</td><td>5~7</td><td>5쪽</td></tr>
<tr><td>실험동물 · 동물실험 대체법 (13주차 복습)</td><td>8~18</td><td>6~12쪽</td></tr>
<tr><td>전임상 · 탐색적 vs 규제적 · GLP (12주차 복습)</td><td>19~31</td><td>13~19쪽</td></tr>
<tr><td><b>CMC · CRO · CDMO · 비임상 CRO</b></td><td>32~37</td><td>20~24쪽</td></tr>
<tr><td><b>독성실험의 종류 · 단회투여독성시험</b></td><td>38~45</td><td>25~30쪽</td></tr>
<tr><td><b>유효성 평가 모델 · GLP 해설서 · FDA 비임상 리뷰</b></td><td>46~52</td><td>31~35쪽</td></tr></table>
<p class="box"><span class="tag">기말</span>새 내용 1순위 = <pk>독성실험 종류별 정의</pk>(단회 vs 반복 · 생식발생 · 유전 · 면역 · 발암성 · 국소 · 흡입)와 <pk>단회투여독성시험 조건</pk>(2종 이상 · 설치류 + 토끼 아닌 비설치류 · 관찰 2주).</p>"""),

dict(title="Q&amp;A — 이눌린의 배설과 약물의 재흡수", slide="2", img="s02.jpg",
     sub="Why is inulin neither reabsorbed nor secreted? Does a reabsorbed drug stay forever?",
     kw=["이눌린 = 여과된 만큼 배설", "과당 중합체", "유일한 물질 아님", "재흡수 ≠ 영구 잔류"],
     sum="이눌린은 <b>재흡수·분비가 안 돼서 사구체에서 여과된 만큼 그대로 배설</b>돼 → 그래서 여과율(GFR) 측정에 써. 하지만 그런 물질이 이눌린뿐은 아니고, <b>약물이 재흡수돼도 몸에 영원히 남는 건 아니야</b>(다시 여과되거나 간 대사·담즙으로 제거).",
     lab="슬라이드 내용",
     tr="""<p><b>질문</b>: 이눌린은 왜 재흡수·분비되지 않는가? 다른 물질도 그러한가? 재흡수된 약물은 몸에 영원히 남는가?</p>
<p><b>핵심 개념</b>: 이눌린은 재흡수·분비되지 않아 <g>여과된 만큼 배설</g>됨. 약물 재흡수는 영구 잔류를 뜻하지 않음</p>
<ol><li><b>이눌린의 성질</b>: 과당이 이어진 물질로, 물에 잘 녹고 회수되기 어려움</li>
<li><b>유일한 물질은 아님</b>: 이오헥솔도 측정에 쓰이며, 처리는 물질·운반 장치에 따름</li>
<li><b>재흡수는 되돌아옴</b>: 다시 여과되거나 간 대사·담즙 배출로 제거될 수 있음</li></ol>
<p>✗ 다른 물질이 모두 재흡수·분비되는 것은 아니며, 약물이 재흡수된다고 영원히 남는 것도 아님</p>
<p>→ <y>이눌린은 여과량을 반영하며, 약물 재흡수는 제거 속도를 늦출 수 있지만 제거 자체를 막는 것은 아님</y></p>""",
     ex="""<p>12주차 배설 단원 복습: 신장 기능 지표는 <b>BUN·크레아티닌</b>, 순수 여과율은 <b>이눌린</b>.</p>
<table class="t"><tr><th>질문</th><th>답</th></tr>
<tr><td>이눌린은 왜?</td><td>과당 중합체 → 수용성·운반체 없음 → 재흡수·분비 ✗</td></tr>
<tr><td>다른 물질도?</td><td>이오헥솔(조영제) 등도 여과율 측정에 사용</td></tr>
<tr><td>재흡수된 약은?</td><td>다시 돌다가 재여과·<b>간 대사</b>·<b>담즙 배출</b>로 결국 제거</td></tr></table>
<p class="box"><span class="tag">함정</span><pk>“재흡수 = 영구 잔류” ✗</pk> — 재흡수는 제거를 <b>늦출</b> 뿐. “이눌린은 배설률이 높다” ✗ → <b>여과된 만큼만</b> 배설.</p>"""),

dict(title="Q&amp;A — 동맥 투여는 왜 흔하지 않은가", slide="3", img="s03.jpg",
     sub="Why is intra-arterial administration uncommon?",
     kw=["정맥 F = 100%", "장기 노출↑", "출혈·혈전·혈관 손상", "이점 &gt; 위험일 때 선택"],
     sum="목표 장기로 가는 동맥에 바로 넣으면 처음 지날 때 농도를 높일 수 있어. 하지만 <b>출혈·혈전·혈관 손상 위험</b>과 장비·숙련이 필요해서, <b>장기 노출의 이점이 시술 위험보다 클 때만</b> 선택해. 불가능해서 드문 게 아니야.",
     lab="슬라이드 내용",
     tr="""<p><b>질문</b>: 목표 장기로 가는 동맥에 직접 투여하면 농도를 높일 수 있는데, 동맥주사가 일반적이지 않은 이유는?</p>
<p><b>핵심 개념</b>: 동맥 투여는 실제 사용되지만, <g>장기 노출의 이점이 시술의 위험과 부담보다 클 때 선택</g>함</p>
<ol><li><b>개념을 구분함</b>: 정맥주사의 생체이용률은 원칙적으로 100%임</li>
<li><b>장기 노출을 높임</b>: 처음 통과할 때 높은 농도 노출이 가능하나 전신 복귀도 가능함</li>
<li><b>위험과 부담을 비교함</b>: 출혈·혈전·혈관 손상 위험과 장비·숙련이 필요함</li></ol>
<p>✗ 목표 조직의 농도 감소는 분포·제거의 문제이며, 정맥주사의 생체이용률 자체가 낮아진 것은 아님</p>
<p>→ <y>동맥 투여는 불가능해서 드문 것이 아니며, 효과·안전성·편의성을 함께 고려해 선택하는 방법</y></p>
<p class="note">그림: 간동맥 내 관과 간 혈관의 영상(동물실험 예)</p>""",
     ex="""<table class="t"><tr><th></th><th>정맥(IV)</th><th>동맥(IA)</th></tr>
<tr><td>F</td><td><b>1 (100%)</b></td><td>전신 기준으론 같음</td></tr>
<tr><td>장점</td><td>쉽고 안전</td><td>목표 장기에 <b>첫 통과 고농도</b></td></tr>
<tr><td>단점</td><td>—</td><td>출혈·혈전·혈관 손상, 장비·숙련 필요</td></tr></table>
<p>예: 간암에 간동맥으로 항암제를 넣는 시술처럼, 이득이 확실할 때 쓰여.</p>
<p class="box"><span class="tag">함정</span>“정맥주사의 F가 낮아서 목표 장기 농도가 낮다” ✗ → 목표 조직 농도는 <pk>분포·제거</pk>의 문제. IV는 여전히 F = 1.</p>"""),

dict(title="Q&amp;A — 장벽을 우회하거나 통로를 활용함", slide="4", img="s04.jpg",
     sub="Delivering drugs to eye · testis · brain barriers",
     kw=["눈·정소·뇌 장벽", "직접 투여(유리체·뇌척수액)", "운반 통로 활용", "도달 + 안전성 확인"],
     sum="눈·정소·뇌의 장벽을 넘기려면 약물 성질을 바꾸는 것 말고도, <b>투여 경로를 바꿔 장벽을 우회</b>(유리체·뇌척수액에 직접 투여)하거나 <b>기존 운반 통로를 활용</b>(뇌혈관 장벽의 운반체에 부착)할 수 있어. 다만 표적 깊은 곳까지 가는지와 안전성을 따로 확인해야 해.",
     lab="슬라이드 내용",
     tr="""<p><b>질문</b>: 눈·정소·뇌의 장벽을 표적으로 할 때, 약물 성질 조절 외에 어떤 전달 방법을 활용할 수 있는가?</p>
<p><b>핵심 개념</b>: <g>직접 투여로 장벽을 우회하거나 기존 운반 통로를 활용</g>함. 표적 도달과 안전성을 확인해야 함</p>
<ol><li><b>투여 경로를 바꿈</b>: 눈의 유리체 또는 뇌척수액으로 직접 투여하기도 함</li>
<li><b>운반 통로를 활용함</b>: 뇌혈관 장벽의 통로를 이용할 운반체 부착법을 연구함</li>
<li><b>실제 도달을 확인함</b>: 기관별 장벽 차이와 표적 위치·안전성을 함께 고려함</li></ol>
<p>✗ 뇌척수액 투여나 운반체 부착만으로 뇌 조직 깊은 곳 또는 표적 조직까지의 전달이 보장되는 것은 아님</p>
<p>→ <y>눈·정소·뇌에 같은 방법을 그대로 적용하지 않으며, 기관과 투여 경로에 맞게 전달 방법을 정함</y></p>
<p class="note">그림: 뇌척수액으로 직접 투여하여 장벽을 우회하는 예</p>""",
     ex="""<p>12주차 분포 단원 복습: 혈관 장벽이 특히 촘촘한 곳 <b>3곳 = 뇌·눈·정소(난소)</b>.</p>
<table class="t"><tr><th>전략</th><th>예</th></tr>
<tr><td>① 약물 성질 조절</td><td>지용성·크기 조절 (기존 방법)</td></tr>
<tr><td>② 장벽 <b>우회</b></td><td>유리체 내 주사(눈) · 척수강/뇌척수액 투여(뇌)</td></tr>
<tr><td>③ 통로 <b>활용</b></td><td>뇌혈관 장벽의 운반체·수용체에 붙여 실어 나름</td></tr></table>
<p class="box"><span class="tag">함정</span>“뇌척수액에 넣으면 뇌 전체에 전달이 보장된다” ✗ — <pk>도달·안전성은 따로 확인</pk>, 기관마다 방법이 다름.</p>"""),

dict(title="Chapter 5 · 지난 시간 요약 (PK · 전임상)", slide="5·6·7", img=["s06.jpg", "s07.jpg"],
     sub="Chapter 5. 전임상연구: 독성연구 &amp; 유효성평가 · Summary of the last class",
     kw=["PK = 용량 ↔ 체내 농도", "F = 도달량/투여량 (IV = 1)", "1형 vs 2형 대사", "Non-GLP = 유연한 설계", "Organoid / Organ-on-a-chip"],
     sum="Chapter 5(전임상: 독성연구 &amp; 유효성평가)를 다시 열면서 지난 내용을 두 장으로 정리했어. ① <b>PK(ADME)</b> 핵심 공식·키워드, ② <b>전임상</b> — 탐색적(Discovery) vs 규제적(Development), <b>Non-GLP는 설계가 유연하고 독성 + 유효성 시험</b>을 함께, 그리고 동물실험 대체법.",
     lab="슬라이드 내용",
     tr="""<p><b>5</b> Chapter 5. 전임상연구: 독성연구 &amp; 유효성평가</p>
<p><b>6 신약개발 과정에서 약동학(PK)</b>: 약의 용량과 체내 약물농도의 관계 · 약물에 대한 인체의 효과 · ADME 연구</p>
<ul><li>Absorption: Bioavailability, 흡수 경로에 따라 다름 (IV = 1.0) · <g>생체유용성 = 전신순환에 도달한 약물의 양 / 투여한 약물의 양</g></li>
<li>Distribution: “혈액 내의 약물 농도” / 순환계 + 림프계 / 뇌, 생식기 / 간질액</li>
<li>Metabolism: 간의 1형 대사(산화/환원/가수분해) / 2형 대사(Conjugation)</li>
<li>Excretion: 신장의 기능 / Inulin(이눌린) / Clearance Rate</li></ul>
<p><b>7 전임상연구</b>: 동물연구(ADME 체내동태·약효/약리) · Drug candidate까지 = Drug discovery: <b>탐색적</b> · 이후 = Drug development: <b>규제적</b></p>
<ul><li>Non/GLP vs GLP 연구 · <g>Non GLP study의 특징: 연구 design의 flexibility</g></li>
<li>Non GLP study: <b>Toxicity + Efficacy testing</b> · 동물실험 대체법: Organoid / Organ-on-a-chip</li></ul>""",
     ex="""<table class="t"><tr><th>ADME</th><th>시험에 나올 한 줄</th></tr>
<tr><td>A</td><td>F = 도달량/투여량, <b>IV = 1</b>, 경구 &lt; 1</td></tr>
<tr><td>D</td><td>순환계 + <b>림프계</b>, 장벽(뇌·생식기)</td></tr>
<tr><td>M</td><td>1형 = 산화·환원·가수분해(CYP) / 2형 = <b>포합</b></td></tr>
<tr><td>E</td><td>신장 · <b>이눌린</b> = 순수 여과율</td></tr></table>
<p class="box"><span class="tag">기말</span><pk>Non-GLP = 설계 유연(flexibility) + 독성·유효성 시험</pk>, 탐색적 = Discovery(후보 전) / 규제적 = Development(후보 후).</p>"""),
]
