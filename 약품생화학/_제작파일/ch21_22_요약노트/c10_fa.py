from parts import *
P = P1
E = [
dict(t="c", id="c21-big", part=P, title="21장 큰 그림 — 남는 연료를 ‘기름’으로 저축한다", sub="Lipid biosynthesis · Ch21 Slides 2–3",
core="밥을 많이 먹어 남은 탄소는 <b>아세틸-CoA → 말로닐-CoA → 팔미트산(C16)</b>으로 바뀌어 중성지방(저장)·막 인지질(구조)·콜레스테롤(호르몬 원료)이 된다. 지방산 합성은 β-산화의 <b>거꾸로가 아니라 별도의 길</b>이다.",
detail="""<p><b>Lipid biosynthesis (리피드 바이오신세시스, 지질 생합성)</b> = 21장 전체. 17장에서 지방을 ‘태우는’ 법(β-산화)을 배웠다면 21장은 ‘만드는’ 법.</p>
<table class="t"><tr><th></th><th>합성</th><th>분해 (β-산화, 17장)</th></tr>
<tr><td>장소</td><td><b>세포질</b> (식물: 엽록체)</td><td><b>미토콘드리아 기질</b></td></tr>
<tr><td>효소</td><td>지방산 합성효소(FAS) — 한 덩어리</td><td>β-산화 효소 4종 — 따로따로</td></tr>
<tr><td>2탄소 단위</td><td><b>말로닐-CoA(3C)</b>가 붙고 CO<sub>2</sub> 1개 나감</td><td>아세틸-CoA(2C)로 잘려 나감</td></tr>
<tr><td>아실기 운반</td><td><b>ACP</b> (아실 운반 단백질)</td><td><b>CoA</b></td></tr>
<tr><td>전자</td><td><b>NADPH</b> 소비 (환원)</td><td>FAD · NAD<sup>+</sup> 환원 (산화)</td></tr>
<tr><td>β-하이드록시 중간체</td><td><b>D</b>-형</td><td><b>L</b>-형</td></tr></table>
<p>왜 길을 따로? 같은 길이면 만들자마자 분해되는 <y>헛바퀴(futile cycle)</y> → 장소·효소·조효소를 달리해 <b>따로따로 켜고 끈다</b>.</p>
<div class="term">＊[용어: 아세틸-CoA = 탄소 2개짜리 ‘연료 블록’. 포도당·아미노산·지방산 어느 쪽에서 와도 이 블록으로 모인다]</div>""",
side=[("img", 3, "Ch21 슬라이드 3 — 합성과 분해는 다른 길", 170),
      ("ana", "β-산화 = 기차를 <b>뒤 칸부터 2칸씩 떼어내기</b>(미토콘드리아 역). 합성 = 세포질 공장에서 <b>3칸짜리 블록(말로닐)을 붙이고 1칸(CO₂)을 버려 2칸씩 늘리기</b>."),
      ("tip", "TB 21-5 · 21-6 · 21-38 · 21-39: 합성 vs 분해 차이 4–5가지(장소, ACP/CoA, NADPH/NAD⁺, 말로닐, D/L)를 그대로 묻는다.")],
one="합성 = 세포질 · ACP · NADPH · 말로닐 · D형 / 분해 = 미토 · CoA · NAD⁺·FAD · 아세틸 · L형."),

dict(t="c", id="c21-acc", part=P, title="첫 관문 ACC — 아세틸-CoA에 CO₂를 붙여 말로닐-CoA로", sub="Acetyl-CoA carboxylase (ACC) · Ch21 Slides 4–5",
core="<b>ACC(아세틸-CoA 카복실화효소)</b>가 비오틴을 이용해 아세틸-CoA(2C)에 CO<sub>2</sub>(HCO<sub>3</sub><sup>−</sup>)를 붙여 <b>말로닐-CoA(3C)</b>를 만든다. ATP 1개가 들고, 이것이 지방산 합성의 <b>속도 결정 단계</b>다.",
formula="<span class=\"fx\">아세틸-CoA + HCO₃⁻ + ATP → 말로닐-CoA + ADP + Pᵢ</span>",
detail="""<p>ACC는 기능 도메인 3개 (동물은 한 폴리펩타이드, 세균은 단백질 3개):</p>
<ol><li><b>비오틴 카복실화효소</b>: HCO<sub>3</sub><sup>−</sup> + ATP로 <b>비오틴에 CO<sub>2</sub></b>를 붙임 (ATP 쓰임)</li>
<li><b>비오틴 운반 단백질(BCCP)</b>: Lys 곁사슬에 붙은 비오틴이 <b>긴 그네 팔</b>처럼 흔들려 이동</li>
<li><b>트랜스카복실화효소</b>: CO<sub>2</sub>를 아세틸-CoA에 넘김 → 말로닐-CoA</li></ol>
<p>말로닐의 CO<sub>2</sub>는 다음 단계(축합)에서 <y>다시 빠져나간다</y> → 탄소는 2개만 남지만, 탈카복실화가 축합 반응을 강하게 밀어 주는 ‘에너지 스프링’.</p>
<div class="term">＊[용어: 비오틴 = 비타민 B₇. 카복실기(–COO⁻)를 옮기는 효소의 단골 조효소 — 피루브산 카복실화효소(포도당신생)도 비오틴]</div>""",
example="""<b>Q.</b> ¹⁴CO<sub>2</sub>로 지방산을 합성하면 방사능은 지방산 어디에? (TB 21-3, 21-36)<br>
<b>Step 1</b> ¹⁴CO<sub>2</sub> → 말로닐-CoA의 <b>맨 끝 카복실기</b>에 들어감<br>
<b>Step 2</b> 축합(KS) 때 바로 그 카복실기가 <b>CO<sub>2</sub>로 떨어져 나감</b><br>
<b>Step 3</b> ∴ 지방산에는 방사능이 <b>전혀 없다</b>. (반대로 아세틸-CoA의 메틸 탄소를 표지하면 말로닐-CoA의 <b>C-2</b>로 — TB 21-35)""",
side=[("img", 5, "Ch21 슬라이드 5 — 흔들리는 비오틴 팔 (도메인 3개)", 190),
      ("ana", "비오틴 = <b>그네 탄 배달원</b>. 한쪽 작업대에서 CO₂를 받아 싣고, 흔들려 반대쪽 작업대에 내려놓는다."),
      ("trap", "ACC 반응에 <b>ACP는 필요 없다</b>(TB 21-2). ACP는 그다음 FAS 단계. 또 ‘말로닐-CoA를 말론산 + CoA로 만든다’도 틀림 — 출발은 아세틸-CoA + CO₂.")],
one="ACC: 아세틸-CoA + CO₂ + ATP → 말로닐-CoA. 조효소 비오틴, 속도 결정 단계, 붙인 CO₂는 곧 다시 떠난다."),

dict(t="c", id="c21-fas", part=P, title="지방산 합성효소(FAS)와 ACP — 한 덩어리 조립 라인", sub="Fatty acid synthase · acyl carrier protein · Ch21 Slides 6–7, 10",
core="척추동물의 <b>FAS I</b>은 도메인 7개가 한 폴리펩타이드에 있는 <b>이량체</b>. 자라는 사슬은 <b>ACP의 –SH</b>(4′-포스포판테테인 팔)와 <b>KS의 Cys–SH</b> 사이를 오가며 2탄소씩 길어진다.",
detail="""<table class="t"><tr><th></th><th>FAS I (척추동물·진균)</th><th>FAS II (식물·세균)</th></tr>
<tr><td>구조</td><td>도메인 7개가 <b>한 사슬</b>, 이량체</td><td>단계마다 <b>따로 된 효소</b></td></tr>
<tr><td>산물</td><td>팔미트산(16:0) 하나</td><td>여러 길이·불포화 지방산</td></tr></table>
<p><b>FAS I의 7개 도메인</b>: <b>MAT</b>(말로닐/아세틸-CoA-ACP 전달효소) · <b>KS</b>(β-케토아실-ACP 합성효소, 축합) · <b>KR</b>(β-케토아실 환원효소) · <b>DH</b>(β-하이드록시아실 탈수효소) · <b>ER</b>(에노일 환원효소) · <b>ACP</b> · <b>TE</b>(티오에스터레이스, 다 만들면 떼어냄)</p>
<p><b>ACP(acyl carrier protein, 아실 운반 단백질)</b>: Ser에 <y>4′-포스포판테테인</y>(비타민 <b>판토텐산</b> 유래, CoA에도 있는 같은 팔)이 붙어 있고 끝이 <b>–SH</b>. 사슬을 <b>티오에스터</b>로 매달고 도메인 사이를 그네처럼 이동.</p>
<div class="term">＊[용어: 티오에스터 = C(=O)–S 결합. 에너지가 높아 다음 반응이 잘 일어나게 ‘장전’된 상태]</div>""",
side=[("img", 7, "Ch21 슬라이드 7 — FAS I 도메인 7개", 180),
      ("img", 10, "Ch21 슬라이드 10 — ACP의 4′-포스포판테테인 팔", 130),
      ("tip", "ACP와 CoA의 공통점 = 판토텐산 유래 –SH 팔 (TB 21-6 A ‘판토텐산 유도체가 관여’ = 합성·분해 둘 다 O). ‘아실-CoA가 중간체’는 분해만(합성은 아실-ACP).")],
one="FAS I = 7도메인 한 사슬(이량체). 사슬은 ACP의 판테테인 –SH와 KS의 Cys –SH를 오가며 자란다."),

dict(t="c", id="c21-cycle", part=P, title="2탄소 붙이기 4단계 — 축합 → 환원 → 탈수 → 환원", sub="Condensation · reduction · dehydration · reduction · Ch21 Slides 8–19",
core="준비(MAT가 아세틸 → KS, 말로닐 → ACP) 후 ① <b>축합</b>(KS, CO<sub>2</sub> 방출) ② <b>환원</b>(KR, NADPH) ③ <b>탈수</b>(DH, H<sub>2</sub>O 방출) ④ <b>환원</b>(ER, NADPH) → 사슬을 KS로 옮기고 다음 말로닐 장전. 한 바퀴에 <b>탄소 2개</b>.",
detail="""<table class="t"><tr><th>단계</th><th>효소</th><th>변화</th><th>나가고 들어가는 것</th></tr>
<tr><td>준비</td><td>MAT</td><td>아세틸기 → <b>KS Cys–SH</b>, 말로닐기 → <b>ACP –SH</b></td><td>CoA 2개 나감</td></tr>
<tr><td>① 축합</td><td>KS</td><td>아세틸(2C) + 말로닐(3C) → <b>아세토아세틸-ACP(4C)</b></td><td><b>CO<sub>2</sub></b> 나감</td></tr>
<tr><td>② 환원</td><td>KR</td><td>C=O → <b>D-β-하이드록시</b>뷰티릴-ACP</td><td><b>NADPH</b></td></tr>
<tr><td>③ 탈수</td><td>DH</td><td>→ <b><i>trans</i>-Δ²-</b>뷰텐오일-ACP (크로토닐)</td><td><b>H<sub>2</sub>O</b> 나감</td></tr>
<tr><td>④ 환원</td><td>ER</td><td>이중결합 → 단일결합 → <b>뷰티릴-ACP(4C)</b></td><td><b>NADPH</b></td></tr>
<tr><td>자리 이동</td><td>—</td><td>뷰티릴 → KS, 새 말로닐 → ACP → 다음 바퀴</td><td></td></tr></table>
<p>β-산화(산화 → 수화 → 산화 → 티올분해)와 <y>정확히 거꾸로</y>의 화학. 단 중간체가 <b>D형</b>, 조효소가 <b>NADPH</b>.</p>""",
example="""<b>Q.</b> β-하이드록시뷰티릴-ACP → 뷰티릴-ACP 사이 중간체와 조효소는? (TB 21-37, 21-40)<br>
<b>Step 1</b> 탈수(DH): −H<sub>2</sub>O → <i>trans</i>-Δ²-뷰텐오일-ACP<br>
<b>Step 2</b> 환원(ER): + NADPH + H<sup>+</sup> → 뷰티릴-ACP + NADP<sup>+</sup><br>
<b>Step 3</b> 말로닐에서 온 탄소 = <b>ACP 쪽 2개</b>(C-1, C-2), 아세틸(프라이머)에서 온 것 = ω 쪽 끝 2개.""",
side=[("img", 9, "Ch21 슬라이드 9 — 2탄소 붙이는 4단계", 200),
      ("ana", "레고 조립: <b>붙이고(축합) → 다듬고(환원) → 물 빼고(탈수) → 다시 다듬고(환원)</b>. 한 블록 붙일 때마다 NADPH 연료 2통."),
      ("trap", "크로토닐(<i>trans</i>-2-뷰텐오산) 티오에스터는 합성·분해 <b>둘 다</b>에 나온다 → TB 21-5 A ‘합성에만’은 틀린 말이지만, 이 문항의 정답(틀린 것)은 D ‘분해는 세포질, 합성은 미토’(정반대).")],
one="축합(CO₂↑) → 환원(NADPH) → 탈수(H₂O↑) → 환원(NADPH). 한 바퀴 = 2C, NADPH 2."),

dict(t="c", id="c21-ledger", part=P, title="팔미트산(C16) 한 분자의 장부 — 왜 H₂O가 6개일까", sub="Overall reaction for palmitate · Ch21 Slides 20–21",
core="팔미트산 = 아세틸-CoA <b>1</b>(프라이머) + 말로닐-CoA <b>7</b> → 일곱 바퀴. NADPH <b>14</b>, CO<sub>2</sub> <b>7</b> 방출. 말로닐-CoA 7개를 만드는 데 ATP <b>7</b>. 물은 탈수로 7개 나오지만 마지막 가수분해에 1개 써서 <b>순 6개</b>.",
formula="""<span class="fx">아세틸-CoA + 7 말로닐-CoA + 14 NADPH + 14 H⁺ → 팔미트산 + 7 CO₂ + 8 CoA + 14 NADP⁺ + 6 H₂O</span><br>
<span class="fx">합치면: 8 아세틸-CoA + 7 ATP + 14 NADPH + 14 H⁺ → 팔미트산 + 8 CoA + 7 ADP + 7 Pᵢ + 14 NADP⁺ + 6 H₂O</span>""",
detail="""<ul><li>C16 ÷ 2 = 아세틸 단위 <b>8개</b> → 1개는 시작(KS에 붙는 프라이머), <b>7개</b>는 말로닐로 바꿔야 함 → ACC가 ATP <b>7</b>.</li>
<li>바퀴마다 NADPH 2 (KR, ER) × 7 = <b>14</b>.</li>
<li>바퀴마다 CO<sub>2</sub> 1 (축합) × 7 = <b>7</b> (= ACC가 붙였던 그 CO<sub>2</sub> → 순 CO<sub>2</sub>는 0).</li>
<li>물: 탈수로 7개 나옴 → 마지막에 <b>티오에스터레이스(TE)</b>가 ACP–S–팔미토일을 <b>가수분해</b>(H<sub>2</sub>O 1개 사용)해 유리 팔미트산 → <b>순 6</b>.</li></ul>
<p>FAS가 내놓는 건 <y>유리 팔미트산</y>. 연장·TAG 합성에 쓰려면 다시 CoA가 붙어 팔미토일-CoA가 된다.</p>""",
side=[("img", 21, "Ch21 슬라이드 21 — 전체 반응식", 180),
      ("tip", "숫자 카드: <b>1 + 7 / 14 NADPH / 7 ATP / 7 CO₂ / 6 H₂O</b>. 교수님이 수업6에서 “6이야 7이야? 확인해 봐”라고 숙제로 내신 바로 그 숫자."),
      ("trap", "NADH가 아니라 <b>NADPH</b>(TB 21-1: 필요 없는 것 = NADH).")],
one="1 아세틸 + 7 말로닐 → C16. NADPH 14 · ATP 7 · CO₂ 7 · H₂O 6(7 − TE 가수분해 1)."),

dict(t="c", id="c21-shuttle", part=P, title="재료 조달 — NADPH는 어디서, 아세틸-CoA는 어떻게 세포질로", sub="NADPH sources · citrate shuttle · Ch21 Slides 23–28",
core="합성은 <b>세포질</b>인데 아세틸-CoA는 <b>미토콘드리아</b>에서 생기고 막을 못 지나간다 → <b>시트르산</b>으로 바꿔 내보내는 <b>시트르산 셔틀</b>. NADPH는 <b>오탄당 인산 경로</b>와 <b>말산 효소</b>(식물은 명반응)에서.",
detail="""<p><b>① 시트르산 셔틀</b> (슬라이드 28)</p>
<ol><li>기질: 아세틸-CoA + OAA → (시트르산 합성효소) <b>시트르산(6C)</b></li>
<li>시트르산 수송체로 세포질로</li>
<li>세포질: <b>ATP-시트르산 분해효소</b>(ATP 사용) → <b>아세틸-CoA(2C) + OAA(4C)</b></li>
<li>OAA → (말산 탈수소효소, NADH) 말산 → (<b>말산 효소</b>) 피루브산 + CO<sub>2</sub> + <b>NADPH</b> → 피루브산은 미토로 돌아감 (또는 말산이 말산-α-KG 수송체로 돌아감)</li></ol>
<p>이 아세틸-CoA는 <y>지방산 산화가 아니라 피루브산·아미노산(알라닌 등)</y>에서 온 것 — 태운 지방을 다시 만들면 비효율이니까.</p>
<p><b>② NADPH 공급원</b> (슬라이드 25–26): <b>오탄당 인산 경로</b>(G6P → 리불로스 5-인산, <b>G6PD</b>) — 주 공급원 · <b>말산 효소</b>(말산 → 피루브산) · 식물은 <b>광합성 명반응</b>.</p>
<p><b>③ 장소의 차이</b>: 미토 = 분해(이화), <b>NADH ≫ NADPH</b> / 세포질 = 합성(동화), <b>NADPH ≫ NADH</b>. 연장·불포화·스테로이드·인지질 합성은 <b>소포체</b>.</p>""",
side=[("img", 28, "Ch21 슬라이드 28 — 시트르산 셔틀", 200),
      ("ana", "아세틸-CoA는 미토 문을 못 지나는 <b>큰 택배</b> → 시트르산이라는 <b>큰 상자</b>에 넣어 내보내고, 세포질에서 상자를 뜯어(ATP-시트르산 분해효소) 꺼낸다. 빈 상자(OAA)는 말산으로 접어 돌려보내며 덤으로 NADPH 한 장."),
      ("trap", "TB 21-9: ‘NADPH가 <b>핵</b>에서 말산 효소로 만들어진다’ ❌ — <b>세포질</b>. CoA는 막을 넘지 않는다(O).")],
one="아세틸-CoA → 시트르산으로 포장해 세포질로(시트르산 셔틀). NADPH = PPP(주) + 말산 효소."),

dict(t="c", id="c21-reg", part=P, title="조절 — ACC가 스위치, 합성과 산화는 서로 반대로", sub="Regulation of fatty acid synthesis · Ch21 Slides 29–30",
core="속도 결정 효소 <b>ACC</b>: <b>시트르산 ⊕</b>(중합해 섬유로 활성), <b>팔미토일-CoA ⊖</b>, <b>인슐린 ⊕</b>(탈인산화), <b>글루카곤·에피네프린 ⊖</b>(인산화). 합성 중 쌓인 <b>말로닐-CoA가 CPT1을 막아 β-산화를 끈다</b> — 상반(reciprocal) 조절.",
detail="""<table class="t"><tr><th>신호</th><th>ACC에 하는 일</th><th>의미</th></tr>
<tr><td><b>시트르산</b> ↑</td><td>알로스테릭 ⊕, 이량체 → <b>긴 섬유(중합체) = 활성형</b></td><td>TCA가 넘침 → 남는 탄소를 지방으로</td></tr>
<tr><td><b>팔미토일-CoA</b> ↑</td><td>⊖, 섬유 해체</td><td>산물이 충분 (되먹임)</td></tr>
<tr><td><b>인슐린</b></td><td>탈인산화 → ⊕</td><td>“배부르다, 저장하자”</td></tr>
<tr><td><b>글루카곤·에피네프린</b> (AMPK)</td><td>인산화 → ⊖</td><td>“배고프다/사자가 쫓아온다, 에너지가 필요해”</td></tr></table>
<p><b>상반 조절</b>: 합성이 돌면 말로닐-CoA ↑ → <y>카르니틴 아실전달효소 I(CPT1)</y> 억제 → 지방산이 미토로 못 들어가 β-산화 OFF. 반대로 굶을 때는 ACC OFF → 말로닐-CoA ↓ → β-산화 ON.</p>
<div class="term">＊[용어: CPT1 = 지방산을 미토콘드리아 안으로 들이는 ‘출입문’ 효소 (17장)]</div>""",
side=[("img", 30, "Ch21 슬라이드 30 — ACC 조절", 190),
      ("ana", "ACC는 <b>공장 정문</b>. 시트르산(원료 넘침)이 오면 직원들이 줄지어(중합) 일하고, 팔미토일-CoA(재고 넘침)가 오면 해산. 공장이 돌면 말로닐-CoA가 <b>소각장 문(CPT1)을 잠근다</b>."),
      ("tip", "TB 21-7: 속도 결정 단계 = <b>ACC 반응</b>. 축합(KS)이 아님.")],
one="ACC: 시트르산·인슐린 ON / 팔미토일-CoA·글루카곤·에피네프린 OFF. 말로닐-CoA ⊣ CPT1 → 합성 중엔 산화 OFF."),

dict(t="c", id="c21-desat", part=P, title="연장 · 불포화화 — 소포체에서 길이를 늘리고 이중결합을 넣는다", sub="Elongation · desaturation · mixed-function oxidase · Ch21 Slides 31–33",
core="팔미트산(16:0) → <b>소포체(·미토)</b>에서 말로닐-CoA로 2C씩 연장 → 스테아르산(18:0) … 아라키돈산(20:4). 이중결합은 <b>지방아실-CoA 불포화효소</b>가 넣는데, O<sub>2</sub> 하나로 <b>지방산과 NADPH를 함께 산화</b>하는 <b>혼합기능 산화효소</b>다. 포유류는 Δ9 너머에 이중결합을 못 넣어 <b>리놀레산·리놀렌산은 필수</b>.",
detail="""<p><b>① 연장</b>: 소포체 막 효소들. 같은 4단계(축합·환원·탈수·환원), 2C 공급원은 <b>말로닐-CoA</b>(아세틸-CoA가 직접 아님 — TB 21-8), 사슬은 CoA에 매달림.</p>
<p><b>② 불포화화</b>: 포유류 불포화효소는 <b>Δ⁴, Δ⁵, Δ⁶, Δ⁹</b> 자리만 → 팔미트산·스테아르산의 Δ9에 넣어 팔미톨레산·올레산. <y>Δ9 너머(Δ12, Δ15)는 불가</y> → <b>리놀레산(18:2 Δ9,12)</b>, α-리놀렌산(18:3)은 <b>식물에서 먹어야 함</b> → 아라키돈산(에이코사노이드 원료)의 출발점 (TB 21-10, 21-42).</p>
<p><b>③ 혼합기능 산화효소</b> (슬라이드 33): 전자 흐름 NADPH → <b>시토크롬 b₅ 환원효소(FAD)</b> → <b>시토크롬 b₅</b> → 불포화효소 → O<sub>2</sub>. O<sub>2</sub>의 전자 4개 중 2개는 지방산에서, 2개는 NADPH에서 → <b>2 H<sub>2</sub>O</b>. 두 기질을 동시에 산화 = mixed-function. <pk>ATP는 필요 없다</pk>(TB 21-11).</p>""",
side=[("img", 33, "Ch21 슬라이드 33 — 불포화효소의 전자 전달", 190),
      ("trap", "수업6(30:59)에서 교수님은 “불포화화 = 지방산이 <b>환원</b>”이라고 하셨지만, 이중결합을 만들면 지방산은 H 2개를 잃으니 <b>산화</b>. 환원되는 건 O₂(→ H₂O)."),
      ("ana", "불포화 지방산 = 꼬리가 <b>꺾인</b> 지방 → 빽빽이 못 쌓여 유동성·휘발성 ↑ (교수님: 향수·곤충 페로몬·메뚜기 이야기).")],
one="연장 = 소포체, 말로닐-CoA. 불포화 = O₂ + NADPH → cyt b₅ (혼합기능 산화효소, ATP ✕). Δ9 너머 불가 → 리놀레산 필수."),

dict(t="c", id="c21-eico", part=P, title="에이코사노이드 — 아라키돈산의 두 갈래와 NSAID", sub="Eicosanoids · COX · lipoxygenase · NSAIDs · Ch21 Slides 34–38",
core="막 인지질에서 떼어낸 <b>아라키돈산(20:4)</b>이 <b>COX</b>(고리형) → 프로스타글란딘·<b>트롬복세인</b>, <b>리폭시제네이스</b>(선형) → <b>류코트라이엔</b>. NSAID(아스피린·이부프로펜)는 COX를 막는다.",
detail="""<table class="t"><tr><th></th><th>고리형 경로</th><th>선형 경로</th></tr>
<tr><td>효소</td><td><b>COX</b>(사이클로옥시제네이스, 프로스타글란딘 H₂ 합성효소)</td><td><b>리폭시제네이스</b></td></tr>
<tr><td>산물</td><td>프로스타글란딘(통증·염증·열), <b>트롬복세인</b>(혈소판 응집)</td><td>류코트라이엔</td></tr>
<tr><td>작용</td><td>염증 → 해열·진통·소염의 표적</td><td><b>기도 평활근 수축 → 천식</b></td></tr>
<tr><td>약</td><td><b>NSAID</b>: 아스피린(비가역 아세틸화), 이부프로펜·나프록센(경쟁적)</td><td>류코트라이엔 억제제</td></tr></table>
<p>출발: 인지질 → (<b>포스포리페이스 A₂</b>) 아라키돈산 — <y>TAG 가수분해가 아님</y>(TB 21-12). 스테로이드(코르티코스테로이드)는 이 단계를 억제.</p>
<p><b>COX-1 vs COX-2</b> (수업6): 비선택적 NSAID는 COX-1까지 막아 <b>위장관 출혈</b> → 위장 보호제 병용. 그래서 COX-2 선택적 억제제: 바이옥스·벡스트라(<b>심장 부작용으로 퇴출</b>), <b>셀레콕시브</b>는 이부프로펜보다 위험이 높지 않아 생존.</p>""",
side=[("img", 35, "Ch21 슬라이드 35 — 고리형 경로와 아스피린", 175),
      ("img", 37, "Ch21 슬라이드 37 — 류코트라이엔과 천식", 115),
      ("trap", "아스피린은 아라키돈산 <b>합성</b>을 막는 게 아니라 <b>COX</b>를 막는다. 트롬복세인은 <b>고리형</b>(COX) 경로 — 그래서 이부프로펜이 트롬복세인 합성의 초기 단계를 막는다(TB 21-12 정답 A).")],
one="아라키돈산 → COX(고리: PG·트롬복세인, NSAID 표적) / 리폭시제네이스(선형: 류코트라이엔, 천식)."),

# ───────────── 개념확인
dict(t="q", id="q21-compare", part=P, kind=["chk", "bl"], title="지방산 합성 vs β-산화 표 채우기", src="개념확인 · TB 21-39 형식", sub="빈칸 8개 — 교수님 수업6 비교표",
q="""<table class="t"><tr><th></th><th>합성</th><th>β-산화</th></tr>
<tr><td>활성화(운반) 그룹</td><td>(가)</td><td>(나)</td></tr>
<tr><td>전자 운반 조효소</td><td>(다)</td><td>(라)</td></tr>
<tr><td>붙거나 떨어지는 단위</td><td>(마)</td><td>(바)</td></tr>
<tr><td>세포 내 장소 (동물)</td><td>(사)</td><td>(아)</td></tr></table>""",
a="(가) ACP (나) CoA (다) NADPH (라) NAD⁺·FAD (마) 말로닐(+ 프라이머 아세틸) (바) 아세틸 (사) 세포질 (아) 미토콘드리아 기질",
steps=[("운반: 합성은 FAS의 <b>ACP</b>, 분해는 <b>CoA</b>", "둘 다 판토텐산 유래 –SH 팔."),
       ("조효소: 합성은 환원 → <b>NADPH</b>, 분해는 산화 → <b>NAD<sup>+</sup>·FAD</b>", ""),
       ("단위: 합성은 <b>말로닐-CoA(3C)</b>로 넣고 CO<sub>2</sub>를 버려 2C, 분해는 <b>아세틸-CoA</b>로 떨어짐", ""),
       ("장소: 합성 <b>세포질</b>(식물 엽록체), 분해 <b>미토콘드리아 기질</b>", "TB 21-5 D는 이걸 뒤집어 놓은 틀린 보기.")],
one="ACP·NADPH·말로닐·세포질 ↔ CoA·NAD⁺·아세틸·미토."),

dict(t="q", id="q21-pal", part=P, kind=["chk", "calc"], title="스테아르산(C18)은 얼마나 들까?", src="개념확인 · 계산", sub="팔미트산 장부를 응용",
q="""FAS로 팔미트산(C16)을 만든 뒤 소포체에서 한 번 연장해 <b>스테아르산(C18)</b>을 만든다. 아세틸-CoA에서 출발할 때 필요한:<br>
(1) 말로닐-CoA 개수 = <span class="blank">(가)</span> &nbsp; (2) ATP(ACC) = <span class="blank">(나)</span> &nbsp; (3) NADPH = <span class="blank">(다)</span><br>
(4) 이 과정이 일어나는 세포 내 장소 두 곳 = <span class="blank">(라)</span>""",
a="(가) 8 (나) 8 (다) 16 (라) 세포질(FAS) + 소포체(연장)",
steps=[("C18 = 프라이머 아세틸 1(2C) + 말로닐 유래 2C × 8 → 말로닐 <b>8</b>", "팔미트산 7 + 연장 1."),
       ("말로닐 1개 = ACC의 ATP 1개 → <b>8</b>", ""),
       ("바퀴마다 NADPH 2 × 8 = <b>16</b>", "연장 효소도 같은 4단계(환원 2번)."),
       ("FAS = 세포질, 연장 = 매끈한 소포체", "")],
one="C2n 지방산: 말로닐 n−1, ATP n−1, NADPH 2(n−1)."),
]
