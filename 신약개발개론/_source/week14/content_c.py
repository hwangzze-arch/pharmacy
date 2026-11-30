# (C) 개발 단계와 위탁기관 · CMC · CRO · CDMO · 비임상 CRO (슬라이드 32~37)
PAGES = [
dict(title="전임상 동물연구 — 개발 단계와 위탁기관(CRO · CDMO)", slide="32", img="s32.jpg",
     sub="Drug development stages and outsourcing partners",
     kw=["Discovery", "Pre-clinical → IND", "Clinical Phase 1~3", "Manufacture · 시판 후", "CRO · CDMO"],
     sum="신약개발 4단계 — <b>Discovery</b>(표적~선도물질 최적화) → <b>Pre-Clinical Development</b>(후보 선정·전임상·<b>IND 신청</b>) → <b>Clinical</b>(Phase 1~3) → <b>Manufacture</b>(FDA 심사·시판 후 모니터링). 제약사가 이걸 다 직접 하지 않고, 연구는 <b>CRO</b>, 개발·생산은 <b>CDMO</b>에 맡겨.",
     lab="슬라이드 내용",
     tr="""<table class="t"><tr><th>단계</th><th>하는 일</th></tr>
<tr><td><b>Discovery</b></td><td>Target ID · Target Validation · Hit Discovery · Hit to Lead · Lead optimisation</td></tr>
<tr><td><b>Pre-Clinical Development</b></td><td><b>Candidate Selection</b> · Pre-clinical Development · <b>IND Application</b></td></tr>
<tr><td><b>Clinical Development</b></td><td>Phase 1 · Phase 2 · Phase 3</td></tr>
<tr><td><b>Manufacture</b></td><td>FDA Review · Post Market Monitoring</td></tr></table>
<p>오른쪽 화살표: <b>CRO</b>(위쪽, 연구 쪽) · <b>CDMO</b>(아래쪽, 개발·생산 쪽)가 단계를 나눠 맡음</p>""",
     ex="""<p>지금까지 배운 흐름을 한 장에: 6·9·11주차(Hit → Lead → 후보) = <b>Discovery</b>, 12~14주차(전임상·GLP) = <b>Pre-Clinical</b>, 다음 단원 = <b>Clinical</b>.</p>
<p>전임상의 끝 = <g>IND(Investigational New Drug) 신청</g> → 승인되면 사람 대상 임상 시작.</p>
<p class="box"><span class="tag">기말</span>순서 <pk>Discovery → Pre-clinical(후보 선정 → IND) → Clinical(Phase 1~3) → Manufacture(심사·시판 후)</pk>. Candidate Selection이 Pre-clinical의 시작.</p>"""),

dict(title="CMC · CRO", slide="33", img="s33.jpg",
     sub="Chemistry, Manufacturing and Controls · Contract Research Organization",
     kw=["CMC = 화학합성·생산·품질관리", "시험약 생산 · 대량생산", "CRO = R&amp;D 대행", "비임상 CRO / 임상 CRO"],
     sum="<b>CMC</b> = 화학합성(Chemistry)·공장생산(Manufacturing)·품질관리(Control)를 맡는 부서로, 전임상/임상용 시험약을 만들고 허가 후엔 대량생산을 담당해. <b>CRO</b> = 제약사의 연구(특히 임상시험)를 대신해 주는 R&amp;D 대행기업이고, <b>비임상 CRO와 임상 CRO</b>로 나뉘어.",
     lab="슬라이드 내용",
     tr="""<p><b>CMC</b> <span class="note">(슬라이드 표기: CMO: Contract Research Organization)</span></p>
<ul><li>화학합성(<b>C</b>hemistry) · 공장생산(<b>M</b>anufacturing) · 품질관리(<b>C</b>ontrol 또는 quality control)</li>
<li>신약개발에서 <g>전임상/임상용 시험약을 만들어 주고, 인허가 획득 후에는 출시를 목적으로 의약품의 대량 생산을 담당</g>하는 곳을 CMC 부서라고 함</li>
<li>그림: 강제 분해 시험 · COA 평가 · IND/BLA 서류 · 안정성 시험 · 로트 출하 · 제품 특성 분석 · 공정 중 지원 · 불순물 분석</li></ul>
<p><b>CRO (Contract Research Organization)</b></p>
<ul><li>신약개발을 하는 과정에서 제약회사의 임상시험을 대행해 주는 <b>R&amp;D 대행기업</b></li>
<li>초기에는 주로 임상시험 대행, 데이터관리 및 허가 지원 → 최근에는 임상시험 설계, 판매허가, 시판 후 관리 등 <b>신약개발 전 과정</b>으로 서비스 확대</li>
<li><b>비임상 CRO / 임상 CRO</b></li></ul>""",
     ex="""<table class="t"><tr><th>약어</th><th>풀네임</th><th>역할</th></tr>
<tr><td><b>CMC</b></td><td>Chemistry, Manufacturing and Controls</td><td>시험약 제조·품질관리 → 허가 후 대량생산</td></tr>
<tr><td><b>CRO</b></td><td>Contract <b>Research</b> Organization</td><td>연구(비임상·임상시험) 대행</td></tr>
<tr><td><b>CMO</b></td><td>Contract <b>Manufacturing</b> Organization</td><td>생산 대행</td></tr></table>
<p class="note">슬라이드 괄호의 “CMO: Contract Research Organization”은 표기 실수로 보여 — CMO = Contract <b>Manufacturing</b> Organization.</p>
<p>13주차 녹화에서 “GLP 스터디를 진행하는 기구 = CMC”라고 했던 부분: 이 슬라이드 기준으로 <b>GLP 독성시험을 대행하는 곳은 비임상 CRO</b>, CMC는 시험약을 만드는 쪽이야.</p>
<p class="box"><span class="tag">기말</span><pk>CMC = 제조·품질(시험약·대량생산) / CRO = 연구·시험 대행</pk>. R(Research) vs M(Manufacturing) 한 글자 바꾸기 주의.</p>"""),

dict(title="CDMO (Contract Development and Manufacturing Organization)", slide="34", img="s34.jpg", style=["--fs:8.9pt"],
     sub="CMO → CDMO · CRO → CDMO → CPO service chain",
     kw=["CMO → CDMO", "개발 + 생산 대행", "API · 제형 생산", "소규모 → 대규모 생산"],
     sum="생산만 맡던 <b>CMO</b>가 개발까지 맡는 <b>CDMO</b>(Contract Development and Manufacturing Organization)로 커졌어. 흐름은 <b>CRO</b>(발굴·전임상) → <b>CDMO</b>(공정 개발·원료의약품·제형 생산) → <b>CPO</b>(포장). 소규모 생산은 전임상~Phase II, 대규모는 Phase III~상업 생산.",
     lab="슬라이드 내용",
     tr="""<p><b>CMO → CDMO</b>: Contract Development and Manufacturing Organization</p>
<table class="t"><tr><th>서비스</th><th>하는 일</th></tr>
<tr><td><b>CRO</b></td><td>Drug Discovery · Target identification · Lead Discovery · Medicinal Chemistry · Preclinical in vivo / in vitro · Formulation Development</td></tr>
<tr><td><b>CDMO</b> – Development</td><td>Drug Development · Sourcing · Cell Line Development · Scale Up · Tech Transfer · Process analytical development</td></tr>
<tr><td><b>CDMO</b> – API Production</td><td>Extraction · Synthesis · Fermentation(small molecules) · Other methods</td></tr>
<tr><td><b>CDMO</b> – Formulation</td><td>Solids · Semi-Solids · Non-sterile liquids · Sterile liquids · Other FDF</td></tr>
<tr><td><b>CPO</b></td><td>Packaging: Primary · Secondary · Tertiary</td></tr></table>
<p>Scale: <b>Small scale</b> production (preclinical, phase II) · <b>Large scale</b> production (phase III, commercial)</p>""",
     ex="""<p>한 줄로: <g>CRO = 연구, CDMO = 개발 + 생산, CPO = 포장</g>.</p>
<p>API = Active Pharmaceutical Ingredient(원료의약품), FDF = Finished Dosage Form(완제의약품).</p>
<p class="box"><span class="tag">기말</span><pk>CDMO = Contract Development and Manufacturing Organization</pk> — CMO(생산만)에서 <b>개발(Development)</b>이 더해진 것.</p>"""),

dict(title="비임상시험실시기관 지정 현황 · 비임상 CRO", slide="35·36", img=["s35.jpg", "s36.jpg"],
     sub="Designated GLP non-clinical testing facilities (2021. 6.) · non-clinical CRO",
     kw=["식약처 GLP 지정기관", "기관마다 시험 분야 다름", "1호 = 안전성평가연구소", "단회 vs 반복투여"],
     sum="식약처가 지정한 <b>비임상시험실시기관(GLP 기관)</b> 목록이야 — 기관마다 할 수 있는 시험(단회·반복투여, 생식발생, 유전, 면역, 발암성, 국소독성, 흡입, 독성동태, 안전성약리 등)이 달라. 비임상 CRO는 이런 <b>안전성(독성) 시험을 대행</b>해.",
     lab="슬라이드 내용",
     tr="""<p><b>35 비임상시험실시기관 지정 현황 (2021. 6.)</b></p>
<ul><li>표: 시험기관 · 지정일자 · 시험분야(독성시험 — 단회투여·반복투여·생식발생·유전·항원성·면역·발암·국소독성·국소내성·흡입 등 / 분석 — 독성동태 등 / 기타 — 안전성약리 등) · 대표자 · 연락처</li>
<li>예: 한국화학연구원 부설 안전성평가연구소(<b>1호</b>, 1988), ㈜바이오톡스텍, ㈜켐온, 서울대병원 의생명연구원, 대구가톨릭대 GLP센터, 호서대 안전성평가센터 등</li></ul>
<p><b>36 비임상 CRO — 안전성 평가 · 일반독성시험</b></p>
<ul><li>메뉴: 일반독성 · 생식·발생독성 · 유전독성 · 대체독성 · 항원성 · 면역독성 · 발암성 · 국소독성 · 국소내성 · 독성자료전산화</li>
<li>“<g>단회투여독성시험</g>”: 시험물질을 시험동물에 단회투여(24시간 이내 분할 투여 포함)하였을 때 <b>단기간</b> 내에 나타나는 독성을 질적·양적으로 검사하는 시험</li>
<li>“<g>반복투여독성시험</g>”: 시험물질을 시험동물에 반복투여하여 <b>중·장기간</b> 내에 나타나는 독성을 질적·양적으로 검사하는 시험</li></ul>""",
     ex="""<p>12주차 GLP와 연결: 허가용(규제적) 독성시험은 <b>GLP 기관으로 지정된 곳</b>에서 해야 자료로 인정돼. 그래서 식약처가 기관을 <b>지정</b>하고 시험 분야별로 관리해.</p>
<table class="t"><tr><th></th><th>단회투여</th><th>반복투여</th></tr>
<tr><td>투여</td><td>1회 (24시간 내 분할 포함)</td><td>반복</td></tr>
<tr><td>보는 독성</td><td><b>단기간</b></td><td><b>중·장기간</b></td></tr></table>
<p class="box"><span class="tag">기말</span>“24시간 이내 분할 투여”도 <pk>단회</pk>로 봐. 단회 = 단기, 반복 = 중·장기.</p>"""),

dict(title="비임상 CRO 평가 항목", slide="37", img="s37.jpg",
     sub="Services offered by a non-clinical CRO",
     kw=["일반독성 · 발암성", "생식·발생 · 유전독성", "안전성약리", "유효성 평가 · 대체시험법", "AAALAC"],
     sum="비임상 CRO 한 곳이 맡는 평가 항목을 모은 그림이야 — 독성시험(일반·발암·국소·생식발생·유전·면역)뿐 아니라 <b>안전성약리, 조직·임상병리, 체내분포, 유효성(효능) 평가, 동물대체시험법, 약물대사 분석</b>까지. AAALAC은 동물실험 시설 국제 인증이야.",
     lab="슬라이드 내용",
     tr="""<table class="t"><tr><th>분류</th><th>항목</th></tr>
<tr><td>독성</td><td>일반독성시험 · 발암성시험 · 국소독성시험 · 생식/발생독성시험 · 유전독성시험 · 면역독성시험</td></tr>
<tr><td>기타 안전성</td><td>안전성약리시험 · 수생생태독성시험 · 조직병리/임상병리 · 발육기동물시험</td></tr>
<tr><td>약효·체내동태</td><td>체내분포(세포치료제) · 유효성(효능)평가 · 약물대사분석사업</td></tr>
<tr><td>대체·인증</td><td>동물대체시험법 · <b>AAALAC</b></td></tr></table>""",
     ex="""<p>13주차의 <b>“안전성 → 유효성”</b> 두 단계가 여기 다 들어 있어: 독성·안전성약리 = 안전성, 유효성(효능)평가 = 유효성.</p>
<p>AAALAC = 실험동물 관리·사용 기준을 국제적으로 인증하는 기관(동물 복지·시설 신뢰성).</p>
<p>13주차 FDA 현대화법 2.0의 흐름대로 <b>동물대체시험법</b>도 CRO 서비스 항목에 들어와 있어.</p>
<p class="box"><span class="tag">기말</span>비임상 CRO = <pk>독성(안전성) + 유효성 + 대체시험법</pk>까지 대행.</p>"""),
]
