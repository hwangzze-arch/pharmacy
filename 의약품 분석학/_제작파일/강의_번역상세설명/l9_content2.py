PAGES = [
# 16
dict(img=16, slide=16, title="카르보닐기의 IR — 종류별 파수 순서", sub="Amide < acid < ketone < aldehyde < ester < anhydride < acid chloride",
kw=["아마이드 ~1650", "카복실산 ~1710", "케톤 ~1715", "알데하이드 ~1730", "에스터 ~1740", "산무수물 ~1780", "산염화물 ~1800", "공명 ↓ · 수소결합 ↓ · 유발효과 ↑"],
sum="C=O 파수 순서: 아마이드(1650) < 카복실산(1710) < 케톤(1715) < 알데하이드(1730) < 에스터(1740) < 산무수물(1780) < 산염화물(1800). 아마이드는 N의 공명으로 C=O 단일결합 성질↑, 카복실산은 분자 간 수소결합으로 C=O 약화, 에스터·산무수물·산염화물은 O·Cl의 전자 끌기(유발효과)로 C=O 강화.",
tr="""<p><b>카르보닐기의 적외선 분광 스펙트럼</b></p>
<p>그림: 아마이드 (~1650 cm⁻¹) &lt; 카복실산 (~1710) &lt; 케톤 (~1715) &lt; 알데하이드 (~1730) &lt; 에스터 (~1740), 산무수물 (~1780), 산염화물 (~1800)</p>
<ul><li><b>카복실산</b>: 산 분자들 사이의 <b>수소결합</b>이 C=O 결합을 약화시킨다</li>
<li><b>에스터, 산무수물, 산염화물</b>: O와 Cl의 <b>유발 전자끌기 효과</b>(inductive electron withdrawing effect)가 C=O 결합을 강화시킨다</li></ul>""",
ex="""<table class="t"><tr><th>화합물</th><th>C=O (cm⁻¹)</th><th>기준(케톤 1715) 대비 이유</th></tr>
<tr><td><b>아마이드</b></td><td>~1650 (가장 낮음)</td><td>N 비공유전자쌍 <b>공명</b> (O=C-N ↔ ⁻O-C=N⁺) → C=O 단일결합 성질↑ → k↓</td></tr>
<tr><td><b>카복실산</b></td><td>~1710</td><td><b>분자 간 수소결합</b>(이량체) → C=O 약화</td></tr>
<tr><td>케톤</td><td>~1715</td><td>기준값</td></tr>
<tr><td>알데하이드</td><td>~1730</td><td>알킬이 하나뿐 → 전자 주는 효과 적음 → C=O 덜 약해짐 (+ 2850–2750 Fermi doublet)</td></tr>
<tr><td><b>에스터</b></td><td>~1740</td><td>-OR의 O가 <b>유발효과</b>로 전자 끌기 &gt; 공명 → k↑</td></tr>
<tr><td><b>산무수물</b></td><td>~1780 (1810·1760 두 개)</td><td>유발효과 큼 + 짝지음으로 두 띠</td></tr>
<tr><td><b>산염화물</b></td><td>~1800 (가장 높음)</td><td>Cl의 <b>강한 유발효과</b>, Cl은 공명 기여 작음</td></tr></table>
<ul><li>외우는 법: <b>“아-산-케-알-에-무-염”</b> (낮은 → 높은). 반응성 순서(산염화물이 가장 반응성 큼, 아마이드가 가장 안정)와 같은 방향이라 유기화학이랑 같이 외우면 편해.</li>
<li>같은 헤테로원자라도 <b>N은 공명(파수↓)</b>, <b>O·Cl은 유발(파수↑)</b>이 우세. N이 전기음성도가 낮아 전자쌍을 잘 내주기 때문.</li></ul>
<div class="box"><span class="tag">족보</span>순서 배열형, “C=O 파수가 가장 높은/낮은 것” 단골. 이유까지 묻는 주관식이면 <b>공명·수소결합·유발효과</b> 세 단어를 꼭 써.</div>"""),

# 17
dict(img=17, slide=17, title="카르보닐 예 ① — 케톤 · 카복실산 · 공액 케톤", sub="Isopropylacetone 1716 · isovaleric acid 1710 · mesityl oxide 1690",
kw=["Isopropylacetone 1716 (케톤)", "Isovaleric acid 1710 (산)", "Mesityl oxide 1690 (α,β-불포화)", "C=C 1662"],
sum="실제 스펙트럼 비교: 포화 케톤 isopropylacetone 1716, 카복실산 isovaleric acid 1710(+ 넓은 O-H), α,β-불포화 케톤 mesityl oxide 1690(공액으로 ↓)과 C=C 1662.",
tr="""<p><b>카르보닐기의 적외선 분광 스펙트럼</b></p>
<ul><li><b>Isopropylacetone</b> (4-메틸-2-펜탄온): <b>1716 cm⁻¹</b> (C=O, s)</li>
<li><b>Isovaleric acid</b> (3-메틸뷰탄산): <b>1710 cm⁻¹</b> (C=O, s)</li>
<li><b>Mesityl oxide</b> (4-메틸-3-펜텐-2-온): <b>1690 cm⁻¹</b> (C=O, s), <b>C=C (1662)</b></li></ul>
<p>그림: 세 화합물의 IR 스펙트럼, 가로축 파수 (cm⁻¹), 세로축 투과율 (%)</p>""",
ex="""<ul><li>세 개 모두 탄소 골격이 비슷(C5–C6, 아이소프로필기)해서 <b>C=O 주변 환경만</b> 비교하는 좋은 예야.</li></ul>
<table class="t"><tr><th>화합물</th><th>구조 특징</th><th>C=O</th><th>다른 단서</th></tr>
<tr><td>Isopropylacetone</td><td>포화 케톤</td><td><b>1716</b></td><td>O-H 없음, C-H 3000 아래만</td></tr>
<tr><td>Isovaleric acid</td><td>카복실산</td><td><b>1710</b> (수소결합 ↓)</td><td><b>3300–2500 아주 넓은 O-H</b></td></tr>
<tr><td>Mesityl oxide</td><td><b>α,β-불포화</b> 케톤 (C=C-C=O)</td><td><b>1690</b> (공액 ↓)</td><td><b>C=C 1662</b> (공액으로 강해짐)</td></tr></table>
<ul><li>케톤과 산은 C=O가 6 cm⁻¹밖에 차이 안 나서 C=O만으로 구별 못 해 → <y>O-H 띠의 유무</y>로 구별.</li>
<li>Mesityl oxide: 6번 “공명” 예시(1715 → 1675–1680) 그대로. 보통 지방족 C=C는 약한데(15번 1650 w) <b>C=O와 공액</b>되면 극성이 생겨 강하게 보여.</li></ul>"""),

# 18
dict(img=18, slide=18, title="카르보닐 예 ② — 분자 내 수소결합 · 방향족 공액", sub="Salicylic acid 1662 vs benzoic acid 1686",
kw=["Salicylic acid 1662", "분자 내 수소결합", "Benzoic acid 1686", "방향족 공액 → C=O ↓"],
sum="Salicylic acid(1662)는 ortho-OH가 C=O와 분자 내 수소결합을 해서 C=O가 더 약해져 Benzoic acid(1686)보다 낮아. 방향족 카르보닐은 고리의 π 오비탈과 C=O의 π 오비탈이 겹쳐(공액) 포화 카르보닐보다 파수가 낮아.",
tr="""<p><b>카르보닐기의 적외선 분광 스펙트럼</b> — 수소결합(hydrogen bond)</p>
<ul><li><b>Salicylic acid</b>: <b>1662 cm⁻¹</b> (C=O, s) — 그림: ortho-OH의 H와 C=O의 O 사이 수소결합</li>
<li><b>Benzoic acid</b>: <b>1686 cm⁻¹</b> (C=O, s)</li>
<li>방향족 카르보닐은 방향족 고리의 π 오비탈과 카르보닐의 π 오비탈이 <b>중첩</b>되어 결합이 약해지므로 흡수 파수가 포화 카르보닐에 비해 <b>감소</b></li></ul>""",
ex="""<p>카복실산 C=O를 단계별로 내려가는 걸로 정리하면:</p>
<table class="t"><tr><th>화합물</th><th>C=O</th><th>더해진 효과</th></tr>
<tr><td>지방족 카복실산 (isovaleric acid)</td><td>1710</td><td>분자 간 수소결합</td></tr>
<tr><td><b>Benzoic acid</b></td><td><b>1686</b></td><td>+ <b>방향족 공액</b> (π-π 중첩)</td></tr>
<tr><td><b>Salicylic acid</b></td><td><b>1662</b></td><td>+ <b>분자 내 수소결합</b> (ortho-OH, 6원 고리)</td></tr></table>
<ul><li><b>분자 내 vs 분자 간 수소결합</b> 구별법: 분자 간은 <b>농도</b>를 묽히면(CCl₄ 희석) 사라짐(19번), 분자 내는 <b>희석해도 그대로</b>. 살리실산의 띠가 희석해도 안 변하면 분자 내라는 증거.</li>
<li>7번 아스피린(아세틸살리실산)의 카복실 C=O는 1690 → OH가 아세틸화돼서 분자 내 수소결합이 없어지니까 살리실산(1662)보다 높아. 연결해서 기억해.</li></ul>
<div class="box"><span class="tag">족보</span>“살리실산이 벤조산보다 C=O 파수가 낮은 이유” → <b>분자 내 수소결합으로 C=O 결합 약화(k↓)</b>. 서술형 1–2줄로 바로 써지게.</div>"""),

# 19
dict(img=19, slide=19, title="알코올 O-H — 수소결합과 띠 모양", sub="Cyclohexanol: neat 3331 (broad, s) vs CCl₄ solution 3623 (sharp, w)",
kw=["알코올 O-H 3300–3400 (강함)", "Neat 3331 넓음", "분자 간 수소결합", "CCl₄ 용액 3623 좁음·약함", "자유 O-H"],
sum="알코올 O-H는 대개 3300–3400에서 강하게 나와. Cyclohexanol을 그대로(neat) 찍으면 분자 간 수소결합으로 결합이 약해지고 길이가 들쭉날쭉해 3331에서 넓게, CCl₄로 묽히면 수소결합 확률이 떨어져 원래 O-H가 3623에서 좁게(약하게) 나와.",
tr="""<p><b>알코올성 수산화기의 적외선 분광 스펙트럼</b></p>
<p>대부분의 알코올의 O-H기는 <b>3300–3400 cm⁻¹</b>에서 강한 흡수띠를 보임</p>
<p><b>Cyclohexanol</b></p>
<ul><li><b>Neat</b>: <b>3331 cm⁻¹</b> (O-H, s) — <b>분자 간 수소결합</b>의 영향으로 결합 세기가 약해지고 결합 길이가 유동적이어서 흡수띠의 선폭이 <b>넓음</b></li>
<li><b>CCl₄ 용액</b>: <b>3623 cm⁻¹</b> (O-H, w) — 분자 간 수소결합 확률이 떨어져 원래의 O-H 결합에 대한 흡수띠가 나타남</li></ul>""",
ex="""<table class="t"><tr><th></th><th>Neat (순수 액체)</th><th>CCl₄ 묽은 용액</th></tr>
<tr><td>수소결합</td><td>분자 간 수소결합 많음</td><td>거의 없음 (<b>자유 O-H</b>)</td></tr>
<tr><td>파수</td><td><b>3331</b> (낮음)</td><td><b>3623</b> (높음)</td></tr>
<tr><td>모양</td><td><b>넓음(broad)</b></td><td><b>날카로움(sharp)</b></td></tr>
<tr><td>세기</td><td>강함</td><td>약함 (농도 낮음)</td></tr></table>
<ul><li><b>왜 낮아지나?</b> O-H···O 수소결합이 H를 끌어당겨 O-H 결합이 길어지고 약해짐(k↓) → 파수↓.</li>
<li><b>왜 넓어지나?</b> 수소결합 길이·세기가 분자마다 제각각(이량체, 삼량체, 사슬…) → 여러 파수의 흡수가 겹쳐 넓은 띠.</li>
<li>15번 표의 “수소결합이 없으면 <b>3650–3600에서 좁은 흡수대</b>”가 바로 이 3623이야. CCl₄를 쓰는 이유(9번)도 여기서 확인.</li>
<li>카복실산 O-H는 이량체로 수소결합이 더 강해서 <b>3300–2500</b>까지 훨씬 넓게 퍼져.</li></ul>
<div class="box"><span class="tag">족보</span>“같은 화합물인데 측정 조건에 따라 O-H 띠가 달라지는 이유” → 분자 간 수소결합. 넓이·위치·세기 세 가지 다 비교할 수 있게.</div>"""),

# 20
dict(img=20, slide=20, title="아민과 아마이드의 N-H", sub="N-Ethylpropylamine vs propionamide",
kw=["N-H 3200–3400", "O-H보다 수소결합 약함", "2차 아민 → N-H 1개", "NH₂ → 2개 띠", "Propionamide C=O 1650"],
sum="N-H도 수소결합을 하지만 O-H만큼 흔하지 않아 띠가 덜 넓어. NH·NH₂는 3200–3400에서 비교적 강하게 나와. 2차 아민(N-ethylpropylamine)은 N-H가 하나라 띠 하나, 1차 아마이드(propionamide)는 NH₂라 띠 두 개 + C=O 1650.",
tr="""<p><b>아민과 아마이드기의 적외선 분광 스펙트럼</b></p>
<ul><li>N-H 결합은 분자 간 수소결합을 형성할 수 있지만 <b>O-H처럼 발생 빈도가 높지 않음</b></li>
<li>NH 또는 NH₂기가 <b>3200–3400 cm⁻¹</b>에서 비교적 강한 흡수띠를 보임</li></ul>
<ul><li><b>N-Ethylpropylamine</b>: 3400–3200 cm⁻¹ (N-H)</li>
<li><b>Propionamide</b>: 3400–3200 cm⁻¹ (N-H), <b>두 개의 흡수띠</b> / <b>1650 cm⁻¹</b> (C=O, s)</li></ul>""",
ex="""<table class="t"><tr><th>종류</th><th>N-H 수</th><th>3400–3200 띠</th><th>이유</th></tr>
<tr><td>1차 아민 R-NH₂ / 1차 아마이드 R-CONH₂</td><td>2</td><td><b>2개</b></td><td>NH₂의 <b>비대칭(높음)·대칭(낮음)</b> 신축</td></tr>
<tr><td>2차 아민 R₂NH / 2차 아마이드</td><td>1</td><td><b>1개</b></td><td>N-H 하나</td></tr>
<tr><td>3차 아민 R₃N</td><td>0</td><td><b>없음</b></td><td>N-H 없음</td></tr></table>
<ul><li>N-Ethylpropylamine = CH₃CH₂-NH-CH₂CH₂CH₃ → <b>2차 아민, 띠 1개</b>. Propionamide = CH₃CH₂-C(=O)NH₂ → <b>NH₂, 띠 2개</b>.</li>
<li>Propionamide C=O <b>1650</b> = 16번 “아마이드가 가장 낮다”의 실제 예. (아마이드 C=O를 “amide I”, N-H 변각 ~1600을 “amide II”라고도 해.)</li>
<li><b>O-H vs N-H 구별</b>: O-H는 수소결합이 강해 넓고 둥근 띠, N-H는 상대적으로 뾰족하고 NH₂면 쌍둥이 띠.</li></ul>
<div class="box"><span class="tag">족보</span>“1차·2차·3차 아민을 IR로 구별” → N-H 띠 <b>2개 / 1개 / 0개</b>.</div>"""),

# 21
dict(img=21, slide=21, title="탄화수소의 C-H", sub="포화 3000–2800 vs 불포화·방향족 3100–3000",
kw=["C-H 3000 부근", "환경 영향 적음", "포화 3000–2800", "불포화·방향족 3100–3000", "Cyclohexene vs cyclohexane"],
sum="C-H는 주변 환경 영향을 크게 안 받고 3000 근처에 나와. 포화(sp3) C-H는 3000–2800, 벤젠 고리·불포화(sp2) C-H는 3100–3000 → 3000을 기준선으로 위·아래를 보면 돼. 예: cyclohexene(불포화)은 3000 위에도 띠 + C=C, cyclohexane(포화)은 3000 아래만.",
tr="""<p><b>탄화수소의 적외선 분광 스펙트럼</b></p>
<ul><li>C-H 결합은 <b>주변 환경에 크게 영향을 받지 않으며</b>, 3000 cm⁻¹ 부근에서 비교적 강한 흡수띠</li>
<li><b>포화탄화수소</b>의 C-H는 <b>3000–2800</b>, 벤젠환이나 <b>불포화탄화수소</b>의 C-H는 <b>3100–3000 cm⁻¹</b> 사이에서 흡수띠를 보임</li></ul>
<p>그림: 불포화탄화수소(위, cyclohexene) — 3000 위의 =C-H와 C=C(?) 표시 / 포화탄화수소(아래, cyclohexane)</p>""",
ex="""<ul><li>6번 <b>혼성화</b> 규칙의 실제 예: sp3 C-H (2900) &lt; sp2 C-H (3100) &lt; sp C-H (3300).</li>
<li>슬라이드의 “C=C(?)”는 cyclohexene의 C=C 신축(~1650)인데, 거의 대칭인 고리 이중결합이라 쌍극자 변화가 작아 <b>약하게</b> 보여서 물음표를 붙인 거야 → 라만에선 강하게 보임(26번).</li></ul>
<table class="t"><tr><th>C-H 위치</th><th>의미</th></tr>
<tr><td>~3300 (s, sharp)</td><td>말단 알카인 ≡C-H</td></tr>
<tr><td><b>3100–3000</b></td><td>알켄·방향족 =C-H (sp2)</td></tr>
<tr><td><b>3000–2800</b></td><td>알케인 C-H (sp3)</td></tr>
<tr><td>2850–2750 (w, 2개)</td><td>알데하이드 C-H (Fermi doublet)</td></tr></table>
<div class="box"><span class="tag">주의</span>C-H는 거의 모든 유기물에 있어서 “있다/없다”보단 <b>3000 기준 위·아래</b>가 정보야 (15번 “크게 중요하지 않음”).</div>"""),

# 22
dict(img=22, slide=22, title="IR을 이용한 의약품 확인시험", sub="대한민국약전 — Guaifenesin · Nifedipine · Tocopherol",
kw=["확인시험(정성)", "표준품과 같은 파수·같은 강도", "브롬화칼륨정제법", "니페디핀 3330·1680·1528·1226·745", "토코페롤 액막법"],
sum="약전 IR 확인시험 방식은 두 가지: ① 표준품과 함께 측정해서 같은 파수에서 같은 강도의 흡수(구아이페네신 KBr법, 토코페롤 액막법), ② 정해진 파수에서 흡수를 나타냄(니페디핀 KBr법: 3330 N-H, 1680 C=O, 1528·1226 NO₂, 745).",
tr="""<p><b>적외선 분광광도법을 이용한 의약품 확인시험의 예</b></p>
<p><b>Guaifenesin의 확인시험</b><br>이 약 및 구아이페네신 표준품을 건조하여 적외부스펙트럼측정법의 <b>브롬화칼륨정제법</b>에 따라 측정할 때 <b>같은 파수에서 같은 강도의 흡수</b>를 나타낸다.</p>
<p><b>Nifedipine의 확인시험</b><br>이 약을 건조하여 적외부흡수스펙트럼측정법의 <b>브롬화칼륨정제법</b>에 따라 측정할 때 파수 <b>3330 cm⁻¹(N-H), 1680 cm⁻¹(C=O), 1528 cm⁻¹(NO₂), 1226 cm⁻¹(NO₂), 745 cm⁻¹</b> 부근에서 흡수를 나타낸다.</p>
<p><b>Tocopherol의 확인시험</b><br>이 약 및 토코페롤 표준품을 가지고 적외선흡수스펙트럼측정법 중 <b>액막법</b>에 따라 측정하고 두 스펙트럼을 비교할 때 같은 파수에서 같은 강도의 흡수를 나타낸다.</p>
<p>구조: Guaifenesin (거담제), Nifedipine (항고혈압제), Tocopherol (Vit E)</p>""",
ex="""<table class="t"><tr><th>약물</th><th>상태</th><th>조제법</th><th>판정 방식</th></tr>
<tr><td>구아이페네신</td><td>고체</td><td><b>KBr 정제법</b></td><td>표준품과 <b>전체 스펙트럼 비교</b></td></tr>
<tr><td>니페디핀</td><td>고체</td><td><b>KBr 정제법</b></td><td><b>특정 파수</b>에서 흡수</td></tr>
<tr><td>토코페롤</td><td><b>점성 액체</b></td><td><b>액막법</b></td><td>표준품과 전체 비교</td></tr></table>
<ul><li><b>건조</b>하는 이유: 물의 O-H(3400)·1640 띠 제거 (10번 KBr 흡습과 같은 이유).</li>
<li>“같은 파수에서 같은 강도” = <b>지문 영역</b>까지 일치 → 동일 물질 확인 (13번).</li>
<li>니페디핀 파수 해석: 3330 = 다이하이드로피리딘 <b>N-H</b>, 1680 = 공액 <b>에스터 C=O</b>(C=C와 공액이라 1740보다 낮음), 1528 = <b>NO₂ 비대칭</b>, 1226 = 슬라이드는 NO₂로 표기(교과서상 NO₂ 대칭은 보통 1390–1300이라 1226은 에스터 C-O 영역과도 겹쳐; 시험엔 슬라이드대로), 745 = <b>ortho-이치환 벤젠 C-H 면외 변각</b>.</li>
<li>토코페롤은 상온에서 기름 같은 액체라 KBr 정제를 못 만들어 → <b>액막법</b> (12번 표 “액체 → 액막법”).</li></ul>
<div class="box"><span class="tag">족보</span>“토코페롤 확인시험의 IR 조제법?” → <b>액막법</b>. “니페디핀 1528 cm⁻¹ 띠의 작용기?” → <b>NO₂</b>.</div>"""),

# 23
dict(img=23, slide=23, title="확인시험 약물의 실제 IR 스펙트럼", sub="Guaifenesin (a–d 표시) · Nifedipine",
kw=["구아이페네신 O-H 3244", "방향족 1594·1509", "CH₃ 1376", "니페디핀 N-H 3331", "C=O 1688", "C-H 2872–3096"],
sum="구아이페네신 스펙트럼: a = O-H(3244, 넓음), b = 방향족 고리(1594·1509), c = 사슬 C-H 변각(1455), d = 메톡시 CH₃(1376), 2941 C-H. 니페디핀 스펙트럼: 3331 N-H(뾰족), 2872–3096 C-H, 1688/1622 C=O·피리딘, 828 C-N.",
tr="""<p><b>Guaifenesin</b> IR 스펙트럼 (투과율 T vs cm⁻¹, 3600–450)</p>
<p>표시된 피크: <b>3244.87 (a)</b>, 2941.00, <b>1594.37 (b)</b>, 1509.06, <b>1455.50 (c)</b>, <b>1376.75 (d)</b>, 1329.08, 1295.32, 1256.49, 1231.04, 1179.42, 1127.92, 1106.64, 1043.42, 1021.77, 992.53, 933.40, 836.86, 767.98, 743.14</p>
<p>구조 위 화살표: a = 두 OH, b = 벤젠 고리, c = 사슬의 CH, d = OCH₃</p>
<p><b>Nifedipine</b> IR 스펙트럼 (4000–500 cm⁻¹)</p>
<p>표시: <b>3331 (N-H)</b>, <b>2872–3096 (C-H)</b>, <b>1688/1622 (C=O)/(pyridine)</b>, <b>828 (C-N)</b></p>""",
ex="""<table class="t"><tr><th>구아이페네신 띠</th><th>표시</th><th>해석</th></tr>
<tr><td><b>3244</b> (넓고 강함)</td><td>a</td><td>O-H 2개 (1차·2차 알코올), 분자 간 수소결합 → 넓음 (19번)</td></tr>
<tr><td>2941</td><td></td><td>sp3 C-H (3000 아래)</td></tr>
<tr><td><b>1594, 1509</b></td><td>b</td><td>방향족 C=C 고리 진동 (1600·1500 쌍)</td></tr>
<tr><td>1455</td><td>c</td><td>CH₂ 변각</td></tr>
<tr><td>1376</td><td>d</td><td>CH₃ 대칭 변각</td></tr>
<tr><td>1256, 1231 / 1127–1021</td><td></td><td>아릴 에터 C-O / 알코올 C-O (1300–1000, s)</td></tr>
<tr><td>743</td><td></td><td>ortho-이치환 벤젠 C-H 면외 변각</td></tr></table>
<ul><li>구아이페네신엔 C=O가 <b>없어서</b> 1820–1660이 비어 있어 → “C=O부터 본다”(15번)의 반대 예.</li>
<li>니페디핀: 22번 약전 값(3330, 1680)과 실제 스펙트럼(3331, 1688)이 “<b>부근</b>”에서 일치. 약전이 “부근에서”라고 쓰는 이유. 3331 N-H가 <b>뾰족</b>한 건 2차 아민형 N-H 하나라서 (20번).</li></ul>"""),

# 24
dict(img=24, slide=24, title="라만 분광법 — 라만 산란", sub="Raman scattering: Stokes · anti-Stokes · Rayleigh",
kw=["단색광(레이저) 산란", "Rayleigh: ν = νᵢ", "Stokes: νᵢ − ν_R", "anti-Stokes: νᵢ + ν_R", "라만 시프트 ±ν_R", "형광과 차이"],
sum="시료에 레이저(단색광)를 쪼이면 대부분은 같은 진동수로 산란(Rayleigh)되고, 아주 일부가 분자 진동 에너지만큼 진동수가 바뀌어 산란돼 = 라만 산란. 진동수가 줄면 Stokes(νᵢ − ν_R), 늘면 anti-Stokes(νᵢ + ν_R), 차이 ±ν_R이 라만 시프트. 형광과 비슷하지만 입사광 파장에 의존하지 않고, 발색단이 필요 없고, 파수로 표시해.",
tr="""<p><b>라만분광법 (Raman spectroscopy)</b> — 라만 산란 (Raman scattering)</p>
<ul><li>시료(액체, 고체, 기체)에 <b>단색광(레이저)</b>을 쪼이면, 시료로 들어간 단색광의 일부는 입사광과 <b>다른 파장의 빛을 산란</b>하는 현상</li>
<li>산란광의 진동수가 입사광의 진동수 νᵢ보다 큰 라만 산란, 즉 산란광 진동수가 <b>νᵢ + ν_R</b>인 경우를 <b>anti-Stokes shift</b>, 입사광보다 작은 경우, 즉 <b>νᵢ − ν_R</b>인 경우를 <b>Stokes shift</b>라고 함. 입사광과 라만 산란광의 진동수 차 <b>±ν_R</b>을 <b>라만 시프트</b>라 함</li>
<li>산란광의 진동수가 입사광과 같은 경우, 즉 ν_R = 0이면 <b>레이리 산란 (Rayleigh scattering)</b>; 분자나 원자에 의한 빛의 산란은 <b>대부분 레이리 산란</b></li>
<li>형광 현상과 유사점이 있으나, <b>입사광의 파장에 의존적이지 않으며</b>, <b>발색단이 필요 없고</b>, 파장이 아니라 <b>파수(wavenumber)</b>로 스펙트럼을 표시</li></ul>
<p>그림: 시료에서 νᵢ (Rayleigh), νᵢ − ν_R (vibration), νᵢ + ν_R (vibration) 방향으로 산란</p>""",
ex="""<table class="t"><tr><th>산란</th><th>산란광 진동수</th><th>분자 에너지</th><th>세기</th></tr>
<tr><td><b>Rayleigh</b> (탄성)</td><td>νᵢ (같음)</td><td>변화 없음</td><td>압도적 (대부분)</td></tr>
<tr><td><b>Stokes</b></td><td><b>νᵢ − ν_R</b> (낮음, 장파장)</td><td>분자가 에너지 <b>받음</b> (v=0 → v=1)</td><td>약함</td></tr>
<tr><td><b>anti-Stokes</b></td><td><b>νᵢ + ν_R</b> (높음, 단파장)</td><td>분자가 에너지 <b>줌</b> (v=1 → v=0)</td><td><b>더 약함</b> (25번)</td></tr></table>
<p><b>라만 vs 형광</b> (중간고사 형광과 연결!)</p>
<table class="t"><tr><th></th><th>형광</th><th>라만</th></tr>
<tr><td>과정</td><td>실제 들뜬 전자 상태로 <b>흡수</b> → 이완 → 방출</td><td><b>가상 상태</b>를 거친 순간적 <b>산란</b> (흡수 X)</td></tr>
<tr><td>발색단</td><td><b>필요</b></td><td><b>불필요</b></td></tr>
<tr><td>입사광 파장 바꾸면</td><td>방출 파장 <b>그대로</b> (Kasha), 세기만 변함</td><td>산란광 파장은 <b>같이 움직임</b>, 하지만 <b>라만 시프트(cm⁻¹)는 일정</b></td></tr>
<tr><td>가로축</td><td>파장 (nm)</td><td><b>라만 시프트 (cm⁻¹)</b></td></tr>
<tr><td>정보</td><td>전자 상태</td><td><b>진동</b> (IR과 같은 종류)</td></tr></table>
<div class="box"><span class="tag">주의</span>“입사광 파장에 의존하지 않는다”는 <b>라만 시프트 값</b>이 레이저를 바꿔도 같다는 뜻이야. 산란광의 절대 파장은 레이저 따라 바뀌어. 서술형에서 이 구분을 정확히.</div>"""),

# 25
dict(img=25, slide=25, title="라만 에너지 준위 도식", sub="입사광 19,500 cm⁻¹ (514 nm green laser) · 가상 상태 · KMnO₄ 스펙트럼",
kw=["가상 상태(virtual state)", "514 nm = 19,500 cm⁻¹", "Stokes > anti-Stokes 세기", "볼츠만 분포", "라만 시프트는 대칭"],
sum="에너지 도식: 레이저 광자가 분자를 '가상 상태'로 올렸다가 곧바로 산란돼. 원래 바닥 진동 상태로 돌아오면 Rayleigh, v=1로 떨어지면 Stokes, 처음에 v=1에 있다가 v=0으로 떨어지면 anti-Stokes. 상온에선 v=0에 분자가 훨씬 많아 Stokes가 anti-Stokes보다 강해(KMnO₄ 스펙트럼에서 anti-Stokes는 ×10 확대해야 보임).",
tr="""<p><b>라만분광법 (Raman spectroscopy)</b></p>
<p>입사광: <b>ν̄ = 19,500 cm⁻¹</b>, <b>λ = 514 nm (green laser)</b></p>
<p>그림 ①: 에너지 준위 — 바닥 전자 상태의 진동 준위(v = 0, 1), 가상 상태(virtual states), Rayleigh / Stokes / anti-Stokes 화살표</p>
<p>그림 ②: KMnO₄의 라만 스펙트럼 — 가운데 Rayleigh 산란을 기준으로 양쪽에 Stokes(강함)와 anti-Stokes(약함, ×10 확대) 띠가 대칭 위치에 나타남</p>""",
ex="""<ul><li><b>파수 계산 확인</b>: 514 nm = 514×10⁻⁷ cm → 1/λ = <b>19,455 ≈ 19,500 cm⁻¹</b>. 진동이 1000 cm⁻¹인 결합이면 Stokes 산란광 = 18,500 cm⁻¹ (≈ 541 nm), anti-Stokes = 20,500 cm⁻¹ (≈ 488 nm).</li>
<li><b>가상 상태</b>: 실제 전자 들뜸 준위가 아님 → 빛을 “흡수”하지 않으니 <g>발색단이 필요 없고</g>, 어떤 레이저 파장도 쓸 수 있어 (24번).</li>
<li><b>Stokes가 더 강한 이유</b>: anti-Stokes는 처음부터 v=1에 있는 분자만 낼 수 있는데, 상온에선 <b>볼츠만 분포</b>로 대부분 v=0 → Stokes 쪽이 훨씬 강함. 그래서 라만 스펙트럼은 보통 <b>Stokes 쪽</b>만 측정해. (온도↑ → anti-Stokes↑)</li>
<li>Stokes와 anti-Stokes는 Rayleigh 기준 <b>같은 거리(±ν_R)</b>에 대칭으로 나옴 → 라만 시프트는 진동 에너지 그 자체.</li></ul>
<div class="box"><span class="tag">족보</span>“Stokes와 anti-Stokes 중 강한 쪽과 이유” → <b>Stokes, 바닥 진동 상태 분자가 더 많아서(볼츠만 분포)</b>.</div>"""),

# 26
dict(img=26, slide=26, title="IR과 라만은 상호보완적", sub="Dipole moment vs polarizability · 2,4-dichloroacetophenone",
kw=["IR = 쌍극자 모멘트 변화", "라만 = 편극도 변화", "IR 강함: 비대칭 · C=O·O-H·C=N·C-H", "라만 강함: 대칭 · C=C·S-S·N₂·O₂", "진동분광법", "편극도 정의"],
sum="같은 분자를 IR과 라만으로 찍으면 띠 세기가 거의 반대로 나와. IR은 쌍극자 모멘트가 변하는 진동(비대칭, C=O·O-H·C=N·C-H)이 강하고, 라만은 편극도가 변하는 진동(대칭, C=C·S-S·N₂·O₂)이 강해. 그래서 둘을 합쳐 진동분광법이라 해.",
tr="""<p><b>라만분광법</b> — <b>적외선 분광 스펙트럼과 라만 분광 스펙트럼은 상호보완적임</b></p>
<p>그림: 2,4-Dichloroacetophenone의 IR 스펙트럼(위)과 라만 스펙트럼(아래)</p>
<table class="t"><tr><th>적외선 분광학</th><th>라만 분광학</th></tr>
<tr><td><b>쌍극자 모멘트(dipole moment)의 변화</b>가 있는 진동 모드만 IR 흡수</td><td><b>편극도(polarizability)의 변화</b>가 있는 진동 모드만 라만 산란</td></tr>
<tr><td><b>비대칭 진동</b>(anti-symmetric)이 강하게 일어남: <b>C=O, O-H, C=N, C-H</b> 등</td><td><b>대칭 진동</b>(symmetric)이 강하게 일어남: <b>C=C, S-S, N₂, O₂</b> 등</td></tr></table>
<p>IR과 라만 분광법을 <b>진동분광법 (vibrational spectroscopy)</b>이라고 함</p>
<p class="note"><b>편극도</b>: 원자나 분자의 전자구름 같은 전하 분포가 외부 전기장에 의해 원래 모양에서 일그러지는 상대적인 경향. 일반적으로 전자가 차지하는 부피가 클수록 편극도가 커짐. 원자에서는 큰 원자일수록 전자가 느슨하게 잡혀 있어서(작은 원자는 전자가 단단히 묶여 있음) 그렇다.</p>""",
ex="""<ul><li><b>편극도</b> = 전기장이 걸렸을 때 전자구름이 얼마나 잘 찌그러지나. 레이저(전기장)가 전자구름을 흔들어 유도 쌍극자를 만들고, 진동 때문에 그 “찌그러짐 정도”가 같이 출렁이면 라만 산란이 생겨.</li>
<li><b>대칭 진동이 라만에 강한 이유</b>: 대칭 신축은 분자 전체가 부풀었다 줄었다 → 전자구름 부피가 크게 변함 → 편극도 변화↑. 대신 전하 중심은 그대로라 쌍극자 변화는 0 → IR 약함/비활성.</li>
<li><b>극성 결합은 IR, 비극성·크고 무른 결합은 라만</b>: C=O·O-H(극성) → IR 강함 / C=C·C≡C·S-S·N≡N(비극성, 전자 많음) → 라만 강함.</li></ul>
<table class="t"><tr><th></th><th>IR</th><th>라만</th></tr>
<tr><td>원리</td><td>빛 <b>흡수</b></td><td>빛 <b>산란</b></td></tr>
<tr><td>선택 규칙</td><td><b>쌍극자 모멘트</b> 변화</td><td><b>편극도</b> 변화</td></tr>
<tr><td>강한 진동</td><td>비대칭, 극성 (C=O, O-H, N-H)</td><td>대칭, 비극성 (C=C, S-S, 고리 호흡)</td></tr>
<tr><td>물(수용액)</td><td>물이 강하게 흡수 → <b>불리</b></td><td>물 신호 약함 → <b>수용액 OK</b></td></tr>
<tr><td>시료 조제</td><td>KBr·Nujol 등 필요</td><td>거의 불필요, 유리 용기 통과 가능</td></tr>
<tr><td>방해</td><td>물·CO₂</td><td><b>형광</b> (29번)</td></tr></table>
<div class="box"><span class="tag">족보</span>서술형 강력 후보: “<b>IR과 라만의 차이(선택 규칙)</b>와 상보적인 이유”. 쌍극자 vs 편극도, 비대칭 vs 대칭, 예시 각 2개씩 쓰면 만점.</div>"""),

# 27
dict(img=27, slide=27, title="라만 활성 vs 비활성 — CO₂", sub="Symmetric stretch 1340 vs asymmetric stretch 2350",
kw=["대칭 신축 ν₁ 1340: IR 비활성 · 라만 활성", "비대칭 신축 2350: IR 활성 · 라만 비활성", "대칭 진동 → 분자 크기 변화 → 편극도 변화", "상호 배제 규칙"],
sum="CO₂의 대칭 신축(1340)은 쌍극자 변화가 없어 IR 비활성이지만 편극도가 변해 라만 활성. 비대칭 신축(2350)은 쌍극자가 변해 IR 활성이지만 편극도 변화가 없어 라만 비활성. 대칭 진동 → 분자 크기 변화 → 전자 분포 부피 변화 → 편극도 변화 → 라만 활성.",
tr="""<p><b>라만 활성 진동과 라만 비활성 진동</b></p>
<p>i) <b>CO₂의 대칭 신축</b>: O=C=O ν₁ = <b>1340 cm⁻¹</b><br>– 쌍극자 모멘트 변화 없음 → <b>IR 비활성</b><br>– 편극도 변화 있음 → <b>라만 활성</b></p>
<p>ii) <b>CO₂의 비대칭 신축</b>: O=C=O ν₂ = <b>2350 cm⁻¹</b><br>– 쌍극자 모멘트 변화 → <b>IR 활성</b><br>– 편극도 변화 없음 → <b>라만 비활성</b></p>
<p><b>대칭 진동 → 분자 크기 변화 → 전자 분포 용적 변화 → 편극도 변화 → 라만 활성</b></p>""",
ex="""<p>CO₂는 선형(N = 3) → 진동 방식 <b>3N−5 = 4개</b>.</p>
<table class="t"><tr><th>진동</th><th>파수</th><th>쌍극자 변화</th><th>IR</th><th>편극도 변화</th><th>라만</th></tr>
<tr><td><b>대칭 신축</b></td><td>1340</td><td>없음 (두 C=O 쌍극자 상쇄 유지)</td><td><b>×</b></td><td>있음 (분자 전체 부피 변화)</td><td><b>○</b></td></tr>
<tr><td><b>비대칭 신축</b></td><td>2350</td><td>있음</td><td><b>○</b></td><td>없음 (한쪽 늘면 한쪽 줄어 상쇄)</td><td><b>×</b></td></tr>
<tr><td>굽힘 (2개, 겹침)</td><td>667</td><td>있음</td><td>○</td><td>없음</td><td>×</td></tr></table>
<ul><li><b>상호 배제 규칙 (rule of mutual exclusion)</b>: CO₂처럼 <b>대칭 중심</b>이 있는 분자는 IR 활성 진동과 라만 활성 진동이 <b>절대 겹치지 않아</b> → 둘 다 찍어야 진동 전체를 알 수 있음 = 상보성의 극단적 예.</li>
<li>2350은 공기 중 CO₂ 때문에 IR 스펙트럼에 종종 끼는 띠(바탕 보정 필요). 1340은 IR엔 안 보이고 라만에서만 보여 → 28번 공기 라만 스펙트럼의 CO₂ 띠.</li>
<li>(번호 주의: 교과서에선 비대칭 신축을 보통 ν₃라 부르는데 슬라이드는 ν₂로 적었어. 숫자 1340/2350과 활성 여부가 중요.)</li></ul>
<div class="box"><span class="tag">족보</span>표 채우기형: “CO₂ 대칭/비대칭 신축의 IR·라만 활성 여부”. ○×를 정확히, 이유는 <b>쌍극자 vs 편극도</b>.</div>"""),

# 28
dict(img=28, slide=28, title="공기의 라만 스펙트럼", sub="N₂ · O₂ · HC≡CH · CO₂ — Q: H₂O, CH₄, CO는 IR·라만으로 검출 가능한가?",
kw=["N₂·O₂: 라만만 가능", "HC≡CH C≡C", "CO₂ 1340(대칭)", "질문: H₂O·CH₄·CO"],
sum="공기를 라만으로 찍으면 IR로는 안 보이는 N₂, O₂가 뚜렷하게 보여(동핵 이원자 → 쌍극자 변화 없음, 편극도 변화 있음). 아세틸렌 C≡C, CO₂ 대칭 신축도 라만에서 보여. 질문: H₂O, CH₄, CO는? → 셋 다 IR과 라만 모두 검출 가능(세기는 다름).",
tr="""<p><b>공기의 라만 스펙트럼 (Raman spectrum of air)</b></p>
<p>표시된 띠: <b>(N₂)</b>, <b>(O₂)</b>, <b>(HC≡CH)</b>, <b>(CO₂)</b></p>
<p><b>Q: H₂O, CH₄, CO는 적외선과 라만 분광법으로 검출 가능한가?</b></p>""",
ex="""<table class="t"><tr><th>분자</th><th>IR</th><th>라만</th><th>근거</th></tr>
<tr><td><b>N₂, O₂</b></td><td><b>×</b></td><td><b>○</b></td><td>동핵 이원자: 신축해도 쌍극자 0, 편극도는 변함 (2331 / 1556 cm⁻¹)</td></tr>
<tr><td>HC≡CH</td><td>C≡C ×, C-H 비대칭 ○</td><td>C≡C <b>○</b> (강함, ~1974)</td><td>대칭 분자 → 상호 배제</td></tr>
<tr><td>CO₂</td><td>2350·667 ○</td><td>1340 ○ (보통 1285·1388 두 띠로 보임 — Fermi 공명)</td><td>27번</td></tr>
<tr><td><b>H₂O</b></td><td><b>○ (매우 강함)</b></td><td><b>○ (약함)</b></td><td>굽은 분자, 3개 진동 모두 쌍극자·편극도 변함. 단 극성이 커서 IR은 아주 강하고 라만은 약함</td></tr>
<tr><td><b>CH₄</b></td><td><b>○</b></td><td><b>○</b></td><td>정사면체: 대칭 신축(2917)은 <b>라만만</b>, 비대칭 신축(3019)·변각(1306)은 <b>IR·라만 둘 다</b> → 분자로서는 둘 다 검출</td></tr>
<tr><td><b>CO</b></td><td><b>○</b></td><td><b>○</b></td><td><b>이핵</b> 이원자 → 신축 때 쌍극자 변화 ○, 편극도 변화도 ○ (~2143)</td></tr></table>
<ul><li>답: <b>셋 다 IR과 라만 모두로 검출 가능</b>. 대칭 중심이 없는 분자는 한 진동이 IR·라만 둘 다 활성일 수 있어. 대칭 중심이 있는 N₂·O₂·CO₂(대칭 신축)만 한쪽에서 사라져.</li>
<li>응용 포인트: H₂O가 라만에 약하다는 것 = <g>수용액 시료를 라만으로 재기 좋은 이유</g> (26번).</li></ul>
<div class="box"><span class="tag">족보</span>이 Q는 그대로 주관식으로 나오기 좋아. 핵심 문장: “<b>IR은 쌍극자 모멘트, 라만은 편극도 변화가 필요. N₂·O₂는 라만만, CO는 이핵이라 둘 다, H₂O·CH₄도 둘 다(대칭 신축 등 일부 모드는 한쪽만)</b>.”</div>"""),

# 29
dict(img=29, slide=29, title="라만 분광기", sub="Laser · filter · interferometer → FT-Raman (cf. FT-IR) · NIR laser",
kw=["레이저 광원 (산란 약함)", "간섭계 → interferogram → FT", "FT-Raman · FT-IR", "NIR 레이저 785·1064 nm", "532 nm는 형광 유발", "정제 바로 분석"],
sum="라만 산란은 아주 약하지만 입사광 세기에 비례하니까 강한 레이저를 써. 간섭계로 interferogram을 얻어 푸리에 변환하면 FT-Raman(FT-IR과 같은 원리). 요즘은 근적외 레이저(785, 1064 nm)를 써: UV/Vis 레이저(532 nm)와 달리 형광을 일으키지 않고, 투과성이 좋아 정제 같은 고체를 전처리 없이 바로 분석해.",
tr="""<p><b>라만 분광기 (Raman spectrometer)</b></p>
<p>그림: 레이저 → 시료 → (필터) → <b>간섭계(Interferometer)</b> → <b>Interferogram</b> → <b>푸리에 변환(FT)</b> → 스펙트럼. <b>FT-Raman</b> (cf. <b>FT-IR</b>)</p>
<p><b>광원</b></p>
<ul><li>라만 산란은 약하지만 <b>입사광의 세기에 비례</b>하므로 <b>레이저</b> 사용</li>
<li>최근에는 <b>근적외선 레이저</b>(NIR laser; <b>785 또는 1064 nm</b>가 주로 사용)를 광원으로 사용
 <br>➢ UV/Vis(주로 <b>532 nm green laser</b>)와 달리 <b>형광을 유발하지 않음</b>
 <br>➢ <b>투과성이 우수</b>하여 <b>전처리 없이 고체 시료(정제 등)</b>를 바로 분석할 수 있음</li></ul>""",
ex="""<ul><li><b>왜 레이저?</b> 라만 산란은 입사 광자 약 10⁶–10⁸개 중 1개 정도로 아주 약해 → 세고, <b>단색</b>(시프트를 정확히 재려면 입사 진동수가 하나여야)이고, 좁게 모이는 빛이 필요.</li>
<li><b>필터</b>: 압도적으로 강한 Rayleigh 산란(레이저와 같은 파장)을 막아야 약한 라만 신호가 보여 (notch/edge filter).</li>
<li><b>FT(푸리에 변환)</b>: 회절발로 파장을 하나씩 훑는 대신, 간섭계(움직이는 거울)로 모든 파장을 한 번에 측정한 신호(interferogram)를 수학적으로 스펙트럼으로 바꿈 → 빠르고 감도↑. 요즘 IR 장비도 대부분 <b>FT-IR</b> (8번의 회절발식은 옛날 분산형).</li></ul>
<table class="t"><tr><th>레이저</th><th>장점</th><th>단점</th></tr>
<tr><td>532 nm (녹색, Vis)</td><td>라만 세기 큼 (산란 ∝ ν⁴)</td><td><b>형광 유발</b> → 큰 형광 바탕이 라만을 덮음</td></tr>
<tr><td><b>785 / 1064 nm (NIR)</b></td><td><b>형광 X</b> (전자 들뜸시킬 에너지 부족), <b>투과성↑</b> → 정제·포장 너머 측정</td><td>산란 세기↓ → FT·민감한 검출기로 보완</td></tr></table>
<div class="box"><span class="tag">족보</span>“라만에서 NIR 레이저를 쓰는 이유 2가지” → <b>① 형광 유발 안 함 ② 투과성 좋아 전처리 없이 고체(정제) 분석</b>. 형광이 라만의 최대 방해 요인이라는 걸 24번(형광 vs 라만)과 엮어서.</div>"""),

# 30
dict(img=30, slide=30, title="라만 분광법의 응용", sub="Fingerprinting · 제제 직접 분석 · 결정다형 · 휴대용 라만",
kw=["헤로인·모르핀·코데인 구별", "디클로페낙/알긴산나트륨 스펙트럼 빼기", "제조 마지막 단계 QC", "정제의 결정다형", "Handheld Raman"],
sum="응용 3가지: ① 지문(fingerprinting) — 헤로인·모르핀·코데인은 IR로는 매우 비슷하지만 라만으로는 구별 가능. ② 제제 직접 분석 — 알긴산나트륨에 제형화된 디클로페낙은 제제 스펙트럼에서 알긴산나트륨 스펙트럼을 빼서 측정 → 제조 공정 마지막 단계에서 간단한 QC. ③ 정제 속 약물의 결정다형 확인. 휴대용 라만 장비도 있어.",
tr="""<p><b>라만분광법의 응용</b></p>
<p>(1) <b>약물의 fingerprinting</b>으로 활용 가능<br>– <b>heroin, morphine, codeine</b>의 IR 스펙트럼은 아주 유사하지만 라만 스펙트럼은 <b>구별 가능할 만큼 특징적</b>임</p>
<p>(2) <b>약물 제제의 직접 분석</b><br>– <b>Sodium alginate</b>에 제형화된 <b>diclofenac</b>의 분석은 diclofenac 제제 스펙트럼에서 sodium alginate의 스펙트럼을 <b>빼줌</b>으로써 측정 가능하므로, 제제 공정 마지막 단계에서 간편하게 <b>QC</b>가 가능</p>
<p>(3) <b>정제(tablet)</b> 형태 약물의 <b>결정다형(polymorphic form)</b>을 확인하는 데 사용 가능</p>
<p>사진: <b>Handheld Raman spectrometer</b> (휴대용 라만 분광기)</p>""",
ex="""<ul><li><b>(1) 마약류 구별</b>: 세 화합물은 모르핀 골격이 같고 작용기(OH/OCH₃/OAc)만 달라. IR은 극성 작용기 위주라 비슷하게 보이지만, 라만은 <b>골격(고리) 진동</b>에 민감해서 미세한 차이가 드러나. 세관·경찰이 휴대용 라만으로 압수 약물을 현장 판별.</li>
<li><b>(2) 스펙트럼 빼기</b>: 부형제(알긴산나트륨)의 스펙트럼을 알고 있으면 빼서 주성분만 남김 → 추출·분리 <b>없이</b> 완제품에서 바로 확인. 11번 Nujol 띠 빼기와 같은 아이디어. 라만은 물·유리 영향이 작아서 더 쉬워.</li>
<li><b>(3) 결정다형</b>: 같은 분자라도 결정 배열이 다르면 격자 진동(낮은 파수)과 분자 간 상호작용이 달라 라만 스펙트럼이 달라 → 용해도·생체이용률에 영향을 주는 결정형을 정제 상태 그대로 확인. NIR 레이저의 투과성(29번)이 여기서 쓰여.</li>
<li><b>휴대용 라만</b>: 원료 입고 검사(포장 너머로 확인), 위조 의약품 판별, 현장 분석.</li></ul>
<table class="t"><tr><th>라만의 장점 정리</th></tr>
<tr><td>시료 전처리 거의 없음 · 유리병·포장 너머 측정 · 수용액 OK · 비파괴 · 휴대용 가능 · 대칭 결합(C=C, S-S)에 강함</td></tr></table>
<div class="box"><span class="tag">족보</span>“라만 응용 아닌 것은?” 같은 보기 고르기 대비: <b>fingerprinting(마약 구별), 제제 직접 QC(스펙트럼 빼기), 결정다형</b> 세 개를 확실히.</div>"""),
]
