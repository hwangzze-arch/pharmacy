# -*- coding: utf-8 -*-
IMG = lambda n, h=150: f'<img src="img/en-{n:02d}.jpg" style="width:100%;max-height:{h}px;object-fit:contain;border-radius:5px;border:1px solid #e3e6ef">'

P = [
 dict(t="s", cls="c2", ch="2장", pt="ENDNOTE ①", title="Overview — EndNote란? · Terms(용어) · 화면 구성", sl="Slides 2–5 · 11/6 녹취", g="g3",
  sum="EndNote는 ==논문 작성용 대표 서지 관리 도구==(Clarivate). 용어 3개: ++Library++(.enl 파일 + .Data 폴더) · ++Reference++(논문 한 건) · ++Output Style++(참고문헌 서지 형식). "
      "화면은 Menu · Group panel · Reference list · Reference panel.",
  cols=[
   [("", "1. Overview (Slide 2)", """<p>a. 논문 작성용 대표적 서지 관리 도구 (Clarivate)</p><ul><li>논문 작성 시 관련 정보 <b>수집 및 관리</b></li><li>학술지의 지정된 양식으로 <b>인용 및 참고문헌 출력</b>이 가능</li></ul>"""),
    ("y", "Terms ⓐ Library (Slide 3) <span class='tg j'>기출</span>", """<ul><li>EndNote 파일 = <b>.enl</b> (EndNote Library)</li><li><b>*.DATA 폴더</b>: 각 라이브러리 파일이 있는 폴더에 생성되는 <b>하위 폴더</b> (첨부 PDF·그림 등 저장)</li></ul>
<p>⚠ .enl과 .Data는 항상 <b>같은 위치, 같은 이름</b>이어야 작동 (교수님 강조). 하나만 옮기면 라이브러리가 깨짐.</p>"""),
    ("b", "🎙 11/6 수업에서", """<ul><li>설치할 때 <b>zip을 반드시 풀고</b> 설치 (안 풀면 임시로만 작동)</li><li>HWP(한글)와는 연동 안 됨 → Word에서 사용</li><li>Library = 내 논문 보관함 하나, Reference = 그 안의 논문 한 건</li></ul>""")],
   [("y", "Terms ⓑ Reference · ⓒ Output Styles (Slide 4) <span class='tg j'>기출</span>", """<p><b>b. Reference</b>: 개별 정보/자료, <b>Library에 수록된 각각의 데이터</b> (논문 한 건 = Reference 하나)</p>
<p><b>c. Output Styles</b>: 참고문헌의 서지 형식 → 저널에 맞추어서 참고문헌을 작성할 수 있음 (예: Vancouver, Nature, MHRA)</p>"""),
    ("", "화면 구성 (Slide 5)", IMG(5, 175) + """<p style="font-size:.9em;margin-top:3px"><b>Menu</b>(위) · <b>Group panel</b>(왼쪽: All References, Recently Added, Trash, MY GROUPS, FIND FULL TEXT) · <b>Reference list</b>(가운데 목록) · <b>Reference panel</b>(오른쪽: Summary·Edit·PDF, 아래 미리보기)</p>""")],
   [("g", "\"Reference 모양\" 읽는 법 <span class='tg j'>기출</span>", """<p>Reference list 한 줄 = 저자 · 연도 · 제목 · 저널 등 <b>필드</b>로 나뉨. 클립(📎) 아이콘 = PDF 첨부됨.</p>
<p>Reference panel에서 Reference Type(Journal Article, Book Section…)과 필드(Author, Year, Title, Journal, Volume, Pages, Abstract…)를 보고 고침.</p>
<p>아래 미리보기 = 지금 고른 <b>Output Style</b>로 출력될 모양 (스타일을 바꾸면 모양만 바뀌고 데이터는 그대로).</p>"""),
    ("p", "⚠ 함정", """<ul><li>Library ≠ Reference: 보관함 전체 vs 논문 한 건</li><li>.Data는 <b>상위</b> 폴더가 아니라 라이브러리 옆에 생기는 <b>하위</b> 폴더</li>
<li>Output Style을 바꿔도 Reference 데이터는 안 바뀜</li><li>Group panel ≠ Reference panel (왼쪽 분류 vs 오른쪽 상세)</li></ul>"""),
    ("v", "🧠 한 줄", "<b>Library(.enl+.Data) 안에 Reference가 쌓이고, Output Style이 모양을 정한다.</b>")]]),
 dict(t="s", cls="c2", ch="2장", pt="ENDNOTE ②", title="Flowchart — 수집 → 관리 → 작성 · Online search", sl="Slides 6–7", g="g12",
  sum="EndNote 사용 흐름 = ==Reference 수집 → Reference 관리 → Reference 작성==. 수집 방법은 Online search · Direct export · ++Filter import++ · Direct input · PDF import.",
  cols=[
   [("y", "Flowchart (Slide 6) <span class='tg j'>기출</span>", """<table class="t"><tr><th>① Reference 수집</th></tr><tr><td>Online search · Direct export · <b>Filter import</b> · Direct input · PDF import</td></tr>
<tr><th>② Reference 관리</th></tr><tr><td>Group · Preference · Preview · Edit · Etc.</td></tr>
<tr><th>③ Reference 작성</th></tr><tr><td>Reference insertion, edition · Journal style · In MS-word</td></tr></table>"""),
    ("", "슬라이드", IMG(6, 150))],
   [("", "수집 a. Online search (Slide 7)", """<ol><li><b>Online Search</b> → <b>PubMed (NLM)</b> 선택</li><li>검색어 지정 후 <b>Search</b> 클릭</li><li>저장할 Reference 개수 선택</li></ol>
<p>🎙 교수님: Online search는 <b>검색만 해 줌</b> → 그룹을 만들어 <b>Add</b>해야 내 Library에 저장된다. 찾을 논문이 이미 정해져 있을 때 적합.</p>"""),
    ("g", "수집 방법 5가지 비교", """<table class="t"><tr><th>방법</th><th>어떻게</th><th>언제</th></tr>
<tr><td>Online search</td><td>EndNote 안에서 DB(PubMed)를 바로 검색</td><td>찾을 논문이 정해졌을 때</td></tr>
<tr><td>Direct export</td><td>DB 사이트에서 바로 EndNote로 내보내기</td><td>사이트가 지원할 때</td></tr>
<tr><td><b>Filter import</b></td><td>DB에서 파일로 받아 Import + 필터(PubMed (NLM)) 지정</td><td>PubMed 검색 결과 여러 편 (과제 방법)</td></tr>
<tr><td>Direct input</td><td>New Reference로 손으로 입력</td><td>책·보고서 등 DB에 없는 자료</td></tr>
<tr><td>PDF import</td><td>PDF에서 서지 정보를 자동으로 읽음</td><td>PDF 파일만 있을 때</td></tr></table>"""),
    ("p", "⚠ 함정", """<ul><li>순서는 <b>수집 → 관리 → 작성</b> (관리가 먼저 X)</li><li>"Group"은 관리, "Journal style"·"In MS-word"는 작성 단계</li><li>Filter import는 수집 단계</li></ul>"""),
    ("b", "🧠 서술형 틀", "EndNote는 ① Reference <b>수집</b>(Online search, Direct export, Filter import, Direct input, PDF import) → ② <b>관리</b>(Group, Preference, Preview, Edit) → ③ <b>작성</b>(Word에서 인용 삽입·편집, Journal style 적용) 순서로 사용한다.")]]),
 dict(t="s", cls="c2", ch="2장", pt="ENDNOTE ③", title="수집 b·c·d — Filter import 순서 · Direct input 저자 규칙 · PDF import", sl="Slides 8–11", g="g3",
  sum="==Filter import==: PubMed Send to → Citation manager → Create file → EndNote File → Import → 파일 선택 → Import Option ++Other filters → PubMed (NLM)++. "
      "==Direct input==: 저자는 ++한 줄에 한 명++, \"성, 이름\" 또는 \"이름 성\", 이니셜엔 마침표·띄어쓰기, 기관명 뒤 쉼표.",
  cols=[
   [("y", "b. Filter import 순서 (Slide 8) <span class='tg j'>기출</span>", """<ol><li>PubMed에서 논문 선택 → <b>Send to</b> → <b>Citation manager</b> → <b>Create file</b> → 저장</li>
<li>EndNote → <b>File → Import</b></li><li><b>Choose file</b>에서 저장한 파일(pubmed_result.txt / .nbib) 선택</li>
<li><b>Import Option → Other filters</b> 선택</li><li><b>PubMed (NLM)</b> 선택</li></ol>
<p style="font-size:.9em">※ 슬라이드 번호는 ①②④⑤⑥ (③ 누락). Duplicates 옵션: Import All / <b>Discard Duplicates</b>(중복 버림)</p>"""),
    ("p", "⚠ 과제에서 한 실수", """<p>같은 파일을 두 번 반입 → 16건 → <b>Find Duplicates</b>로 8건 정리. 처음부터 <b>Discard Duplicates</b>를 고르면 됨. 정리 후 Imported References가 비어 보이면 <b>Recently Added</b>에서 확인.</p>""")],
   [("y", "c. Direct input — 저자 정보 입력 (Slide 9) <span class='tg j'>기출</span>", """<ol><li><b>New reference</b> 지정</li><li><b>Reference type</b> 지정 (default: <b>journal article</b>)</li><li>저자 정보 입력<ul>
<li>붉은색 표시 – <b>Term list</b>로 자동 입력 (새 이름이라는 뜻)</li><li><b>한 줄에 저자 한 명만</b> 입력</li>
<li>"<b>성, 이름</b>", "<b>이름 성</b>" 형태로 입력</li><li>이니셜은 <b>마침표나 Space</b>를 반드시 사용 (ex. <b>Fisher, J.O.</b> 또는 <b>J O Fisher</b>)</li>
<li><b>기관명, 단체명 뒤에는 쉼표(,)</b> 입력</li><li>표시된 저자명은 <b>모두</b> 입력 (Output Style에 따라 et al. 등으로 자동 표시)</li></ul></li></ol>"""),
    ("", "Book section 입력 (Slide 10)", """<table class="t"><tr><td>Author</td><td>Chapter 저자</td></tr><tr><td>Title</td><td>Chapter 제목</td></tr><tr><td>Editor</td><td>도서의 저자·편자</td></tr><tr><td>Book Title</td><td>도서 제목</td></tr><tr><td>Edition</td><td>판 사항 (2nd, 3rd)</td></tr><tr><td>Pages</td><td>Chapter 페이지 (111-130)</td></tr></table>
<p>④ 그림, 표, 차트, PDF 삽입 가능</p>""")],
   [("y", "d. PDF import (Slide 11) <span class='tg j'>기출</span>", """<ol><li>EndNote → <b>File → Import → File (Folder)</b></li><li>Import File → 반입할 PDF 선택<ul><li><b>Import Option → PDF</b></li><li><b>Text Translation → No translation</b></li></ul></li>
<li><b>Import</b><ul><li>PDF에 제공되는 논문 형식에 따라 서지사항이 <b>자동 입력</b></li><li>PDF 논문 형식에 따라 <b>정상 반입이 안 되는 경우도</b> 있음</li></ul></li></ol>"""),
    ("p", "⚠ 함정 모음", """<ul><li>Filter import의 Import Option = <b>PubMed (NLM)</b> (PDF 아님) / PDF import의 Import Option = <b>PDF</b></li>
<li>저자 여러 명을 한 줄에 쉼표로 이어 쓰기 ✕ → 한 줄에 한 명</li><li>"Fisher JO"처럼 이니셜을 붙여 쓰기 ✕ → Fisher, J.O. / J O Fisher</li>
<li>기관명 뒤 쉼표가 없으면 "성, 이름"으로 잘못 나뉨</li><li>저자를 앞의 몇 명만 입력 ✕ → 모두 입력(et al.은 자동)</li></ul>"""),
    ("v", "🧠 한 줄", "<b>Filter = Send to → Citation manager → Import → Other filters → PubMed(NLM)</b> · <b>저자 = 한 줄 한 명, 이니셜엔 점·띄어쓰기, 기관 뒤 쉼표</b>")]]),
 dict(t="s", cls="c2", ch="2장", pt="ENDNOTE ④", title="Reference 관리 — 중복 · Group · Merge · PDF · Reference list · Find Full Text", sl="Slides 12–14 · 11/6 녹취", g="g3",
  sum="중복은 Library → ==Find Duplicates== → 비교 후 ==Keep This Record==. Group 종류: Group Set · (Custom) Group · Create from Group · ++Smart Group++(조건에 맞으면 자동 업데이트). "
      "Library 합치기 = Import(Import Option: EndNote Library) 또는 Copy & Paste.",
  cols=[
   [("y", "a. 중복 Reference 검색 및 제거 (Slide 12)", """<ol><li>범위 선택 → 메뉴 <b>Library → Find Duplicates</b></li><li>중복 서지 사항을 비교하면서 Reference를 수정</li><li>보존하고자 하는 Reference → <b>Keep This Record</b></li></ol>"""),
    ("", "b. Group 만들기 (Slide 13)", """<table class="t"><tr><th>종류</th><th>뜻</th></tr>
<tr><td>① Group Set</td><td>그룹을 묶는 <b>상위 폴더</b></td></tr><tr><td>② (Custom) Group</td><td>내가 직접 문헌을 넣는 그룹</td></tr>
<tr><td>③ Create from Group</td><td>Custom group에서 서지 목록을 <b>비교·결합·삭제</b>해 새 group 생성</td></tr>
<tr><td>④ <b>Smart Group</b></td><td><b>지정 조건</b>에 맞는 reference group 생성 · 해당 reference를 반입할 때마다 <b>자동 업데이트</b></td></tr></table>""")],
   [("", "c. Merge libraries (Slide 13)", """<p>① <b>Import</b>: Library 하나만 열어 놓은 상태에서 File → Import → Choose File → 반입할 Library 선택 → Import Option에서 <b>EndNote Library</b> → Import</p>
<p>② <b>Copy &amp; Paste</b>: Library A와 B를 함께 열고 A에서 B로 옮길 Reference를 복사해 붙임</p>
<p style="font-size:.9em">🎙 교수님: 새 버전에서는 라이브러리 간 Copy &amp; Paste가 안 됐음 → Import로 합치기</p>"""),
    ("", "d·e. PDF 하이라이트 · Reference list (Slide 14)", """<p>d. PDF에 하이라이트 및 코멘트 입력</p><p>e. Reference list 뽑기: ① Output style 지정 → ② 인용할 참고문헌을 <b>Ctrl</b> 누른 채 여러 개 선택 → ③ <b>Edit → Copy Formatted</b> 후 한글·Word·메모장에 붙여넣기(Ctrl+V) 또는 File → Print</p>
<p style="font-size:.9em">→ HWP는 연동이 안 되지만 Copy Formatted로 <b>글자를 붙여 넣는 건</b> 가능</p>""")],
   [("g", "Find Full Text (11/6 수업 · 과제)", """<p>References → Find Full Text (전체 선택 후!) → 결과: <b>Found PDF</b> / <b>Found URL</b> / <b>Not found</b></p>
<p>교내망에서 더 잘 찾음 · Edit → Preferences → Find Full Text → <b>OpenURL Path</b>에 학교 주소</p>
<p style="font-size:.9em">과제 실제: PDF 1 · URL 4 · Not found 3 (처음엔 1편만 선택해서 1편만 검색됨)</p>"""),
    ("p", "⚠ 함정", """<ul><li>Smart Group = <b>조건</b> 기반 <b>자동</b> 업데이트 / Custom Group = 수동</li><li>Group Set은 문헌을 담는 게 아니라 그룹을 담는 상위 폴더</li>
<li>Merge의 Import Option = <b>EndNote Library</b> (PubMed (NLM) 아님)</li><li>Find Duplicates는 <b>Library</b> 메뉴, Copy Formatted는 <b>Edit</b> 메뉴</li></ul>"""),
    ("v", "🧠 한 줄", "<b>중복 → Find Duplicates·Keep This Record / 자동 그룹 → Smart Group / 합치기 → Import(EndNote Library)</b>")]]),
 dict(t="s", cls="c2", ch="2장", pt="ENDNOTE ⑤", title="Reference 작성 — Word에서 인용 · 편집 · 스타일 · Convert to Plain Text", sl="Slides 15–18 · 11/6 녹취", g="g3",
  sum="Word EndNote 탭: ==Go to EndNote → Reference 선택 → Insert Citation==. 고칠 땐 ++Edit & Manage Citation(s)++ (Delete 키 ✕). "
      "제출·공유 전에는 ==Convert to Plain Text== → Field Code가 제거된 별도 일반 문서(스타일은 유지).",
  cols=[
   [("y", "a. Reference 삽입 (Slide 15)", """<ol><li><b>Go to EndNote</b></li><li>EndNote에서 인용할 Reference 선택</li><li><b>Insert Citation</b> 선택 (Insert Selected Citation(s))</li></ol><p>→ 문서 끝에 참고문헌 목록(Bibliography)이 자동 생성</p>"""),
    ("", "b. Reference 편집 (Slide 16)", """<ol><li><b>Edit &amp; Manage Citation(s)</b> 선택</li><li>화살표로 <b>순서 조정</b></li><li>선택한 Reference 수정·삭제·업데이트 및 추가 인용 가능</li><li>Reference 탭에서 Reference 확인</li></ol>
<p style="font-size:.9em">🎙 인용 번호를 <b>Delete로 지우지 말 것</b> → 목록이 꼬임. 과제에서 Liu ↔ Luney 잘못 넣은 것도 여기서 고침.</p>""")],
   [("", "c. Reference output style (Slide 17)", """<ol><li>Style: Dropdown menu 선택 또는</li><li>Bibliography 옆 화살표 → Dropdown menu로 변경</li><li>원하는 Style 선택</li></ol>
<table class="t"><tr><th>스타일</th><th>본문 표시</th></tr><tr><td>Vancouver</td><td>(1,2) 번호</td></tr><tr><td>Nature</td><td>위첨자 번호</td></tr><tr><td>MHRA</td><td>저자-연도</td></tr></table>
<p style="font-size:.9em">목록에 없으면 Select Another Style…</p>"""),
    ("y", "d. Convert to plain text (Slide 18)", """<ol><li><b>Convert Citations and Bibliography → Convert to Plain Text</b></li><li>EndNote 프로그램과 연동된 <b>원본 문서와는 별도로 일반 문서 생성</b> → "확인"</li><li><b>Style이 그대로 유지</b>되면서 <b>Field Code가 제거</b>된 일반 문서</li></ol>""")],
   [("b", "🎙 왜 Plain Text로 바꾸나 (11/6 · 과제)", """<p>원본에는 내 EndNote Library와 연결된 숨은 코드가 있음 → 받는 사람 컴퓨터엔 내 Library가 없어서 인용이 깨질 수 있음. 바꾸면 겉모습은 같고 글자로 고정 → 어디서 열어도 안전. 대신 <b>더 이상 EndNote로 수정 불가</b> → 원본은 따로 보관.</p>"""),
    ("p", "⚠ 함정", """<ul><li>Convert to Plain Text는 원본을 바꾸는 게 아니라 <b>새 문서</b>를 만듦</li><li>스타일이 사라지는 게 아니라 <b>유지</b>됨 (사라지는 건 Field Code)</li>
<li>순서 바꾸기·삭제 = Edit &amp; Manage (Insert Citation 아님)</li><li>Copy Formatted(EndNote Edit 메뉴) ↔ Insert Citation(Word) 구분</li></ul>"""),
    ("v", "🧠 한 줄", "<b>넣기 Insert Citation · 고치기 Edit & Manage · 모양 Style · 보내기 Convert to Plain Text(새 문서, 코드 제거, 스타일 유지)</b>")]]),
 dict(t="q", cls="c2", ch="2장", pt="개념문제 ①", title="개념문제 — EndNote 용어 · Reference", sl="Q4–Q6",
  qs=[
   dict(tags=[("j", "기출"), ("n", "객관식")], star=3, q="EndNote의 Library에 대한 설명으로 옳은 것은?",
        op=["Library에 수록된 개별 논문 한 건을 말한다.", "확장자는 .enl이며, 같은 위치에 같은 이름의 .Data 폴더가 생긴다.", ".Data 폴더는 라이브러리 파일의 상위 폴더에 생긴다.", ".enl 파일만 옮기면 다른 컴퓨터에서도 첨부 PDF까지 그대로 열린다.", "참고문헌의 서지 형식을 말한다."],
        a="②", x="<p>Library = .enl 파일 + 같은 폴더에 생기는 하위 폴더 *.Data. 둘은 같은 위치·같은 이름이어야 함.</p><p class='x'>① Reference의 설명 ③ 하위 폴더 ④ .Data도 함께 옮겨야 함 ⑤ Output Style</p>"),
   dict(tags=[("j", "기출"), ("n", "빈칸")], star=3, q="EndNote 용어를 채우시오.<br>· [ ] : Library에 수록된 각각의 데이터(개별 정보/자료)<br>· [ ] : 참고문헌의 서지 형식, 저널에 맞추어 참고문헌을 작성",
        a="Reference · Output Style(s)", x="<p>슬라이드 4 그대로. Library(보관함) ⊃ Reference(논문 한 건), Output Style = 출력 모양.</p><p class='x'>Group은 Reference를 분류하는 폴더라 정답 아님.</p>"),
   dict(tags=[("j", "기출"), ("n", "객관식")], star=2, q="EndNote 화면에서 고른 논문의 저자·제목·초록 등 필드를 보고 고치며, 아래에 현재 Output Style로 출력될 모양이 보이는 영역은?",
        op=["Menu", "Group panel", "Reference list", "Reference panel", "MY GROUPS"],
        a="④", x="<p>오른쪽 Reference panel(Summary·Edit·PDF 탭, 아래 미리보기).</p><p class='x'>② 왼쪽 분류 영역(All References, Trash 등) ③ 가운데 목록 한 줄씩 ⑤ Group panel 안의 내 그룹 목록</p>"),
  ]),
 dict(t="q", cls="c2", ch="2장", pt="개념문제 ②", title="개념문제 — Flowchart · 수집", sl="Q7–Q9",
  qs=[
   dict(tags=[("j", "기출"), ("n", "객관식")], star=3, q="EndNote 사용 흐름(Flowchart)에서 단계와 기능의 연결이 <b>옳지 않은</b> 것은?",
        op=["수집 – Online search", "수집 – Filter import", "관리 – Group", "작성 – Journal style", "관리 – PDF import"],
        a="⑤", x="<p>PDF import는 <b>수집</b> 방법(Online search·Direct export·Filter import·Direct input·PDF import).</p><p class='x'>관리 = Group·Preference·Preview·Edit, 작성 = Reference insertion/edition·Journal style·In MS-word.</p>"),
   dict(tags=[("j", "기출"), ("n", "서술")], star=3, q="PubMed 검색 결과를 EndNote로 가져오는 Filter import의 순서를 쓰시오.",
        a="Send to → Citation manager → Create file → File → Import → Choose file → Other filters → PubMed (NLM)",
        x="<p>① PubMed에서 논문 선택 → Send to → Citation manager → Create file로 저장 ② EndNote File → Import ③ Choose file에서 저장한 파일 선택 ④ Import Option → Other filters ⑤ PubMed (NLM) 선택 → Import.</p><p class='x'>Import Option에 PDF나 EndNote Library를 고르면 틀림.</p>"),
   dict(tags=[("j", "기출"), ("n", "객관식")], star=3, q="Direct input에서 저자 정보를 입력하는 방법으로 <b>옳지 않은</b> 것은?",
        op=["한 줄에 저자 한 명만 입력한다.", "\"Fisher, J.O.\" 또는 \"J O Fisher\" 형태로 입력한다.", "기관명·단체명 뒤에는 쉼표를 입력한다.", "저자가 많으면 앞의 3명만 입력하고 et al.을 직접 쓴다.", "붉은색으로 표시된 이름은 Term list에 자동 입력된다."],
        a="④", x="<p>표시된 저자명은 <b>모두</b> 입력 → et al. 같은 표시는 Output Style이 자동으로 함.</p><p class='x'>①②③⑤는 슬라이드 9 그대로. 이니셜은 마침표나 Space 필수.</p>"),
  ]),
 dict(t="q", cls="c2", ch="2장", pt="개념문제 ③", title="개념문제 — PDF import · 관리 · 작성", sl="Q10–Q12",
  qs=[
   dict(tags=[("j", "기출"), ("n", "객관식")], star=2, q="EndNote의 PDF import에 대한 설명으로 <b>옳지 않은</b> 것은?",
        op=["File → Import → File(Folder)에서 시작한다.", "Import Option은 PDF를 고른다.", "Text Translation은 No translation으로 둔다.", "PDF 형식에 따라 서지사항이 자동 입력된다.", "어떤 PDF든 항상 서지사항이 정확히 반입된다."],
        a="⑤", x="<p>슬라이드 11: \"PDF 논문 형식에 따라 정상 반입이 안 되는 경우도 있음\".</p><p class='x'>①~④는 슬라이드 그대로.</p>"),
   dict(tags=[("n", "짝짓기")], star=2, q="알맞게 짝지으시오.<br>(가) 중복 문헌 정리 (나) 조건에 맞는 문헌을 자동으로 모으는 그룹 (다) 다른 Library 합치기<br>ⓐ Smart Group ⓑ Find Duplicates → Keep This Record ⓒ Import(Import Option: EndNote Library)",
        a="(가)-ⓑ (나)-ⓐ (다)-ⓒ", x="<p>Smart Group은 반입할 때마다 자동 업데이트. Merge는 Import 또는 Copy &amp; Paste(새 버전에선 Import 권장).</p><p class='x'>Create from Group은 기존 Custom group들을 비교·결합·삭제해 새로 만드는 것 — Smart Group과 혼동 주의.</p>"),
   dict(tags=[("h", "교수님 강조"), ("n", "객관식")], star=3, q="Word에서 Convert to Plain Text를 했을 때의 설명으로 옳은 것은?",
        op=["원본 문서의 인용이 일반 텍스트로 바뀐다.", "참고문헌 스타일이 지워진다.", "Field Code가 제거된 별도의 일반 문서가 생기고 스타일은 유지된다.", "변환 후에도 Edit & Manage로 인용 순서를 바꿀 수 있다.", "인용 번호를 지울 때는 Delete 키를 쓰면 된다."],
        a="③", x="<p>슬라이드 18: 원본과 별도로 일반 문서 생성, Style 유지 + Field Code 제거.</p><p class='x'>① 원본은 그대로 ② 스타일 유지 ④ 연동이 끊겨 수정 불가 ⑤ Delete ✕ → Edit &amp; Manage</p>"),
  ]),
]
