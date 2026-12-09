from parts import *

pairs = dict(t="r", id="f-pairs", html=f"""
<div class="hd"><span class="bd">FINAL ①</span><div class="tt"><h1>헷갈리는 짝 총정리 — 시험 직전 10분</h1><div class="sb">Confusing pairs · 다답형 O/X의 함정은 대부분 여기서 나온다</div></div><span class="pt">{PF}</span></div>
<div class="body"><div class="main full">
<table class="t"><tr><th style="width:21%">헷갈리는 짝</th><th>A</th><th>B</th></tr>
<tr><td>막 수용체 vs 핵 수용체</td><td>펩타이드·카테콜아민·에이코사노이드 · 2차 전령(cAMP·IP₃) · <b>빠름</b>·증폭</td><td>스테로이드·비타민 D·레티노이드·갑상샘·PPAR · 반응 요소 → 전사 · <b>느림</b>·오래</td></tr>
<tr><td>RIA vs ELISA</td><td>방사성 표지 호르몬과 비표지 호르몬이 항체에 <b>경쟁</b> → 표준 곡선</td><td>효소 달린 <b>2차 항체</b>가 1차 항체에 → 색 변화</td></tr>
<tr><td>K_d 크다 vs 작다</td><td>K_d ↑ = 약하게 결합</td><td>K_d ↓ = <b>강하게</b> 결합 · 스캐차드 기울기 −1/K_d, x절편 B_max</td></tr>
<tr><td>프로인슐린 vs 성숙 인슐린</td><td>단일 사슬, <b>C 펩타이드</b> 포함</td><td>C 펩타이드 잘림 → A·B 사슬 이황화결합</td></tr>
<tr><td>Tyr 유래 vs Trp 유래</td><td>카테콜아민(도파민·NE·E) · 갑상샘 호르몬 · 엔도르핀 N말단 <b>Tyr</b></td><td>세로토닌 · <b>멜라토닌</b> (교수님 “모두 Tyr” ⚠️)</td></tr>
<tr><td>레티날 vs 레티노산</td><td>시각(시스–트랜스 이성질화)</td><td>핵 수용체 → 성장·분화 · <b>아큐탄</b> = 임신 금기</td></tr>
<tr><td>T4 vs T3</td><td>요오드 4 · 많이 분비, 전구체</td><td>요오드 3 · <b>활성형</b> (T4 → T3 탈요오드)</td></tr>
<tr><td>백색 vs 갈색 지방</td><td>TAG 저장 · 미토 적음</td><td>미토 많음 · <b>써모제닌(UCP1)</b> → 짝풀림 → 열</td></tr>
<tr><td>백색 vs 적색 근육</td><td>fast-twitch · <b>무산소</b> · 글리코젠·포스포크레아틴 → 젖산 · 빨리 지침</td><td>slow-twitch · <b>유산소</b> · 미토·미오글로빈 많음 · 지방산 · 오래</td></tr>
<tr><td>심장 vs 뇌</td><td>완전 유산소, <b>지방산</b> 주 연료</td><td>지방산 ✕ → <b>포도당</b>, 굶으면 케톤체</td></tr>
<tr><td>인슐린 vs 글루카곤</td><td><b>β세포</b> · “잘 먹었다” · 저장 ↑</td><td><b>α세포</b> · “배고프다” · 글리코젠 분해·포도당신생·케톤체 (간만, 근육 ✕)</td></tr>
<tr><td>에피네프린 vs 코르티솔</td><td>급성 스트레스 · 초 단위 · 싸우거나 도망</td><td><b>만성</b> 스트레스 · 근육 단백질 분해·포도당신생 → 인슐린 저항성</td></tr>
<tr><td>ob/ob vs db/db</td><td><b>렙틴</b> 유전자 결함 → 렙틴 주사로 회복</td><td>렙틴 <b>수용체</b> 결함 → 렙틴 주사 무효</td></tr>
<tr><td>α-MSH vs NPY</td><td>POMC 뉴런 · <b>anorexigenic</b> · 덜 먹고 더 태움 · 렙틴 ⊕</td><td><b>orexigenic</b> · 많이 먹고 대사 ↓ · 렙틴·인슐린·PYY·GLP-1 ⊖ · 그렐린 ⊕</td></tr>
<tr><td>렙틴 vs 아디포넥틴</td><td>α-나선 · 지방 많으면 ↑ · JAK-STAT</td><td>β-가닥 · 비만이면 ↓ · <b>AMPK</b> 활성화 · 인슐린 감수성 ↑</td></tr>
<tr><td>AMPK vs mTORC1</td><td>에너지 부족(AMP ↑) → <b>이화 ↑ 동화 ↓</b></td><td>영양·성장인자(BCAA) → 동화·성장 ↑ · 암 · AMPK가 억제</td></tr>
<tr><td>PPARγ vs PPARα vs PPARδ</td><td>γ = 지방 조직 · 지방세포 분화 · 인슐린 감수성 (TZD)</td><td>α = 간 지방산 산화 · 굶주림 (피브레이트) · δ = 근육 지방산 산화·열</td></tr>
<tr><td>1형 vs 2형 당뇨</td><td>자가면역 β세포 파괴 · 인슐린 없음 · 주사 · 케톤산증</td><td>인슐린 저항성 · 비만·지질 부담 · 경구약 · 고삼투압 고혈당 상태</td></tr>
<tr><td>GLP-1 작용제 vs DPP-4 억제제</td><td>세마글루타이드·엑세나타이드 = GLP-1 흉내(분해 저항)</td><td>시타글립틴 = GLP-1 <b>분해</b> 효소를 막음</td></tr></table>
</div></div>""")

