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
<div class="big"><b>21–22</b><span>장</span></div>
<h1>지질 생합성<br>· 아미노산<br>· 뉴클레오타이드</h1><div class="en">Lipid Biosynthesis · Biosynthesis of Amino Acids, Nucleotides, and Related Molecules (Lehninger)</div>
<div class="pill">시험대비 요약노트 (TB추가)</div>
<div class="chips"><span>지방산 · 에이코사노이드 · TG 회로 · 막 인지질</span><span>콜레스테롤 · 스타틴 · 지질단백질 · ApoE4</span><span>질소 고정 · 아미노산 · 헴 · 신경전달물질</span><span>퓨린 · 피리미딘 · RNR · 엽산 · 통풍</span></div>
<div class="stt">개념 <b>{NC}</b> · 문제 <b>{NQ}</b><br>교수님 TB {NTB} · 🎤 수업 5·6·8·9 + 플립드 반영<br>p.1–{TOTAL}</div></div>
<div class="rp"><div class="rh"><h2>목차</h2><span>개념 = 개념 쪽 · 문제 = 그 파트 문제 묶음(개념확인 + 교수님 TB)</span></div>
<div class="toc">{TOC}</div></div>""")

guide = dict(t="r", id="f-guide", html=f"""
<div class="hd"><span class="bd">읽기 전에 ①</span><div class="tt"><h1>시험 형식 · 출제 스타일 · 이 노트 쓰는 법</h1><div class="sb">Exam format · how this note is built</div></div><span class="pt">{P0}</span></div>
<div class="body"><div class="main">
<div class="sec">📅 지난 시험에서 배운 것 (생화학 시험 기록)</div>
<table class="t"><tr><th>2026 중간고사</th><td>13–18장, 총 <b>53문제</b> = 객관식 50(하나 고르기 + <b>다답형</b>: 맞는 것 모두 고르기) + <b>빈칸 채우기 3</b>. 서술형 없음.</td></tr>
<tr><th>기말 범위</th><td>19–20장(별도 노트) + <b>21–22장(이 노트)</b> + 23장(수업 후 별도 노트) — 교수님 공지 “23장까지”</td></tr>
<tr><th>이 노트</th><td>Chap21_note(지질 생합성, 96장) + Chap22_note(아미노산·뉴클레오타이드, 94장) · 수업 5·6·8·9 녹취 · 12/2 플립드 클래스 · 교수님 테스트뱅크 Ch21 59문제 + Ch22 69문제</td></tr></table>
<div class="sec">🎯 그래서 이렇게 공부한다</div>
<ul><li><b>다답형 대비</b>: 테스트뱅크의 “틀린 것 고르기(not / except / false)”와 「다답형」 문제에서 <y>보기 다섯 개를 전부 O/X로</y>. 해설의 ⭕/❌ 줄을 꼭 읽기.</li>
<li><b>빈칸 대비</b>: <pk>팔미트산 1 + 7 · NADPH 14 · ATP 7 · H₂O 6 · TG 회로 75% · LDL 160 / HDL 40 · C5 → C10 → C15 → C30 · N₂ 8e⁻ 16ATP · EQPR·SGC·DNMTK·AVLI·FYW·H · 퓨린 Q·G·D · 크레아틴 GRM · 글루타티온 ECG</pk></li>
<li><b>약물 표적 지도</b>(약대 시험·국시): NSAID(COX) · TZD(PPARγ) · 스타틴(HMG-CoA 환원효소) · 아자세린(Gln 아마이드기 전달효소) · 5-FU(TS) · MTX(DHFR) · 하이드록시유레아(RNR) · 알로퓨리놀(XO) — FINAL ③ 표.</li>
<li>교수님 테스트뱅크는 <b>문제 하나 = 한 쪽</b>: 영어 원문 → 번역 → 풀이칸 / 정답(영어 + 한글) → 쉬운 풀이. 128문제 전부 강의 범위 안이라 하나도 빼지 않았어.</li></ul>
</div><div class="side">
<div class="card tip"><div class="ct">📌 이 노트 사용법</div><ol style="margin:0"><li>개념 페이지 정독 (💡→📖→📐→✍️→🧠), 🎤 상자는 교수님이 직접 짚은 것</li><li>바로 뒤 문제에서 <b>오른쪽을 가리고</b> 왼쪽 풀이칸에 직접 풀기</li><li>틀린 문제는 “👉 왜?” 줄과 🧠 한 줄만 다시</li><li>시험 직전: 맨 끝 「혼동 쌍」 「숫자 카드」 「약물 표적」</li></ol></div>
<div class="card"><div class="ct">🖍 표시 약속</div><y>노랑 = 핵심 개념</y> · <g>초록 = 공식·결론</g> · <pk>분홍 = 시험 포인트·함정</pk><br>
<span class="qk tb">교수님 기출 · TB</span> 교수님 테스트뱅크 · <span class="qk chk">개념확인</span> 직접 만든 연습<br>
★ = 교수님이 “중요”, “기억해 두라”고 하신 것 · 슬라이드 그림은 Ch21/Ch22 강의자료 번호</div>
<div class="card trap"><div class="ct">⚠️ 테스트뱅크 정답 주의 (⚠️ 상자로 표시)</div>21-16(정답은 C가 맞음) · 21-29(레시틴도 들어 있음) · 21-34(정답은 D B₁₂가 맞음) · 22-30(CTP도 정답) · 22-31(보기 모두 애매)</div>
</div></div>""")

story = dict(t="r", id="f-story", html=f"""
<style>
.st-grid{{display:grid;grid-template-columns:1fr 1fr 1fr;gap:9px;margin-top:9px;flex:1;}}
.sc-b{{background:#fff;border:1px solid var(--line);border-top:4px solid var(--c);border-radius:11px;padding:10px 14px;font-size:1.08em;line-height:1.72;}}
.sc-b .t{{font-weight:800;color:var(--c);font-size:1.05em;}} .sc-b .w{{display:inline-block;background:var(--c);color:#fff;border-radius:6px;font-size:.78em;font-weight:700;padding:0 7px;margin:2px 0 3px 0;}}
.sc-b .p{{font-size:.85em;color:#6c7280;}}
</style>
<div class="hd"><span class="bd">읽기 전에 ②</span><div class="tt"><h1>21–22장 스토리 — 밥 한 끼가 뱃살 · 막 · 호르몬 · DNA가 되기까지</h1><div class="sb">13–20장은 연료를 ‘태우는’ 이야기, 21–22장은 남는 재료로 ‘짓는’ 이야기 · 개념마다 📍 몸속 어디?로 다시 나와</div></div><span class="pt">{P0}</span></div>
<div class="core"><span class="lb">🧭 줄거리</span>과식한 저녁 → 남는 아세틸-CoA는 <b>세포질 공장</b>에서 지방산 → 뱃살(TAG)·막(인지질)·콜레스테롤(호르몬) <b>← 21장</b> / 먹은 단백질의 질소는 글루탐산·글루타민을 거쳐 아미노산 → 헴·신경전달물질·<b>DNA 재료</b> <b>← 22장</b></div>
<div class="st-grid">
<div class="sc-b" style="--c:#d6336c"><div class="t">① 지방 공장 — 지방산 합성</div><span class="w">간·지방세포 세포질</span><br>미토에서 넘친 아세틸-CoA를 시트르산 상자에 담아 세포질로. ACC가 말로닐-CoA를 찍고, FAS 조립 라인이 NADPH를 연료로 2칸씩 붙여 팔미트산. 소포체에서 늘리고 꺾어(불포화) 마무리. 다치면 아라키돈산 → 프로스타글란딘(아스피린이 막음).<div class="p">PART 1 · 개념 01–09</div></div>
<div class="sc-b" style="--c:#c2410c"><div class="t">② 뱃살 창고 — TAG · TG 회로</div><span class="w">지방조직 ⇄ 혈액 ⇄ 간</span><br>글리세롤 3-인산 + 지방산 → 포스파티드산 → TAG. 창고는 75%를 늘 꺼냈다 다시 넣으며(TG 회로) 대기. 스트레스(코르티솔)는 창고 문을 열어 혈당을 망치고(인슐린 저항성), 당뇨약 TZD는 다시 잠근다.<div class="p">PART 2 · 개념 10–12</div></div>
<div class="sc-b" style="--c:#862e9c"><div class="t">③ 세포의 벽 — 막 인지질</div><span class="w">소포체 → 모든 막</span><br>CDP로 활성화해 머리를 붙인 PC·PE·PS·PI, 신경을 감싸는 스핑고마이엘린, 뇌의 항산화 막 플라스말로겐. 막은 음전하라 –COO⁻ 약은 잘 못 들어간다.<div class="p">PART 3 · 개념 13–15</div></div>
<div class="sc-b" style="--c:#4651c8"><div class="t">④ 콜레스테롤과 혈액 택배</div><span class="w">간 → 혈액 → 혈관 벽 · 뇌</span><br>간이 아세틸-CoA로 콜레스테롤(스타틴이 막는 HMG-CoA 환원효소). 부신은 그걸로 코르티솔. 지질단백질 트럭: LDL이 넘치면 혈관에 쏟아 플라크, HDL 청소차가 간으로 회수. 뇌에선 ApoE가 배달(E4는 부실 → 알츠하이머).<div class="p">PART 4 · 개념 16–21</div></div>
<div class="sc-b" style="--c:#127a64"><div class="t">⑤ 질소의 입국 — 아미노산 공장</div><span class="w">콩 뿌리혹 → 음식 → 간</span><br>콩 뿌리혹 세균이 ATP 16개로 N₂를 NH₄⁺로. 글루타민 합성효소가 입국 심사. 해당·TCA 중간체 뼈대에 아미노기를 붙여 6가족 20개 — 사람은 9개를 못 만들어 음식으로.<div class="p">PART 5 · 개념 22–29</div></div>
<div class="sc-b" style="--c:#9c36b5"><div class="t">⑥ 아미노산의 변신 · DNA 재료</div><span class="w">골수 · 뇌 · 분열 세포</span><br>Gly → 헴(막히면 포르피린증) → 빌리루빈(황달). Tyr → 도파민, Trp → 세로토닌, Glu → GABA. Gln·Gly·Asp로 퓨린, Asp로 피리미딘, RNR이 DNA 재료, 엽산이 T를 만든다. 다 쓴 퓨린은 요산 → 통풍(알로퓨리놀).<div class="p">PART 6–7 · 개념 30–38</div></div>
</div>""")

from lecture import LEC, CLASS
_KEY = {
    5: [("합성 vs 분해: 장소·효소·중간체가 다르다", "c21-big"), ("ACC 비오틴이 <b>그네처럼</b>", "c21-acc"), ("★ 축합 → 환원 → 탈수 → 환원", "c21-cycle")],
    6: [("“<b>6 H₂O? 7 H₂O?</b> 확인해 봐”", "c21-ledger"), ("★ NADPH 공급 · 시트르산 셔틀 · 상반 조절", "c21-shuttle"), ("★ COX · NSAID · 류코트라이엔 · COX-2", "c21-eico"), ("★ “<b>이게 더 중요</b>” 코르티솔 → 인슐린 저항성", "c21-pepck")],
    8: [("★ HMG-CoA 환원효소 · 스타틴 · SREBP", "c21-cholreg"), ("★ LDL ≥ 160 · HDL &lt; 40 · 역수송", "c21-lipo"), ("★ “PRPP 이외에 뭐가 필요했죠?” Q·G·D", "c22-purine"), ("★ 알로퓨리놀 · 알란토인 “<b>기억해 두라</b>”", "c22-salv")],
    9: [("★ 막 음전하 = “<b>막 투과성</b>을 결정”", "c21-memb"), ("★ “<b>CDP가 반드시 필요</b>, 기억할 점”", "c21-cdp"), ("★ 스타틴 “<b>약시에 나오겠죠</b>”", "c21-cholreg"), ("★ “밀도 = 단백질의 밀도”", "c21-lipo")],
    "플립드": [("Ch21 A–E: TG 회로 · 막 인지질 · 콜레스테롤 · 지질단백질 · ApoE4", "c21-pepck"), ("Ch22 A–E: 포르피린증 · 빌리루빈 · RNR · 엽산 · 알로퓨리놀", "c22-rnr")],
}
_WHAT = {5: "21.1 지방산 합성 시작", 6: "21.1 · 21.2", 8: "녹화: 21.4 · 지질 운반 · 22장 전체", 9: "TG 회로 복습 · 21.3 · 21.4", "플립드": "직소 수업 (Ch21 · Ch22)"}
_rows = ""
for n in CLASS:
    ids = [k for k, v in LEC.items() if any(x[0] == n for x in v)]
    key = "".join(f"<li>{t} — {{{{REF:{i}}}}}</li>" for t, i in _KEY[n])
    lab = f"수업{n}" if isinstance(n, int) else n
    _rows += f'<tr><td><b>{lab}</b><br>{CLASS[n]}<br><span class="ko">{_WHAT[n]}</span></td><td><ul style="margin:0">{key}</ul></td><td style="font-size:.86em">' + " · ".join(f"{{{{REF:{i}}}}}" for i in ids) + "</td></tr>"
_rows = _rows.replace("{{", "{").replace("}}", "}")
lecpage = dict(t="r", id="f-lec", html=f"""
<div class="hd"><span class="bd">읽기 전에 ①-2</span><div class="tt"><h1>🎤 교수님 강조 체크리스트 — 수업 5 · 6 · 8 · 9 + 플립드 클래스</h1><div class="sb">녹취에서 교수님이 직접 짚은 것 · 해당 개념 페이지 오른쪽의 파란 「🎤 수업 강조」 상자에 시각과 함께 있어</div></div><span class="pt">{P0}</span></div>
<div class="body"><div class="main full">
<table class="t"><tr><th style="width:13%">수업</th><th style="width:50%">교수님이 직접 강조·정정한 것</th><th>🎤 상자가 있는 개념</th></tr>{_rows}</table>
<div class="card trap" style="margin-top:6px"><div class="ct">⚠️ 강의 말과 교재가 다른 곳 (해당 🎤 상자에 ⚠️로 표시)</div>축합은 KS가 · 불포화화는 지방산 <b>산화</b> · SCAP–SREBP가 골지로(Insig 아님) · ABCA1 결함 = 탕헤르병 · 스테로이드 합성은 부신 · nitrite(아질산) · P 클러스터 · 에리트로스 4-인산 · GABA = 항불안 · 퓨린 N은 글루타민 · RNR은 –S•가 3′-H를</div>
<div class="small" style="margin-top:6px">원본: 약품생화학 폴더의 「기말고사 대비 수업5·6·8·9 정리.pdf」(수업8 = 녹화강의), 「Flipped class 준비」.</div>
</div></div>""")

bigmap = dict(t="r", id="f-map", html=f"""
<style>
.mp{{display:flex;flex-direction:column;justify-content:space-around;gap:8px;margin-top:8px;flex:1;font-size:1.12em;line-height:1.65;}}
.lane{{background:#fff;border:1px solid var(--line);border-radius:12px;padding:7px 12px;}}
.lane .lt{{font-weight:800;font-size:1.05em;margin-bottom:3px;}}
</style>
<div class="hd"><span class="bd">읽기 전에 ③</span><div class="tt"><h1>한 장으로 보는 큰 그림 — 아세틸-CoA와 질소가 어디로 가나</h1><div class="sb">Big map: fatty acids · TAG · phospholipids · cholesterol · lipoproteins · N₂ → amino acids → derivatives → nucleotides</div></div><span class="pt">{P0}</span></div>
<div class="mp">
<div class="lane"><div class="lt" style="color:#d6336c">🧈 지방산 (세포질)</div>미토 아세틸-CoA →(시트르산 셔틀) 세포질 아세틸-CoA →(<b>ACC</b>, 비오틴, ATP · ⊕시트르산·인슐린 ⊖팔미토일-CoA·글루카곤) 말로닐-CoA →(<b>FAS</b>: 축합 → 환원 → 탈수 → 환원, NADPH) <b>팔미트산</b> [1 + 7 · NADPH 14 · ATP 7 · H₂O 6] →(소포체) 연장 · 불포화(cyt b₅, O₂) → 아라키돈산 →(<pk>COX/NSAID</pk>) PG·TX / (리폭시제네이스) LT</div>
<div class="lane"><div class="lt" style="color:#c2410c">🛢 TAG · 막 인지질</div>글리세롤 3-인산 + 아실-CoA ×2 → <b>포스파티드산</b> → ① DAG → <b>TAG</b>(지방조직, TG 회로 75%, PEPCK: <pk>코르티솔 ⊖ / TZD ⊕</pk>) ② CDP-DAG + 세린·이노시톨·글리세롤 → PS·PI·PG·카디오리핀 / CDP-콜린 + DAG → PC (PE + SAM ×3 → PC) · 팔미토일-CoA + 세린 → 세라마이드 → 스핑고마이엘린</div>
<div class="lane"><div class="lt" style="color:#4651c8">🧪 콜레스테롤 · 지질 운반</div>아세틸-CoA → HMG-CoA →(<b>HMG-CoA 환원효소</b>, <pk>스타틴</pk>, SREBP) 메발론산 → C5 → C10 → C15 → <b>스쿠알렌 C30</b> → 콜레스테롤 → 스테로이드(부신 P-450)·담즙산·비타민 D · 장 → 킬로미크론 → 간 → VLDL → IDL → <b>LDL</b>(B-100, LDL 수용체) / <b>HDL</b>(A-I, ABCA1, LCAT, SR-BI, 역수송)</div>
<div class="lane"><div class="lt" style="color:#127a64">🌱 질소 → 아미노산</div>N₂ →(질소고정효소, 8e⁻, 16ATP) NH₄⁺ →(<b>글루타민 합성효소</b>, 누적 억제·아데닐화) Gln →(GOGAT) Glu → 아미노기 전달 → <b>α-KG(EQPR) · 3PG(SGC) · OAA(DNMTK) · 피루브산(AVLI) · PEP+E4P(FYW) · R5P(H)</b></div>
<div class="lane"><div class="lt" style="color:#9c36b5">🧬 유래 분자 · 뉴클레오타이드</div>Gly + 숙시닐-CoA → ALA → … → <b>헴</b>(포르피린증) → 빌리루빈 · Tyr → 도파민 → NE → E · Trp → 세로토닌 · Glu → GABA · His → 히스타민 · GRM → 크레아틴 · ECG → GSH · Arg → NO · R5P → <b>PRPP</b> → (Q·G·D·포밀 THF·CO₂) IMP → AMP·GMP / (카바모일 인산 + Asp) UMP → CTP · <b>RNR</b>(dATP ⊖) → dNDP · dUMP →(<b>TS</b> · <pk>5-FU</pk>) dTMP ·(<b>DHFR</b> · <pk>MTX</pk>) · 하이포잔틴 → 잔틴 → 요산(<pk>알로퓨리놀</pk>)</div>
</div>""")

FLIP = [("Ch21-A", "TG 회로와 조절 물질", "c21-pepck"), ("Ch21-B", "막 인지질의 종류·특징", "c21-memb"), ("Ch21-C", "콜레스테롤 합성 단계·조절", "c21-cholreg"),
        ("Ch21-D", "지질단백질·역콜레스테롤 수송", "c21-transport"), ("Ch21-E", "아포지질단백질 E4", "c21-athero"),
        ("Ch22-A", "포르피린증의 원인·증상", "c22-heme"), ("Ch22-B", "빌리루빈의 기능·질환", "c22-bili"), ("Ch22-C", "RNR의 조절", "c22-rnr"),
        ("Ch22-D", "엽산 결핍과 DNA 합성", "c22-dtmp"), ("Ch22-E", "알로퓨리놀의 작용 기전", "c22-salv")]
ONE = {"Ch21-A": "재에스터화 75% · PEPCK: 코르티솔 ↓(FFA ↑, 인슐린 저항성) / TZD ↑(감수성 ↑)",
       "Ch21-B": "글리세롤 뼈대(PE·PC 0, PS·PI·PG −1, 카디오리핀) vs 스핑고신 뼈대 · 플라스말로겐 · 막 음전하",
       "Ch21-C": "아세틸-CoA → HMG-CoA → 메발론산 → C5 → 스쿠알렌 → 콜레스테롤 · 인슐린/글루카곤 · SREBP · 스타틴",
       "Ch21-D": "킬로미크론 → VLDL → LDL(LDL 수용체) / HDL: ApoA-I + ABCA1 → LCAT → SR-BI · 탕헤르병",
       "Ch21-E": "성상세포 → 뉴런 배달 · E4 운반 ↓ → Aβ · 미토 손상 → 알츠하이머 (3배 · 8–12배)",
       "Ch22-A": "헴 합성 효소 결핍 → 앞(ALA·PBG) 복통·신경 / 뒤(포르피린) 광과민 · 조지 3세",
       "Ch22-B": "헴 → 빌리버딘 → 빌리루빈(항산화) → 포합 → 유로빌린·스테르코빌린 · 황달",
       "Ch22-C": "주 조절 ATP ⊕ / dATP ⊖ · 특이성 ATP→C·U, dTTP→G, dGTP→A · ADA → SCID",
       "Ch22-D": "메틸렌 THF → dTMP · 결핍 → U 혼입 → 절단 → 거대적모구 빈혈 · 신경관 결손",
       "Ch22-E": "하이포잔틴 닮은꼴 → 옥시퓨리놀 → XO의 Mo 결합 = 자살 억제 → 요산 ↓"}
_fr = "".join(f'<tr><td><b>{c}</b></td><td><b>{t}</b><br><span style="color:#5c6170">{ONE[c]}</span></td><td style="white-space:nowrap">{{REF:{i}}}</td></tr>' for c, t, i in FLIP)
flip = dict(t="r", id="f-flip", html=f"""
<div class="hd"><span class="bd">읽기 전에 ④</span><div class="tt"><h1>12/2 플립드 클래스 주제 10개 — 교수님이 고른 핵심</h1><div class="sb">Jigsaw: 조에서 학번 순서로 A–E · 전문가 그룹 토의 → 홈 그룹 3분 설명 → 자원자 발표</div></div><span class="pt">{P0}</span></div>
<div class="body"><div class="main full">
<table class="t"><tr><th style="width:9%">주제</th><th>문제 · 한 줄 답</th><th style="width:15%">개념 페이지</th></tr>{_fr}</table>
<div class="card tip" style="margin-top:6px"><div class="ct">📌 왜 따로 모았나</div>교수님이 직접 “이 다섯 가지를 설명할 수 있어야 한다”고 고른 주제 = 서술형이 없어도 <b>다답형 보기</b>로 그대로 나오기 좋은 내용. 자세한 3분 대본과 칠판 그림은 「Flipped class 준비」, 「Flipped class 내 담당 E」 PDF.</div>
</div></div>""")

E = [cover, guide, lecpage, story, bigmap, flip]
