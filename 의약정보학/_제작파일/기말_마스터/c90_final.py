# -*- coding: utf-8 -*-
C = dict(cls="c9", ch="FINAL")
P = [
 dict(t="s", **C, pt="서술형", title="서술형 모범답안 — 4문항 대비 (정의 → 내용 → 예 → 의미)", sl="족보: \"최대한 자세하게\"", g="g2",
  cols=[
   [("y", "① ITT vs PP <span class='tg j'>기출</span>", "<b>ITT</b>는 약을 한 번이라도 투여받은 대상자를 탈락·비순응과 관계없이 처음 배정된 군 그대로 모두 분석한다. 실제 진료 상황을 반영해 <b>일반화 가능성</b>이 높지만, 끝까지 치료받았을 때의 <b>순수한 효과</b>는 알기 어렵다. <b>PP</b>는 프로토콜을 지키지 않은 대상자를 제외하고 끝까지 따른 사람만 분석해 순수한 약효를 보기 좋지만 일반화 가능성이 낮다. ITT에서 유의성을 입증하기가 더 어렵고 보수적이어서 <b>ITT가 더 선호</b>된다. (예: 67명 투여·62명 완료 → ITT 분모 67, PP 분모 62)"),
    ("y", "② 내적 vs 외적 타당성 <span class='tg j'>기출</span>", "<b>내적 타당성</b>은 연구 범위 안에서 결과가 정확하고 방법·분석이 일관되어 결론이 뒷받침되는 정도로, 연구가 잘 설계되었는지·비뚤림이 적은지·결과를 믿을 수 있는지로 평가하며 <b>설계</b>(무작위·눈가림·ITT)가 결정한다. <b>외적 타당성</b>은 결과를 실제 환자·상황으로 <b>일반화</b>할 수 있는 정도다. 예: 한·일 환자만 대상으로 한 클로피도그렐 연구는 CYP2C19 차이 때문에 서양인에게 그대로 적용하기 어렵다. 내적 타당성이 먼저 확보되어야 외적 타당성을 논할 수 있다."),
    ("y", "③ Introduction 항목 <span class='tg j'>기출</span>", "서론에는 ① 연구의 <b>배경</b>(질환 현황·문제) ② 연구가 <b>왜 중요한지</b> ③ 기존 연구와 <b>무엇이 다른지</b> ④ <b>목적 또는 가설</b>이 있어야 한다. 보통 \"○○ 환자가 증가하고 있다\"로 시작해 빌드업하고 끝에 목적·가설을 제시한다. 독자는 이 가설을 기준으로 방법과 결과가 그것을 입증하기에 적절한지 평가한다."),
    ("y", "④ Bias의 종류 <span class='tg j'>기출</span>", "비뚤림은 결과를 한쪽으로 치우치게 하는 체계적 오차다. ① <b>설계</b>: 선택·배정 비뚤림(대표성 없는 집단, 무작위 오류) ② <b>연구자</b>: 면담자·연구비 비뚤림 ③ <b>환자</b>: 호손 효과(관찰을 의식)·회상 비뚤림 ④ <b>방법</b>: 측정 비뚤림 ⑤ <b>일반</b>: 출판 비뚤림(부정적 결과 미발표, funnel plot으로 확인). 무작위 배정·배정 은폐·눈가림·표준화된 측정·사전 등록으로 줄인다.")],
   [("g", "⑤ RCT의 장점 <span class='tg j'>기출</span>", "RCT는 대상자를 무작위로 시험군과 대조군에 배정해 알려진·알려지지 않은 교란 요인을 두 군에 <b>고르게</b> 분포시키므로, 결과 차이를 중재 때문이라고 해석할 수 있다(인과 관계). 눈가림과 함께 쓰면 환자·연구자 비뚤림을 줄이고, 대조군과 비교해 자연 경과·위약 효과와 구분할 수 있어 개별 연구 중 <b>근거 수준이 가장 높다</b>. 다만 비용·시간이 많이 들고 엄격한 대상 선정으로 일반화가 제한될 수 있다."),
    ("g", "⑥ EndNote Flowchart <span class='tg j'>기출</span>", "EndNote는 ① <b>Reference 수집</b>(Online search, Direct export, Filter import, Direct input, PDF import) → ② <b>Reference 관리</b>(Group, Preference, Preview, Edit — 중복 제거·그룹 분류) → ③ <b>Reference 작성</b>(Word에서 Insert Citation·Edit &amp; Manage, Journal style 적용) 순서로 사용한다."),
    ("g", "⑦ Filter import 순서 <span class='tg j'>기출</span>", "PubMed에서 논문 선택 → <b>Send to → Citation manager → Create file</b>로 저장 → EndNote <b>File → Import</b> → <b>Choose file</b>에서 저장한 파일 선택 → Import Option <b>Other filters → PubMed (NLM)</b> → (Duplicates: Discard Duplicates) → Import."),
    ("g", "⑧ Direct input 저자 입력 <span class='tg j'>기출</span>", "New reference → Reference type 지정(기본 Journal article) → 저자는 <b>한 줄에 한 명</b>, \"<b>성, 이름</b>\" 또는 \"<b>이름 성</b>\", 이니셜은 <b>마침표나 Space</b>(Fisher, J.O. / J O Fisher), <b>기관·단체명 뒤 쉼표</b>, 표시된 저자는 <b>모두</b> 입력(et al.은 Output Style이 자동). 붉은 글씨 = Term list에 새로 자동 등록."),
    ("p", "✍ 서술형 채점 대비 요령", "<ul><li>정의 한 문장 → 핵심 내용(항목·장단점) → 예시 → 의미/결론 순서</li><li>슬라이드 영어 키워드를 괄호로 함께 (generalizability, true effect 등)</li><li>비교 문제는 표처럼 \"A는 ~, 반면 B는 ~\"</li></ul>")]]),
 dict(t="s", **C, pt="혼동 쌍", title="혼동 쌍 총정리 — 한 줄로 구분", sl="Confusing pairs", g="g2",
  cols=[
   [("", "PubMed · EndNote", """<table class="t"><tr><th>A</th><th>B</th><th>구분</th></tr>
<tr><td>Clipboard</td><td>Collections</td><td>임시 8시간·500건·로그인 X ↔ 영구·로그인 O</td></tr>
<tr><td>Save</td><td>Send to</td><td>파일 다운로드(Text·CSV) ↔ 다른 곳으로(Clipboard·Citation manager)</td></tr>
<tr><td>Summary (text)</td><td>Abstract (text)</td><td>제목·저자 ↔ 초록까지</td></tr>
<tr><td>Library</td><td>Reference</td><td>보관함(.enl+.Data) ↔ 논문 한 건</td></tr>
<tr><td>Reference</td><td>Output Style</td><td>데이터 ↔ 출력 모양</td></tr>
<tr><td>Group panel</td><td>Reference panel</td><td>왼쪽 분류 ↔ 오른쪽 상세·미리보기</td></tr>
<tr><td>Online search</td><td>Filter import</td><td>EndNote 안에서 검색(그룹에 Add해야 저장) ↔ 받은 파일 반입</td></tr>
<tr><td>Filter import 옵션</td><td>PDF import 옵션</td><td>Other filters → PubMed (NLM) ↔ PDF + No translation</td></tr>
<tr><td>Custom Group</td><td>Smart Group</td><td>수동 ↔ 조건 기반 자동 업데이트</td></tr>
<tr><td>Group Set</td><td>Create from Group</td><td>상위 폴더 ↔ 기존 그룹 비교·결합·삭제로 새 그룹</td></tr>
<tr><td>Copy Formatted</td><td>Insert Citation</td><td>EndNote Edit 메뉴(글자 복사) ↔ Word 인용 삽입</td></tr>
<tr><td>Edit &amp; Manage</td><td>Delete 키</td><td>올바른 수정 방법 ↔ 하면 안 됨</td></tr>
<tr><td>원본 문서</td><td>Plain Text 문서</td><td>Field Code 있음·수정 가능 ↔ 코드 제거·스타일 유지·새 문서</td></tr></table>""")],
   [("", "DLE · 통계", """<table class="t"><tr><th>A</th><th>B</th><th>구분</th></tr>
<tr><td>Methods·Results</td><td>Discussion</td><td>객관적 ↔ 저자의 설득·해석</td></tr>
<tr><td>Demographics</td><td>Limitations</td><td>Results ↔ Discussion</td></tr>
<tr><td>Experimental</td><td>Observational</td><td>연구자가 배정 ↔ 원래 군 관찰</td></tr>
<tr><td>Cohort</td><td>Case-control</td><td>현재→미래(전향) ↔ 결과로 골라 과거(후향)</td></tr>
<tr><td>RR</td><td>OR</td><td>코호트·률 ↔ 환자-대조군·비</td></tr>
<tr><td>Placebo</td><td>Active control</td><td>가짜 약 ↔ 기존 약(암·HIV)</td></tr>
<tr><td>ITT</td><td>PP</td><td>모두·일반화·선호 ↔ 지킨 사람만·순수 효과</td></tr>
<tr><td>Mean(SD)</td><td>Median(range)</td><td>정규분포 ↔ 비정규(이상치)</td></tr>
<tr><td>등간</td><td>비율</td><td>임의 0점(온도·IQ) ↔ 절대 0점(시간·혈압·나이)</td></tr>
<tr><td>명목</td><td>서열</td><td>이름뿐(성별) ↔ 순서 있음(병기·통증 점수)</td></tr>
<tr><td>Type I (α)</td><td>Type II (β)</td><td>위양성(없는데 있다) ↔ 위음성(있는데 없다), 검정력 = 1−β</td></tr>
<tr><td>ARR</td><td>RRR</td><td>절대 차이 ↔ 대조군 대비 상대 감소</td></tr>
<tr><td>NNT</td><td>NNH</td><td>작을수록 좋음(최고 1) ↔ 클수록 좋음</td></tr>
<tr><td>Hawthorne</td><td>Recall</td><td>관찰 의식(환자) ↔ 기억 부정확(환자, 환자-대조군)</td></tr>
<tr><td>Interviewer</td><td>Funding</td><td>평가자의 말·태도 ↔ 연구비·주식 (둘 다 연구자)</td></tr>
<tr><td>Internal</td><td>External</td><td>설계·믿을 만한가 ↔ 일반화(real-world)</td></tr>
<tr><td>Primary endpoint</td><td>Secondary</td><td>보통 1개·설계 결정 ↔ 보조 (1차 실패면 결론 X)</td></tr></table>""")]]),
 dict(t="s", **C, pt="숫자·빈칸", title="꼭 외울 숫자 · 슬라이드 빈칸 정답 한눈에 (정답본 기준)", sl="단답형 대비", g="g2",
  cols=[
   [("y", "숫자", """<table class="t"><tr><th>숫자</th><th>의미</th></tr>
<tr><td>8시간 · 500건</td><td>PubMed Clipboard 임시 저장</td></tr><tr><td>5건</td><td>Create alert 메일 포함 기본 건수 → 늘리기</td></tr>
<tr><td>250–300 words</td><td>Abstract 단어 수</td></tr><tr><td>1개</td><td>보통 primary endpoint 수</td></tr>
<tr><td>α 0.05 · power 80~90%</td><td>표본 크기 계산의 흔한 기준 (β 0.2 → 80%)</td></tr>
<tr><td>95% CI · 1</td><td>1을 포함하면 유의하지 않음</td></tr><tr><td>1</td><td>NNT의 최고값 / NNH의 최악값</td></tr>
<tr><td>0.25 · 0.45 · 0.55 · 0.35 · 4</td><td>37쪽 연습: ARR · RRR · RR · OR · NNT</td></tr>
<tr><td>NCI grade ≥2</td><td>교수님 EGF 연구 1차 결과(구내염)</td></tr>
<tr><td>138 → 69/69 → 67 → 62</td><td>EGF 연구 흐름 (ITT 분모 67, PP 62)</td></tr>
<tr><td>5~10년</td><td>금연으로 폐암 예방 효과를 보려면 필요한 기간 (1년은 부적절)</td></tr></table>"""),
    ("b", "EndNote 단어 빈칸", """<p>Library = [.enl] 파일 + [*.DATA] 하위 폴더 · 수집 → 관리 → 작성 · Filter import: Send to → [Citation manager] → Create file → File → Import → [Other filters] → [PubMed (NLM)] · PDF import: Import Option [PDF], Text Translation [No translation] · Find Duplicates → [Keep This Record] · Merge: Import Option [EndNote Library] · [Convert to Plain Text] → Field Code 제거, Style 유지</p>""")],
   [("g", "DLE 슬라이드 빈칸 정답 (정답본)", """<table class="t"><tr><th>쪽</th><th>빈칸 정답</th></tr>
<tr><td>6</td><td>a. Efficient b. Relevant (c. Practical d. Painless)</td></tr>
<tr><td>7</td><td>overall quality · introduction · method · results · bias · Validity</td></tr>
<tr><td>9</td><td>primary research articles</td></tr><tr><td>11</td><td>Demographics · outcomes · Limitations</td></tr>
<tr><td>12</td><td>Peer review · resources</td></tr><tr><td>13</td><td>Roadmap · overstate (250–300 words)</td></tr>
<tr><td>14</td><td>Background · different · Purpose (or hypothesis)</td></tr>
<tr><td>15</td><td>most important · validity · details · design · population · Intervention · Outcome</td></tr>
<tr><td>16–18</td><td>Experimental · Observational · Cohort · Cost-benefit · Pilot study · Survey research</td></tr>
<tr><td>19</td><td>Inclusion &amp; exclusion · Sample size · before initiation · Type I &amp; II error · equal · independent · investigators bias</td></tr>
<tr><td>21</td><td>Length</td></tr><tr><td>22</td><td>Intent-to-treat · one dose · generalizability · true effect · Per-protocol · excludes · not compliant</td></tr>
<tr><td>23</td><td>Equal · Zero-point · Categories · Ranked</td></tr><tr><td>26</td><td>relationship · Models</td></tr>
<tr><td>27</td><td>time-to-event · Censored</td></tr><tr><td>29</td><td>False positive · False negative</td></tr>
<tr><td>32</td><td>the event rate · bad outcome</td></tr><tr><td>34·35</td><td>cohort · case-control</td></tr>
<tr><td>38</td><td>baseline</td></tr><tr><td>39</td><td>Selection · funding · Hawthorne effect · Publication</td></tr>
<tr><td>40</td><td>your own</td></tr><tr><td>41·42</td><td>Internal · well designed · External · generalizability · real-world patients</td></tr></table>""")]]),
 dict(t="s", **C, pt="암기카드", title="암기카드 — 시험 직전 5분", sl="Last-minute", g="g4",
  cols=[
   [("y", "PubMed (2)", "Filter(유형·연도·종·언어) · Save = Text/CSV · Send to: Clipboard 8h·500 / Collections 로그인 / Citation manager → EndNote · Create alert(My NCBI, 기본 5건)"),
    ("y", "EndNote 용어", "Library(.enl + .Data 하위 폴더, 같은 위치·이름) · Reference(한 건) · Output Style(서지 형식) · 화면: Menu·Group panel·Reference list·Reference panel")],
   [("b", "EndNote 수집", "흐름 수집→관리→작성 · Filter: Send to→Citation manager→Create file→Import→Other filters→PubMed(NLM) · 저자: 한 줄 한 명·성, 이름·이니셜 점/띄어쓰기·기관 뒤 쉼표·모두 입력 · PDF: Import Option PDF·No translation·안 될 수도"),
    ("b", "EndNote 관리·작성", "Find Duplicates→Keep This Record · Smart Group 자동 · Merge = Import(EndNote Library) · Go to EndNote→Insert Citation · Edit & Manage(Delete ✕) · Convert to Plain Text: 새 문서·Field Code 제거·Style 유지")],
   [("g", "DLE 읽기", "Efficient·Relevant·Practical·Painless · 12단계 · 원저 평가 · Abstract = Roadmap·250–300·overstate · 서론 = 배경·중요성·차별점·목적 · Methods 가장 중요 · 대상 = 선정/제외·표본(사전, Type I&II)·무작위(equal & independent)"),
    ("g", "분석·통계", "ITT(모두·일반화·선호) vs PP(순수 효과) · 척도 4 · 정규→평균(SD) · 검정표 · 생존 = time-to-event·censored·KM·log-rank·Cox · α 위양성 β 위음성 · CI에 1 있으면 무효")],
   [("p", "임상 효과", "ARR = 대조−시험 · RRR = ARR/대조 · RR 코호트(률) · OR 환자-대조군(비) · NNT = 1/ARR(작을수록) · NNH(클수록) · 37쪽: 0.25·0.45·0.55·0.35·4"),
    ("p", "비뚤림·타당성·EGF", "설계 Selection/allocation · 연구자 Interviewer/funding · 환자 Hawthorne/recall · 방법 Measurement · 일반 Publication · 내적 = well designed / 외적 = generalizability · EGF: 1차 NCI grade ≥2 OM 실패")]]),
]