nums = dict(t="r", id="f-nums", html=f"""
<div class="hd"><span class="bd">FINAL ②</span><div class="tt"><h1>숫자 · 짝 카드 — 빈칸 문제는 여기서 나온다</h1><div class="sb">Numbers & mnemonics to memorize</div></div><span class="pt">{PF}</span></div>
<div class="body"><div class="main">
<table class="t"><tr><th>항목</th><th>숫자 · 짝</th></tr>
<tr><td>혈당 유지</td><td><b>4.5 mM</b> (≈ 81 mg/dL) · 4대 호르몬 = 인슐린 · 글루카곤 · 에피네프린 · 코르티솔</td></tr>
<tr><td>당뇨 진단</td><td>공복 <b>≥ 126</b> (전 단계 110–125) · 2시간 ≥ 200 · HbA1c <b>≥ 6.5 %</b> (5.7–6.4 전 단계)</td></tr>
<tr><td>BMI</td><td>체중(kg) / 키(m)² · <b>25</b> 미만 정상 · 25–30 과체중 · <b>30</b> 초과 비만</td></tr>
<tr><td>생존 일수 (70 kg)</td><td>지방 15 kg · 기초 대사 1,800 kcal/일 → 지방 ~75일 + 단백질 ~13일 + 글리코젠 ~1일 ≈ <b>89일</b></td></tr>
<tr><td>호르몬 K_d</td><td>µM–nM (작을수록 강함) · 스캐차드: 기울기 <b>−1/K_d</b>, x절편 <b>B_max</b></td></tr>
<tr><td>TRH 정제</td><td>양 <b>200만</b> · 돼지 <b>100만</b> 마리의 시상하부 · 트라이펩타이드</td></tr>
<tr><td>갑상샘 축</td><td><b>TRH</b>(시상하부) → <b>TSH</b>(뇌하수체 전엽) → <b>T4·T3</b>(갑상샘) · 요오드 4 / 3</td></tr>
<tr><td>POMC 산물</td><td><b>ACTH · α-MSH · β-엔도르핀</b> · β/γ-리포트로핀 · γ-MSH · Met-엔케팔린</td></tr>
<tr><td>비타민 D 활성화</td><td>피부(UV) → 간(<b>25</b>-OH) → 콩팥(<b>1,25</b>-(OH)₂D₃ = 칼시트리올)</td></tr>
<tr><td>퓨린 합성 아미노산 3</td><td><b>글루타민 · 아스파르트산 · 글라이신</b> (교수님 “시험 문제 내면?”)</td></tr>
<tr><td>당뇨 증상 · 케톤체</td><td>당뇨 증상 = 다식 · 다뇨 · 다갈 + 체중 감소 · 케톤체 = 아세톤 · 아세토아세트산 · β-하이드록시뷰티르산</td></tr>
<tr><td>렙틴 신호 순서</td><td>수용체 이합체 → <b>JAK</b> Tyr 인산화 → <b>STAT</b> 결합·인산화 → 이합체 → 핵 → POMC 전사</td></tr>
<tr><td>PPAR 짝</td><td>PPAR + <b>RXR</b> 이합체 → PPRE · γ = TZD · α = 피브레이트</td></tr></table>
</div><div class="side">
<div class="fbox"><div class="sec f">📐 꼭 써 볼 흐름 4개</div>
<span class="fx">포도당 → ATP ↑ → K_ATP 닫힘 → 탈분극 → Ca²⁺ 유입 → 인슐린 분비</span><br>(설포닐유레아 = K_ATP 차단)<br>
<span class="fx">Arg → NO → 가용성 구아닐릴 고리화효소 → cGMP → 평활근 이완</span><br>
<span class="fx">GI관 → 간문맥 → 간(CYP450) → 전신</span> = 초회 통과<br>
<span class="fx">근육 젖산 → 간 포도당신생 → 포도당 → 근육</span> = 코리 회로</div>
<div class="card ana"><div class="ct">🎈 한 문장 요약</div>23장 = 호르몬이라는 <b>명령서</b>로 간·지방·근육·뇌가 <b>분업</b>해 혈당 4.5 mM을 지키고, 지방이 넘쳐 신호가 안 먹히면(렙틴·인슐린 <b>저항성</b>) 비만과 2형 당뇨가 된다.</div>
</div></div>""")

