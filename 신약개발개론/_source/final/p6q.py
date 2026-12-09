# 04 개념문제 — GLP to Clinic (15주차)
from lib import qpage, mc, ox, sa

ST = '--pc:var(--amber);--pcs:var(--amber-s)'


def add():
    qpage('15주차', 'PART 04 · 개념문제', 'GLP to Clinic · NOAEL · HED · MRSD', [
        sa('개념 37', '15주차', '오가노이드와 장기 칩(Organ-on-a-chip) 기술의 가장 중요한 공통점을 쓰시오.',
           '정답: 둘 다 <b>사람 세포</b>를 사용한다 (동물 대신 사람의 약물 반응을 모사).'),
        mc('개념 38', '15주차', 'MRSD 도출 순서로 옳은 것은?',
           ['HED → NOAEL → 안전계수 → MRSD', 'NOAEL → 안전계수 → HED → MRSD',
            'NOAEL → HED → 가장 적절한 종 선택 → 안전계수로 나눔 → MRSD',
            'MABEL → NOAEL → HED → MRSD', 'NOAEL → 가장 큰 HED 선택 → 안전계수를 곱함 → MRSD'],
           '③', '가장 <b>작은</b> HED를 골라 안전계수(10)로 <b>나눈다</b>.', one='NOAEL → HED → 종 → ÷10'),
        mc('개념 39', '15주차', 'NOAEL·MRSD·MABEL에 대한 설명으로 옳지 <u>않은</u> 것은?',
           ['NOAEL은 유해 반응이 관찰되지 않은 최고 용량이다.', 'MRSD는 사람 첫 투여 용량의 최대값이다.',
            'HED는 체표면적을 기준으로 환산한다.', 'MABEL은 세포 실험 등으로 정하는 효과 최소 용량이다.',
            'MABEL은 보통 NOAEL 기준 용량보다 높게 나온다.'],
           '⑤', 'MABEL이 <b>훨씬 낮음</b>. 임상 용량은 MABEL ~ NOAEL 사이.', one='MABEL < NOAEL'),
        ox('개념 40', '15주차', [
            '여러 종의 HED 중 기본적으로 가장 작은 값을 고른다.',
            '안전계수는 일반적으로 10이며, 되돌릴 수 없는 독성이 있으면 더 크게 잡는다.',
            '사람 Km은 60 kg, 체표면적 1.62 m² 기준으로 약 37이다.',
            '한 번만 투여하는 약도 반드시 6개월 반복투여 시험이 필요하다.',
            'NOAEL은 TD50보다 높은 용량이다.'],
           'O O O X X', why='④ 한 번만 쓰는 약은 단회투여만으로 끝나기도. ⑤ NOAEL은 <b>유해 영향이 나타나지 않는 최고 용량</b>이라 집단 절반에 독성이 나타나는 TD50보다 훨씬 <b>낮음</b>.'),
        sa('개념 41', '15주차', 'NOAEL과 MRSD의 영문 풀네임을 쓰시오.',
           '정답: NOAEL = <b>No Observed Adverse Effect Level</b> / MRSD = <b>Maximum Recommended Starting Dose</b>'),
        sa('개념 42', '15주차', '장벽 통과·ADME 연구에는 어떤 모델을, 구하기 어려운 사람 세포(예: 감각신경절 세포)가 필요하면 어떤 모델을 주로 쓰는지 쓰시오.',
           '정답: 장벽 통과·ADME = <b>장기 칩</b> / 구하기 어려운 세포 = <b>오가노이드</b>'),
    ], style=ST)
