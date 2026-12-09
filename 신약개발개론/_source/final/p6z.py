# 04 요약 ⓪ 11·14주차 Q&A 모음 + 족보 디테일 (검수 때 보강)
from lib import page, ph
from p6z_rows import ROWS

ST = '--pc:var(--amber);--pcs:var(--amber-s)'

RIGHT = '''
<div class="card" style="border-color:#f3c98a"><h3 style="font-size:10.5pt;color:#b45309">족보 디테일 — GLP 흐름 “빨간 동그라미”</h3>
<div class="small"><b>시험의 개시</b>: 시험책임자가 시험계획서 작성 → <b>QA 점검</b> → <b>운영책임자 승인</b><br>
<b>검체 및 자료의 보관</b>: 검체·자료 <b>확인</b> → 검체·자료 <b>이관</b></div></div>
<div class="card"><h3 style="font-size:10.5pt">한글 용어 (15주차 “읽어 두세요”)</h3>
<div class="small"><b>Hit = 유효물질</b> · <b>Lead = 선도물질</b> · Drug candidate = 후보물질</div></div>
<div class="card"><h3 style="font-size:10.5pt">반복투여 기간 (ICH 표)</h3>
<div class="small">임상 ≤ 2주 → 2주 · 2주~6개월 → 임상과 같게 · 6개월 초과 → <b>설치류 6개월 · 비설치류 9개월</b><br>
(교수님: 보통 최대 6개월, 그 이상은 발암성 쪽)</div></div>
'''


def add():
    rows = ''.join(f'<tr><td><b>{w}</b><br>{q}</td><td>{a}</td></tr>' for w, q, a in ROWS)
    page(ph('11·14주차', 'PART 04', 'Q&amp;A 모음 · 족보 디테일 — 질문 범위도 시험 범위', '11·14주차 녹취 · 족보')
         + '<div class="body row"><div class="col" style="flex:1.35"><table class="t"><tr><th>질문</th><th>교수님 답</th></tr>'
         + rows + '</table></div><div class="col" style="flex:1">' + RIGHT + '</div></div>', style=ST)
