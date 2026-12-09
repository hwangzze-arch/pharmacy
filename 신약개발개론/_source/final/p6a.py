# 04 요약 ① 15주차 Q&A — 시험 범위 (교수님: "질문 범위까지 시험 범위")
from lib import page, ph
from p6a_r import RIGHT

ST = '--pc:var(--amber);--pcs:var(--amber-s)'


def add():
    page(ph('15주차', 'PART 04', 'Q&amp;A 7개 — 질문 범위도 시험 범위', '15주차 슬라이드 2~8') + '''
<div class="body row">
  <div class="col" style="flex:1">
    <div class="lead"><span class="k">한 줄 요약</span>교수님: “<b>질문 범위까지 시험 범위</b>”. 오가노이드와 장기 칩의 공통점 = <span class="y">둘 다 사람 세포를 씀</span> (“맞추면 5점?”)</div>
    <table class="t">
      <tr><th></th><th>오가노이드</th><th>장기 칩</th></tr>
      <tr><td>성격</td><td>생물학 — 세포가 <b>자발적 분화</b></td><td>공학 — <b>통제된 환경</b>(흐름·3D)</td></tr>
      <tr><td>세포</td><td>구하기 어려운 세포도 만듦(눈, 감각신경절)</td><td>아무 세포나(상용 세포 OK)</td></tr>
      <tr><td>쓰는 곳</td><td><b>암세포</b> · 환자별 반응 · VZV 감염</td><td><b>장벽 통과 · ADME</b> · 폐 호흡·공기 노출</td></tr>
    </table>
    <div class="callout memo"><div class="t">🧷 외주(CRO)에 맡기는 이유</div><div class="small"><b>제약회사를 믿지 못해서</b> → GLP로 <b>제3자</b> 검증 · 판매 단계는 규제 영역 · 외주해도 <b>책임은 남음</b></div></div>
  </div>
  <div class="col" style="flex:1">''' + RIGHT + '''
  </div>
</div>''', style=ST)
