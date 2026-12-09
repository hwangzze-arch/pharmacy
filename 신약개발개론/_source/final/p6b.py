# 04 요약 ② NOAEL → HED → MRSD 계산 (15주차)
from lib import page, ph
from p6b_l import LEFT
from p6b_r import RIGHT

ST = '--pc:var(--amber);--pcs:var(--amber-s)'


def add():
    page(ph('15주차', 'PART 04', 'NOAEL → HED → MRSD — 사람 첫 투여량 계산', '15주차 슬라이드 12~30')
         + '<div class="body row"><div class="col" style="flex:1">' + LEFT
         + '</div><div class="col" style="flex:1">' + RIGHT + '</div></div>', style=ST)
