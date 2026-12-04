from parts import *
P = P5
E = [
dict(t="c", id="c22-ncycle", part=P, title="22장 큰 그림 · 질소 순환과 아나목스", sub="Nitrogen cycle · anammox · Ch22 Slides 2–7",
core="공기의 N₂는 사람이 못 쓴다. 세균이 <b>N₂ → NH₄⁺</b>(질소 고정)로 바꿔 줘야 생태계가 질소를 쓴다. 질소는 NH₄⁺ → 글루탐산·글루타민 → 아미노산 20개 → 헴·신경전달물질·뉴클레오타이드로 간다. <b>아나목스</b> 세균은 산소 없이 NH₄⁺ + NO₂⁻ → N₂.",
detail="""<p><b>22장 지도</b>: 22.1 질소 대사(고정·흡수) → 22.2 아미노산 합성 → 22.3 아미노산 유래 분자 → 22.4 뉴클레오타이드</p>
<table class="t"><tr><th>과정</th><th>변화</th><th>누가</th></tr>
<tr><td>질소 고정</td><td>N₂ → NH₄⁺ (0 → −3, 환원)</td><td>질소고정 세균 (뿌리혹박테리아, 아조토박터, 남세균)</td></tr>
<tr><td>질산화</td><td>NH₄⁺ → NO₂⁻ → NO₃⁻ (산화)</td><td>질산화 세균 (산소 필요)</td></tr>
<tr><td>탈질화</td><td>NO₃⁻ → N₂</td><td>탈질 세균 (무산소)</td></tr>
<tr><td><b>아나목스</b></td><td>NH₄⁺ + <b>NO₂⁻</b> → N₂ + 2H₂O</td><td>아나목스 세균 (<b>무산소</b>, 자유생활)</td></tr></table>
<p><b>아나목스</b> (슬라이드 6–7): 세균 안 막 주머니 <b>아나목소좀</b>에서 NO₂⁻ → NH₂OH, + NH₃ → <b>하이드라진(N₂H₄, 로켓 연료)</b> → N₂. 이때 나온 H⁺가 막에 기울기를 만들어 <b>ATP 합성효소</b>로 ATP (19장 화학삼투와 같은 원리). 최종 전자 수용체 = <b>아질산</b>. 하수처리에 이용.</p>
<p>식물은 흙의 NO₃⁻를 흡수해 <b>질산 환원효소 → 아질산 환원효소</b>로 다시 NH₄⁺로 환원해 쓴다.</p>""",
side=[("img", 105, "Ch22 슬라이드 5 — 질소 순환", 165),
      ("img", 107, "Ch22 슬라이드 7 — 아나목스 반응", 140),
      ("trap", "TB 22-2: 아나목스는 콩과 식물의 <b>공생균이 아니다</b>(정답 B). 공생균은 질소고정 세균(뿌리혹박테리아). 수업8에서 ‘nitrate’라고 들린 것도 실제는 <b>nitrite(NO₂⁻)</b>.")],
one="N₂ →(고정) NH₄⁺ →(질산화) NO₂⁻ → NO₃⁻ →(탈질) N₂. 아나목스: NH₄⁺ + NO₂⁻ → N₂H₄ → N₂, 무산소, H⁺ 기울기 → ATP."),

dict(t="c", id="c22-nfix", part=P, title="질소고정효소 — 전자 8개, ATP 16개, 산소에 약하다", sub="Nitrogenase complex · Ch22 Slides 8–11",
core="N₂ → 2NH₃는 ΔG'° = <b>−33.5 kJ/mol</b>로 유리하지만 N≡N이 너무 단단해 <b>활성화 에너지가 매우 높다</b>. 질소고정효소 복합체(<b>Fe 단백질 + MoFe 단백질</b>)가 전자 <b>8개</b>(6개는 N₂, 2개는 H₂)와 <b>ATP 16개</b>로 억지로 밀어붙인다. 산소에 비활성화된다.",
formula="<span class=\"fx\">N₂ + 10H⁺ + 8e⁻ + 16ATP → 2NH₄⁺ + 16ADP + 16Pᵢ + H₂</span>",
detail="""<ul><li><b>다이나이트로젠에이스 환원효소 (Fe 단백질)</b>: 4Fe-4S + ATP 자리. ATP 2개가 붙었다 가수분해될 때마다 전자 <b>1개</b>를 넘김 (ATP가 <b>구조 변화</b>를 일으킴)</li>
<li><b>다이나이트로젠에이스 (MoFe 단백질)</b>: <b>P 클러스터 → FeMo 보조인자</b>(Fe-S-Mo-호모시트르산)에서 N₂ 환원. 두 단백질 모두 <b>철</b> 함유 (TB 22-1 E, 22-5 B)</li>
<li>전자의 길: <b>피루브산</b> → 페레독신(또는 플라보독신) → 환원효소 → 다이나이트로젠에이스 → N₂</li>
<li><b>산소에 매우 약함</b> → 뿌리혹의 <b>레그헤모글로빈</b>이 O₂를 붙잡아 보호, 남세균은 이형세포에서만 고정</li></ul>
<p>숫자: N 하나 0 → −3, 두 개 → 전자 <b>6</b> + 필수 부산물 H₂에 전자 <b>2</b> = <b>8</b> / 전자 1개당 ATP 2 → <b>16</b>. 생물계에서 가장 비싼 반응 중 하나.</p>""",
side=[("img", 111, "Ch22 슬라이드 11 — 질소고정효소 복합체의 질소 고정", 185),
      ("trap", "“ΔG'°가 양수라서 ATP가 필요” ❌ — ΔG'°는 음수, ATP는 <b>활성화 에너지 장벽</b>을 넘기 위해. ‘N₂ 1몰에 ATP 1개’ ❌ (TB 22-1 정답 D)."),
      ("ana", "N≡N = <b>세 겹 자물쇠</b>. 열쇠공(Fe 단백질)이 ATP 동전 2개를 넣을 때마다 열쇠 하나(전자 1개)를 넘겨, 금고(FeMo 보조인자) 안에서 자물쇠를 연다.")],
one="N₂ + 8e⁻ + 16ATP → 2NH₄⁺ + H₂. Fe 단백질(4Fe-4S) + MoFe 단백질(FeMo 보조인자). 전자 = 피루브산 → 페레독신. 산소에 약함."),

dict(t="c", id="c22-gs", part=P, title="★ 글루타민 합성효소 — 질소가 들어오는 관문이자 조절점", sub="Glutamine synthetase · glutamate synthase · amidotransferases · Ch22 Slides 12–16",
core="NH₄⁺는 <b>글루탐산 + NH₄⁺ + ATP → 글루타민</b>(글루타민 합성효소)으로 들어오고, 세균은 <b>글루탐산 합성효소(GOGAT)</b>로 α-KG + 글루타민 → 글루탐산 2개. 이 효소는 8가지 산물의 <b>누적(협동) 억제</b>와 <b>아데닐화(= 비활성)</b> 두 겹으로 조절된다.",
formula="""<span class="fx">글루탐산 + NH₄⁺ + ATP → 글루타민 + ADP + Pᵢ + H⁺</span> (① 글루탐산 + ATP → γ-글루타밀 인산 ② + NH₄⁺ → 글루타민 + Pᵢ)<br>
<span class="fx">α-KG + 글루타민 + NADPH + H⁺ → 2 글루탐산 + NADP⁺</span> (글루탐산 합성효소)<br>
합: α-KG + NH₄⁺ + NADPH + ATP → 글루탐산 + NADP⁺ + ADP + Pᵢ""",
detail="""<p><b>① 누적 억제</b> (슬라이드 13): 글루타민의 질소를 쓰는 최종 산물 6가지 — <b>AMP, CTP, Trp, His, 카바모일 인산, 글루코사민 6-인산</b> — 와 <b>Gly, Ala</b>이 각각 조금씩 억제, 많을수록 더해짐.</p>
<p><b>② 공유 변형 — 아데닐화</b> (슬라이드 14): 소단위체 12개 각각의 Tyr에 AMP(<b>AT</b>, 아데닐릴전달효소). <y>아데닐화 = 비활성</y>. AT의 방향은 조절 단백질 <b>PII</b>가 정함: 질소 부족(α-KG·ATP ↑) → <b>UT</b>가 PII에 UMP(우리딜릴화) → AT가 탈아데닐화 → <b>활성</b> / 질소 넉넉(Gln·Pᵢ ↑) → PII–UMP 제거 → 아데닐화 → <b>비활성</b>.</p>
<p><b>③ 글루타민 아마이드기 전달효소</b> (슬라이드 15): 활성 부위 <b>Cys</b>가 글루타민을 공격 → 글루타밀-효소 <b>공유 중간체</b> + NH₃ → NH₃는 <b>터널</b>로 두 번째 활성 부위 → 수용체에 붙음, 산물 글루탐산. <pk>ATP로 글루타민을 활성화하지 않는다</pk>(TB 22-7). 퓨린·피리미딘·Trp·His·아미노당의 N 공급 → 아자세린·아시비신의 표적.</p>""",
side=[("img", 114, "Ch22 슬라이드 14 — 아데닐화 조절 (AT · PII · UT)", 175),
      ("img", 115, "Ch22 슬라이드 15 — 아마이드기 전달효소 (Cys · 터널)", 120),
      ("trap", "아데닐화(AMP 붙음) = <b>OFF</b>. “인산화”가 아님. TB 22-6: 글루타민 합성효소는 글루탐산 → 글루타민, 글루탐산 합성효소는 <b>α-KG → 글루탐산</b>(정답 E).")],
one="Glu + NH₄⁺ + ATP → Gln (GS) / α-KG + Gln + NADPH → 2Glu (GOGAT). GS: 8가지 누적 억제 + 아데닐화 = OFF (PII·UT·AT)."),

dict(t="c", id="c22-family", part=P, title="아미노산 합성 6가족 — 탄소 뼈대는 해당·TCA·PPP에서", sub="Amino acid biosynthetic families · Table 22-1 · Ch22 Slides 17–19",
core="20개 아미노산의 탄소 뼈대는 6개 전구체에서: <b>α-KG → E Q P R</b> · <b>3PG → S G C</b> · <b>OAA → D N M T K</b> · <b>피루브산 → A V L I</b> · <b>PEP + 에리트로스 4-인산 → F Y W</b> · <b>리보스 5-인산 → H</b>. 아미노기는 주로 <b>글루탐산</b>(아미노기 전달, PLP), 일부는 글루타민.",
detail="""<table class="t"><tr><th>전구체 (어디서)</th><th>아미노산</th><th>사람에겐</th></tr>
<tr><td>α-케토글루타르산 (TCA)</td><td>Glu, Gln, Pro, Arg</td><td>비필수 (Arg 조건부)</td></tr>
<tr><td>3-포스포글리세르산 (해당)</td><td>Ser, Gly, Cys</td><td>비필수 (Cys는 Met 필요)</td></tr>
<tr><td>옥살로아세트산 (TCA)</td><td>Asp, Asn, <b>Met, Thr, Lys</b></td><td>Asp·Asn만 비필수</td></tr>
<tr><td>피루브산 (해당)</td><td>Ala, <b>Val, Leu, Ile</b></td><td>Ala만 비필수</td></tr>
<tr><td>PEP + 에리트로스 4-인산 (해당 + PPP)</td><td><b>Phe, Trp</b>, Tyr</td><td>Tyr는 Phe에서</td></tr>
<tr><td>리보스 5-인산 (PPP)</td><td><b>His</b></td><td>필수</td></tr></table>
<p><b>필수 아미노산 9</b> (사람): His, Ile, Leu, Lys, Met, Phe, Thr, Trp, Val — 사람에겐 그 경로가 통째로 없어 <b>음식(단백질)</b>으로 먹어야 함 (TB 22-49).</p>
<p>18장 분해와 짝: 분해 끝(PRHEQ → α-KG, ND → OAA, ACWGST → 피루브산)이 합성 시작과 거의 같다. 탄소 뼈대 짝: <b>Ala = 피루브산, Glu = α-KG, Asp = OAA</b> (TB 22-50).</p>""",
side=[("img", 119, "Ch22 슬라이드 19 — 6가족 한눈에 (표 22-1)", 195),
      ("ana", "외우기: <b>“EQPR · SGC · DNMTK · AVLI · FYW · H”</b> — 6묶음."),
      ("tip", "TB 22-8: 비필수 아미노산 = 사람도 세균도 만들 수 있는 것(D). TB 22-56: 아미노산 → ‘부모’(세린·알라닌·아스파르트산·글루탐산·코리스민산) 짝짓기.")],
one="α-KG(EQPR) · 3PG(SGC) · OAA(DNMTK) · 피루브산(AVLI) · PEP+E4P(FYW) · R5P(H). 필수 9 = H I L K M F T W V."),

dict(t="c", id="c22-akg3pg", part=P, title="α-KG 가족과 3PG 가족 — Glu → Pro·Arg, 3PG → Ser → Gly·Cys", sub="Glutamate · proline · arginine · serine · glycine · cysteine · Ch22 Slides 20–27",
core="<b>α-KG → Glu → Gln · Pro · Arg</b>: 프롤린은 γ-세미알데하이드가 저절로 고리, 아르지닌은 N-아세틸로 고리를 막아 <b>오르니틴 → 요소 회로</b>로. <b>3PG → (산화 → 아미노 → 탈인산) Ser → Gly</b>(THF에 C1 넘김) · <b>Cys</b>(세균·식물은 황화물, 포유류는 <b>호모시스테인 + 세린</b>).",
detail="""<p><b>① α-KG 가족</b> (슬라이드 20–23)</p>
<ul><li><b>Pro</b>: Glu → (ATP) γ-글루타밀 인산 → (NAD(P)H) γ-세미알데하이드 → <b>저절로 고리(P5C)</b> → 환원 → Pro (TB 22-51)</li>
<li><b>Arg</b>: Glu에 아세틸기를 먼저 붙여 <y>고리 닫힘을 막고</y> 같은 단계 → N-아세틸오르니틴 → <b>오르니틴</b> → (<b>요소 회로</b>) 시트룰린 → 아르지니노숙신산 → Arg. 포유류는 오르니틴 δ-아미노전달효소로 오르니틴 ⇄ γ-세미알데하이드 → Pro.</li>
<li>그래서 <b>오르니틴·프롤린·아르지닌·글루탐산</b>은 서로 대사적으로 연결 (TB 22-11)</li></ul>
<p><b>② 3PG 가족</b> (슬라이드 24–27)</p>
<ul><li><b>Ser</b>: 3PG → (NAD⁺, 산화) 3-포스포하이드록시피루브산 → (Glu, 아미노기 전달) 3-포스포세린 → (−Pᵢ) Ser</li>
<li><b>Gly</b>: Ser의 β-탄소 → <b>THF</b> → N⁵,N¹⁰-메틸렌 THF (세린 하이드록시메틸전달효소, PLP) — 1탄소 단위의 주 공급원 → dTMP 합성으로</li>
<li><b>Cys</b>: 세균·식물 = 세린 → O-아세틸세린 + <b>S²⁻</b>(황산 → APS → PAPS → 아황산 → 황화물, NADPH) / 포유류 = <b>호모시스테인(Met에서) + 세린</b> → 시스타싸이오닌 → Cys + α-케토뷰티르산 (PLP)</li></ul>""",
side=[("img", 121, "Ch22 슬라이드 21 — 프롤린·아르지닌 (N-아세틸화)", 150),
      ("img", 125, "Ch22 슬라이드 25 — 3PG → 세린 → 글라이신", 150),
      ("tip", "TB 22-12: 포도당 C-1 표지 → 해당과정에서 C-1은 3PG의 <b>C-3</b>(인산 붙은 쪽) → 세린의 <b>R기 탄소(–CH₂OH)</b>(정답 C).")],
one="Glu →(고리) Pro / →(N-아세틸, 오르니틴, 요소 회로) Arg. 3PG → 산화 → 아미노 → 탈인산 = Ser → Gly(+THF), Cys(포유류: 호모시스테인 + Ser)."),

dict(t="c", id="c22-oaa", part=P, title="OAA · 피루브산 가족 — Asp β-세미알데하이드가 갈림길", sub="Asp · Asn · Lys · Met · Thr · Ala · Val · Leu · Ile · Ch22 Slides 28–37",
core="OAA → (아미노기 전달) <b>Asp</b> → Asn(Gln의 N) / → <b>Asp β-세미알데하이드</b> → ① Lys (DAP 경로) ② <b>호모세린</b> → Thr, Met. 피루브산 → <b>Ala</b>(ALT) / → (TPP, 아세토락트산 합성효소) Val·Leu, Thr(α-케토뷰티르산)과 함께 <b>Ile</b>. <pk>Asp β-세미알데하이드부터는 포유류가 못 한다</pk>(수업8).",
detail="""<ul><li><b>Asn</b>: Asp + <b>Gln</b> + ATP(→ AMP + PPᵢ) → Asn + Glu (아스파라진 합성효소) — 항암제 L-아스파라기네이스 연결</li>
<li><b>Asp → β-세미알데하이드</b>: 인산화(아스파토키네이스, ATP) → 환원(NADPH). 동질효소 A₁·A₂·A₃를 Lys·Thr·Met이 따로 억제 (효소 다중성)</li>
<li><b>Lys</b>: + 피루브산 → 고리 → 숙시닐 보호 → 아미노기 전달(Glu) → <b>meso-다이아미노피멜산</b>(세균 세포벽 재료) → 탈카복실화 → Lys. 곁사슬 N은 <b>글루탐산</b>에서 (TB 22-16)</li>
<li><b>호모세린</b> → Thr(호모세린 키네이스 → 트레오닌 합성효소, PLP) / → Met(+ Cys의 S → 시스타싸이오닌 → 호모시스테인 → <b>N⁵-메틸 THF + B₁₂</b>로 메틸화) — 그래서 THF가 없으면 <b>Met</b> 부족 (TB 22-15)</li>
<li><b>Ala</b>: 피루브산 + Glu ⇄ Ala + α-KG — <b>ALT(= GPT, SGPT)</b>, 간 기능 검사 지표</li>
<li><b>Val · Ile</b>: 피루브산 → (아세토락트산 합성효소, <b>TPP</b>) → 이성질화·환원 → 탈수 → 아미노기 전달(같은 효소 세트). Ile은 <b>Thr → α-케토뷰티르산</b>이 들어옴. <b>Leu</b>: α-케토아이소발레르산 + 아세틸-CoA → (TCA 첫머리 같은 3단계) → α-케토아이소카프로산 → Leu</li></ul>""",
side=[("img", 130, "Ch22 슬라이드 30 — Asp → β-세미알데하이드 갈림길", 140),
      ("img", 135, "Ch22 슬라이드 35 — 피루브산 · Thr → Ile · Val", 150),
      ("trap", "TB 22-13: OAA에서 탄소 뼈대가 오지 <b>않는</b> 것 = 프롤린(α-KG). TB 22-14: 호모세린 = <b>Met과 Thr의 공통 전구체</b>.")],
one="OAA → Asp → Asn / β-세미알데하이드 → Lys · 호모세린(→ Thr → Ile, → Met). 피루브산 → Ala(ALT), Val·Leu·Ile(TPP)."),

dict(t="c", id="c22-arom", part=P, title="방향족 가족과 히스티딘 — 시킴산 → 코리스민산, PRPP + ATP", sub="Shikimate · chorismate · tryptophan synthase · histidine · Ch22 Slides 38–44",
core="<b>PEP + 에리트로스 4-인산</b> → DAHP → <b>시킴산</b> → (PEP 하나 더) → <b>코리스민산</b>(핵심 갈림길) → ① 안트라닐산(Gln의 N) → + PRPP → 인돌 → <b>트립토판 합성효소</b>(세린, PLP, 인돌 터널) → Trp ② 프리펜산 → Phe / Tyr. <b>His</b>는 <b>PRPP + ATP</b>에서, 떨어져 나온 <b>AICAR</b>는 퓨린 합성으로 재활용.",
detail="""<ul><li><b>코리스민산까지</b> (슬라이드 39): PEP + E4P → DAHP → 3-다이하이드로퀸산 → 시킴산 → 시킴산 3-인산 → + PEP → EPSP(글리포세이트 표적) → <b>코리스민산</b>. 사람엔 없는 경로 → Phe·Trp 필수</li>
<li><b>Trp</b> (슬라이드 40–41): 코리스민산 + <b>Gln</b> → 안트라닐산(인돌 N = <b>Gln</b>, TB 22-17) → + PRPP → … → 인돌-3-글리세롤 인산 → <b>트립토판 합성효소</b>: α 소단위체가 인돌 + G3P로 자름(PLP ✕) → 인돌이 <b>터널</b>로 β 소단위체 → 세린 + PLP → 아미노아크릴산 중간체 + 인돌 → Trp (TB 22-55)</li>
<li><b>Phe·Tyr</b> (슬라이드 42): 코리스민산 → (뮤테이스) 프리펜산 → 탈수소(NAD⁺) → 4-하이드록시페닐피루브산 → Tyr / 탈수 → 페닐피루브산 → Phe. 포유류는 <b>Phe → Tyr</b>(페닐알라닌 하이드록실화효소, BH₄)만 가능 → PKU</li>
<li><b>His</b> (슬라이드 43–44): PRPP + <b>ATP</b> 축합 → … → Gln의 N 받으며 <b>AICAR</b>(→ 퓨린 합성) + 이미다졸글리세롤 인산 → … → 히스티디놀 → (NAD⁺ ×2) His. His의 N 하나는 ATP의 <b>퓨린 고리</b>에서 (TB 22-20)</li></ul>""",
side=[("img", 139, "Ch22 슬라이드 39 — 코리스민산 합성 (시킴산 경로)", 160),
      ("img", 141, "Ch22 슬라이드 41 — 트립토판 합성효소 (인돌 터널, PLP)", 130),
      ("tip", "TB 22-18: 에리트로스 4-인산 → <b>Phe</b>. TB 22-19: 방향족의 핵심 중간체 = <b>시킴산</b>. 수업8의 ‘erythrocyte 4-phosphate’ = <b>에리트로스</b> 4-인산(적혈구와 무관).")],
one="PEP + E4P → 시킴산 → 코리스민산 → Trp(Gln N + PRPP + Ser, 터널) / Phe·Tyr(프리펜산). His = PRPP + ATP → AICAR 재활용."),

dict(t="c", id="c22-aareg", part=P, title="아미노산 합성의 조절 — 되먹임의 네 가지 모양", sub="Feedback inhibition · concerted · sequential · enzyme multiplicity · Ch22 Slides 45–47",
core="경로의 첫 전념 단계 효소를 최종 산물이 억제한다. 산물이 여럿이면 <b>누적(협동) 억제</b>(GS), 갈림길이 있으면 <b>순차적 되먹임</b>, 같은 반응에 <b>동질효소 여러 개</b>(아스파토키네이스 A₁·A₂·A₃)를 두어 한 산물이 넘쳐도 다른 산물이 굶지 않게 한다.",
detail="""<table class="t"><tr><th>방식</th><th>뜻</th><th>예</th></tr>
<tr><td>단순 되먹임</td><td>최종 산물 ⊣ 첫 효소</td><td><b>Ile ⊣ 트레오닌 탈수효소</b></td></tr>
<tr><td><b>누적(협동) 억제</b></td><td>여러 산물이 각자 조금씩, 함께면 강하게</td><td>글루타민 합성효소 (8가지)</td></tr>
<tr><td><b>순차적 되먹임</b></td><td>산물 ⊣ 자기 갈림길 → 쌓인 갈림길 중간체 ⊣ 공동 첫 효소</td><td>AMP/GMP, Lys/Thr/Met</td></tr>
<tr><td><b>효소 다중성</b></td><td>같은 반응의 동질효소를 각기 다른 산물이 억제</td><td>아스파토키네이스 A₁·A₂·A₃</td></tr></table>
<p>목적: <y>한 산물이 넘친다고 공동 출발점을 꺼서 다른 산물까지 굶지 않게</y> (TB 22-57).</p>
<p><b>22.2 요약 5문장</b> (슬라이드 47): ① α-KG → Glu, Gln, Pro, Arg ② 비필수 3 + 필수 6이 OAA·피루브산에서 ③ 코리스민산이 Trp·Phe·Tyr의 핵심 중간체 ④ His는 퓨린 합성 전구체를 씀 ⑤ 알로스테릭 조절.</p>""",
side=[("img", 146, "Ch22 슬라이드 46 — 맞물린 조절 (Asp 가족)", 190),
      ("tip", "수업8: “All these reactions are regulated by various kinds of allosteric regulation and feedback inhibitions — concerted inhibition, sequential feedback inhibition.”")],
one="단순(Ile ⊣ Thr 탈수효소) · 누적(GS) · 순차적(갈림길) · 효소 다중성(아스파토키네이스)."),

dict(t="q", id="q22-family", part=P, kind=["chk", "bl"], title="아미노산 ↔ 부모 분자 짝짓기", src="개념확인 · TB 22-56 형식", sub="6가족을 손으로",
q="""각 아미노산의 탄소 뼈대 출발 물질(α-KG / 3PG / OAA / 피루브산 / 코리스민산 / 리보스 5-인산)을 쓰시오.<br>
(가) 프롤린 (나) 시스테인 (다) 트레오닌 (라) 류신 (마) 트립토판 (바) 히스티딘 (사) 라이신 (아) 글라이신""",
a="(가) α-KG (나) 3PG (다) OAA (라) 피루브산 (마) 코리스민산(PEP + E4P) (바) 리보스 5-인산(PRPP) (사) OAA (아) 3PG",
steps=[("α-KG = E Q P R → 프롤린", ""), ("3PG = S G C → 시스테인·글라이신", "세린을 거쳐."),
       ("OAA = D N M T K → 트레오닌·라이신", "Asp β-세미알데하이드."), ("피루브산 = A V L I → 류신", "α-케토아이소발레르산 + 아세틸-CoA."),
       ("코리스민산 → 트립토판", "PEP + 에리트로스 4-인산 → 시킴산."), ("리보스 5-인산 → PRPP → 히스티딘", "")],
one="EQPR · SGC · DNMTK · AVLI · FYW · H."),
]
