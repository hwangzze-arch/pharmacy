# (E) 토끼를 빼는 이유 · 독성시험기준 개정 (슬라이드 43~45)
PAGES = [
dict(title="실험동물 안전성 평가 — 왜 토끼를 빼나 (Rabbit Digestive System)", slide="43·44", img=["s43.jpg", "s44.jpg"],
     sub="Safety assessment of drugs using laboratory animals · rabbit digestion (caecotrophy)",
     kw=["토끼 = 토끼목(Lagomorpha)", "설치목(Rodentia) 아님", "식분(caecotrophy)", "위에 음식 장기 잔류", "경구 흡수 방해"],
     sum="단회투여독성시험에서 비설치류로 <b>토끼를 제외</b>하는 이유: 토끼는 설치류가 아니라 <b>토끼목(Lagomorpha)</b>인데, <b>자기 변(맹장변)을 다시 먹는 식분</b> 습성 때문에 절식시켜도 상당량의 음식이 <b>위에 오래 남아 약물 흡수를 방해</b>해 → 특히 <b>경구투여</b> 시험에서 문제가 돼.",
     lab="슬라이드 내용",
     tr="""<p><b>43 Evaluating the safety of drugs using laboratory animals</b> — 「실험동물을 이용한 의약품의 안전성 평가」(이영순, 서울대 수의대, 2000) + 앞의 단회투여독성시험 세부방법</p>
<p>“… 그리고 비설치류에서는 토끼를 제외하였는데, 사실상 토끼는 Rodentia가 아니고 <b>Lagomorpha(중치목)</b>이기는 하지만, <g>시험물질 투여 전 절식의 과정을 거쳐도 상당량의 섭취된 식물이 위 내에 장기간 존재하므로 실제적으로 약물의 흡수를 방해하기 때문에 특히 시험물질의 경구투여에서는 문제가 되므로 제외</g>시켰다.”</p>
<p><b>44 Rabbit Digestive System</b></p>
<ul><li>먹이 → 위 → 소장 → <b>맹장(Caecum)</b>에서 세균 발효 → 부드러운 변(<b>Caecotrophs, soft faeces</b>)을 밤·아침에 <b>다시 먹음(Re-ingestion)</b></li>
<li>소화 안 되는 큰 섬유 → 딱딱한 변(hard faeces)으로 배출</li></ul>""",
     ex="""<table class="t"><tr><th>왜 토끼는 비설치류 단회투여 시험에서 빠지나</th></tr>
<tr><td>① 분류: 설치목(Rodentia) ✗ → <b>토끼목(Lagomorpha)</b></td></tr>
<tr><td>② 습성: <b>식분(caecotrophy)</b> — 맹장변을 다시 먹음</td></tr>
<tr><td>③ 결과: 절식해도 <b>위에 음식이 오래 남음</b></td></tr>
<tr><td>④ 문제: <b>경구투여</b> 시 약물 흡수 방해 → 결과 해석 어려움</td></tr></table>
<p class="note">논문 원문의 “중치목”은 토끼목(Lagomorpha)의 옛 이름이야.</p>
<p class="box"><span class="tag">기말</span>토끼 제외 이유 = <pk>식분 → 위에 음식 잔류 → 경구 흡수 방해</pk>. “토끼가 설치류라서” ✗. 다만 다음 쪽(45)처럼 2022년 개정으로 <b>토끼도 쓸 수 있게</b> 바뀜.</p>"""),

dict(title="의약품등의 독성시험기준 주요 개정 (2022)", slide="45", img="s45.jpg",
     sub="Major revisions to toxicity testing standards for pharmaceuticals (MFDS, 2022. 3. 2.)",
     kw=["식약처 2022. 3. 2.", "타당한 근거 → 1종 가능", "토끼(비설치류) 사용 가능", "반복투여흡입 = 원칙 랫드"],
     sum="식약처가 2022년 3월 「의약품등의 독성시험기준」을 개정했어. 단회·반복투여독성시험은 원래 <b>2종 이상(설치류 1 + 토끼 제외 비설치류 1)</b>이었는데, <b>타당한 근거가 있으면 1종으로 가능</b>하고 <b>토끼(비설치류)도 사용 가능</b>해졌어. 반복투여흡입은 <b>원칙적으로 랫드</b>(사유 있으면 다른 포유동물).",
     lab="슬라이드 내용",
     tr="""<p><b>식품의약품안전처 보도참고자료</b> (배포 2022. 3. 2.) — 붙임 「의약품등의 독성시험기준」 주요 개정 내용</p>
<table class="t"><tr><th>시험법</th><th>구분</th><th>종전</th><th>개정</th></tr>
<tr><td>단회·반복투여 독성시험</td><td>시험동물 선택</td><td>2종 이상으로 1종은 설치류, 1종은 <b>토끼를 제외한</b> 비설치류</td><td><g>타당한 근거 있는 경우 1종으로 가능하며 토끼(비설치류) 사용 가능</g></td></tr>
<tr><td>반복투여흡입</td><td>시험동물 선택</td><td>마우스, 랫드, 기니픽, 토끼, 개 중 1종 이상</td><td><g>원칙적으로 랫드</g>, 사유가 있는 경우 포유동물 중 선택 가능</td></tr></table>""",
     ex="""<p>앞 쪽(41)의 단회투여독성시험 세부방법은 <b>개정 전(종전)</b> 기준이야. 시험에서 “현재 기준”을 물으면 개정 내용으로 답해야 해.</p>
<table class="t"><tr><th></th><th>종전</th><th>2022 개정</th></tr>
<tr><td>동물 수</td><td>2종 이상</td><td>근거 있으면 <b>1종</b></td></tr>
<tr><td>토끼</td><td>비설치류에서 <b>제외</b></td><td>비설치류로 <b>사용 가능</b></td></tr>
<tr><td>흡입 반복</td><td>5종 중 1종 이상</td><td>원칙 <b>랫드</b></td></tr></table>
<p>개정 취지는 불필요한 동물 사용을 줄이는 방향(13주차 동물실험 대체·감소 흐름)과 맞닿아 있어.</p>
<p class="box"><span class="tag">함정</span>“2022 개정 후에도 토끼는 비설치류로 쓸 수 없다” ✗ / “반복투여흡입은 개를 원칙으로” ✗ → <pk>랫드</pk>.</p>"""),
]
