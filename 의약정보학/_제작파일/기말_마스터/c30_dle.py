# -*- coding: utf-8 -*-
IMG = lambda n, h=150: f'<img src="img/dle-{n:02d}.jpg" style="width:100%;max-height:{h}px;object-fit:contain;border-radius:5px;border:1px solid #e3e6ef">'
C = dict(cls="c3", ch="3장")

P = [
 dict(t="s", **C, pt="DLE ①", title="DLE 개요 — 왜 평가하나 · 12단계 한눈에", sl="Slides 1–7 · 11/24 녹취", g="g3",
  sum="논문은 너무 많고 시간은 적다 → 학술지 읽기는 ==Efficient · Relevant · Practical · Painless==여야 한다. 그래서 12단계 문헌 평가 능력을 기른다. "
      "교수님: \"AI 요약을 쓰더라도 비평적(critical)으로 보지 않으면 저자 주장만 받아들이게 된다.\"",
  cols=[
   [("y", "2.1 DLE overview (Slide 6)", """<p>So many articles, so little time… Journal reading should be</p>
<ol type="a"><li><b>Efficient</b> (효율적)</li><li><b>Relevant</b> (관련 있는)</li><li>Practical (실용적)</li><li>Painless (고통 없는)</li></ol><p>→ Therefore, we need to develop literature evaluation skills.</p>"""),
    ("b", "🎙 11/24 교수님", """<ul><li>요즘 논문이 너무 많아졌고(AI 영향도) 시간은 한정 → 효율적으로 필요한 것만 뽑기</li><li>임상에선 <b>내 환자에게 적용할 수 있는</b> 실용성이 중요</li>
<li>AI를 쓰더라도 "내가 알고 컨트롤하는 사람"이어야 함</li><li>읽기에는 ① 그 분야 배경 지식 ② 통계 지식이 필요</li></ul>""")],
   [("y", "12 steps for developing DLE skills (Slide 7)", """<table class="t"><tr><td>1)</td><td>Find relevant articles</td></tr><tr><td>2)</td><td>Classify the article</td></tr>
<tr><td>3)</td><td>Evaluate <b>overall quality</b> of the article</td></tr><tr><td>4)</td><td>Evaluate the <b>introduction</b> section</td></tr>
<tr><td>5)</td><td>Evaluate the <b>method</b> section – the study design</td></tr><tr><td>6)</td><td>Evaluate the method section – statistics</td></tr>
<tr><td>7)</td><td>Review the <b>results</b></td></tr><tr><td>8)</td><td>Identify the <b>bias</b></td></tr><tr><td>9)</td><td>Evaluate author's conclusions</td></tr>
<tr><td>10)</td><td><b>Validity</b> of the study</td></tr><tr><td>11)</td><td>References</td></tr><tr><td>12)</td><td>Memory or trash?</td></tr></table>""")],
   [("g", "외우는 법", """<p>찾고(1) → 분류하고(2) → 전체 질(3) → 서론(4) → 방법-설계(5) → 방법-통계(6) → 결과(7) → 비뚤림(8) → 저자 결론(9) → 타당성(10) → 참고문헌(11) → 기억할까 버릴까(12)</p>
<p>= 논문을 <b>앞에서부터 순서대로</b> 읽으며 평가하고, 마지막에 종합 판단</p>"""),
    ("p", "⚠ 함정", """<ul><li>3단계는 introduction이 아니라 <b>overall quality</b>(저널·제목·저자·기관·초록)</li><li>방법은 <b>설계(5)</b>와 <b>통계(6)</b> 두 단계로 나뉨</li><li>비뚤림(8)은 결과(7) 다음</li></ul>"""),
    ("v", "🧠 한 줄", "<b>논문 읽기 = Efficient·Relevant·Practical·Painless + 12단계로 앞에서부터 비판적으로</b>")]]),
 dict(t="s", **C, pt="DLE ②", title="Step 1–2 — 논문 찾기·분류 · 논문의 구성(a~k)", sl="Slides 8–11 · 11/24 녹취", g="g3",
  sum="문헌 평가는 보통 ==primary research articles==(1차 연구 논문, 원저)를 대상으로 한다. 논문 구성: Title · Authors · ==Abstract== · Introduction · Methods · "
      "Results(++Demographics++ · Primary & secondary ++outcomes++ · Statistical significance) · Discussion(Where this research fits in · ++Limitations++) · Conclusion · References · Acknowledgement & sponsors.",
  cols=[
   [("", "Step 1·2 (Slides 8–9)", """<p>1) Find relevant articles — PubMed·Embase 등에서 찾고 EndNote로 정리 (지난 과제)</p><p>2) Classify — primary · secondary · tertiary 중 어디?</p>
<p>Literature evaluation is usually of <b>primary research articles</b>.</p>
<p style="font-size:.9em">🎙 12/11: DLE 과제는 리뷰 말고 <b>original article(원저)</b>로 평가하라.</p>"""),
    ("b", "🎙 임상 논문은 무엇이 다른가 (11/24)", """<ul><li>사람 대상 → <b>연구 윤리</b>가 가장 중요 (해를 주지 않는다)</li><li>저자 <b>소속</b> 공개 → 제약회사 소속이면 COI</li>
<li>설계는 연구 전에 완벽히 끝나 있어야 하고 <b>ClinicalTrials.gov</b>에 사전 등록 → 중간에 바꾸면 윤리 위반</li></ul>""")],
   [("y", "Parts of the published article (Slides 10–11)", """<table class="t"><tr><td>a. Title</td><td>g. Results — <b>Demographics</b> · Primary &amp; secondary <b>outcomes</b> · Statistical significance</td></tr>
<tr><td>b. Authors</td><td>h. Discussion — Where this research fits in · <b>Limitations</b></td></tr>
<tr><td>c. <b>Abstract</b></td><td>i. Conclusion</td></tr><tr><td>d. Introduction</td><td>j. References</td></tr>
<tr><td>e. Methods</td><td>k. Acknowledgement &amp; sponsors</td></tr></table>"""),
    ("", "각 부분이 하는 일 (11/24)", """<ul><li><b>Methods·Results</b> = 객관적 내용 / <b>Discussion</b> = 저자가 의미를 <b>설득</b>하는 부분(가장 어려움)</li>
<li>Results의 <b>Table 1 = baseline characteristics</b>(기저 특성) — 두 군이 비슷한지 보여 줌</li>
<li>Acknowledgement·sponsor = <b>COI</b> 확인 (주식 보유, 약 공급만 받고 개입 X 등을 투명하게 공개)</li></ul>""")],
   [("g", "Discussion의 뼈대 (12/11)", """<ol><li>첫 단락 = <b>결과 요약</b></li><li>왜 이런 결과인지 해석 — 뇌피셜 X, in vitro·animal study 등 <b>근거</b>로</li><li>장점과 단점(한계)</li><li>어떻게 활용될 수 있나</li></ol>"""),
    ("p", "⚠ 함정", """<ul><li>Limitations는 Results가 아니라 <b>Discussion</b> 항목</li><li>Demographics는 <b>Results</b>(Table 1)</li><li>Discussion에는 보통 표를 쓰지 않음 (서술로 설득)</li><li>DLE 대상은 보통 1차 문헌(리뷰 X)</li></ul>"""),
    ("v", "🧠 한 줄", "<b>원저를 평가 · Results = 대상특성·결과·유의성 / Discussion = 위치·한계</b>")]]),
 dict(t="s", **C, pt="DLE ③", title="Step 3–4 — 전반적 질(저널·저자·기관·초록) · 서론", sl="Slides 12–14 · 11/24·12/11", g="g3",
  sum="Step 3: Journal(Reputation · ==Peer review==) · Titles · Authors · Institution(Academy vs industry · 적절한 ==resources== and patients). "
      "Abstract = 논문의 ==Roadmap==, 보통 !!250–300 words!!, 결론이 결과를 ==overstate==할 수 있어 초록만 보고 결론 X. Step 4 서론 = ++Background · 중요성 · How different · Purpose or hypothesis++.",
  cols=[
   [("", "Step 3 — First section (Slide 12)", """<ol type="a"><li>Journal — Reputation · <b>Peer review</b></li><li>Titles</li><li>Authors — Informs who conducted the study</li>
<li>Research institution — Academy vs. industry · Appropriate <b>resources</b> and patients for the study?</li></ol>"""),
    ("y", "Abstract (Slide 13) <span class='tg j'>기출</span>", """<ol type="a"><li><b>Roadmap</b> of the article</li><li>Abbreviated summary of the study</li><li>Structured vs. unstructured</li>
<li>Watch for errors (eg. wrong dose listed)</li><li>Conclusion may <b>overstate</b> value of results</li><li>Do not make conclusion just by reading the abstract</li><li>Usually <b>250–300 words</b></li></ol>""")],
   [("b", "🎙 초록이 과장되는 이유 (11/24)", """<p>저자에겐 초록이 독자를 끄는 <b>훅(hook)</b> + 글자 수 제한 → 약한 결과는 빼고 잘된 것 위주로 씀. 그래서 초록만 보고 평가하면 안 됨.</p>
<p style="font-size:.9em">구조화(Background·Methods·Results·Interpretation 소제목) vs 비구조화(한 문단) — "별로 크게 중요한 내용은 아니고요"</p>
<p style="font-size:.9em">⚠ 수업 중 한 번 "300~500단어"라고 말씀하셨지만 슬라이드·2교시 설명은 <b>250–300 words</b> → 슬라이드 기준</p>"""),
    ("y", "Step 4 — Introduction (Slide 14) <span class='tg j'>기출 서술</span>", """<ol type="a"><li><b>Background</b> of the study</li><li>Why the study is important</li><li>How this study is <b>different</b></li><li><b>Purpose or hypothesis</b></li></ol>
<p>🎙 대부분 "전 세계적으로 ○○ 환자가 증가하고 있다"로 빌드업 → 끝에 명확한 <b>목표·가설</b> 제시. 읽는 사람은 그 가설을 기억하고 방법이 그걸 증명하기에 적절한지 봄.</p>""")],
   [("g", "서술형 모범답안 — Introduction 항목", """<p>서론에는 ① 연구의 <b>배경</b>(질환의 현황·문제점) ② 이 연구가 <b>왜 중요한지</b>(필요성) ③ 기존 연구와 <b>무엇이 다른지</b>(차별점) ④ 연구의 <b>목적 또는 가설</b>이 있어야 한다. 독자는 목적·가설을 기준으로 방법과 결과가 이를 입증하기에 적절한지 평가한다.</p>"""),
    ("p", "⚠ 함정", """<ul><li>Abstract는 Roadmap·요약이지 결론의 근거가 아님</li><li>초록 단어 수 = 250–300 (500·1000 등 오답)</li><li>Step 3에 Introduction은 없음</li><li>기관 평가: Academy vs <b>industry</b>(산업계 → 후원 영향 의심)</li></ul>"""),
    ("v", "🧠 한 줄", "<b>초록 = 로드맵·250–300·과장 주의 / 서론 = 배경·중요성·차별점·목적(가설)</b>")]]),
 dict(t="s", **C, pt="DLE ④", title="Step 5 ① — 연구 설계 · 연구 대상(선정·제외·표본 크기·무작위)", sl="Slides 15–19 · 11/24 녹취", g="g3",
  sum="Methods는 ==single most important section== (Garbage in, garbage out). 설계: ++Experimental++(RCT·crossover) vs ++Observational++(Cohort·Case-control·Cross-sectional). "
      "대상: ==Inclusion & exclusion== criteria, ==Sample size==(연구 시작 전 결정, ++Type I & II error++ 개념), Randomization(==equal and independent== chance, 환자·연구자 비뚤림 감소).",
  cols=[
   [("y", "2.6 Methods (Slide 15)", """<ol type="a"><li>Single <b>most important</b> section</li><li>Need special knowledge in research design &amp; statistics</li><li>Assess the <b>validity</b> of the study</li>
<li>Should be evaluated critically</li><li>Should provide enough <b>details</b> to replicate the study</li></ol><p>Study <b>design</b> · Study <b>population</b> · <b>Intervention</b> vs. control · <b>Outcome</b>/endpoint measures · Statistics</p>"""),
    ("", "연구 설계 (Slides 16–18)", """<table class="t"><tr><th>구분</th><th>예</th></tr>
<tr><td>a. <b>Experimental</b> (연구자가 배정)</td><td>RCT, crossover(Drug A → washout → Drug B)</td></tr>
<tr><td>b. <b>Observational</b> (원래 속한 군 관찰)</td><td><b>Cohort</b>(현재→미래 추적) · Case-control(결과 있음/없음 → 과거 추적) · Cross-sectional(한 시점 조사)</td></tr>
<tr><td>c. Pharmacoeconomic</td><td>Cost-<b>benefit</b>(화폐) · Cost-effective(생존기간 등 자연 단위) · Cost-minimization · Cost-utility(<b>QALY</b>)</td></tr>
<tr><td>d. Etc.</td><td><b>Pilot</b> study · Case study · <b>Survey</b> research · Post-marketing surveillance(phase 4)</td></tr></table>""")],
   [("y", "Study population (Slide 19) <span class='tg j'>기출</span>", """<ol type="a"><li>Subject selection — define the study population</li><li><b>Inclusion &amp; exclusion</b> criteria</li>
<li><b>Sample size</b> — 전체를 연구 못 해서 사용 · 결정 방법을 밝혀야 함 · <b>before initiation</b>(시작 전)에 결정 · 차이를 검출할 만큼 충분 · <b>Type I &amp; II error</b></li>
<li>Randomization — <b>equal and independent</b> chance of receiving any treatment · Decrease patients and <b>investigators bias</b></li></ol>"""),
    ("b", "🎙 \"더 꼼꼼하게 볼 연구 대상\" (11/24)", """<ul><li>선정·제외 기준이 <b>결과(outcome)에 영향</b>을 주지 않는지 비판적으로 ("아 그래 그래" X)</li><li>예: EGF 구내염 연구 → 처음부터 구강이 깨끗한 사람만, 두경부 방사선 치료자 제외 → 내적 타당성↑</li>
<li>표본 크기: 미리 계산한 최소 환자 수만 → 더 모으면 <b>IRB 위반</b></li></ul>""")],
   [("g", "RCT의 장점 <span class='tg j'>기출</span>", """<ul><li>무작위 배정 → 알려진·알려지지 않은 교란 요인이 두 군에 <b>고르게</b> 분포 → 차이를 약 때문이라고 말할 수 있음(인과 관계)</li>
<li>눈가림과 함께 쓰면 환자·연구자 <b>비뚤림 감소</b></li><li>대조군 비교 → 자연 경과·위약 효과와 구분</li><li>근거 피라미드에서 메타분석 바로 아래 → <b>근거 수준이 높음</b></li></ul>
<p style="font-size:.9em">단점: 비용·시간 큼, 윤리적으로 못 하는 질문 있음, 엄격한 대상 → 일반화↓</p>"""),
    ("p", "⚠ 함정", """<ul><li>표본 크기는 연구 <b>후</b>가 아니라 <b>전</b>에</li><li>Cohort = 관찰 연구(실험 X)</li><li>Crossover는 실험 설계(관찰 X)</li><li>경제성 평가 세부는 "수업하는 내용 아님" → 이름·단위만</li></ul>"""),
    ("v", "🧠 한 줄", "<b>방법이 제일 중요 · 실험(배정) vs 관찰(그대로) · 대상 = 선정/제외·표본(사전)·무작위(동등·독립)</b>")]]),
 dict(t="s", **C, pt="DLE ⑤", title="Step 5 ② — 중재·대조·눈가림 · 기간·순응도·결과변수 · ITT vs PP", sl="Slides 20–22 · 11/24 녹취", g="g3",
  sum="대조군은 보통 ==placebo==, 약이 없으면 생명이 위험한 환자(암·HIV)는 ++active control++. 눈가림 open·single·==double==(가장 흔함)·triple. "
      "==ITT== = 한 번이라도 약을 받은 사람 모두 분석(일반화↑, 순수 효과↓, 더 선호) / ==PP== = 프로토콜을 지킨 사람만(순수 효과↑, 일반화↓).",
  cols=[
   [("", "Intervention / control · Blinding (Slide 20)", """<p>중재: 약·<b>용량·경로·기간</b>을 구체적으로 → "이 용량·이 기간이면 효과를 보기에 충분한가?" 비판</p>
<p>대조: <b>위약</b> 또는 <b>활성 약(active control)</b></p>
<table class="t"><tr><th>눈가림</th><th>모르는 사람</th></tr><tr><td>Open</td><td>없음</td></tr><tr><td>Single</td><td>한쪽(보통 환자 또는 평가자)</td></tr><tr><td><b>Double</b></td><td>환자 + 연구자 (가장 흔함)</td></tr><tr><td>Triple</td><td>+ 통계 분석자</td></tr></table>"""),
    ("b", "🎙 예시로 외우기 (11/24)", """<ul><li><b>Active control</b>: 신약 항암제 vs 기존 항암제, HIV 신약 vs 기존 항바이러스제 (위약 쓰면 사망·진행)</li>
<li><b>기간</b>: 금연 1년으로 폐암 예방 효과? → 최소 5~10년 필요 → 부적절</li><li>EGF 연구는 구내염이라 당장 사망 위험이 없어서 위약 가능</li></ul>""")],
   [("", "기간 · 순응도 · 결과변수 (Slide 21)", """<p>c. <b>Length</b> of study</p><p>d. Compliance &amp; ADR monitoring — 결과에 영향 줄 수 있어 평가 (예: 600명 중 300명이 부작용으로 중단했다면 그 부작용이 무엇인지)</p>
<p>Outcome/endpoint: Biological · Clinical · Morbidity/mortality · Quality of life · Cost/benefit</p>
<p><b>Primary endpoint는 보통 1개</b> → 설계 전체(대상·표본 크기)를 결정 → 1차에서 실패하면 2차가 좋아도 "효과 있다" 말하기 어려움</p>"""),
    ("y", "Types of analysis (Slide 22) <span class='tg j'>기출 서술</span>", """<table class="t"><tr><th></th><th>a. Intent-to-treat (ITT)</th><th>b. Per-protocol (PP)</th></tr>
<tr><td>정의</td><td>at least <b>one dose</b>를 받으면 최종 분석에 포함</td><td>중재 요법에 <b>not compliant</b>한 대상을 <b>excludes</b></td></tr>
<tr><td>장점</td><td><b>generalizability</b>(일반화) · 실제 진료 반영</td><td>약의 순수한 효과</td></tr>
<tr><td>단점</td><td>not knowing <b>true effect</b> of full treatment</td><td>일반화 가능성↓</td></tr></table>""")],
   [("g", "서술형 모범답안 — ITT vs PP", """<p><b>ITT</b>는 약을 한 번이라도 투여받은 대상자를 탈락 여부와 관계없이 처음 배정된 군 그대로 모두 분석하는 방법으로, 실제 진료처럼 중도 탈락·비순응을 반영해 <b>일반화 가능성</b>이 높지만 끝까지 치료받았을 때의 <b>순수한 효과</b>는 알기 어렵다. <b>PP</b>는 프로토콜을 지키지 않은 대상자를 제외하고 끝까지 따른 사람만 분석해 <b>순수한 약효</b>를 보기 좋지만 일반화 가능성이 낮다. 통계적 유의성을 입증하기가 더 어렵고 엄격한 <b>ITT를 더 선호</b>한다.</p>"""),
    ("b", "🎙 숫자 예 (교수님 EGF 논문)", "69명 배정 → 67명 투여 → 62명 완료. 구내염 10명이면 ITT = 10/67, PP = 10/62. PP만 냈다면 \"ITT는?\"이라고 물어야 함."),
    ("v", "🧠 한 줄", "<b>ITT = 모두(일반화, 보수적, 선호) / PP = 지킨 사람만(순수 효과)</b>")]]),
 dict(t="s", **C, pt="DLE ⑥", title="Step 6 ① — 자료의 종류 · 기술통계 · 검정 고르기 · 상관·회귀 · 생존 분석", sl="Slides 23–28 · 11/24 녹취", g="g3",
  sum="통계는 ==내 데이터가 어떻게 생겼나==(연속형/범주형 · 정규분포? · 독립/짝?)부터 본다. 정규 → ++평균(SD)++, 비정규 → ++중앙값(범위)++, 범주형 → %. "
      "생존 분석 = 시간 + 사건, 사건 없이 끝나면 ==censored==, 두 군 비교 = log-rank / Cox.",
  cols=[
   [("y", "Types of data (Slide 23)", """<table class="t"><tr><th>척도</th><th>특징</th><th>예</th></tr>
<tr><td>등간(Interval)</td><td><b>Equal</b> distance · 임의로 정한 0점</td><td>온도, IQ, 시험 점수</td></tr>
<tr><td>비율(Ratio)</td><td><b>Zero-point!!</b>(절대 0)</td><td>시간, 혈압, 나이</td></tr>
<tr><td>명목(Nominal)</td><td><b>Categories</b> of data</td><td>Y/N, 성별, 인종, 생존/사망</td></tr>
<tr><td>서열(Ordinal)</td><td><b>Ranked</b> data</td><td>질병 단계, 만족도·통증 점수</td></tr></table>
<p>연속형 → Mean(SD) 또는 Median(range) / 범주형 → Frequency, percentage</p>
<p style="font-size:.9em">🎙 중간고사 점수는 정규분포가 아니라 <b>중앙값·범위</b>로 냄. n이 아주 작은데 평균(SD)이면 통계 개념이 없는 것.</p>"""),
    ("p", "⚠ 함정", """<ul><li>등간척도: 더하기·빼기 O, "두 배" 비교 ✕ (20도가 10도의 2배 덥지 않음)</li><li>통증 점수 = <b>서열</b>(등간 X)</li><li>표준편차는 정규분포일 때</li></ul>""")],
   [("", "검정 고르기 (Slides 24–25)", """<table class="t"><tr><th></th><th>정규(모수)</th><th>비정규(비모수)</th></tr>
<tr><td>연속·2군 독립</td><td>independent t-test</td><td>Mann-Whitney U</td></tr>
<tr><td>연속·2군 짝(전후)</td><td>paired t-test</td><td>Wilcoxon</td></tr>
<tr><td>연속·3군 이상</td><td>ANOVA</td><td>Kruskal-Wallis</td></tr>
<tr><td>범주·독립</td><td>chi-square</td><td>Fisher's exact (기대빈도 작을 때)</td></tr>
<tr><td>범주·짝</td><td colspan="2">McNemar</td></tr></table>
<p style="font-size:.9em">ANOVA·Kruskal-Wallis는 "어딘가 다르다"만 → 어디인지는 추가 분석 · 귀무가설 = "차이 없다" (거짓임을 보여 대립가설을 지지)</p>"""),
    ("", "상관 · 회귀 (Slide 26)", """<p>c. <b>Correlation</b>: 위험 인자와 결과 사이 <b>relationship</b>의 통계 분석 (예: 나이↑ ∝ 고혈압↑), r</p>
<p>d. <b>Linear regression</b>: 결과가 입력 변수의 함수인지 <b>Models</b> — Y = a + bx + ε, r² (예: 나이 1살당 SBP 얼마↑)</p>""")],
   [("y", "생존 분석 (Slides 27–28)", """<ul><li>Variable of interest is <b>time-to-event</b> (시간 + 사건 둘 다)</li><li><b>Censored</b> data(중도절단): 연구가 끝날 때까지 사건이 없거나 추적 중단</li>
<li>누적 생존 추정: Life-table(LT) · <b>Kaplan-Meier(KM)</b> — 사건마다 계단처럼 떨어지는 곡선</li><li>두 군 비교: <b>log-rank test</b> · <b>Cox</b> proportional hazard model(→ HR)</li></ul>"""),
    ("", "슬라이드 24", IMG(24, 120)),
    ("v", "🧠 한 줄", "<b>데이터 모양 먼저(연속/범주·정규·짝) → 검정 선택 · 생존 = 시간+사건, censored, KM·log-rank·Cox</b>")]]),
 dict(t="s", **C, pt="DLE ⑦", title="Step 6 ② — 오류·검정력·신뢰구간 · 임상 효과(ARR·RRR·RR·OR·NNT)", sl="Slides 29–37 · 12/11 녹취", g="g3",
  sum="==Type I(α)== = 차이 없는데 있다고(위양성) · ==Type II(β)== = 차이 있는데 없다고(위음성) · 검정력 = 1−β. 95% CI는 ++1을 포함하면 유의하지 않음++. "
      "ARR = 대조 − 시험, RRR = ARR ÷ 대조, ==RR = 코호트==(률), ==OR = 환자-대조군==(비), NNT = 1 ÷ ARR.",
  cols=[
   [("y", "오류 · 검정력 · 표본 크기 (Slides 29–31)", """<table class="t"><tr><th>오류</th><th>뜻</th></tr><tr><td>Type I (α)</td><td><b>False positive</b> — H0가 참인데 기각</td></tr>
<tr><td>Type II (β)</td><td><b>False negative</b> — H0가 거짓인데 기각 못 함</td></tr></table>
<p>검정력 = 1 − β (β 0.2 → 80%)</p><p>표본 크기 계산 = <b>α(0.05) + power(80~90%) + 선행 연구의 차이</b> → power가 높을수록 환자 수↑ (논문 Study population 부분에 적혀 있음)</p>"""),
    ("b", "🎙 95% CI (12/11)", """<ul><li>같은 연구를 100번 하면 95번은 이 범위 안 → <b>좁을수록</b> 신뢰도↑</li><li><b>1을 포함하면</b> 통계적으로 유의하지 않음 (예: HR 1.8, CI 0.8~2.6 → 우연일 수 있음)</li>
<li>"무엇보다도 가장 중요한 것은 그 값이 1을 포함하고 있느냐"</li></ul>""")],
   [("", "임상 효과 공식 (Slides 32–36)", """<table class="t"><tr><th></th><th>사건 O</th><th>사건 X</th></tr><tr><td>노출/시험군</td><td>A</td><td>B</td></tr><tr><td>대조군</td><td>C</td><td>D</td></tr></table>
<table class="t"><tr><td><b>ARR</b></td><td>대조군 사건률 − 시험군 사건률 (10% − 4% = 0.06)</td></tr>
<tr><td><b>RRR</b></td><td>ARR ÷ 대조군 사건률 (= 1 − RR) (0.06/0.09 = 0.67)</td></tr>
<tr><td><b>RR</b></td><td>[A/(A+B)] ÷ [C/(C+D)] — <b>코호트</b> (전체 수를 알아 "률")</td></tr>
<tr><td><b>OR</b>(Odds Ratio, 오즈비)</td><td>(A/B) ÷ (C/D) — <b>환자-대조군</b> (분모를 못 정해 "비")</td></tr>
<tr><td><b>NNT</b></td><td>1 ÷ ARR (최고 = 1) · <b>NNH</b>는 클수록 좋음</td></tr></table>
<p style="font-size:.9em">ARR 한계: 9→3%와 99→93%가 똑같이 6% → 상대적 크기는 RRR로 (0.67 vs 0.06)</p>""")],
   [("y", "연습 계산 (Slide 37) <span class='tg h'>교수님 강조</span>", """<p>수술 사망 30/100, 내과 치료 사망 110/200</p>
<table class="t"><tr><td>ARR</td><td>0.55 − 0.30 = <b>0.25</b></td></tr><tr><td>RRR</td><td>0.25/0.55 = <b>0.45</b> (= 1 − RR)</td></tr>
<tr><td>RR</td><td>0.30/0.55 = <b>0.55</b></td></tr><tr><td>OR</td><td>(30/70)/(110/90) = <b>0.35</b></td></tr><tr><td>NNT</td><td>1/0.25 = <b>4</b></td></tr></table>
<p style="font-size:.9em">"이거 산수죠? 연습 계산 따라서 해 보세요" · 원래 RR과 OR은 한 연구에 같이 못 씀(설계가 다름) — 여기선 연습용 가정</p>"""),
    ("p", "⚠ 함정", """<ul><li>코호트인데 OR로 냈다 → "시작부터 잘못된" 것</li><li>NNT는 <b>작을수록</b>, NNH는 <b>클수록</b> 좋음</li><li>NNT는 올림 (3.4 → 4)</li><li>HR은 다변량(생존) 분석에서</li></ul>"""),
    ("v", "🧠 한 줄", "<b>CI에 1이 있으면 무효 · RR 코호트(률) / OR 환자-대조군(비) · NNT = 1/ARR</b>")]]),
 dict(t="s", **C, pt="DLE ⑧", title="Step 7–8 — 결과 검토 · 비뚤림(bias)의 종류", sl="Slides 38–39 · 12/11 녹취", g="g3",
  sum="결과: 두 군이 ==baseline==에서 비슷한가(Table 1, 달라도 ++PS matching·다변량 보정++이면 OK) · 모두 분석했나(ITT) · ==표와 그림을 먼저==. "
      "비뚤림: Design(++Selection or allocation++) · Investigator(++Interviewer or funding++) · Patient(++Hawthorne effect or recall++) · Method(Measurement) · General(++Publication++).",
  cols=[
   [("", "Step 7 Review the results (Slide 38)", """<ol type="a"><li>Study groups similar at <b>baseline</b>?</li><li>모든 환자가 결과에 포함? (ITT/PP)</li><li>Methods에서 정한 outcome이 모두 결과에 제시?</li>
<li>표·그림이 본문과 일치?</li><li>결과를 믿을 만한가 · 임상적 의미</li><li>Adverse effects &amp; mortality described?</li></ol>"""),
    ("b", "🎙 12/11", """<ul><li>Table 1 = 기저 특성 · 큰 RCT는 무작위로 균질해짐</li><li>불균질해도 <b>PS matching</b>(특성 맞는 사람끼리 짝)·<b>다변량 분석</b>으로 보정했으면 문제 아닐 수 있음 → 통계 쪽을 볼 것</li>
<li>핵심 파악은 <b>표·그림 먼저</b> (가장 집약적)</li></ul>""")],
   [("y", "Types of bias (Slide 39) <span class='tg j'>기출</span>", """<table class="t"><tr><th>분류</th><th>정답본 빈칸</th><th>교수님 예시</th></tr>
<tr><td>a. Design induced</td><td><b>Selection</b> or allocation</td><td>배정: 난수표·번호 꼬임 / 선택: 조치원 주민으로 한국 치킨 소비량? · 한·일 환자만으로 클로피도그렐 효과(CYP2C19 차이)</td></tr>
<tr><td>b. Investigator</td><td>Interviewer or <b>funding</b></td><td>통증 점수 물으며 "오늘 좋아 보이시는데요?" / 후원사 주식 보유</td></tr>
<tr><td>c. Patient</td><td><b>Hawthorne effect</b> or recall</td><td>공장 조도 실험: 관찰받는 걸 의식해 생산량↑ / 과거 흡연량 기억 부정확</td></tr>
<tr><td>d. Method</td><td>Measurement</td><td>측정 도구가 부적절</td></tr>
<tr><td>e. General</td><td><b>Publication</b></td><td>"망한" 부정적 결과는 발표 안 함 → 메타분석에서 funnel plot으로 확인</td></tr></table>""")],
   [("g", "서술형 모범답안 — Bias", """<p>비뚤림은 연구 결과를 한쪽으로 치우치게 하는 체계적 오차로 ① <b>설계</b>(선택·배정) ② <b>연구자</b>(면담자·연구비) ③ <b>환자</b>(호손 효과·회상) ④ <b>방법</b>(측정) ⑤ <b>일반</b>(출판) 비뚤림이 있다. 무작위 배정·배정 은폐·눈가림·표준화된 측정·사전 등록으로 줄인다.</p>"""),
    ("p", "⚠ 함정", """<ul><li>Hawthorne = <b>환자</b> 비뚤림 (연구자 X)</li><li>Funding = <b>연구자</b> 비뚤림</li><li>Publication = 일반(General)</li><li>Recall은 특히 <b>환자-대조군</b>(과거를 물어서)</li></ul>"""),
    ("v", "🧠 한 줄", "<b>설계-선택/배정 · 연구자-면담/연구비 · 환자-호손/회상 · 방법-측정 · 일반-출판</b>")]]),
 dict(t="s", **C, pt="DLE ⑨", title="Step 9–12 — 저자 결론 · 내적 vs 외적 타당성 · 평가 도구 · 참고문헌 · 기억할까 버릴까", sl="Slides 40–47 · 12/11 녹취", g="g3",
  sum="Draw ==your own== conclusions first — 저자는 결과를 ==overstate==할 수 있다. ++Internal validity++ = 연구 자체가 ==well designed==되어 믿을 만한가(설계가 결정) / "
      "++External validity++ = ==generalizability==, ==real-world patients==에게 쓸 수 있나. 참고문헌은 원문 대조(AI hallucination 주의).",
  cols=[
   [("", "Step 9 Author's conclusions (Slide 40)", """<ul><li>Draw <b>your own</b> conclusions first (결과를 염두에 두고)</li><li>저자가 결과 가치를 <b>over-stated</b>? ("매우" 중요하다고 말함)</li>
<li>강점·한계를 알고 있나? · 내 결론과 저자 결론을 <b>항상 구분</b></li></ul><p style="font-size:.9em">🎙 논문 게재를 위해 리뷰어에게 뽐내야 해서 과장될 수 있음</p>"""),
    ("y", "Step 10 Validity (Slides 41–42) <span class='tg j'>기출 서술</span>", """<table class="t"><tr><th></th><th>Internal (내적)</th><th>External (외적)</th></tr>
<tr><td>질문</td><td>Was the study <b>well designed</b>? 비뚤림이 적나? 결과를 믿을 수 있나?</td><td>Can the results be used in <b>real-world patients</b> or situations? (<b>generalizability</b>)</td></tr>
<tr><td>결정</td><td><b>설계</b>(무작위·눈가림·ITT)</td><td>대상·상황이 현실과 비슷한가</td></tr>
<tr><td>깨지는 예</td><td>비뚤림·교란</td><td>조치원만 / 아시아인만 / 엄격한 제외 기준</td></tr></table>""")],
   [("g", "서술형 모범답안 — 내적 vs 외적", """<p><b>내적 타당성</b>은 연구 범위 안에서 결과가 정확하고 방법·분석이 일관되어 저자의 결론이 잘 뒷받침되는 정도로, 연구가 잘 설계되었는지·비뚤림이 적은지·결과를 믿을 수 있는지로 평가하며 <b>설계</b>가 결정한다. <b>외적 타당성</b>은 결과를 연구 대상 밖의 실제 환자·상황으로 <b>일반화</b>할 수 있는 정도다. 예: 한·일 환자만 대상으로 한 연구는 내적으로 타당해도 서양인에게 그대로 적용하기 어렵다. 내적 타당성이 먼저 확보되어야 외적 타당성을 논할 수 있다.</p>"""),
    ("", "타당성 평가 도구 (Slides 43–45, 참고)", """<p>치료·위해·SR·가이드라인·경제성 평가 항목 · 도구: <b>AGREE II</b>(임상 가이드라인), GRADE, Johns Hopkins 등 — "참고로 알아 두시면"</p>""")],
   [("", "Step 11 References · Step 12 (Slides 46–47)", """<p>이상한 문장이 있으면 끝의 참고문헌 <b>원문을 찾아 대조</b></p><p>🎙 AI가 만든 참고문헌은 <b>가짜</b>가 많고, 원문과 다른 뜻으로 <b>hallucination</b>하는 경우가 있음</p>
<p>Step 12: <b>Memory or trash?</b> — 기억할 논문인지 버릴 논문인지 최종 판단</p>"""),
    ("p", "⚠ 함정", """<ul><li>외적 타당성 = generalizability (내적 X)</li><li>내적 타당성은 <b>설계</b>가 결정</li><li>내 결론을 <b>먼저</b>, 저자 결론은 나중에 비교</li><li>평가 도구 세부는 참고만</li></ul>"""),
    ("v", "🧠 한 줄", "<b>내 결론 먼저 · 내적 = 잘 설계·믿을 만한가 / 외적 = 실제 환자에게 일반화되나</b>")]]),
 dict(t="s", **C, pt="RESEARCH ARTICLE", title="Research Article — 교수님 EGF 구내염 RCT (족보: \"NCI grade >2 OM\")", sl="11/24 녹취 · 족보", g="g3",
  sum="조혈모세포 이식 환자의 구내염(oral mucositis, OM) 예방에 EGF 스프레이. 무작위·이중맹검·위약 대조 ==phase 2== RCT. ==Primary endpoint = NCI grade ≥2 구내염 발생률== → 실패(\"꽝\"), "
      "통증·삶의 질 같은 2차 결과는 개선 → 1차 실패라 \"EGF 효과 있다\"고 말하기 어려움.",
  cols=[
   [("y", "PICO와 설계 <span class='tg j'>기출</span>", """<table class="t"><tr><td>P</td><td>조혈모세포 이식을 받은 (혈액)암 환자 — 성인, 구강 상태가 깨끗한 사람</td></tr>
<tr><td>I</td><td>국소 recombinant human EGF 스프레이 (상피세포 회복 → 당뇨발 궤양에 쓰던 약)</td></tr>
<tr><td>C</td><td>위약 (모양·맛·냄새가 같게 제작)</td></tr>
<tr><td>O</td><td><b>1차: NCI grade 2 이상 구내염 발생률</b> / 2차: 통증 점수, 삶의 질</td></tr></table>
<p>무작위 · <b>double-blind</b> · placebo-controlled · <b>phase 2</b> · single center · 스폰서 대웅(약 공급만, 연구 개입 X) · 연구자 서울대병원 의사·약사</p>"""),
    ("b", "왜 구내염이 문제인가", "항암제는 턴오버가 빠른 세포(암·머리카락·<b>점막</b>)를 공격 → 입안 전체가 헐고 피가 남 → 식사 불가(영양 불균형) + 점막 손상으로 감염 위험↑. 지금도 마땅한 약이 없음.")],
   [("", "Methods에서 배울 점", """<ul><li><b>Inclusion</b>: 성인, 조혈모세포 이식, 기저 구강 상태 깨끗</li><li><b>Exclusion</b>: 두경부 방사선 치료 등 결과에 영향을 줄 요인 → 내적 타당성↑</li>
<li><b>IRB</b> 승인 · <b>표본 크기</b> 사전 계산(초과 모집 = IRB 위반)</li><li>컴퓨터 프로그램으로 <b>1:1 무작위</b> · 연구 끝까지 모두 눈가림(masking)</li>
<li>용량·횟수·기간이 효과를 보기에 충분한가 → 분야 지식 필요</li></ul>"""),
    ("", "Results (흐름도)", """<p>138명 무작위 → EGF 69 / 위약 69 · EGF 중 67명 투여(2명 거부) → 5명 중단 → 62명 완료 · 위약 3명 철회 → 66명 완료</p><p>→ <b>ITT</b>로 분석 (67명 기준, 더 엄격해서 리뷰어가 선호)</p>""")],
   [("g", "결과 해석과 교훈", """<ul><li>1차 결과 실패 → 모든 설계가 1차 결과를 입증하려고 만든 것이라 2차가 좋아도 결론 X → 3상 못 감</li>
<li>눈가림 중 A군이 좋아 보였는데 열어 보니 반대(EGF가 더 심함) → Discussion에서 "손상이 시작될 때 EGF를 주면 악화된다"는 실험 연구를 근거로 설명 (뇌피셜 X)</li>
<li>부정적 결과도 발표 → 출판 비뚤림을 줄이는 예</li></ul>"""),
    ("p", "⚠ 함정", """<ul><li>Primary endpoint = 구내염 <b>발생률(NCI grade ≥2)</b>, 통증·삶의 질은 2차</li><li>phase <b>2</b>, double-blind, 위약 대조</li><li>스폰서가 있어도 약 공급만 하고 개입하지 않았음을 <b>공개</b> → COI 관리</li></ul>"""),
    ("v", "🧠 한 줄", "<b>EGF 구내염 RCT: 1차 = NCI grade ≥2 OM 발생률 실패 → 2차가 좋아도 효과 결론 X</b>")]]),
]