drugs = dict(t="r", id="f-drugs", html=f"""
<div class="hd"><span class="bd">FINAL ③</span><div class="tt"><h1>약물 · 질환 총정리 — 23장 생화학 위의 약</h1><div class="sb">Drugs and diseases in hormonal regulation · 약대 시험 · 국시 대비</div></div><span class="pt">{PF}</span></div>
<div class="body"><div class="main full">
<table class="t"><tr><th style="width:22%">약 · 질환</th><th style="width:26%">표적 · 원인</th><th>생화학 근거 · 주의</th></tr>
<tr><td>설포닐유레아 (톨부타마이드 · 글리뷰라이드 · 글리메피라이드)</td><td>β세포 <b>ATP-개폐 K⁺ 채널</b> 차단</td><td>탈분극 → Ca²⁺ → 인슐린 분비 = “안 먹었는데도 잘 먹었다는 신호” · 저혈당 주의</td></tr>
<tr><td>메트포르민 (바이구아나이드)</td><td><b>AMPK</b> 활성화</td><td>간 포도당 생성 ↓ · 근육 포도당 흡수 ↑ · 운동도 AMPK</td></tr>
<tr><td>TZD (피오글리타존 · 로시글리타존)</td><td><b>PPARγ</b> 작용제</td><td>지방세포 분화·지방산 저장 ↑ → 인슐린 감수성 ↑, 아디포넥틴 ↑ · 체중 증가 · 트로글리타존 철회</td></tr>
<tr><td>피브레이트</td><td><b>PPARα</b> 작용제</td><td>간 지방산 산화 ↑ → 중성지방 ↓</td></tr>
<tr><td>GLP-1 작용제 (세마글루타이드 = 오젬픽 · 위고비, 엑세나타이드)</td><td>GLP-1 수용체</td><td>인슐린 분비 ↑ · NPY ⊖ → 식욕 ↓ · <b>지질 달아 알부민 결합</b> + 분해 자리 변형 → 지속 ↑ · 위고비 = 더 고용량</td></tr>
<tr><td>DPP-4 억제제 (시타글립틴)</td><td>GLP-1 <b>분해</b> 효소 억제</td><td>내 GLP-1을 오래 → 인슐린 분비 ↑ · 경구</td></tr>
<tr><td>SGLT2 억제제</td><td>콩팥 포도당 <b>재흡수</b> 억제</td><td>소변으로 포도당 배출 · 경구</td></tr>
<tr><td>인슐린 주사</td><td>인슐린 수용체</td><td>1형 필수 · 2형 진행 시</td></tr>
<tr><td>오피오이드 (모르핀)</td><td>μ-오피오이드 수용체</td><td>엔도르핀·엔케팔린과 구조 유사(Tyr로 시작) · 진통 + 다행감 → 중독 · 암성 통증엔 필수</td></tr>
<tr><td>아큐탄 (아이소트레티노인)</td><td>레티노산 핵 수용체</td><td>여드름약 · <b>임신 금기</b>(기형) · 임부엔 아세트아미노펜</td></tr>
<tr><td>니트로글리세린 · 실데나필</td><td>NO 공여 · PDE5 억제</td><td>cGMP ↑ → 혈관 확장</td></tr>
<tr><td>mTOR 억제제 (라파마이신)</td><td>mTORC1</td><td>세포 성장·단백질 합성 ✕ → 항암 · 면역 억제</td></tr>
<tr><td>비만 수술</td><td>위 절제 + 소장 연결</td><td>그렐린 ↓ · 흡수 ↓</td></tr>
<tr><td>갑상샘 항진 vs 저하</td><td>T3·T4 ↑ / ↓ (요오드 결핍 → 갑상샘종)</td><td>항진 = 불안·체중 ↓·더위 못 참음(여성 ~2 %) / 저하 = 피로·체중 ↑·추위</td></tr>
<tr><td>골다공증</td><td>비타민 D·에스트로젠 ↓</td><td>폐경 후 골밀도 ↓ → 햇빛 + 운동 · 모델 = 난소 제거 암컷 마우스</td></tr>
<tr><td>당뇨 합병증</td><td>고혈당 → 혈관 손상</td><td>망막병증(실명) · 신증(투석) · 신경병증(궤양·절단) · 심근경색·뇌졸중 · 케톤산증(1형) / 고삼투압 고혈당 상태(2형)</td></tr></table>
</div></div>""")

E = [pairs, nums, drugs]
