from parts import *

pairs = dict(t="r", id="f-pairs", html=f"""
<div class="hd"><span class="bd">FINAL ①</span><div class="tt"><h1>헷갈리는 짝 총정리 — 시험 직전 10분</h1><div class="sb">Confusing pairs · 다답형 O/X의 함정은 대부분 여기서 나온다</div></div><span class="pt">{PF}</span></div>
<div class="body"><div class="main full">
<table class="t"><tr><th style="width:21%">헷갈리는 짝</th><th>A</th><th>B</th></tr>
<tr><td>지방산 합성 vs β-산화</td><td>세포질 · ACP · NADPH · 말로닐 · <b>D</b>-β-하이드록시 · FAS 한 덩어리</td><td>미토 기질 · CoA · NAD⁺·FAD · 아세틸 · <b>L</b>형 · 효소 따로</td></tr>
<tr><td>ACC vs FAS</td><td>ACC: 아세틸-CoA + CO₂ + ATP → 말로닐-CoA, <b>비오틴</b>, 속도 결정, ACP ✕</td><td>FAS: 말로닐 + 아세틸 → 팔미트산, <b>ACP</b>(판토텐산), NADPH</td></tr>
<tr><td>KS vs ACP의 –SH</td><td>KS = <b>Cys</b>의 –SH (아세틸·자라는 사슬)</td><td>ACP = <b>4′-포스포판테테인</b>의 –SH (말로닐)</td></tr>
<tr><td>글리세롤 3-인산 vs G3P</td><td>글리세<b>롤</b> 3-인산: DHAP 환원, TAG·인지질 뼈대</td><td>글리세<b>르알데하이드</b> 3-인산: 해당·캘빈 중간체</td></tr>
<tr><td>COX vs 리폭시제네이스</td><td>고리형 → PG·<b>트롬복세인</b>, NSAID(아스피린 비가역)</td><td>선형 → <b>류코트라이엔</b> → 천식</td></tr>
<tr><td>코르티솔 vs TZD</td><td>지방 PEPCK ↓ → FFA ↑ → 인슐린 <b>저항성</b></td><td>PPARγ → PEPCK ↑ → FFA ↓ → 인슐린 <b>감수성</b></td></tr>
<tr><td>CDP-DAG 전략 vs CDP-머리 전략</td><td>CDP-DAG + 세린·이노시톨·글리세롤 → PS·PI·PG</td><td>CDP-콜린/에탄올아민 + DAG → PC·PE (케네디)</td></tr>
<tr><td>글리세로인지질 vs 스핑고지질</td><td>글리세롤 뼈대, 에스터 2, PA에서</td><td>스핑고신 뼈대(팔미토일-CoA + 세린), 아마이드, CDP-DAG ✕</td></tr>
<tr><td>ACAT vs LCAT</td><td>세포 안: 아실-CoA로 콜레스테롤 에스터화(저장)</td><td>혈장 HDL: <b>레시틴</b>의 아실기로 에스터화</td></tr>
<tr><td>머리-꼬리 vs 머리-머리</td><td>C5 + C10 → C15 (PPᵢ 1)</td><td>C15 + C15 → 스쿠알렌 C30 (PPᵢ 2, NADPH)</td></tr>
<tr><td>LDL vs HDL</td><td>CE 최다, ApoB-100, LDL 수용체, 말초로 공급, ≥ 160 위험</td><td>단백질 최다, ApoA-I, ABCA1·LCAT·SR-BI, 간으로 회수, &lt; 40 위험</td></tr>
<tr><td>가족성 고콜레스테롤혈증 vs 탕헤르병</td><td>LDL 수용체 결함 → LDL ↑</td><td>ABCA1 결함 → HDL 거의 없음</td></tr>
<tr><td>글루타민 합성효소 vs 글루탐산 합성효소</td><td>Glu + NH₄⁺ + ATP → Gln</td><td>α-KG + Gln + NADPH → 2 Glu (GOGAT)</td></tr>
<tr><td>아데닐화 vs 우리딜릴화</td><td>GS의 Tyr에 AMP = GS <b>OFF</b> (AT)</td><td>PII에 UMP (UT) → AT가 탈아데닐화 → GS <b>ON</b></td></tr>
<tr><td>사람 Cys vs 세균 Met</td><td>Met → 호모시스테인 + 세린 → Cys (S: Met → Cys)</td><td>Cys + 호모세린 → 호모시스테인 → Met (S: Cys → Met)</td></tr>
<tr><td>헴 합성 막힘: 앞 vs 뒤</td><td>ALA·PBG(선형) → 복통·신경</td><td>포르피린(고리) → 광과민·치아 형광</td></tr>
<tr><td>퓨린 vs 피리미딘 합성</td><td>PRPP <b>먼저</b>, Q·G·D·포밀 THF·CO₂ → IMP</td><td>고리 먼저(카바모일 인산 + Asp), PRPP <b>나중</b> → UMP</td></tr>
<tr><td>RNR 두 조절 자리</td><td>주 조절: ATP ⊕ / dATP ⊖ (전체)</td><td>기질 특이성: ATP→CDP·UDP, dTTP→GDP, dGTP→ADP</td></tr>
<tr><td>5-FU vs MTX</td><td>FdUMP → TS <b>자살 기질</b></td><td>DHFR <b>경쟁적</b> 억제 (트라이메토프림 = 세균 DHFR)</td></tr>
<tr><td>퓨린 vs 피리미딘 분해</td><td>→ <b>요산</b>(사람에서 멈춤) → 통풍</td><td>고리 열림 → NH₄⁺(<b>요소</b>) + 숙시닐-CoA</td></tr></table>
</div></div>""")