QP = lambda pt, sl, qs: dict(t="q", **C, pt=pt, title="개념문제 — " + sl[0], sl=sl[1], qs=qs)

P += [
 QP("개념문제 ①", ("DLE 개요 · 논문 구성", "Q13–Q15"), [
   dict(tags=[("n", "빈칸")], star=2, q="So many articles, so little time… Journal reading should be<br>a. [ ] b. [ ] c. Practical d. Painless",
        a="Efficient · Relevant", x="<p>정답본 슬라이드 6. 효율적이고, 내가 보려는 것과 관련 있고, 실용적이고, 고통 없이.</p><p class='x'>Quick·Fast 등은 정답본에 없는 단어.</p>"),
   dict(tags=[("n", "객관식")], star=2, q="DLE 12단계의 순서로 옳은 것은?",
        op=["overall quality → introduction → method(design) → method(statistics) → results → bias", "introduction → overall quality → results → method → bias", "overall quality → method → introduction → bias → results", "classify → find → results → bias → validity", "results → method → introduction → conclusions"],
        a="①", x="<p>1 Find → 2 Classify → 3 Overall quality → 4 Introduction → 5 Method-design → 6 Method-statistics → 7 Results → 8 Bias → 9 Conclusions → 10 Validity → 11 References → 12 Memory or trash.</p><p class='x'>나머지는 논문을 읽는 순서가 뒤섞임.</p>"),
   dict(tags=[("n", "객관식")], star=2, q="논문 구성 요소 중 Results에 해당하지 <b>않는</b> 것은?",
        op=["Demographics", "Primary & secondary outcomes", "Statistical significance", "Limitations", "Table 1 baseline characteristics"],
        a="④", x="<p>Limitations는 <b>Discussion</b>(Where this research fits in · Limitations).</p><p class='x'>①②③은 슬라이드 11의 Results 항목, ⑤ Table 1 = 기저 특성(Demographics)</p>"),
 ]),
 QP("개념문제 ②", ("전반적 질 · 초록", "Q16–Q18"), [
   dict(tags=[("n", "빈칸")], star=2, q="Step 3 — Journal: Reputation · [ ] / Research institution: Academy vs. industry · Appropriate [ ] and patients for the study?",
        a="Peer review · resources", x="<p>정답본 슬라이드 12. 동료 심사를 하는 저널, 그 연구를 할 인력·시설(자원)과 환자를 갖춘 기관인지.</p><p class='x'>facilities·budget 등은 정답본 단어가 아님.</p>"),
   dict(tags=[("h", "교수님 강조"), ("n", "객관식")], star=3, q="논문의 Acknowledgement·sponsor·COI에 대한 설명으로 <b>옳지 않은</b> 것은?",
        op=["저자가 연구 약을 만든 회사의 주식을 많이 갖고 있으면 공개해야 한다.", "제약회사에서 약만 공급받고 연구에 개입하지 않았다면 그 사실을 밝힌다.", "저자의 소속은 COI를 판단하는 데 쓰인다.", "COI가 있으면 그 논문은 무조건 거짓이다.", "연구비를 어디서 받았는지 명시한다."],
        a="④", x="<p>COI는 <b>잠재적</b> 영향이지 결과가 거짓이라는 뜻이 아님 → 투명하게 공개하고 읽는 사람이 감안.</p><p class='x'>①②③⑤는 11/24 수업 내용 그대로.</p>"),
   dict(tags=[("n", "객관식")], star=3, q="Abstract에 대한 설명으로 <b>옳지 않은</b> 것은?",
        op=["논문의 Roadmap이다.", "Structured와 unstructured 형식이 있다.", "결론이 결과의 가치를 overstate할 수 있다.", "초록만 읽어도 논문의 가치를 판단하기에 충분하다.", "잘못된 용량 같은 오류가 있을 수 있다."],
        a="④", x="<p>슬라이드 13: Do not make conclusion just by reading the abstract.</p><p class='x'>①②③⑤는 슬라이드 그대로. 저자에게 초록은 훅(hook)이라 잘된 결과 위주.</p>"),
 ]),
 QP("개념문제 ③", ("초록 · 서론 · RCT", "Q19–Q21"), [
   dict(tags=[("j", "기출"), ("n", "단답")], star=3, q="DLE에서 Abstract는 보통 몇 단어로 쓰는가?",
        a="250–300 words", x="<p>정답본 슬라이드 13 \"Usually 250–300 words\". 2교시 교수님 설명도 같음.</p><p class='x'>수업 중 한 번 \"300~500단어\"라고 하셨지만 슬라이드 기준으로 답할 것.</p>"),
   dict(tags=[("j", "기출"), ("n", "서술")], star=3, q="논문의 Introduction에 들어가야 할 항목을 쓰고, 독자가 서론을 읽으며 확인할 점을 설명하시오.",
        a="배경 · 중요성 · 차별점 · 목적/가설", x="<p>① Background(질환 현황·문제) ② Why important(필요성) ③ How different(기존 연구와 차이) ④ Purpose or hypothesis. 독자는 끝에 제시된 목적·가설을 기억하고, 방법이 그것을 입증하기에 적절한지, 이미 끝난 연구를 반복하는 건 아닌지 판단한다.</p>"),
   dict(tags=[("j", "기출"), ("n", "객관식")], star=3, q="RCT의 장점으로 가장 거리가 <b>먼</b> 것은?",
        op=["무작위 배정으로 교란 요인이 두 군에 고르게 분포한다.", "결과의 차이를 중재 때문이라고 해석하기 쉽다(인과 관계).", "눈가림과 함께 쓰면 비뚤림을 줄일 수 있다.", "비용과 시간이 적게 든다.", "근거 수준이 높다."],
        a="④", x="<p>RCT는 비용·시간이 <b>많이</b> 드는 것이 단점(교수님 EGF 연구도 4년, 인건비·보상비).</p><p class='x'>①②③⑤는 RCT의 장점.</p>"),
 ]),
 QP("개념문제 ④", ("연구 대상 · 무작위 · 대조군", "Q22–Q24"), [
   dict(tags=[("j", "기출"), ("n", "객관식")], star=3, q="Study population을 평가할 때 \"더 꼼꼼하게\" 확인해야 할 내용으로 <b>옳지 않은</b> 것은?",
        op=["선정·제외 기준이 결과에 영향을 주지 않는지", "표본 크기를 어떻게 정했는지 밝혔는지", "표본 크기를 연구 시작 전에 정했는지", "표본 크기를 연구가 끝난 뒤 유의한 결과가 나올 때까지 늘렸는지가 장점인지", "무작위 배정을 했는지"],
        a="④", x="<p>표본 크기는 Type I·II error를 바탕으로 <b>시작 전</b>에 정함. 결과를 보며 늘리는 건 문제이고, 계산보다 많이 모으면 IRB 위반.</p><p class='x'>①②③⑤는 슬라이드 19 내용.</p>"),
   dict(tags=[("n", "빈칸")], star=2, q="Randomization ensures [ ] and [ ] chance of receiving any of the treatment, and decreases patients and [ ] bias.",
        a="equal · independent · investigators", x="<p>정답본 슬라이드 19. 동등하고 독립적인 기회 → 환자·연구자 비뚤림 감소.</p><p class='x'>random·fair 같은 단어는 정답본 표현이 아님.</p>"),
   dict(tags=[("h", "교수님 강조"), ("n", "객관식")], star=2, q="신약 항암제의 효과를 보는 임상시험에서 대조군으로 가장 알맞은 것은?",
        op=["위약", "아무것도 투여하지 않음", "기존에 쓰던 항암제(active control)", "건강한 사람", "같은 신약의 저용량"],
        a="③", x="<p>암·HIV처럼 약이 없으면 생명이 위험한 환자는 위약을 쓰면 윤리 문제 → <b>active control</b>.</p><p class='x'>①② 사망 위험 ④ 대상이 다름 ⑤ 용량 비교 연구일 뿐 표준 대조 아님</p>"),
 ]),
 QP("개념문제 ⑤", ("ITT · 척도 · 검정", "Q25–Q27"), [
   dict(tags=[("j", "기출"), ("n", "서술")], star=3, q="ITT 분석과 PP 분석을 정의하고, 각각의 장단점과 어느 쪽이 더 선호되는지 쓰시오.",
        a="ITT = 투여받은 모두(일반화↑·순수효과↓·선호) / PP = 지킨 사람만(순수효과↑·일반화↓)",
        x="<p>ITT: at least one dose를 받은 사람을 처음 배정 군 그대로 모두 분석 → 실제 진료 반영·일반화(+), 끝까지 치료한 진짜 효과는 모름(−). PP: 프로토콜을 지키지 않은 사람을 제외 → 순수 약효(+), 일반화(−). 유의성 입증이 더 어려운 ITT를 더 선호(ITT에서 유의하면 PP에서도 유의).</p>"),
   dict(tags=[("n", "짝짓기")], star=2, q="척도를 짝지으시오.<br>(가) 체온(℃) (나) 혈압 (다) 생존/사망 (라) 통증 점수 0~10<br>ⓐ 명목 ⓑ 서열 ⓒ 등간 ⓓ 비율",
        a="(가)-ⓒ (나)-ⓓ (다)-ⓐ (라)-ⓑ", x="<p>온도는 임의 0점(등간), 혈압·시간·나이는 절대 0점(비율), 생존/사망은 이름뿐(명목), 통증 점수는 순서만 있음(서열).</p><p class='x'>통증 점수를 등간으로 고르는 실수가 많음.</p>"),
   dict(tags=[("n", "객관식")], star=2, q="같은 환자 50명의 약 복용 전후 혈압(연속형)을 비교하는데 정규분포를 따르지 않는다. 알맞은 검정은?",
        op=["independent t-test", "paired t-test", "Mann-Whitney U test", "Wilcoxon test", "chi-square test"],
        a="④", x="<p>같은 사람의 전후 = <b>짝(paired)</b>, 비정규 = 비모수 → Wilcoxon.</p><p class='x'>② 정규일 때 ①③ 독립 두 군 ⑤ 범주형</p>"),
 ]),
 QP("개념문제 ⑥", ("신뢰구간 · 오류 · 임상 효과 계산", "Q28–Q30"), [
   dict(tags=[("h", "교수님 강조"), ("n", "객관식")], star=3, q="결과 해석으로 옳은 것은?",
        op=["HR 1.8 (95% CI 0.8–2.6) → 위험이 유의하게 1.8배 높다", "RR 0.72 (95% CI 0.56–0.92) → 위험이 유의하게 줄었다", "RR 0.98 (95% CI 0.47–2.01) → 위험이 유의하게 줄었다", "신뢰구간이 넓을수록 결과를 더 믿을 수 있다", "OR 0.35 (95% CI 0.2–1.3) → 유의하게 줄었다"],
        a="②", x="<p>CI가 1을 포함하지 않으므로 유의.</p><p class='x'>①③⑤ CI가 1을 포함 → 유의하지 않음 ④ 좁을수록 신뢰도↑</p>"),
   dict(tags=[("n", "객관식")], star=2, q="제1종·제2종 오류와 검정력에 대한 설명으로 <b>옳지 않은</b> 것은?",
        op=["제1종 오류는 차이가 없는데 있다고 하는 위양성이다.", "제2종 오류는 차이가 있는데 없다고 하는 위음성이다.", "β가 0.2이면 검정력은 80%다.", "검정력을 높이면 필요한 환자 수가 줄어든다.", "표본 크기 계산에는 α, 검정력, 선행 연구의 차이가 필요하다."],
        a="④", x="<p>검정력이 높을수록 환자 수가 <b>더 많이</b> 필요(12/11).</p><p class='x'>①②③⑤는 12/11 수업 그대로.</p>"),
   dict(tags=[("h", "교수님 강조"), ("n", "계산")], star=3, q="수술군 사망 30/100, 내과 치료군 사망 110/200일 때 ARR, RRR, NNT를 구하시오.",
        a="ARR 0.25 · RRR 0.45 · NNT 4", x="<p>대조(내과) 0.55, 시험(수술) 0.30 → ARR = 0.55 − 0.30 = 0.25 → RRR = 0.25/0.55 = 0.45(= 1 − RR 0.55) → NNT = 1/0.25 = 4명.</p><p class='x'>RR = 0.30/0.55 = 0.55, OR = (30/70)/(110/90) = 0.35도 같이 연습.</p>"),
 ]),
 QP("개념문제 ⑦", ("비뚤림 · 타당성", "Q31–Q33"), [
   dict(tags=[("j", "기출"), ("n", "짝짓기")], star=3, q="비뚤림 분류에 맞게 짝지으시오.<br>(가) Design induced (나) Investigator (다) Patient (라) General<br>ⓐ Hawthorne effect or recall ⓑ Publication ⓒ Selection or allocation ⓓ Interviewer or funding",
        a="(가)-ⓒ (나)-ⓓ (다)-ⓐ (라)-ⓑ", x="<p>정답본 슬라이드 39. Method bias = Measurement.</p><p class='x'>Hawthorne을 연구자 비뚤림으로, Funding을 설계 비뚤림으로 고르는 실수 주의.</p>"),
   dict(tags=[("j", "기출"), ("n", "객관식")], star=3, q="다음 사례와 비뚤림의 연결이 <b>옳지 않은</b> 것은?",
        op=["관찰받는 것을 의식한 노동자들의 생산량이 조도와 관계없이 늘었다 – Hawthorne effect", "조치원 주민만 조사해 한국인의 치킨 소비량이라고 결론 – selection bias", "평가자가 \"오늘 좋아 보이시네요\"라고 말한 뒤 통증 점수를 물었다 – interviewer bias", "효과가 없었던 연구가 발표되지 않아 메타분석이 긍정적으로 치우쳤다 – publication bias", "환자-대조군 연구에서 과거 흡연량을 부정확하게 기억했다 – funding bias"],
        a="⑤", x="<p>과거 기억이 부정확한 것은 <b>recall bias</b>(환자 비뚤림).</p><p class='x'>funding bias는 연구비·후원사와의 이해관계에서 생김. ①~④는 12/11 교수님 예시 그대로.</p>"),
   dict(tags=[("j", "기출"), ("n", "서술")], star=3, q="내적 타당성과 외적 타당성을 비교 설명하고, 예를 하나 드시오.",
        a="내적 = 잘 설계·믿을 만한가(설계) / 외적 = 일반화",
        x="<p>내적: 연구 안에서 결과가 정확하고 결론이 뒷받침되는 정도 — 잘 설계되었나, 비뚤림이 적나, 믿을 수 있나(설계가 결정). 외적: 결과를 실제 환자·상황으로 일반화할 수 있는 정도(generalizability). 예: 한·일 환자만 대상으로 한 클로피도그렐 연구는 내적으로 타당해도 서양인에게 그대로 적용하기 어렵다(외적↓).</p>"),
 ]),
 QP("개념문제 ⑧", ("Research Article · 연구 설계", "Q34–Q36"), [
   dict(tags=[("j", "기출"), ("n", "단답")], star=3, q="교수님의 조혈모세포 이식 환자 EGF 스프레이 RCT에서 1차 평가지표(primary endpoint)는?",
        a="NCI grade 2 이상 구내염(oral mucositis) 발생률", x="<p>족보 \"NCI grade &gt;2 OM\". 통증 점수·삶의 질은 2차 결과.</p><p class='x'>통증·삶의 질을 1차로 쓰면 틀림.</p>"),
   dict(tags=[("j", "기출"), ("n", "객관식")], star=3, q="위 EGF 연구에 대한 설명으로 <b>옳지 않은</b> 것은?",
        op=["무작위·이중맹검·위약 대조 phase 2 시험이었다.", "두경부 방사선 치료를 받은 환자는 제외했다.", "1차 결과에서 효과가 없었지만 2차 결과(통증·삶의 질)는 개선됐다.", "2차 결과가 좋았으므로 EGF가 구내염 예방에 효과적이라고 결론 내릴 수 있다.", "ITT 방식으로 분석했다."],
        a="④", x="<p>모든 설계는 1차 결과를 입증하려고 만든 것 → 1차에서 실패하면 2차가 좋아도 \"효과 있다\"고 말하기 어려움(그래서 3상 못 감).</p><p class='x'>①②③⑤는 11/24 수업 내용.</p>"),
   dict(tags=[("h", "교수님 강조"), ("n", "객관식")], star=3, q="연구 설계와 위험 지표의 연결로 옳은 것은?",
        op=["코호트 연구 – 오즈비(OR)", "환자-대조군 연구 – 상대위험도(RR)", "코호트 연구 – 상대위험도(RR)", "단면 연구 – NNT만 사용", "환자-대조군 연구 – 전체 집단 수를 알아 발생률을 구함"],
        a="③", x="<p>코호트는 전체 집단을 정해 추적 → 발생<b>률</b> → RR. 환자-대조군은 결과로 사람을 골라 분모를 정할 수 없음 → 오즈<b>비</b>(OR).</p><p class='x'>① \"시작부터 잘못된\" 조합 ② 반대 ⑤ 코호트의 설명</p>"),
 ]),
]
