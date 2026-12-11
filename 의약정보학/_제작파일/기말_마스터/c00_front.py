# -*- coding: utf-8 -*-
COVER = """
<div class="k">PHAR276 · DRUG INFORMATICS · 기말고사 대비 노트</div>
<h1>의약정보학<br>기말고사 통합<br>마스터 노트</h1>
<div class="s">PubMed 결과 관리 → EndNote → DLE 12단계 → 연구 설계 · 통계 → 비뚤림 · 타당성</div>
<div class="pills"><span class="pill">상세요약</span><span class="pill">개념문제 {NQ}</span><span class="pill">서술형 모범답안 8</span><span class="pill">선배 족보 반영</span><span class="pill">녹취록 3회 반영</span><span class="pill">빈칸 정답 · 암기카드</span></div>
<div class="note"><span class="r">기말 범위 = PubMed(2) + EndNote + Drug literature evaluation</span> · 강의계획서상 <b>12/18(금) 기말시험</b>, 성적의 <b>35%</b>.<br>
형식: 중간고사와 같다면 <b>20문항 = 객관식 15 · 단답 1 · 서술 4</b> (10/22 중간 실제 구성).<br>
각 장은 <b>요약 페이지 → 개념문제 페이지</b> 순서, 마지막에 <b>서술형 모범답안</b>과 <b>암기카드</b>.<br>
선배 족보에 나온 문항은 「기출 복기」, 녹취록에서 강조한 건 「교수님 강조」로 표시했어.</div>
<div class="stat">
 <div><b>67</b><span>슬라이드<br>EndNote 19 +<br>DLE 48</span></div>
 <div><b>14</b><span>족보 기말 주제<br>전부 문항으로 매칭</span></div>
 <div><b>{NQ}</b><span>개념문제<br>서술형 4 포함</span></div>
 <div><b>8</b><span>서술형<br>모범답안 틀</span></div>
</div>
<div class="toc"><div class="h">CONTENTS</div>
 <div class="r"><i>00</i><span>한 장 지도 · 시험 형식<em>Map &amp; exam format</em></span><b>2</b></div>
 <div class="r"><i>00</i><span>족보 · 녹취록 분석<em>What seniors saw</em></span><b>{P:JOKBO}</b></div>
 <div class="r"><i>01</i><span>PubMed 결과 관리<em>Managing results</em></span><b>{P:PUBMED (2)}</b></div>
 <div class="r"><i>02</i><span>EndNote 사용하기<em>Using EndNote</em></span><b>{P:ENDNOTE ①}</b></div>
 <div class="r"><i>03</i><span>Drug Literature Evaluation<em>문헌 평가</em></span><b>{P:DLE ①}</b></div>
 <div class="r"><i>✓</i><span>서술형 · 혼동 쌍 · 숫자 · 암기카드<em>Final review</em></span><b>{FINALP}</b></div>
</div>
<div class="chs">
 <div style="--c:#ea580c"><b>1장 PubMed (2)</b>Filter · Save · Send to · My NCBI 알림</div>
 <div style="--c:#4f46e5"><b>2장 EndNote</b>Library · Flowchart · 수집 · 관리 · Word 인용</div>
 <div style="--c:#0f766e"><b>3장 DLE</b>12단계 · 설계 · 통계 · ARR/NNT · 비뚤림 · 타당성</div>
 <div style="--c:#db2777"><b>FINAL</b>서술형 공식 · 혼동 쌍 · 숫자 · 빈칸 정답</div>
</div>
<div class="src">[KU] PubMed_2026 · [KU] EndNote_2026 · [KU] DLE_2026(빈칸 정답본) · 쉬운 설명 · 선배 족보 · 11/6·11/24·12/11 녹취록 · 강의계획서를 바탕으로 정리</div>
"""