nums = dict(t="r", id="f-nums", html=f"""
<div class="hd"><span class="bd">FINAL ②</span><div class="tt"><h1>숫자 · 짝 카드 — 빈칸 문제는 여기서 나온다</h1><div class="sb">Numbers & mnemonics to memorize</div></div><span class="pt">{PF}</span></div>
<div class="body"><div class="main">
<table class="t"><tr><th>항목</th><th>숫자 · 짝</th></tr>
<tr><td>팔미트산 (C16)</td><td>아세틸-CoA <b>1</b> + 말로닐-CoA <b>7</b> · NADPH <b>14</b> · ATP <b>7</b> · CO₂ <b>7</b> · H₂O <b>6</b></td></tr>
<tr><td>FAS I</td><td>도메인 <b>7</b>(MAT·KS·KR·DH·ER·ACP·TE), 이량체</td></tr>
<tr><td>포유류 불포화효소</td><td>Δ<b>4, 5, 6, 9</b> → 리놀레산(18:2 Δ9,12)·리놀렌산 필수</td></tr>
<tr><td>아라키돈산</td><td><b>20:4</b> (Δ5,8,11,14) → 에이코사노이드</td></tr>
<tr><td>TG 회로 재에스터화</td><td><b>~75 %</b></td></tr>
<tr><td>아이소프렌 → 스쿠알렌</td><td>C<b>5</b> → C<b>10</b>(제라닐) → C<b>15</b>(파네실) → C<b>30</b>(스쿠알렌) → 콜레스테롤 C<b>27</b> · 메발론산 ATP <b>3</b></td></tr>
<tr><td>지질 기준 (2014 급여)</td><td>LDL <b>≥ 160</b> mg/dL 처방 · 기준치 70–130 · 정상 &lt; 100 · HDL <b>&lt; 40</b> 위험</td></tr>
<tr><td>아토르바스타틴</td><td>연 <b>120억 달러</b></td></tr>
<tr><td>ApoE4 위험</td><td>1개 <b>~3배</b> · 2개 <b>~8–12배</b> · 112·158번 아미노산</td></tr>
<tr><td>질소 고정</td><td>N₂ + 10H⁺ + <b>8e⁻</b> + <b>16 ATP</b> → 2NH₄⁺ + H₂ · ΔG'° <b>−33.5</b> kJ/mol</td></tr>
<tr><td>GS 누적 억제제</td><td><b>8</b>: AMP · CTP · Trp · His · 카바모일 인산 · 글루코사민 6-P · Gly · Ala</td></tr>
<tr><td>아미노산 6가족</td><td><b>EQPR · SGC · DNMTK · AVLI · FYW · H</b> · 필수 9 = H I L K M F T W V</td></tr>
<tr><td>퓨린 고리</td><td><b>Q</b>(N3, N9) · <b>G</b>(C4, C5, N7) · <b>D</b>(N1) · 포밀 THF(C2, C8) · CO₂(C6)</td></tr>
<tr><td>아미노산 유래 분자</td><td>크레아틴 <b>G·R·M</b> · 글루타티온 <b>E·C·G</b>(γ) · 헴 = Gly + 숙시닐-CoA · NO = Arg</td></tr>
<tr><td>ATCase</td><td>K₀.₅ <b>12 → 23</b> mM (CTP) · ATP가 되돌림</td></tr>
<tr><td>ADA 결핍</td><td>dATP <b>~100배</b> → RNR OFF → SCID</td></tr></table>
</div><div class="side">
<div class="fbox"><div class="sec f">📐 반응식 4개</div>
<span class="fx">아세틸-CoA + HCO₃⁻ + ATP → 말로닐-CoA</span><br>(ACC, 비오틴)<br>
<span class="fx">8 아세틸-CoA + 7 ATP + 14 NADPH → 팔미트산 + 6 H₂O …</span><br>
<span class="fx">Glu + NH₄⁺ + ATP → Gln</span> · <span class="fx">α-KG + Gln + NADPH → 2 Glu</span><br>
<span class="fx">dUMP + 메틸렌 THF → dTMP + DHF</span><br>(TS) → DHF + NADPH → THF (DHFR)</div>
<div class="card ana"><div class="ct">🎈 한 문장 요약</div>21장 = 남는 <b>아세틸-CoA</b>로 기름(지방산·TAG·막·콜레스테롤)을 짓고 혈액 트럭(지질단백질)으로 나른다. 22장 = <b>질소</b>를 들여와 아미노산을 짓고, 그 아미노산으로 헴·신경전달물질·DNA 재료를 만들고, 다 쓴 퓨린은 요산으로 버린다.</div>
</div></div>""")

