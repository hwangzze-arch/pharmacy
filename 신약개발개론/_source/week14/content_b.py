# (B) 오가노이드 발전·분화 · Organ-on-a-chip 기술·구조 · 오가노이드-온-칩 (슬라이드 14~18)
PAGES = [
dict(title="오가노이드의 발전 · 분화 (Organoid development · differentiation)", slide="14·15", img=["s14.jpg", "s15.jpg"],
     sub="Organoid development timeline · differentiation by germ layer",
     kw=["성체 줄기세포 유래", "hPSC(iPSC·ESC) 유래", "배엽별 분화", "성장인자 칵테일"],
     sum="오가노이드는 2009년 <b>장 오가노이드</b>를 시작으로 위·간·췌장·뇌·신장·폐·혈관·태반까지 빠르게 늘었어. 만드는 길은 두 가지 — <b>사람 만능줄기세포(PSC)</b>를 배엽(내배엽·중배엽·외배엽)으로 먼저 분화시키거나, <b>성체 줄기세포(AdSC)</b>를 성장인자 + ECM에 바로 넣어 키우는 것.",
     lab="슬라이드 내용",
     tr="""<p><b>14 Organoid development</b> (연도별)</p>
<ul><li><b>Adult(성체) organoids</b>: 장(2009) · 위(2010) · 간(2013) · 췌장(2015) · 태반(2018) · 장기 기도(2019)</li>
<li><b>hPSC-derived organoids</b>: 장·망막(2011) · 대뇌·간·신장(2013) · 위·폐(2014) · 췌장(2015) · 대장·심장(2017) · 혈관(2019) · 태반(2021)</li></ul>
<p><b>15 Organoid differentiation</b></p>
<ul><li>사람 → <b>Reprogramming</b> → PSCs → 배엽 유도 신호(Activin A, BMP4, Wnt 등)
  <ul><li><b>내배엽</b> → 장·위·간·폐·갑상선 오가노이드</li>
  <li><b>중배엽</b> → 신장·혈관 오가노이드</li>
  <li><b>외배엽</b> → 뇌 오가노이드</li></ul></li>
<li>사람 → <b>AdSC isolation</b> → AdSCs + Growth factors + <b>ECM embedding</b> → 장·폐·위·간·췌장·자궁내막·전립선 오가노이드</li>
<li>각 오가노이드마다 켜는(Activated)·끄는(Repressed) 신호(Wnt·FGF·EGF·BMP·TGF 등)가 다름</li></ul>""",
     ex="""<table class="t"><tr><th>출발 세포</th><th>과정</th><th>예</th></tr>
<tr><td><b>PSC</b> (iPSC·ESC)</td><td>역분화 → 배엽 분화 → 장기</td><td>뇌·신장·혈관·간</td></tr>
<tr><td><b>AdSC</b> (성체 줄기세포)</td><td>분리 → 성장인자 + ECM</td><td>장·위·간·전립선</td></tr></table>
<p>13주차 녹화 강의의 말: “<b>칵테일 레시피</b>(특정 성장인자·화학인자)가 이미 많이 알려져 있어서” 원하는 장기로 분화시킬 수 있어 — 그 레시피가 이 그림의 신호 목록이야.</p>
<p class="box"><span class="tag">기말</span>오가노이드 = <pk>줄기세포(PSC 또는 성체 줄기세포)를 분화시킨 3D 조직</pk>. 세부 연도·신호 이름보다 <b>두 갈래(PSC vs 성체)</b>를 기억.</p>"""),

dict(title="Organ-on-a-chip 기술 · 구조", slide="16·17", img=["s16.jpg", "s17.jpg"],
     sub="Organ-on-a-chip technology: microphysiological stimulus · chip structure",
     kw=["미세생리 자극", "Human-on-a-chip", "관류 · 액적 플랫폼", "단일·이중·다중 채널"],
     sum="Organ-on-a-chip은 혈관처럼 흐르는 채널·늘어나는 막 등으로 <b>미세생리 자극</b>을 줘. 환자 유래 세포나 세포주에 약물·배지를 펌프로 흘려 영상·바이오마커로 분석하고, 칩 구조는 <b>단일 채널부터 다공성 막으로 나눈 이중·다중 채널</b>까지 있어.",
     lab="슬라이드 내용",
     tr="""<p><b>16 Organ-on-a-chip technology: Provide Microphysiological stimulus</b></p>
<ul><li>Human-on-a-chip 개념도: 혈관 내피가 깔린 채널, 늘어났다 줄어드는 막(폐 호흡 모사), 박동하는 심장 근육, 공생 세균이 사는 장벽 등</li>
<li>환자 유래 세포·세포주 + 약물·배지 → <b>펌프</b> → 관류형(perfusion)/액적형(droplet) 플랫폼 → 영상·세포 분석·바이오마커·센서</li></ul>
<p><b>17 Organ-on-a-chip and structure</b></p>
<ul><li>Single Channel · Double Channel(Parallel / Sandwich, <b>다공성 막</b>) · Multi Channel</li>
<li>혈관 기능(영양·산소 운반, 온도 조절)과 칩(3D 세포 배양, 미세유체, 장기 기능 모사)의 공통점</li></ul>""",
     ex="""<p><b>미세생리 자극(microphysiological stimulus)</b> = 그냥 접시 배양과 달리, 몸속처럼 액체가 흐르고(전단 응력) 조직이 늘어나는 환경을 주는 것. 그래서 사람 반응을 더 잘 흉내 내.</p>
<p>13주차 녹화 강의: 칩은 “어떻게 분화됐는지가 아니라 <b>영양 공급 시스템</b>이 중요” · 채널은 <b>혈관(동맥·모세혈관·정맥)의 영양 공급</b>을 모사.</p>
<p>이중 채널(샌드위치)은 <b>다공성 막</b>으로 두 세포층을 나눠 장벽(예: 혈관-조직)을 흉내 내.</p>
<p class="box"><span class="tag">기말</span><pk>OoC = 미세유체 칩 + 흐름(영양 공급)</pk>. 오가노이드(분화)와 정의를 맞바꾼 보기 주의.</p>"""),

dict(title="오가노이드 vs 오가노이드-온-칩", slide="18", img="s18.jpg",
     sub="Organoid and organoid-on-a-chip",
     kw=["정적 배양 한계", "동물 모델 한계", "오가노이드 = 관류 없음", "오가노이드-온-칩으로 보완"],
     sum="정적 세포 배양·동물 모델·체외 조직(ex vivo)은 각각 한계가 있고, 오가노이드도 <b>성숙 불완전·관류 없음</b> 같은 한계가 있어. 오가노이드를 칩에 넣어 <b>관류(흐름)</b>를 주면 생리적 구조·영양 공급이 좋아져 — 그게 <b>오가노이드-온-칩</b>(예: 망막)이야.",
     lab="슬라이드 내용",
     tr="""<p><b>18 Organoid and Organoid-on-a-chip</b></p>
<ul><li>정적 세포 배양 ✗: 비생리적 세포/배지 비율 · ECM 없음 · 단일 세포 종류</li>
<li><b>동물 모델 ✗</b>: 다른 (병태)생리 · 비용·수급(영장류·대형동물) · <b>윤리 문제</b></li>
<li>체외 조직(ex vivo) ✗: 짧은 수명 · 수급 제한 · 공여자 차이</li>
<li>오가노이드 ＋ 복잡한 조직·장기 배양·윤리 문제 없음 / ✗ <b>성숙 불완전 · 관류 없음</b></li>
<li><b>Retina-on-a-chip</b> ＋ ECM 포함 생리 구조 · 혈관 유사 관류 · 지속적 배지 공급 · 기계적 안정성</li></ul>""",
     ex="""<table class="t"><tr><th>모델</th><th>주요 한계</th></tr>
<tr><td>정적 배양</td><td>ECM 없음 · 단일 세포</td></tr>
<tr><td>동물 모델</td><td>사람과 다른 생리 · 비용 · <b>윤리</b></td></tr>
<tr><td>ex vivo</td><td>짧은 시간만 실험 가능</td></tr>
<tr><td>오가노이드</td><td>성숙 불완전 · <b>관류 없음</b></td></tr>
<tr><td>오가노이드-온-칩</td><td>→ 관류·영양 공급으로 보완</td></tr></table>
<p class="box"><span class="tag">시험 포인트</span>오가노이드의 한계 = <pk>관류(perfusion) 없음</pk> → 칩으로 보완 = 오가노이드-온-칩.</p>"""),
]
