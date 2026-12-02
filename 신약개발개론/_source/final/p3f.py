# 03 요약 ⑥ 독성실험의 종류 · 단회투여독성시험 · 토끼 · FDA 비임상 리뷰 (14주차)
from lib import page, ph

ST = '--pc:var(--violet);--pcs:var(--violet-s)'


def add():
    page(ph('14주차', 'PART 03', '독성실험의 종류 · 단회투여독성시험 · FDA 비임상 리뷰', '14주차 슬라이드 38~52') + '''
<div class="body row">
  <div class="col" style="flex:1">
    <table class="t">
      <tr><th>독성실험</th><th>정의 키워드</th></tr>
      <tr><td><b>단회투여</b></td><td>1회(24h 내 분할 포함) → <b>단기간</b></td></tr>
      <tr><td><b>반복투여</b></td><td>반복 → <b>중·장기간</b></td></tr>
      <tr><td>생식·발생</td><td>수태능 · 배아-태아 · 출생 전후</td></tr>
      <tr><td>유전</td><td>유전자 · 염색체</td></tr>
      <tr><td>면역</td><td><b>항원성</b> + 기타 면역독성</td></tr>
      <tr><td>발암성</td><td><b>장기간(1~2년)</b> → 암 유발</td></tr>
      <tr><td>국소</td><td>피부자극 · <b>안점막</b>자극</td></tr>
      <tr><td>흡입</td><td>기체·증기·에어로솔 흡입투여</td></tr>
    </table>
    <div class="callout memo"><div class="t">🔬 FDA 비임상 리뷰 — 세마글루타이드</div><div class="small">일반독성: 생쥐·랫드·원숭이 <b>3·6·12개월</b> · 발암성: 생쥐·랫드 <b>2년</b> → 일관되게 <b>갑상선 C세포</b> 과형성·종양 → GLP-1 계열 라벨 <b>박스 경고</b>. 미국 = non-clinical, 다른 나라 = preclinical.</div></div>
  </div>
  <div class="col" style="flex:1">
    <div class="card" style="border-color:#c9bdf3"><h3 style="font-size:10.5pt;color:#5b3fd1">단회투여독성시험 세부방법</h3>
    <div class="small">동물 <b>2종 이상</b> = 설치류 + <b>토끼 제외 비설치류</b>(보통 쥐 + 개)<br>최소 1종은 <b>암·수 모두</b><br>투여경로 <b>2개 이상</b> (정맥만 쓰는 약이면 정맥만)<br>경구 = 강제투여 + 투여 전 <b>절식</b><br>용량: 설치류 = <b>개략의 치사량</b> / 비설치류 = 독성증상<br>관찰 <b>통상 2주</b> · 체중 <b>3회 이상</b></div></div>
    <div class="card"><h3 style="font-size:10.5pt">왜 토끼를 빼나 → 2022 개정</h3>
    <div class="small">토끼는 <b>위에 음식이 오래 남아</b> 절식해도 <b>경구 흡수</b>가 달라짐(맹장변을 다시 먹는 습성)<br>→ <b>2022 식약처 개정</b>: 타당한 근거가 있으면 <b>1종 가능 · 토끼 사용 가능</b> (경구 단회는 여전히 ✗)</div></div>
    <div class="callout trap"><div class="t">⚠ 함정</div><div class="small"><span class="p">단회 = 중·장기 ✗</span> · <span class="p">면역독성 = 유전자 영향 ✗</span> · “토끼가 설치류라서 제외” ✗ · 숫자 <b>2종 · 2경로 · 2주 · 체중 3회</b></div></div>
  </div>
</div>''', style=ST)
