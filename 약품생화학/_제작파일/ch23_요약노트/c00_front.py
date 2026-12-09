from parts import *

cover = dict(t="r", id="f-cover", cls="cvx", html="""
<style>
.page.cvx{padding:0;flex-direction:row;background:#fbf9f4;}
.cvx .lp{width:92mm;flex:none;height:100%;background:linear-gradient(170deg,#f06595 0%,#d6336c 30%,#9c36b5 66%,#4a1d5e 100%);color:#fff;padding:14mm 8mm 12mm 10mm;display:flex;flex-direction:column;}
.cvx .lp .s{font-size:12px;font-weight:700;opacity:.9;letter-spacing:.06em;}
.cvx .lp .k{letter-spacing:.32em;font-size:12px;font-weight:700;opacity:.92;margin-top:5mm;}
.cvx .lp .big{display:flex;align-items:flex-end;gap:3px;margin-top:3mm;line-height:.9;white-space:nowrap;}
.cvx .lp .big b{font-size:94px;font-weight:800;letter-spacing:-4px;}
.cvx .lp .big span{font-size:34px;font-weight:800;margin-bottom:9px;}
.cvx .lp h1{font-size:26px;line-height:1.3;margin:7mm 0 3px 0;font-weight:800;}
.cvx .lp .en{font-size:11.5px;opacity:.85;line-height:1.45;}
.cvx .lp .pill{display:inline-block;margin-top:4mm;background:#fff;color:#9c36b5;border-radius:14px;padding:3px 12px;font-size:12px;font-weight:800;align-self:flex-start;}
.cvx .lp .chips{margin-top:5mm;display:flex;flex-direction:column;gap:5px;font-size:11px;}
.cvx .lp .chips span{background:rgba(255,255,255,.16);border:1px solid rgba(255,255,255,.3);border-radius:8px;padding:3px 9px;}
.cvx .lp .stt{margin-top:auto;font-size:12.5px;line-height:1.75;}
.cvx .lp .stt b{font-size:19px;font-weight:800;}
.cvx .rp{flex:1;min-width:0;padding:10mm 11mm 11mm 9mm;display:flex;flex-direction:column;}
.cvx .rh{display:flex;align-items:baseline;gap:10px;border-bottom:1px solid #dfe5ee;padding-bottom:5px;}
.cvx .rh h2{margin:0;font-size:15px;color:#4a1d5e;}
.cvx .rh span{font-size:10.5px;color:#6b7686;}
.cvx .toc{flex:1;min-height:0;display:grid;grid-template-columns:1fr 1fr;column-gap:16px;margin-top:5px;grid-auto-flow:column;grid-template-rows:repeat(var(--rows),1fr);}
.cvx .tr{display:flex;align-items:center;gap:7px;border-bottom:1px solid #eef1f5;font-size:11px;min-width:0;line-height:1.3;}
.cvx .tr .bg{flex:none;width:30px;text-align:center;border-radius:8px;font-size:9.5px;font-weight:700;color:#fff;padding:1px 0;}
.cvx .bg.g{background:#8b8fa0;} .cvx .bg.c{background:#d6336c;} .cvx .bg.q{background:#862e9c;} .cvx .bg.f{background:#4a1d5e;}
.cvx .tr .nm{flex:none;width:40px;font-weight:700;color:#4a1d5e;}
.cvx .tr .ti{flex:1;min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;color:#2c3038;}
.cvx .tr .pg{flex:none;font-weight:700;color:#6b7686;width:26px;text-align:right;}
.cvx .tr.part{border-bottom:none;font-weight:700;color:#ae3ec9;font-size:10.5px;letter-spacing:.03em;}
.cvx .ft{left:auto;right:11mm;width:auto;border-top:none !important;}
.cvx .ft span:not(:last-child){display:none;}
</style>
<div class="lp"><div class="s">약품생화학 · 기말 대비 노트</div><div class="k">CHAPTER</div>
<div class="big"><b>23</b><span>장</span></div>
<h1>포유류 대사의<br>호르몬 조절과 통합</h1><div class="en">Hormonal Regulation and Integration of Mammalian Metabolism (Lehninger)</div>
<div class="pill">시험대비 요약노트 (TB추가)</div>
<div class="chips"><span>호르몬 신호 · 수용체 · RIA · 스캐차드</span><span>호르몬 8종 · POMC · 엔도르핀 · 비타민 D</span><span>간 · 지방 · 근육 · 심장 · 뇌의 분업</span><span>인슐린 · 글루카곤 · 렙틴 · AMPK · PPAR · 당뇨</span></div>
<div class="stt">개념 <b>{NC}</b> · 문제 <b>{NQ}</b><br>교수님 TB {NTB} · 🎤 수업 10·11·12 반영<br>p.1–{TOTAL}</div></div>
<div class="rp"><div class="rh"><h2>목차</h2><span>개념 = 개념 쪽 · 문제 = 그 파트 문제 묶음(개념확인 + 교수님 TB)</span></div>
<div class="toc">{TOC}</div></div>""")


