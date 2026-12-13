# 합본 문제 페이지
from lib import qpage
from qa_q1 import Q1
from qa_q2 import Q2

ST = '--pc:#c2185b;--pcs:#fde8f3'


def add():
    qpage('합본', '★ 수업답변 합본 · 문제', '합본에서 5~8문제 — 연습', Q1 + Q2, style=ST)
