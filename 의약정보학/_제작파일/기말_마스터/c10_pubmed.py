# -*- coding: utf-8 -*-
P = [
 dict(t="s", cls="c1", ch="1장", pt="PUBMED (2)", title="PubMed 결과 보기·보관하기 → EndNote로 넘기기", sl="PubMed Slides 33–39 · 11/6 녹취", g="g3",
  sum="검색이 끝나면 ==Filter로 거르고== → ==Save(Text·CSV)==나 ==Send to==로 보관한다. EndNote로 넘길 때는 "
      "Send to → ++Citation manager++ → Create file. 자주 보는 검색은 My NCBI 로그인 후 ==Create alert==로 메일 알림.",
  cols=[
   [("", "검색 결과 살펴보기 (Slides 33–34)", """<ul><li>정렬(제시 순서) 기준 · 제시 형태(Summary·Abstract) 바꾸기</li>
<li>연도별 발표 논문 수 그래프</li><li><b>Filter</b>: 출판 유형(Article type), 출판 연도, 문헌 종류, 연구 대상(Species: Humans), 언어 등 → 더 필요하면 <b>Additional filters</b>로 추가</li></ul>
<p style="font-size:.92em">과제 실제: 6차 검색에서 RCT 27 → +Meta-Analysis 44 → +Humans 44 → +English 43. 필터는 Details 검색식 끝에 [Filter]로 붙는다.</p>"""),
    ("y", "검색 결과 보관하기 ① Save (Slide 35)", """<p>Text 또는 <b>CSV</b> 파일로 다운로드</p>
<ul><li>Selection: <b>All results</b> / All results on this page(→ 이 페이지 10개만!) / Selection(체크한 것)</li>
<li>Format: <b>Summary (text)</b>(제목·저자만) / <b>Abstract (text)</b>(초록까지) / PubMed / PMID / CSV</li></ul>"""),
    ("p", "⚠ 과제에서 실제로 한 실수", """<ul><li>"All results on this page"로 저장 → 10편만 저장됨</li><li>이전 체크가 남아 다른 논문이 섞임 → <b>Clear</b> 후 저장</li>
<li>형식이 Summary로 저장됨 → 초록이 필요하면 Abstract (text)</li><li>해결: 필요한 논문만 <b>PMID로 검색</b>해서 All results로 저장</li></ul>""")],
   [("y", "검색 결과 보관하기 ② Send to (Slide 36)", """<table class="t"><tr><th>메뉴</th><th>특징</th></tr>
<tr><td><b>Clipboard</b></td><td>==임시 저장 8시간, 최대 500건== · 로그인 불필요</td></tr>
<tr><td>My Bibliography · Collections</td><td>==로그인 필요== (My NCBI 계정) · 영구 보관</td></tr>
<tr><td><b>Citation manager</b></td><td>==EndNote 등 서지관리 프로그램== 파일(.nbib)로 내보내기</td></tr></table>"""),
    ("", "상세 결과 보기 (Slides 37–38)", """<ul><li>원문 링크(Full text links) · 인용 표기 정보(Cite) · 저자 검색 · 저널 검색 · 초록 · SNS 공유 · 논문 링크(Similar articles, Cited by)</li>
<li>논문에 색인된 <b>MeSH terms</b> → 관련 용어를 참고해 검색어에 활용</li></ul>"""),
    ("g", "EndNote로 넘기는 순서 (Filter import의 PubMed 쪽)", """<p>PubMed에서 논문 선택 → <b>Send to</b> → <b>Citation manager</b> → <b>Create file</b> → 저장(.nbib)</p>
<p>→ 이어서 EndNote에서 File → Import (2장 p.8)</p>""")],
   [("", "My NCBI: 검색 저장과 알림 (Slide 39)", """<p><b>a. 설정 순서</b></p><ol><li>검색 실행</li><li>검색창 아래 <b>"Create alert"</b> → My NCBI 로그인</li>
<li>검색 이름 지정, 주기 선택 (daily / weekly / monthly)</li><li>이메일 형식·건수 설정 후 저장</li></ol>
<p><b>b. Tip</b></p><ul><li>메일 포함 건수 기본값 <b>5건</b> → 늘려 두기</li><li>Report format "PubMed" → EndNote 등으로 바로 가져오기</li><li>새 결과 0건일 때도 메일 받기 → 알림 작동 확인</li></ul>"""),
    ("b", "🎙 다시 보는 검색 핵심 (중간 범위 복습)", """<ul><li><b>Advanced → History and Search Details</b>에서 내 검색어가 어떻게 바뀌었는지(Query) 꼭 확인</li>
<li>자연어 = 자동 용어 매핑으로 MeSH·변형어까지 넓힘 → 민감도↑ / MeSH = 특이도↑</li>
<li>[tiab]·* (절단)·" "(어구)를 쓰면 자동 매핑 안 됨</li><li>AND = 줄이기, OR = 넓히기, ( ) = 먼저 계산</li></ul>"""),
    ("p", "⚠ 헷갈리는 짝", """<ul><li>Clipboard(임시·로그인 X) ↔ Collections(영구·로그인 O)</li><li>Save(파일 다운로드) ↔ Send to(다른 곳으로 보내기)</li><li>Summary(제목만) ↔ Abstract(초록까지)</li></ul>""")]]),
 dict(t="q", cls="c1", ch="1장", pt="개념문제", title="개념문제 — PubMed 결과 관리", sl="Q1–Q3",
  qs=[
   dict(tags=[("n", "객관식")], star=3, q="PubMed의 Send to 기능에 대한 설명으로 <b>옳지 않은</b> 것은?",
        op=["Clipboard는 로그인 없이 쓸 수 있는 임시 저장 공간이다.", "Clipboard에는 최대 500건까지 담을 수 있다.", "Clipboard 내용은 영구적으로 보관된다.", "Collections를 쓰려면 My NCBI 로그인이 필요하다.", "Citation manager는 EndNote 같은 서지관리 프로그램용 파일을 만든다."],
        a="③", x="<p>Clipboard는 <b>8시간 임시 저장</b>(최대 500건). 영구 보관은 로그인이 필요한 My Bibliography·Collections.</p><p class='x'>①②④⑤는 슬라이드 36 그대로라 옳음.</p>"),
   dict(tags=[("n", "빈칸")], star=2, q="PubMed에서 EndNote로 문헌을 보내는 순서를 채우시오.<br>논문 선택 → [ ] 클릭 → [ ] 선택 → Create file → 저장",
        a="Send to · Citation manager", x="<p>Save가 아니라 <b>Send to</b> 메뉴 안의 <b>Citation manager</b>. 만들어진 파일(.nbib)을 EndNote의 File → Import로 가져온다.</p><p class='x'>Save는 Text·CSV 다운로드라 EndNote 반입용이 아님(오답 유도).</p>"),
   dict(tags=[("n", "객관식")], star=2, q="필요한 논문 24편의 초록만 정확히 파일로 받고 싶다. 가장 알맞은 방법은?",
        op=["검색 결과에서 24편을 하나씩 체크하고 All results on this page로 저장", "24편의 PMID를 검색창에 붙여 넣고 Save → All results → Abstract (text)", "Save → Summary (text)로 저장", "Send to → Clipboard에 담고 8시간 뒤 확인", "Create alert로 메일 받기"],
        a="②", x="<p>PMID로 검색하면 정확히 그 논문만 나오고, <b>Abstract (text)</b> 형식이라 초록까지 들어간다(과제에서 쓴 해결법).</p><p class='x'>① 이 페이지 10개만 저장·이전 체크가 섞일 수 있음 ③ Summary는 초록 없음 ④ 임시 보관일 뿐 파일 아님 ⑤ 새 논문 알림 기능</p>"),
  ]),
]

# 중간고사와 같은 글자 크기에 맞춰 두 쪽으로 나눔
_p = P[0]
_c1, _c2, _c3 = _p["cols"]
P[0:1] = [dict(_p, g="g2", cols=[_c1, _c2]),
          dict(_p, g="g3", title="PubMed — My NCBI 알림 · 검색 핵심 복습 · 헷갈리는 짝", sum=None, cols=[[c] for c in _c3])]
