# (G) FDA 비임상 리뷰 예시 — 세마글루타이드 ① 문서 · 약물 정보 · 일반독성 (슬라이드 48~50)
PAGES = [
dict(title="FDA 비임상 리뷰 예시 — Ozempic(세마글루타이드) · 약물 정보", slide="48·49", img=["s48.jpg", "s49.jpg"],
     sub="Example: FDA non-clinical review · Drug information",
     kw=["CDER", "Non-clinical review", "semaglutide", "GLP-1 수용체 작용제", "알부민 결합 → 긴 반감기"],
     sum="실제 FDA가 신약을 심사할 때 쓴 <b>비임상(전임상) 심사 문서</b>를 예시로 봐. 약은 <b>세마글루타이드</b> — 장기 지속형 <b>GLP-1 수용체 작용제</b>로, 지방산 사슬로 <b>알부민에 붙어</b> 반감기가 길고, 8번 아미노산을 바꿔 <b>DPP-4 분해</b>를 줄였어.",
     lab="슬라이드 내용",
     tr="""<p><b>48</b> CENTER FOR DRUG EVALUATION AND RESEARCH (CDER) · APPLICATION NUMBER: 215256Orig1s000 · <b>NON-CLINICAL REVIEW(S)</b></p>
<p><b>49 Drug Information</b></p>
<ul><li>Generic Name: Ozempic(표시) · Code Name: Semaglutide, NNC0113-0217 · CAS RN910463-68-2</li>
<li>Molecular Formula/Weight: C<sub>187</sub>H<sub>291</sub>N<sub>45</sub>O<sub>59</sub> / 4113.58 g/mol</li>
<li>구조: <g>낮은 청소율·긴 반감기</g>가 되도록 설계 — 26번 라이신에 친수성 링커로 붙인 <b>지방산</b>이 <b>알부민 결합</b>을 도움 · 8번 위치를 알라닌 → 2-아미노이소뷰티르산으로 바꿔 <b>DPP-4 분해</b>를 줄임</li>
<li>Pharmacologic Class: Long acting <b>GLP-1 receptor agonist</b></li>
<li>제형: 1 mL 프리필드 주사기를 일회용 펜에 조립 · 세마글루타이드 0.5 · 1.0 · 2.0 · 2.27 · 3.2 mg/mL + 부형제(인산나트륨, 염화나트륨, pH 조절제, 주사용수; pH 7.4)</li></ul>""",
     ex="""<p>12주차 PD/PK와 연결: <b>알부민(단백질) 결합</b> → 신장으로 덜 걸러지고 오래 머묾 → 주 1회 투여가 가능해.</p>
<p class="note">신청번호 215256과 2.27·3.2 mg/mL 농도는 비만용 세마글루타이드(<b>Wegovy</b>) 허가 때의 문서로 보여. 성분(세마글루타이드)은 Ozempic과 같아.</p>
<p>과제로 쓴 <b>Zepbound(티르제파타이드)</b>와 같은 계열(GLP-1 작용)이라, 뒤에 나올 <b>갑상선 C세포 종양</b> 결과가 Zepbound 라벨의 <b>박스 경고</b>와 연결돼.</p>
<p class="box"><span class="tag">기말</span>FDA 심사 문서도 <pk>약물 정보 → 일반독성 → 생식독성 → 발암성</pk> 순서로, 앞에서 배운 독성실험 종류 그대로 정리돼 있어.</p>"""),

dict(title="General Toxicity — 세마글루타이드 일반(반복투여)독성", slide="50", img="s50.jpg",
     sub="Mice 3 months · rats 6 months · monkeys 12 months",
     kw=["생쥐 3 · 랫드 6 · 원숭이 12개월", "갑상선 C세포 증식", "NOAEL", "MRHD 배수", "약리작용에 따른 이차 변화"],
     sum="세마글루타이드 독성을 <b>생쥐(3개월)·랫드(6개월)·원숭이(12개월)</b>에서 봤어. 생쥐에선 <b>갑상선 C세포 증식</b>이 주된 소견이고 NOAEL을 못 정했어. 랫드는 가역적·경미한 변화뿐이라 최고 용량이 NOAEL, 원숭이는 고용량에서 심장 소견이 있어 NOAEL이 사람 최대 권장용량의 2배 노출이야.",
     lab="슬라이드 내용",
     tr="""<ul><li>독성 프로파일: mice, rats, monkeys에서 각각 최대 <b>3, 6, 12개월</b></li>
<li><b>생쥐</b>(13주 피하투여): 모든 투여군에서 갑상선 <g>C세포 과형성(C-cell hyperplasia)</g>·C세포 둥지, 확장된 ultimobranchial duct (AUC 기준 MRHD의 6배) · 간 무게 감소는 간 글리코겐 감소와 상관 → <b>약리작용에 따른 이차적</b> 변화 · 일부 수컷에서 간 괴사·경미한 비대(64배) · <b>NOAEL 설정 불가</b></li>
<li><b>랫드</b>(26주 이상 피하투여): 가역적·경미한 Brunner샘 비대(비유해) · <b>NOAEL = 최고 용량</b>(0.6 mg/kg/day, MRHD의 10배)</li>
<li><b>원숭이</b>(12개월): 고용량 암컷 1마리에서 이단맥·동성빈맥·좌각차단 유사 기록(MRHD 5배), 고용량 수컷 1마리 좌심실의 경미한 공포화·변성(10~12배) — 투여와의 관련성 배제 못 함 · <b>NOAEL = 0.06 mg/kg</b>(AUC 기준 MRHD의 2배)</li></ul>""",
     ex="""<table class="t"><tr><th>약어</th><th>뜻</th></tr>
<tr><td><b>NOAEL</b></td><td>No Observed Adverse Effect Level — 유해 영향이 관찰되지 않은 최대 용량</td></tr>
<tr><td><b>MRHD</b></td><td>Maximum Recommended Human Dose — 사람 최대 권장용량 (“○배” = 사람 노출 대비 배수)</td></tr></table>
<p>독성 심사는 결국 <b>“사람이 쓰는 양의 몇 배에서 무슨 일이 생기나”</b>를 보는 것 → 배수가 클수록 안전 여유가 커.</p>
<p class="box"><span class="tag">기말</span><pk>NOAEL = 무유해영향용량</pk> · 3종(생쥐·랫드·원숭이) = 설치류 + 비설치류 원칙과 연결.</p>"""),
]
