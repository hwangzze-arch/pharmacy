# ★ NOAEL · HED · MRSD 계산 (실전 41~44) — 교수님: "계산하는 시험 문제가 나올 건데, Km 값은 드릴 예정"
from lib import qpage, page, ph, sa, es

ST = '--pc:#b45309;--pcs:#fef3c7'
CA = '<span class="hint">계산</span>'
KM = '<br><span style="font-size:.9em;color:#6b7280">(Km: 사람 37 · 생쥐 3 · 랫드 6 · 토끼 12 · 원숭이 12 · 개 20)</span>'


def add():
    qpage('실전', '★ 계산', 'NOAEL · HED · MRSD 계산', [
        sa('실전 41', '15주차', '생쥐 NOAEL = 37 mg/kg, 개 NOAEL = 3.7 mg/kg이다. 각 HED와 MRSD(안전계수 10)를 구하시오.' + KM,
           '풀이: 생쥐 HED = 37 × 3 / 37 = <b>3 mg/kg</b> · 개 HED = 3.7 × 20 / 37 = <b>2 mg/kg</b> → 가장 작은 HED = <b>개 2</b> → MRSD = 2 ÷ 10 = <b>0.2 mg/kg</b>', extra=CA),
        sa('실전 42', '15주차', '랫드 NOAEL 18.5, 토끼 NOAEL 7.4, 개 NOAEL 3.7 mg/kg일 때 MRSD를 구하시오. (안전계수 10)' + KM,
           '풀이: 랫드 18.5 × 6/37 = <b>3</b> · 토끼 7.4 × 12/37 = <b>2.4</b> · 개 3.7 × 20/37 = <b>2</b> → 최소 = <b>개 2 mg/kg</b> → MRSD = <b>0.2 mg/kg</b> (60 kg 성인 12 mg)', extra=CA),
        sa('실전 43', '15주차', '실전 42에서 “개는 이 약의 대사 효소가 사람과 달라 비정상적으로 민감하다”는 근거가 확인됐다. MRSD는?',
           '풀이: 근거가 있으면 그 종을 제외 → 다음으로 작은 <b>토끼 HED 2.4</b> → MRSD = <b>0.24 mg/kg</b> (개를 쓸 때 0.2보다 높아짐 = 종 제외 효과)', extra=CA),
    ], style=ST)

    page(ph('실전', '★ 계산 · 서술', '실전 44 — 사람 첫 투여량 도출 (족보 서술형)', '15주차') + '<div class="body grid2">' + ''.join([
        es('실전 44', '15주차', '랫드 1년 시험 NOAEL = 4.3 mg/kg/day, 개 1년 시험 NOAEL = 0.04 mg/kg/day이다. FDA 가이드라인에 따라 MRSD를 구하는 과정을 단계별로 서술하시오.' + KM,
           '① <b>NOAEL 결정</b>: 랫드 4.3, 개 0.04 mg/kg<br>'
           '② <b>HED 환산</b>(HED = NOAEL × 동물 Km / 사람 Km 37): 랫드 = 4.3 × 6/37 = <b>0.6973 mg/kg</b> · 개 = 0.04 × 20/37 = <b>0.0216 mg/kg</b><br>'
           '③ <b>가장 적절한 종</b>: 가장 민감한 종 = 가장 작은 HED = <b>개(0.0216)</b><br>'
           '④ <b>안전계수 10</b>으로 나눔: MRSD = 0.0216 ÷ 10 = <b>0.00216 mg/kg</b><br>'
           '⑤ (60 kg 성인 ≈ 0.13 mg). 심각·비가역 독성 등이 있으면 안전계수를 10보다 크게.', extra=CA),
        '<div class="callout trap" style="align-self:start"><div class="t">계산 답안 체크리스트</div><div class="small">'
        '① 공식을 먼저 쓰기: <b>HED = NOAEL × Km(동물) / Km(사람)</b><br>'
        '② NOAEL 숫자끼리 비교 ✗ → <b>HED로 바꾼 뒤</b> 최소값<br>'
        '③ 안전계수는 <b>나누기</b>(곱하기 ✗)<br>'
        '④ 단위 mg/kg 유지 · 필요하면 × 60 kg<br>'
        '⑤ Km은 시험에서 줌 → 표 읽는 법만 확인</div></div>',
    ]) + '</div>', style=ST)
