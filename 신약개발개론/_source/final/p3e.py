# 03 요약 ⑤ 규제적 전임상 — GLP · GMP · CMC · CRO · CDMO (14주차)
from lib import page, ph

ST = '--pc:var(--violet);--pcs:var(--violet-s)'


def add():
    page(ph('14주차', 'PART 03', '규제적 전임상 — GLP · GMP · CMC · CRO · CDMO', '14주차 슬라이드 19~37') + '''
<div class="body row">
  <div class="col" style="flex:1">
    <div class="lead"><span class="k">한 줄 요약</span>규제적 전임상 = 후보물질 확정 후 <span class="y">사람에게 쓸 독성 용량</span>을 찾는 단계. 개발자 자료를 믿지 않으므로 <b>제3자(CRO)</b>가 <b>GLP</b>대로 시험한다.</div>
    <table class="t">
      <tr><th></th><th>GLP</th><th>GMP</th></tr>
      <tr><td>풀네임</td><td>Good <b>Laboratory</b> Practice</td><td>Good <b>Manufacturing</b> Practice</td></tr>
      <tr><td>대상</td><td>비임상 <b>시험</b></td><td>사람용 약 <b>공장 생산</b></td></tr>
      <tr><td>핵심</td><td>SOP · <b>기록</b> · 제3자 감독</td><td>재현성 있는 medical grade</td></tr>
    </table>
    <div class="callout memo"><div class="t">🧷 교수님 포인트</div><div class="small">의뢰자는 될 수 있어도 <b>시험자는 될 수 없음</b> · CRO는 <b>식약처 감독</b>을 받고 문제 생기면 책임 · 보고서는 식약처에도 감 · 사람용 약은 동물실험만 약 20~30억</div></div>
  </div>
  <div class="col" style="flex:1">
    <table class="t">
      <tr><th>약어</th><th>풀네임</th><th>역할</th></tr>
      <tr><td><b>CMC</b></td><td>Chemistry, Manufacturing, Control</td><td><b>GMP 그레이드 시험약 제조</b></td></tr>
      <tr><td><b>CRO</b></td><td>Contract <b>Research</b> Organization</td><td>연구 대행 — 비임상(동물실험) / 임상(1~3상)</td></tr>
      <tr><td><b>CMO</b></td><td>Contract <b>Manufacturing</b> Org.</td><td>생산 대행</td></tr>
      <tr><td><b>CDMO</b></td><td>Contract <b>Development and Manufacturing</b> Org.</td><td>제형 개발 + API·완제 생산 <b>통합</b></td></tr>
    </table>
    <div class="small" style="margin-top:1.5mm">흐름: 후보 확정 → <b>CMC</b>가 GMP 약 제조 → <b>CRO</b>에 맡겨 GLP 시험 → 임상·생산은 <b>CDMO</b>. 규제적 전임상부터는 <b>제형·구조 변화 없음</b>, 모르는 건 용량·투여 횟수뿐.</div>
    <div class="callout trap"><div class="t">⚠ 함정</div><div class="small"><span class="p">CRO의 R = Research(Manufacturing ✗)</span> · GLP ↔ GMP 맞바꾸기 · GLP 기관은 <b>식약처 지정</b>, 수의사 여부가 아니라 SOP·리포팅·제3자 감독의 문제</div></div>
  </div>
</div>''', style=ST)