guide = dict(t="r", id="f-guide", html=f"""
<div class="hd"><span class="bd">읽기 전에 ①</span><div class="tt"><h1>시험 형식 · 출제 스타일 · 이 노트 쓰는 법</h1><div class="sb">Exam format · how this note is built</div></div><span class="pt">{P0}</span></div>
<div class="body"><div class="main">
<div class="sec">📅 지난 시험에서 배운 것 (생화학 시험 기록)</div>
<table class="t"><tr><th>2026 중간고사</th><td>13–18장, 총 <b>53문제</b> = 객관식 50(하나 고르기 + <b>다답형</b>: 맞는 것 모두 고르기) + <b>빈칸 채우기 3</b>. 서술형 없음.</td></tr>
<tr><th>기말 범위</th><td>19–20장 · 21–22장(별도 노트) + <b>23장(이 노트)</b> — 교수님 공지 “23장까지”</td></tr>
<tr><th>이 노트</th><td>Chap23_note(호르몬 조절과 대사 통합, 107장) · 수업 10(12/1) · 11(12/8) · 12(12/9 종강) 녹취 · 교수님 테스트뱅크 Ch23 <b>55문제</b>(객관식 35 + 단답 20)</td></tr></table>
<div class="sec">🎯 그래서 이렇게 공부한다</div>
<ul><li><b>다답형 대비</b>: “틀린 것 고르기”와 「다답형」에서 <y>보기 다섯 개를 전부 O/X로</y>. 23장은 특히 <b>짝</b>(막 vs 핵 수용체 · 백색 vs 적색 근육 · 백색 vs 갈색 지방 · α-MSH vs NPY · ob vs db · 1형 vs 2형)이 함정.</li>
<li><b>빈칸 대비</b>: <pk>혈당 4.5 mM · 공복 126 / 110–125 · HbA1c 6.5 % · BMI 25 / 30 · K_d 작을수록 강함 · 기울기 −1/K_d · 생존 약 89일 · TRH → TSH → T3·T4 · POMC → ACTH·α-MSH·β-엔도르핀 · JAK-STAT · RXR</pk></li>
<li><b>약물 지도</b>(약대 시험·국시): 설포닐유레아(K⁺ 채널) · 메트포르민(AMPK) · TZD(PPARγ) · GLP-1 작용제(세마글루타이드) · DPP-4 억제제 · SGLT2 억제제 · 피브레이트(PPARα) · 아큐탄 · 오피오이드 — FINAL ③ 표.</li>
<li>교수님 테스트뱅크는 <b>문제 하나 = 한 쪽</b>: 영어 원문 → 번역 → 풀이칸 / 정답(영어 + 한글) → 쉬운 풀이. 55문제 전부 강의 범위 안이라 하나도 빼지 않았어.</li></ul>
</div><div class="side">
<div class="card tip"><div class="ct">📌 이 노트 사용법</div><ol style="margin:0"><li>개념 페이지 정독 (💡→📖→📐→✍️→🧠), 🎤 상자는 교수님이 직접 짚은 것</li><li>바로 뒤 문제에서 <b>오른쪽을 가리고</b> 왼쪽 풀이칸에 직접 풀기</li><li>틀린 문제는 “👉 왜?” 줄과 🧠 한 줄만 다시</li><li>시험 직전: 맨 끝 「혼동 쌍」 「숫자 카드」 「약물 · 질환」</li></ol></div>
<div class="card"><div class="ct">🖍 표시 약속</div><y>노랑 = 핵심 개념</y> · <g>초록 = 공식·결론</g> · <pk>분홍 = 시험 포인트·함정</pk><br>
<span class="qk tb">교수님 기출 · TB</span> 교수님 테스트뱅크 · <span class="qk chk">개념확인</span> 직접 만든 연습<br>
★ = 교수님이 “중요”, “시험 문제 내면?”이라고 하신 것 · 슬라이드 그림은 Ch23 강의자료 번호</div>
<div class="card trap"><div class="ct">⚠️ 테스트뱅크 정답 주의 (⚠️ 상자로 표시)</div>23-34(아디포넥틴이 식욕을? — 키 E) · 23-40(갑상샘 호르몬 = 티로글로불린 아님, T3·T4는 작은 분자)</div>
</div></div>""")

