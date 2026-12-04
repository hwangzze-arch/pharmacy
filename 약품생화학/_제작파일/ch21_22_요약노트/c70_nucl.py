from parts import *
P = P7
E = [
dict(t="c", id="c22-purine", part=P, title="★ 퓨린 합성 — PRPP 위에서 고리를 쌓는다", sub="De novo purine synthesis · IMP → AMP/GMP · regulation · Ch22 Slides 67–75",
core="퓨린 고리 원자 = <b>Gln(Q) · Gly(G) · Asp(D)</b> + 포밀기(N¹⁰-포밀 THF) 2 + CO₂. 리보스 5-인산(PPP) → <b>PRPP</b> → PRPP <b>위에서</b> 11단계로 고리를 쌓아 <b>IMP</b> → AMP(Asp, GTP) / GMP(Gln, ATP). 첫 단계(글루타민-PRPP 아마이드기 전달효소)를 AMP·GMP·IMP가 되먹임 억제.",
detail="""<table class="t"><tr><th>출처</th><th>원자</th></tr>
<tr><td><b>Gln</b> 아마이드 N (2번)</td><td>N3, N9</td></tr><tr><td><b>Gly</b> (통째로)</td><td>C4, C5, N7</td></tr>
<tr><td>포밀기(<b>N¹⁰-포밀 THF</b>, 2번)</td><td>C2, C8</td></tr><tr><td><b>CO₂</b></td><td>C6</td></tr><tr><td><b>Asp</b></td><td>N1 (푸마르산으로 빠지며)</td></tr></table>
<p><b>경로</b>: ① PRPP + Gln → 5-포스포리보실아민 (<b>첫 전념 단계</b>) ② + Gly ③ + 포밀 THF ④ + Gln ⑤ 5각 고리 닫힘(AIR) ⑥ + CO₂ ⑦ + Asp ⑧ −푸마르산(<b>AICAR</b>) ⑨ + 포밀 THF ⑩ 6각 고리 닫힘 → <b>IMP</b>. 리보스에 붙는 N9는 <b>Gln</b>에서.</p>
<p><b>IMP → AMP</b>: + Asp + <b>GTP</b> → 아데닐로숙신산 → −푸마르산 / <b>IMP → GMP</b>: 산화(NAD⁺) → XMP → + <b>Gln</b> + ATP → GMP. <y>A를 만들 땐 G, G를 만들 땐 A</y>를 써서 균형.</p>
<p><b>조절</b> (슬라이드 74): PRPP 합성효소 ⊣ ADP · <b>글루타민-PRPP 아마이드기 전달효소 ⊣ AMP·GMP·IMP</b> · 갈림길에서 AMP ⊣ 자기 쪽, GMP ⊣ 자기 쪽 (순차적).</p>
<p><b>약</b> (슬라이드 75): 글루타민 흉내 <b>아자세린·아시비신</b> → 글루타민 아마이드기 전달효소의 Cys를 공격 → 퓨린·CTP·Trp 합성 차단(항암). 엽산 길항제(MTX)도 포밀 THF 단계를 막음.</p>""",
side=[("img", 171, "Ch22 슬라이드 71 — 퓨린 고리 원자의 출처", 150),
      ("img", 174, "Ch22 슬라이드 74 — 퓨린 합성 조절", 145),
      ("tip", "수업8 마지막 질문 “<b>PRPP 이외에 뭐가 필요했었죠?</b>” → Q · G · D + 포밀기 + CO₂. 교수님 판서 ‘G, D, Q’.")],
one="PRPP 위에서 Gln·Gly·Asp·포밀 THF·CO₂로 IMP → AMP(Asp, GTP) / GMP(Gln, ATP). 첫 효소 ⊣ AMP·GMP·IMP. 아자세린 = Gln 흉내."),

dict(t="c", id="c22-pyr", part=P, title="피리미딘 합성 — 고리 먼저, PRPP는 나중에", sub="De novo pyrimidine synthesis · ATCase · Ch22 Slides 76–77",
core="<b>카바모일 인산</b>(CO₂ + NH₃/Gln) + <b>Asp</b> → (<b>ATCase</b>) N-카바모일아스파르트산 → 고리 → 다이하이드로오로트산 → <b>오로트산</b> → + <b>PRPP</b> → OMP → <b>UMP</b> → UTP → (+ Gln의 N) <b>CTP</b>. <b>ATCase</b>는 CTP가 억제, ATP가 그 억제를 풀어 준다.",
detail="""<table class="t"><tr><th></th><th>퓨린</th><th>피리미딘</th></tr>
<tr><td>PRPP</td><td><b>처음</b>(그 위에서 고리 조립)</td><td><b>고리 완성 후</b>(오로트산 + PRPP)</td></tr>
<tr><td>재료</td><td>Gln·Gly·Asp·포밀 THF·CO₂</td><td><b>카바모일 인산 + Asp</b></td></tr>
<tr><td>첫 산물</td><td>IMP</td><td>UMP</td></tr>
<tr><td>THF</td><td>필요</td><td>(dTMP 만들 때만)</td></tr></table>
<p>사람은 <b>카바모일 인산 합성효소 II</b>(세포질, Gln 사용) — 요소 회로의 CPS I(미토, NH₃)과 구분. 처음 세 효소가 한 단백질(CAD), 세균 CPS는 <b>중간체 터널</b>.</p>
<p><b>ATCase 조절</b> (슬라이드 77): S자 곡선. <b>CTP</b>(피리미딘 최종 산물) → K₀.₅ 12 → 23 mM (억제), <b>ATP</b>(퓨린) → 억제 해제 → 퓨린·피리미딘 균형.</p>
<p>UMP·CMP·TMP의 공통 전구체 = <b>Asp</b> (TB 22-38). <b>오로트산뇨증</b> = 피리미딘 합성 결함(TB 22-35) → 유리딘 투여.</p>""",
side=[("img", 176, "Ch22 슬라이드 76 — 오로트산을 거친 UTP·CTP 합성", 170),
      ("img", 177, "Ch22 슬라이드 77 — ATCase: CTP ⊣, ATP ⊕", 125),
      ("tip", "TB 22-33 정답 B: 퓨린은 PRPP로 <b>시작</b>, 피리미딘은 PRPP를 <b>끝 무렵</b>에. TB 22-37: UMP의 N = <b>Asp + 카바모일 인산</b>.")],
one="카바모일 인산 + Asp → 오로트산 → + PRPP → UMP → UTP → CTP(Gln). ATCase: CTP ⊣, ATP ⊕."),

dict(t="c", id="c22-rnr", part=P, title="★ 리보뉴클레오타이드 환원효소(RNR) — DNA 재료를 만드는 하나의 효소", sub="Ribonucleotide reductase · mechanism · regulation · Ch22 Slides 78–83",
core="RNR이 <b>NDP의 2′-OH를 H로</b> 바꿔 dNDP를 만든다. 전자는 <b>NADPH → 티오레독신(또는 GSH → 글루타레독신)</b> → RNR의 Cys –SH. R2의 <b>티로실 라디칼</b>이 R1의 Cys를 –S•로 만들어 반응 시작. 한 효소가 네 가지를 다 만들어서 <b>주 조절 자리</b>(ATP ⊕, dATP ⊖)와 <b>기질 특이성 자리</b>로 균형을 맞춘다.",
detail="""<ul><li>기질 = <b>이인산(NDP)</b>: ADP, GDP, CDP, UDP → 효소는 <b>하나</b> (TB 22-39 정답 D ❌ ‘각각 따로’)</li>
<li><b>구조</b>: R1(α₂: 활성 부위 –SH, 주 조절 자리, 기질 특이성 자리) + R2(β₂: Fe–O–Fe + <b>Tyr•</b>)</li>
<li><b>메커니즘</b>: ① –S•가 3′-H를 빼앗아 3′-라디칼 ② 2′-OH 양성자화 ③ <b>H₂O로 빠져</b> 라디칼 안정화 양이온 ④ Cys 두 개가 전자 2개를 주고 <b>S–S</b> ⑤ 3′-H 돌려주고 라디칼 재생 ⑥ 티오레독신이 S–S → –SH</li></ul>
<table class="t"><tr><th>자리</th><th>결합</th><th>효과</th></tr>
<tr><td><b>주 조절 자리</b></td><td>ATP / <b>dATP</b></td><td>ATP → 전체 ON, <b>dATP → 전체 OFF</b></td></tr>
<tr><td><b>기질 특이성 자리</b></td><td>ATP·dATP</td><td>CDP·UDP 환원</td></tr>
<tr><td></td><td>dTTP</td><td>GDP 환원 ↑ (CDP·UDP ↓)</td></tr>
<tr><td></td><td>dGTP</td><td>ADP 환원 ↑</td></tr></table>
<p><b>ADA 결핍</b> → 아데노신 → <b>dATP 100배</b> → RNR 전체 OFF → dCTP·dTTP·dGTP 없음 → T·B 림프구 DNA 합성 ✕ → <b>SCID</b> (TB 22-68). 항암: <b>하이드록시유레아</b>(Tyr• 제거), 젬시타빈.</p>""",
side=[("img", 181, "Ch22 슬라이드 81 — RNR 메커니즘", 150),
      ("img", 183, "Ch22 슬라이드 83 — dNTP에 의한 조절", 145),
      ("trap", "수업8 ⚠️ “R2의 Tyr가 3′ 위치와 직접 반응” → Tyr•가 R1의 Cys를 <b>–S•</b>로 만들고, <b>–S•가 3′-H를 빼앗음</b>. 기질 특이성 자리 설명도 수업에선 단순화(위 표가 정확).")],
one="NDP →(RNR) dNDP, 2′-OH → H(물로 빠짐). 전자 NADPH → 티오레독신 → Cys. 주 조절: ATP ⊕ / dATP ⊖. 특이성: ATP→C·U, dTTP→G, dGTP→A. ADA 결핍 → dATP → SCID."),

dict(t="c", id="c22-dtmp", part=P, title="★ 티미딜산(dTMP)과 엽산 — 항암제의 표적", sub="Thymidylate synthase · DHFR · folate deficiency · 5-FU · methotrexate · Ch22 Slides 84–85",
core="dUMP + <b>N⁵,N¹⁰-메틸렌 THF</b> → (<b>티미딜산 합성효소</b>) <b>dTMP</b> + DHF → (<b>DHF 환원효소, NADPH</b>) THF → (세린 → 글라이신) 메틸렌 THF로 재충전. <b>엽산 결핍</b> → dTMP ↓ → DNA에 <b>U가 끼어듦</b> → 절단 → 거대적모구 빈혈·신경관 결손. 항암제: <b>5-FU(FdUMP)</b> → 티미딜산 합성효소, <b>메토트렉세이트</b> → DHFR.",
detail="""<p><b>dTTP까지</b> (TB 22-66): UMP → UDP → (RNR) dUDP → dUTP → (<b>dUTPase</b>) dUMP → (티미딜산 합성효소) dTMP → dTDP → dTTP. CDP → dCDP → dCTP → (탈아미노) dUTP 길도.</p>
<p>메틸렌 THF는 메틸기와 함께 <b>전자</b>도 줘서 DHF로 산화 → 그래서 DHFR로 되살려야 함. THF가 없으면 결국 <b>TMP</b>가 부족 (TB 22-41).</p>
<p><b>엽산 결핍</b> (플립드 Ch22-D): dTMP ↓, dUTP ↑ → DNA 중합효소가 T 자리에 <b>U</b> → 우라실-DNA 글라이코실레이스가 잘라내고 다시 채워도 또 U → 반복하다 <b>DNA 절단·조각</b> → 분열 정지 → 골수 <b>거대적모구 빈혈</b>, 임신 초기 <b>신경관 결손</b> → “임신하면 엽산을 반드시 영양제처럼”(수업8). B₁₂ 결핍은 메틸 함정으로 같은 결과.</p>
<table class="t"><tr><th>약</th><th>표적</th><th>방식</th></tr>
<tr><td><b>5-FU → FdUMP</b></td><td>티미딜산 합성효소</td><td><b>자살 기질</b> — –H 대신 –F를 못 떼서 효소·THF와 공유결합으로 갇힘</td></tr>
<tr><td><b>메토트렉세이트</b>, 아미노프테린</td><td>DHFR (사람)</td><td>강력한 <b>경쟁적 억제</b> → THF 재생 ✕</td></tr>
<tr><td><b>트라이메토프림</b></td><td>DHFR (<b>세균</b>)</td><td>세균 효소 선택적 → 항생제</td></tr></table>""",
side=[("img", 184, "Ch22 슬라이드 84 — 티미딜산 생합성과 엽산 회로", 160),
      ("img", 185, "Ch22 슬라이드 85 — 항암제 표적 (FdUMP · MTX)", 130),
      ("tip", "TB 22-67: 5-FU = 자살 기질, MTX = DHFR 경쟁적 억제. 고용량 MTX 후 <b>류코보린</b>으로 정상 세포 구조. 저용량 MTX는 <b>주 1회</b>.")],
one="dUMP + 메틸렌 THF →(TS) dTMP + DHF →(DHFR·NADPH) THF →(Ser→Gly) 메틸렌 THF. 엽산 ↓ → U 혼입 → 거대적모구 빈혈. 5-FU ⊣ TS, MTX ⊣ DHFR."),

dict(t="c", id="c22-salv", part=P, title="★ 구제 경로 · 퓨린 분해 · 통풍과 알로퓨리놀", sub="Salvage (APRT, HGPRT) · purine catabolism · gout · allopurinol · Ch22 Slides 86–92",
core="<b>구제</b>: 염기 + PRPP → NMP (APRT, <b>HGPRT</b>) — HGPRT 결핍 = <b>레쉬-니한 증후군</b>(’22 약시). <b>분해</b>: AMP → (ADA) 이노신 → <b>하이포잔틴 → 잔틴 → 요산</b>(둘 다 <b>잔틴 산화효소</b>, Mo). 사람은 요산에서 멈춤 → 쌓이면 <b>통풍</b>. <b>알로퓨리놀</b>(하이포잔틴 닮은꼴) → 옥시퓨리놀이 Mo에 붙어 <b>자살 억제</b>.",
detail="""<p><b>① 구제 경로</b> (슬라이드 86): 아데닌 + PRPP → AMP (APRT) · 구아닌/하이포잔틴 + PRPP → GMP/IMP (<b>HGPRT</b>). <b>레쉬-니한</b>: HGPRT 결핍 → PRPP ↑ + 재활용 못 한 퓨린 → <b>퓨린·요산 과다</b>, 신경 장애, <b>자해 행동</b>(X-연관).</p>
<p><b>② 퓨린 분해</b> (슬라이드 87): AMP → 아데노신 → (<b>ADA</b>) 이노신 → 하이포잔틴 → (XO) 잔틴 → (XO) <b>요산</b> / GMP → 구아노신 → 구아닌 → 잔틴. 다른 포유류는 요산 → <b>알란토인</b>(요산 산화효소) → … 사람은 그 효소가 없다. <b>ADA 결핍</b> = 면역결핍(SCID).</p>
<p><b>③ 통풍과 알로퓨리놀</b> (슬라이드 88–89, 플립드 Ch22-E): 요산 → <b>요산나트륨 결정</b>이 관절에 → 통풍 (TB 22-43 D). 알로퓨리놀 = 5각 고리 7·8번 원자 자리만 바뀐 하이포잔틴 → XO가 산화 → <b>옥시퓨리놀</b>이 Mo에 단단히 결합 → 효소 정지 → 요산 ↓, 쌓인 하이포잔틴·잔틴은 잘 녹아 배설 + HGPRT 재활용. “<b>이렇게 기억해 두시면 좋겠습니다</b>”(수업8). 통풍에 나쁜 음식: 과당·맥주·내장·멸치·새우 / 좋은 것: 체리·비타민 C·커피·우유·물.</p>
<p><b>④ 알란토인</b> (슬라이드 90): 보습·각질 용해·상처 치유 → <b>콘트라투벡스</b>(흉터 연고) 성분 — “기억해 두면 좋겠습니다”.</p>
<p><b>⑤ 피리미딘 분해</b> (슬라이드 91): 고리가 열려 NH₄⁺(→ <b>요소</b>) + β-아미노아이소뷰티르산 → 메틸말로닐 세미알데하이드 → <b>숙시닐-CoA</b>. 퓨린 → 요산, 피리미딘 → 요소.</p>""",
side=[("img", 187, "Ch22 슬라이드 87 — 퓨린 뉴클레오타이드 분해", 165),
      ("img", 188, "Ch22 슬라이드 88 — 알로퓨리놀", 125),
      ("trap", "TB 22-44: 항암제가 <b>아닌</b> 것 = 알로퓨리놀(통풍약). 단, 6-MP·아자티오프린과 병용 시 독성 ↑. 급성 발작 치료가 아니라 <b>예방약</b>, HLA-B*5801 주의.")],
one="구제: 염기 + PRPP → NMP (HGPRT 결핍 = 레쉬-니한). 분해: 하이포잔틴 →(XO) 잔틴 →(XO) 요산 → 통풍. 알로퓨리놀 → 옥시퓨리놀 ⊣ XO(Mo). 피리미딘 → 요소 + 숙시닐-CoA."),

dict(t="q", id="q22-drug", part=P, kind=["chk", "bl"], title="약 ↔ 표적 효소 짝짓기", src="개념확인 · 22.4 약물 총정리", sub="약대 시험·국시 단골",
q="""각 약의 표적 효소(또는 작용)를 쓰시오.<br>
(가) 아자세린·아시비신 (나) 5-플루오로유라실(FdUMP) (다) 메토트렉세이트 (라) 트라이메토프림 (마) 하이드록시유레아 (바) 알로퓨리놀 (사) 마이코페놀산 (아) L-아스파라기네이스""",
a="(가) 글루타민 아마이드기 전달효소 (나) 티미딜산 합성효소 (다) DHF 환원효소(사람) (라) DHF 환원효소(세균) (마) RNR(티로실 라디칼) (바) 잔틴 산화효소 (사) IMP 탈수소효소 (아) 혈중 Asn 분해",
steps=[("Gln 흉내 → 활성 부위 Cys 공격 → 퓨린·CTP·Trp 합성 ✕", "TB 22-69."), ("FdUMP = 자살 기질", ""),
       ("MTX = DHFR 경쟁적 억제 → THF ✕", "류코보린 구조."), ("트라이메토프림 = 세균 DHFR 선택적", "+ 설파메톡사졸."),
       ("하이드록시유레아 = R2의 Tyr• 소거", ""), ("알로퓨리놀 → 옥시퓨리놀 ⊣ XO", "통풍 예방."),
       ("마이코페놀산 = IMP → XMP 차단(GMP ↓)", "면역억제."), ("ALL 세포는 Asn 합성이 약해 혈중 Asn에 의존", "")],
one="Gln 흉내(아자세린) · TS(5-FU) · DHFR(MTX/트라이메토프림) · RNR(하이드록시유레아) · XO(알로퓨리놀)."),

dict(t="q", id="q22-rnr", part=P, kind=["chk", "multi"], title="RNR · 엽산 — 맞는 것 모두", src="개념확인 · 다답형 · 플립드 Ch22-C·D", sub="TB 22-39 · 22-41 · 22-68 응용",
q="""DNA 재료 합성에 대한 설명으로 <b>옳은 것을 모두</b> 고르시오.""" + opts(
"RNR은 뉴클레오사이드 일인산(NMP)에 작용한다.",
"dATP가 주 조절 자리에 결합하면 네 가지 NDP의 환원이 모두 억제된다.",
"ADA 결핍 환자는 dATP가 줄어 RNR이 과활성된다.",
"엽산이 부족하면 dUMP가 쌓여 DNA에 우라실이 잘못 들어갈 수 있다.",
"메토트렉세이트는 티미딜산 합성효소를 자살 억제한다."),
a="②, ④",
opx=ox(("①", False, "기질은 <b>이인산(NDP)</b>."), ("②", True, "dATP = 전체 OFF 스위치."),
       ("③", False, "ADA 결핍 → dATP <b>폭증</b> → RNR <b>억제</b> → SCID."), ("④", True, "dTMP ↓ → dUTP ↑ → U 혼입."),
       ("⑤", False, "MTX = <b>DHFR</b> 경쟁적 억제. 자살 억제는 5-FU(FdUMP) → 티미딜산 합성효소.")),
one="RNR 기질 NDP · dATP = 전체 OFF · ADA 결핍 → dATP ↑ → SCID · 엽산 ↓ → U 혼입 · MTX = DHFR."),
]
