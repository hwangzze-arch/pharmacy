# 04 요약 ② 왼쪽 열 — 공식 · 순서 · 예제
LEFT = '''
    <div class="lead"><span class="k">한 줄 요약</span>동물실험의 목적 = <b>NOAEL</b> 구하기 → 사람 첫 투여량의 <span class="y">최대값 MRSD</span>를 정한다. <b>계산 문제 출제 확정, Km 값은 시험에서 줌</b>.</div>
    <div class="card" style="border-color:#f3c98a"><h3 style="font-size:11pt;color:#b45309">계산 순서 (FDA 2005)</h3>
    <div class="small">① 각 종 <b>NOAEL</b> (mg/kg)<br>② <b>HED = NOAEL × 동물 Km ÷ 37</b> (사람 60 kg · 1.62 m² → Km 37)<br>&nbsp;&nbsp;&nbsp;Km 참고: 생쥐 3 · 랫드 6 · 토끼 12 · 원숭이 12 · 개 20 (시험에선 제공)<br>③ <b>가장 작은 HED</b> 선택 (비정상 근거 있으면 제외)<br>④ <b>MRSD = HED ÷ 안전계수 10</b></div></div>
    <table class="t">
      <tr><th>수업 예제</th><th>HED</th><th>MRSD</th></tr>
      <tr><td>생쥐 12.3 · 개 3</td><td>1.0 · 1.62 → <b>생쥐</b></td><td><b>0.1 mg/kg</b></td></tr>
      <tr><td>랫드 4.3 · 개 0.04</td><td>0.697 · 0.0216 → <b>개</b></td><td><b>0.00216</b></td></tr>
      <tr><td>랫드 0.027 · 생쥐 0.5 · 개 0.125</td><td>0.00438 · 0.0405 · 0.0676 → <b>랫드</b></td><td>0.000438</td></tr>
    </table>
'''