from lecture import LEC, CLASS
_KEY = {
    10: [("★ 몸의 지휘 체계 = 군대의 명령 조직", "c23-signal"), ("★ K_d — <b>작을수록 강하게</b> 결합 · 스캐차드", "c23-assay"), ("★ POMC 하나 → ACTH · α-MSH · β-엔도르핀", "c23-peptide"), ("★ “<b>중요한 거는</b>” 엔도르핀 = Tyr로 시작, 모르핀 닮음", "c23-endorphin")],
    11: [("★ 비타민 D3 = 뼈 · 아큐탄 = 임신 금기", "c23-vitd"), ("★ TRH → TSH → T3·T4 · NO → cGMP", "c23-thyroid"), ("★ 간 = distribution center · CYP450 · <b>초회 통과</b>", "c23-liver"), ("★ “퓨린 아미노산 세 개? <b>시험 문제 내면?</b>”", "c23-liverfate"), ("★ 갈색 지방 써모제닌 · 백색/적색 근육", "c23-muscle"), ("★ 심장 = 지방산 · 뇌 = 포도당 · 혈당 4.5 mM", "c23-heartbrain")],
    12: [("★ 4대 호르몬 · 설포닐유레아 “<b>이 원리를 이용한 약</b>”", "c23-insulin"), ("★ “<b>문제를 풀어볼까요?</b>” 생존 일수 ≈ 89일", "c23-starve"), ("★ ob/ob vs db/db · JAK-STAT · α-MSH vs NPY", "c23-appetite"), ("★ “<b>AMPK를 여기서는 강조</b>” · PPARγ", "c23-ampk"), ("★ 126 · “<b>더 중요한 거는</b>” HbA1c 6.5 %", "c23-dm"), ("★ 지질 부담 · GLP-1 · SGLT2", "c23-drugs")],
}
_WHAT = {10: "23.1 신호 · 측정 · 펩타이드", 11: "23.1 호르몬 종류 · 23.2 조직별 대사", 12: "종강: 23.3 · 23.4 · 23.5"}
_rows = ""
for n in CLASS:
    ids = [k for k, v in LEC.items() if any(x[0] == n for x in v)]
    key = "".join(f"<li>{t} — {{{{REF:{i}}}}}</li>" for t, i in _KEY[n])
    _rows += f'<tr><td><b>수업{n}</b><br>{CLASS[n]}<br><span class="ko">{_WHAT[n]}</span></td><td><ul style="margin:0">{key}</ul></td><td style="font-size:.86em">' + " · ".join(f"{{{{REF:{i}}}}}" for i in ids) + "</td></tr>"
_rows = _rows.replace("{{", "{").replace("}}", "}")
lecpage = dict(t="r", id="f-lec", html=f"""
<div class="hd"><span class="bd">읽기 전에 ①-2</span><div class="tt"><h1>🎤 교수님 강조 체크리스트 — 수업 10 · 11 · 12</h1><div class="sb">녹취에서 교수님이 직접 짚은 것 · 해당 개념 페이지 오른쪽의 「🎤 수업 강조」 상자에 시각과 함께 있어</div></div><span class="pt">{P0}</span></div>
<div class="body"><div class="main full">
<table class="t"><tr><th style="width:13%">수업</th><th style="width:50%">교수님이 직접 강조·정정한 것</th><th>🎤 상자가 있는 개념</th></tr>{_rows}</table>
<div class="card trap" style="margin-top:6px"><div class="ct">⚠️ 강의 말과 교재가 다른 곳 (해당 🎤 상자에 ⚠️로 표시)</div>멜라토닌·세로토닌은 Tyr 아닌 <b>Trp</b> · 유포리아 = 다행감(환각 ✕) · 백색 근육 = <b>무산소</b>(빠른) · 임부 등급(아세트아미노펜 B) · “사이로글로불린” → 사이록신 · 글루카곤은 <b>α세포</b> · GLP-1 = <b>anorexigenic</b> · DPP-4는 GLP-1을 <b>분해</b> · 위고비는 <b>고용량</b> · “SGLP2” → SGLT2 · 당뇨 전 단계 110–125</div>
<div class="small" style="margin-top:6px">원본: 약품생화학 폴더의 수업 10·11·12 녹취 정리 PDF.</div>
</div></div>""")