# 중간고사와 같은 글자 크기에 맞춰 혼동 쌍·숫자 페이지를 나눔
_new = []
for _p in P:
    if _p.get("pt") == "혼동 쌍":
        _a, _b = _p["cols"]
        _new += [dict(_p, g="g1", title="혼동 쌍 총정리 ① — PubMed · EndNote", cols=[_a]),
                 dict(_p, g="g1", title="혼동 쌍 총정리 ② — DLE · 통계", cols=[_b])]
    elif _p.get("pt") == "숫자·빈칸":
        _a, _b = _p["cols"]
        _new += [dict(_p, g="g2", title="꼭 외울 숫자 · EndNote 단어 빈칸", cols=[[_a[0]], [_a[1]]]),
                 dict(_p, g="g1", title="DLE 슬라이드 빈칸 정답 한눈에 (정답본 기준)", cols=[_b])]
    else:
        _new.append(_p)
P = _new

# DLE 빈칸 정답표는 행이 많아 두 칸으로 나눔
for _p in P:
    if _p.get("title", "").startswith("DLE 슬라이드 빈칸 정답"):
        _k, _t, _body = _p["cols"][0][0]
        _rows = _body.split("<tr>")[1:]
        _hdr, _rows = "<tr>" + _rows[0], ["<tr>" + r for r in _rows[1:]]
        _h = (len(_rows) + 1) // 2
        _mk = lambda rs: '<table class="t">' + _hdr + "".join(rs).replace("</table>", "") + "</table>"
        _p["g"] = "g2"
        _p["cols"] = [[(_k, _t, _mk(_rows[:_h]))], [(_k, _t + " (계속)", _mk(_rows[_h:]))]]
