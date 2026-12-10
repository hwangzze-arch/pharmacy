# -*- coding: utf-8 -*-
"""문제 쪽 '고를 개수' 표시 조절 — 실제 시험: 정답 개수를 알려주는 문항은 전체의 약 15%, 나머지는 '모두 고르시오'
(사용자 확인 12/10, 2019 기출도 '모두 고르시오'). 해설 쪽 개수는 채점용으로 그대로 둔다.
hide_counts(html, nmap, keep): nmap = {문항번호: 정답 수}, keep = 개수를 보여줄 문항번호 집합"""
import re

_ITEM = re.compile(r'(<div class="setitem[^"]*"><div class="setq"><span class="num">(\d+)\.</span>)(.*?)(</div><div class="ansline">)', re.S)


def _hide(t):
    t = re.sub(r'<span class="pick">\d+개</span>', '', t)
    t = re.sub(r'(\d+)개 고르시오', '모두 고르시오', t)
    t = re.sub(r'고르시오\s*\(\d+개\)', '고르시오', t)
    return re.sub(r'\s*\(\d+개\)', '', t)


def _show(t, n):
    t = _hide(t).replace('모두 고르시오', f'{n}개 고르시오')
    return t + f'<span class="pick">{n}개</span>'


def hide_counts(page_html, nmap=None, keep=()):
    nmap = nmap or {}

    def rep(m):
        qi = int(m.group(2))
        body = _show(m.group(3), nmap[qi]) if qi in keep else _hide(m.group(3))
        return m.group(1) + body + m.group(4)
    h = _ITEM.sub(rep, page_html)
    return h.replace('보기에서 지정 개수만큼 고르시오', '해당하는 것을 모두 고르시오 (개수 표시 문항만 개수 지정)')