story = dict(t="r", id="f-story", html=f"""
<style>
.st-grid{{display:grid;grid-template-columns:1fr 1fr 1fr;gap:9px;margin-top:9px;flex:1;}}
.sc-b{{background:#fff;border:1px solid var(--line);border-top:4px solid var(--c);border-radius:11px;padding:10px 14px;font-size:1.08em;line-height:1.72;}}
.sc-b .t{{font-weight:800;color:var(--c);font-size:1.05em;}} .sc-b .w{{display:inline-block;background:var(--c);color:#fff;border-radius:6px;font-size:.78em;font-weight:700;padding:0 7px;margin:2px 0 3px 0;}}
.sc-b .p{{font-size:.85em;color:#6c7280;}}
</style>
<div class="hd"><span class="bd">읽기 전에 ②</span><div class="tt"><h1>23장 스토리 — 몸이라는 나라의 지휘 체계와 분업</h1><div class="sb">13–22장은 각 경로의 이야기, 23장은 그 경로들을 <b>누가·언제·어느 조직에서</b> 돌리는지 · 개념마다 📍 몸속 어디?로 다시 나와</div></div><span class="pt">{P0}</span></div>
<div class="core"><span class="lb">🧭 줄거리</span>호르몬 = 명령서 → 조직마다 맡은 일이 다름(간 공급 · 근육 이용 · 지방 저장 · 뇌 통제) → 4대 호르몬이 <b>혈당 4.5 mM</b>을 지킴 → 지방이 넘치면 렙틴·아디포넥틴이 신호 → 신호가 안 먹히면(<b>저항성</b>) → <b>2형 당뇨</b></div>
<div class="st-grid">
<div class="sc-b" style="--c:#d6336c"><div class="t">① 명령 체계 — 호르몬 신호</div><span class="w">시상하부 → 뇌하수체 → 표적샘</span><br>신경은 전화, 호르몬은 혈액 우편. 막 수용체(펩타이드·카테콜) → 2차 전령 → 빠르고 증폭 / 핵 수용체(스테로이드·갑상샘) → 전사 → 느리지만 오래. 얼마나 센지는 RIA·ELISA로 재고 스캐차드로 K_d.<div class="p">PART 1 · 개념 01–03</div></div>
<div class="sc-b" style="--c:#c2410c"><div class="t">② 명령서의 종류 — 8가지</div><span class="w">이자 · 뇌하수체 · 부신 · 피부 · 갑상샘</span><br>인슐린은 C 펩타이드를 떼고 성숙, POMC 하나는 ACTH·α-MSH·엔도르핀으로. Tyr → 카테콜아민, 콜레스테롤 → 코르티솔·비타민 D, 요오드 → T4, Arg → NO.<div class="p">PART 2 · 개념 04–09</div></div>
<div class="sc-b" style="--c:#862e9c"><div class="t">③ 조직별 분업</div><span class="w">간 · 지방 · 근육 · 심장 · 뇌</span><br>간 = 분배 센터·해독(초회 통과), 지방 = 창고(갈색은 난로), 백색 근육 = 단거리(무산소), 적색 근육·심장 = 마라톤(지방산), 뇌 = 포도당만(굶으면 케톤체).<div class="p">PART 3 · 개념 10–15</div></div>
<div class="sc-b" style="--c:#4651c8"><div class="t">④ 혈당 지키기 — 4대 호르몬</div><span class="w">이자 β·α세포 · 부신</span><br>먹으면 인슐린(ATP ↑ → K⁺ 채널 닫힘 → Ca²⁺ → 분비, 설포닐유레아), 굶으면 글루카곤, 위급하면 에피네프린, 만성 스트레스엔 코르티솔. 굶으면 글리코젠 → 지방 + 단백질 → 약 89일.<div class="p">PART 4 · 개념 16–20</div></div>
<div class="sc-b" style="--c:#127a64"><div class="t">⑤ 체중 조절 — 렙틴과 친구들</div><span class="w">지방세포 → 시상하부</span><br>지방이 차면 렙틴 → JAK-STAT → α-MSH ↑ · NPY ↓ → 덜 먹고 더 태움. 그렐린은 배고픔, PYY·GLP-1은 포만. 비만인은 렙틴이 많아도 안 들음(저항성). 아디포넥틴 → AMPK, 지질 → PPAR.<div class="p">PART 5 · 개념 21–26</div></div>
<div class="sc-b" style="--c:#9c36b5"><div class="t">⑥ 신호가 무너지면 — 2형 당뇨</div><span class="w">간 · 근육 · 혈관 · 콩팥 · 눈</span><br>지방 창고가 넘치면 간·근육에 지방이 쌓이고 염증(TNF-α) → 인슐린 저항성. 공복 126 · HbA1c 6.5 %. 합병증은 혈관 → 눈·콩팥·신경. 운동 · 메트포르민 · GLP-1 · SGLT2.<div class="p">PART 6 · 개념 27–29</div></div>
</div>""")