P = [
 dict(t="r", cls="cover", html=COVER),
 dict(t="s", cls="c0", ch="총정리", pt="MAP", title="한 장 지도 — PubMed에서 논문 평가까지 한 줄로", sl="Final overview", g="g3",
  chev=[("1 찾기","PubMed"),("2 모으기","EndNote 수집"),("3 관리","중복·그룹"),("4 쓰기","Word 인용"),("5 읽기","DLE 12단계"),("6 숫자","통계·ARR/NNT"),("7 비뚤림","Bias 7종"),("8 판단","내적·외적 타당성")],
  sum="논문을 ==찾고(PubMed)== → ==모으고·인용하고(EndNote)== → ==비판적으로 읽는다(DLE)==. 마지막 단계에서는 연구 설계·통계·비뚤림을 알아야 "
      "\"이 논문을 내 환자에게 써도 되나\"를 판단할 수 있다(내적·외적 타당성). 교수님: \"AI가 요약해 줘도, 내가 알고 컨트롤하는 사람이어야 한다.\"",
  cols=[
   [("b", "🎙 교수님이 말한 기말 공부 포인트", """<ul><li>논문을 읽으려면 <b>① 주제 전문 지식 + ② 통계</b>가 필요 (11/24, 12/11)</li>
<li>Methods가 가장 중요 — \"Garbage in, garbage out\" (쓰레기가 들어가면 쓰레기가 나온다)</li>
<li>Primary endpoint가 설계 전체(대상·표본 크기)를 결정</li>
<li>CI는 <b>1을 포함하느냐</b>가 가장 중요 · RR(코호트) vs OR(환자-대조군) <b>구분</b></li>
<li>표와 그림을 먼저 보라 · 저자 결론은 과장될 수 있다</li>
<li>AI가 만든 참고문헌은 가짜·왜곡이 많다 → 원문 대조</li></ul>""")],
   [("y", "🎯 시험 형식 → 이 노트의 문제 유형", """<table class="t"><tr><th>형식</th><th>노트 표시</th><th>공략</th></tr>
<tr><td>객관식(15)</td><td><span class="tg n">객관식</span></td><td>"옳지 않은 것" → 보기마다 O/X와 틀린 이유</td></tr>
<tr><td>단답형(1)</td><td><span class="tg n">단답</span> <span class="tg n">빈칸</span></td><td>슬라이드 빈칸이 그대로 출제 포인트 → 마지막 장 빈칸 정답표</td></tr>
<tr><td>서술형(4)</td><td><span class="tg n">서술</span></td><td>족보: "최대한 자세하게 안 쓰면 많이 깎임" → 정의 → 내용 → 예 → 의미</td></tr></table>
<p style="font-size:.92em">중간고사 실제 구성(10/22): 20문항 = 객관식 15 · 단답 1 · 서술 4. 서술형 비중이 생각보다 커서 기말은 서술형 연습을 늘림.</p>""")],
   [("", "💡 이 문서 사용법", """<ol><li>요약 페이지를 정독 → 바로 뒤 개념문제로 확인</li>
<li>문제를 풀 때는 아래 초록 정답 칸을 손으로 가리고 ✎ 칸에 먼저 쓰기</li>
<li><span class="tg j">기출</span> = 선배 족보 주제, <span class="tg h">교수님 강조</span> = 녹취록에서 직접 짚은 것</li>
<li>서술형은 마지막 장 <b>모범답안 틀</b>을 그대로 외우기</li>
<li>시험 직전엔 <b>혼동 쌍 · 숫자 · 암기카드</b>만</li></ol>"""),
    ("p", "⚠ 슬라이드 표기 주의", """<ul><li>DLE 빈칸은 <b>정답본 [KU] DLE_2026.pdf</b> 기준 (배포용은 빈칸 버전)</li>
<li>DLE 24쪽 "Kruskal-Walis" → 정확히는 <b>Kruskal-Wallis</b></li>
<li>DLE 29쪽 제2종 오류 "H0가 거짓인데도 H1을 기각" → 정확히는 <b>H0가 거짓인데 H0를 채택(기각 못 함)</b> (31쪽 표는 정상)</li>
<li>EndNote 8쪽 순서 번호에 ③이 빠져 있음(①②④⑤⑥) — 내용 순서만 외우기</li>
<li>교수님 말실수: "귀납 가설" = 대립 가설, "CYP2C9" = CYP2C19</li></ul>""")]]),
 dict(t="s", cls="c0", ch="총정리", pt="JOKBO", title="족보 · 녹취록 분석 — 선배 족보 기말 주제 매칭", sl="Past exams", g="g1",
  cols=[
   [("", "📌 선배 족보 기말 주제 → 이 노트 매칭", """<table class="t"><tr><th>출제 주제 (족보 원문)</th><th>중요도</th><th>요약</th><th>문제</th></tr>
<tr><td>EndNote — Terms의 Library 잘 보기</td><td>★★★</td><td>p.{P:ENDNOTE ①}</td><td>Q4·Q5</td></tr>
<tr><td>EndNote — Reference 모양 (객관식)</td><td>★★★</td><td>p.{P:ENDNOTE ①}</td><td>Q6</td></tr>
<tr><td>EndNote — Flowchart</td><td>★★★</td><td>p.{P:ENDNOTE ②}</td><td>Q7 · 서술</td></tr>
<tr><td>EndNote — Reference 수집 Filter import 순서</td><td>★★★</td><td>p.{P:ENDNOTE ③}</td><td>Q8 · 서술</td></tr>
<tr><td>EndNote — Direct input의 저자정보 입력</td><td>★★★</td><td>p.{P:ENDNOTE ③}</td><td>Q9</td></tr>
<tr><td>EndNote — PDF import</td><td>★★</td><td>p.{P:ENDNOTE ③}</td><td>Q10</td></tr>
<tr><td>Research Article — NCI grade &gt;2 OM (교수님 EGF 논문)</td><td>★★★</td><td>p.{P:RESEARCH ARTICLE}</td><td>Q34–35</td></tr>
<tr><td>DLE form — Abstract 글자수</td><td>★★★</td><td>p.{P:DLE ③}</td><td>Q19</td></tr>
<tr><td>DLE form — Introduction에 필요한 항목 서술</td><td>★★★</td><td>p.{P:DLE ③}</td><td>Q20 · 서술</td></tr>
<tr><td>DLE form — 더 꼼꼼하게 확인해야 하는 연구 대상</td><td>★★</td><td>p.{P:DLE ④}</td><td>Q22</td></tr>
<tr><td>DLE form — Bias의 종류에 대해 잘 알기</td><td>★★★</td><td>p.{P:DLE ⑧}</td><td>Q31–32</td></tr>
<tr><td>DLE form — ITT와 PP 서술</td><td>★★★</td><td>p.{P:DLE ⑤}</td><td>Q25 · 서술</td></tr>
<tr><td>DLE form — 내적 타당성 vs 외적 타당성</td><td>★★★</td><td>p.{P:DLE ⑨}</td><td>Q33 · 서술</td></tr>
<tr><td>DLE form — RCT 장점</td><td>★★</td><td>p.{P:DLE ④}·{P:RESEARCH ARTICLE}</td><td>Q21 · 서술</td></tr></table>
<p style="font-size:.9em">족보 원문: "시험 보기 전, 마지막 진도까지 시험 보는 방식 · 서술형에서 최대한 자세하게 쓰는 것이 좋아요! 많이 안 쓰면 점수가 많이 깎입니다." · Research Article은 "잘 듣고 잘 필기하기".</p>""")]]),
 dict(t="s", cls="c0", ch="총정리", pt="LECTURE", title="녹취록 3회 분석 — 교수님이 직접 짚은 것", sl="Lecture recordings", g="g2",
  cols=[
   [("b", "🎙 녹취록 3회 — 교수님이 직접 짚은 것", """<p><b>11/6 EndNote</b></p><ul><li>zip을 꼭 풀고 설치 · Library = .enl + .Data, 같은 위치·같은 이름</li>
<li>Online search는 검색만 → 그룹 만들어 Add해야 저장</li><li>인용은 Delete로 지우지 말고 Edit &amp; Manage</li><li>보낼 땐 Convert to Plain Text (새 사본, 연동 끊김) · HWP는 연동 안 됨</li></ul>
<p><b>11/24 DLE ①</b></p><ul><li>논문 구조 · COI · ClinicalTrials.gov 사전 등록 · IRB · 표본 크기 사전 계산</li>
<li>교수님 EGF 논문: NCI grade ≥2 구내염이 primary endpoint → 실패</li><li>ITT vs PP · 척도 · 평균(SD) vs 중앙값(범위) · 검정 고르기 · 생존 분석</li></ul>
<p><b>12/11 DLE ② (마지막 수업)</b></p><ul><li>Type I/II · 검정력 · CI · ARR→RRR · RR vs OR · NNT/NNH · 37쪽 연습 계산</li>
<li>비뚤림 7가지 예시 · Discussion 뼈대 · 내적 vs 외적 타당성 · 참고문헌 AI 할루시네이션</li>
<li>DLE 과제는 원저(original article)로 · "과정을 본다"</li></ul>""")],
   [("p", "⚠ 참고만 (수업 범위 밖이라고 한 것)", """<ul><li>경제성 평가 4종 세부 — "제가 수업하는 내용 아니고요"</li><li>표본 크기 계산식 · 통계 세부 · funnel plot 그리는 법</li><li>평가 도구(AGREE II · GRADE · Johns Hopkins) — "참고로"</li></ul>
<p style="font-size:.9em">이름 정도는 알아 두되 깊이는 X. 객관식 보기로는 나올 수 있음.</p>""")]]),
]