drugs = dict(t="r", id="f-drugs", html=f"""
<div class="hd"><span class="bd">FINAL ③</span><div class="tt"><h1>약물 표적 총정리 — 21·22장 생화학 위의 약</h1><div class="sb">Drug targets in lipid, amino acid and nucleotide metabolism · 약대 시험 · 국시 대비</div></div><span class="pt">{PF}</span></div>
<div class="body"><div class="main full">
<table class="t"><tr><th style="width:20%">약</th><th style="width:26%">표적 · 작용</th><th>생화학 근거 · 주의</th></tr>
<tr><td>아스피린 · 이부프로펜 · 나프록센 (NSAID)</td><td><b>COX</b>-1·2 억제</td><td>PG·트롬복세인 ↓ · 아스피린은 비가역 아세틸화(저용량 = 혈전 예방) · COX-1 → 위장관 출혈</td></tr>
<tr><td>셀레콕시브 (바이옥스·벡스트라 퇴출)</td><td>COX-2 선택적</td><td>위장 부작용 ↓, 심혈관 위험 논란</td></tr>
<tr><td>로시글리타존 · 피오글리타존 (TZD)</td><td><b>PPARγ</b> 작용제</td><td>지방 PEPCK ↑ → FFA ↓ → 인슐린 감수성 ↑ · 비만·심부전·심근경색 위험</td></tr>
<tr><td>덱사메타손 · 프레드니솔론 (당질코르티코이드)</td><td>GR → 지방 PEPCK ↓</td><td>FFA ↑ → 인슐린 저항성, 스테로이드 당뇨 · 포스포리페이스 A₂ 억제(항염)</td></tr>
<tr><td>스타틴 (아토르바·심바·로바·프라바)</td><td><b>HMG-CoA 환원효소</b> 경쟁적 억제</td><td>메발론산 닮음 → SREBP → LDL 수용체 ↑ → LDL ↓ · 근육통·CK ↑ · CoQ10 ↓</td></tr>
<tr><td>아자세린 · 아시비신</td><td><b>글루타민 아마이드기 전달효소</b> (Cys 공격)</td><td>퓨린·CTP·Trp·His 합성 ✕ → 항암</td></tr>
<tr><td>L-아스파라기네이스</td><td>혈중 Asn 분해</td><td>ALL 세포는 아스파라진 합성효소가 약함</td></tr>
<tr><td>5-플루오로유라실 (→ FdUMP)</td><td><b>티미딜산 합성효소</b> 자살 기질</td><td>dTMP ✕ · DPD 결핍 시 독성 ↑</td></tr>
<tr><td>메토트렉세이트 · 아미노프테린</td><td><b>DHFR</b> 경쟁적 억제</td><td>THF ✕ → dTMP·퓨린 ✕ · 류코보린 구조 · 저용량은 주 1회</td></tr>
<tr><td>트라이메토프림</td><td><b>세균 DHFR</b> 선택적</td><td>+ 설파메톡사졸(코트리목사졸)</td></tr>
<tr><td>하이드록시유레아 · 젬시타빈</td><td><b>RNR</b> (Tyr 라디칼 소거 · 비가역)</td><td>dNTP ✕ → 백혈병·겸상적혈구병·고형암</td></tr>
<tr><td>마이코페놀산</td><td>IMP 탈수소효소</td><td>GMP ↓ → 림프구 억제(장기이식)</td></tr>
<tr><td>알로퓨리놀 (→ 옥시퓨리놀)</td><td><b>잔틴 산화효소</b> 자살 억제 (Mo)</td><td>요산 ↓ → 통풍 <b>예방</b> · HLA-B*5801 · 6-MP·아자티오프린 병용 시 용량 ↓ · 항암제 아님</td></tr>
<tr><td>레보도파 (+ 카비도파)</td><td>도파민 전구체 (BBB 통과)</td><td>파킨슨 · 말초 탈카복실화(PLP 효소) 억제</td></tr>
<tr><td>SSRI · MAO 억제제</td><td>세로토닌 재흡수 · 모노아민 분해</td><td>항우울 · MAOI + 티라민 → 고혈압 위기</td></tr>
<tr><td>벤조다이아제핀 · 졸피뎀 · 바르비투르산염 · 프로포폴</td><td>GABA_A 양성 알로스테릭 조절</td><td>수면·항불안·항경련 · 포르피린증에 바르비투르산염 금기</td></tr>
<tr><td>시메티딘 (H2) · 항히스타민 (H1)</td><td>히스타민 수용체 차단</td><td>위산 ↓ / 알레르기 · 시메티딘은 P-450 억제</td></tr>
<tr><td>니트로글리세린 · 실데나필</td><td>NO 공여 · PDE5 억제</td><td>cGMP ↑ → 혈관 확장 · 병용 금기(저혈압)</td></tr>
<tr><td>사이클로세린 · 플루오로알라닌</td><td>알라닌 라세메이스</td><td>세균 세포벽 D-Ala ✕ → 항생제</td></tr></table>
</div></div>""")

E = [pairs, nums, drugs]