bigmap = dict(t="r", id="f-map", html=f"""
<style>
.mp{{display:flex;flex-direction:column;justify-content:space-around;gap:8px;margin-top:8px;flex:1;font-size:1.12em;line-height:1.65;}}
.lane{{background:#fff;border:1px solid var(--line);border-radius:12px;padding:7px 12px;}}
.lane .lt{{font-weight:800;font-size:1.05em;margin-bottom:3px;}}
</style>
<div class="hd"><span class="bd">읽기 전에 ③</span><div class="tt"><h1>한 장으로 보는 큰 그림 — 신호 → 조직 → 혈당 → 체중 → 당뇨</h1><div class="sb">Big map: hormone signaling · hormone classes · tissue division of labor · fuel regulation · obesity · type 2 diabetes</div></div><span class="pt">{P0}</span></div>
<div class="mp">
<div class="lane"><div class="lt" style="color:#d6336c">📡 신호</div>시상하부(TRH·CRH) → 뇌하수체(TSH·ACTH) → 표적샘(T3·T4·코르티솔) · <b>막 수용체</b>(펩타이드·카테콜아민·에이코사노이드) → cAMP·IP₃·Tyr 인산화 → <b>빠름·증폭</b> / <b>핵 수용체</b>(스테로이드·비타민 D·레티노이드·갑상샘·PPAR) → 반응 요소 → 전사 → <b>느림</b> · 측정: RIA·ELISA → 스캐차드(기울기 <pk>−1/K_d</pk>, x절편 B_max)</div>
<div class="lane"><div class="lt" style="color:#c2410c">🧾 호르몬 8종</div>① 펩타이드(프리프로인슐린 → 프로인슐린 → C 펩타이드 ✂ · <b>POMC</b> → ACTH·α-MSH·β-엔도르핀) ② 카테콜아민(Tyr → 도파민 → NE → E) ③ 에이코사노이드(PG·TX·LT) ④ 스테로이드(코르티솔·알도스테론·성호르몬) ⑤ 비타민 D(피부 7-디하이드로콜레스테롤 → 간 25-OH → 콩팥 <b>1,25-(OH)₂D₃</b>) ⑥ 레티노이드(아큐탄 금기) ⑦ 갑상샘(T4 → T3) ⑧ NO(Arg → <b>cGMP</b>)</div>
<div class="lane"><div class="lt" style="color:#862e9c">🏭 조직 분업</div>간: G6P·아미노산·지방산 분배, CYP450, <pk>간문맥 → 초회 통과</pk> · 지방: 백색(TAG) / 갈색(<b>써모제닌 = UCP1</b> → 열) · 근육: 백색(빠름, 무산소, 포스포크레아틴·글리코젠 → 젖산 → 코리 회로) / 적색(느림, 유산소, 지방산) · 심장: 완전 유산소, 지방산 · 뇌: 포도당(굶으면 <b>케톤체</b>), Na⁺/K⁺-ATPase</div>
<div class="lane"><div class="lt" style="color:#4651c8">🍽 혈당 4.5 mM</div><b>인슐린</b>(β세포: 포도당 → ATP ↑ → K_ATP 닫힘 → 탈분극 → Ca²⁺ → 분비 · <pk>설포닐유레아</pk>) ⇄ <b>글루카곤</b>(α세포: 글리코젠 분해·포도당신생·케톤체) · <b>에피네프린</b>(급성) · <b>코르티솔</b>(만성 → 인슐린 저항성) · 굶기: 글리코젠 1일 → 지방 + 단백질 → 약 <b>89일</b></div>
<div class="lane"><div class="lt" style="color:#127a64">⚖️ 체중 → 🩸 당뇨</div>지방세포 → <b>렙틴</b> → JAK-STAT → α-MSH ↑ · NPY ↓ (ob/ob = 렙틴 ✕ · db/db = 수용체 ✕) · 그렐린 ⊕ / PYY·GLP-1·인슐린 ⊖ · <b>아디포넥틴 → AMPK</b>(이화 ↑ 동화 ↓, 메트포르민) ⊣ mTORC1 · <b>PPARγ</b>(TZD)·α(피브레이트)·δ → 넘친 지방 → 간·근육 지질 + TNF-α → <b>인슐린 저항성 → 2형 당뇨</b>(126 · HbA1c 6.5 %) → GLP-1 작용제 · DPP-4 억제제 · SGLT2 억제제</div>
</div>""")

E = [cover, guide, lecpage, story, bigmap]
