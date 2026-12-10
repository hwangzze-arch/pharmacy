# -*- coding: utf-8 -*-
"""문제 쪽에서 '고를 개수'를 숨김 — 실제 시험은 정답 개수를 알려주지 않음(2019 기출: '모두 고르시오', 사용자 확인 12/10).
해설 쪽의 개수 표시는 채점용으로 남긴다."""
import re


def hide_counts(page_html):
    h = re.sub(r'<span class="pick">\d+개</span>', '', page_html)
    h = re.sub(r'(\d+)개 고르시오', '모두 고르시오', h)
    h = re.sub(r'고르시오\s*\(\d+개\)', '고르시오', h)
    h = re.sub(r'\s*\(\d+개\)', '', h)
    h = h.replace('보기에서 지정 개수만큼 고르시오', '해당하는 것을 모두 고르시오 (정답 개수 비공개)')
    return h
