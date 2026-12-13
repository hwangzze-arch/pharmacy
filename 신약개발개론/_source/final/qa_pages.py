# ★ 수업답변 합본 22개 — 교수님 공지(12/12): "해당 자료에서 최소 5문제, 최대 8문제"
from lib import page, ph
from qa_rows import R
import qa_q

ST = '--pc:#c2185b;--pcs:#fde8f3'
NOTE = ('<div class="callout trap" style="margin-bottom:2mm"><div class="t">📣 교수님 공지 (12/12)</div>'
        '<div class="small">“중간고사 이후 수업답변 합본 — <b>해당 자료에서 최소 5문제, 최대 8문제</b> 나올 예정” · '
        '각 슬라이드의 <b>마지막 두 줄(오해 ✗ · 결론)</b>이 보기로 바뀌기 좋아요. 원본: <code>중간이후_수업답변_합본_2026-12-12.pdf</code></div></div>')


def add():
    chunks = [R[0:5], R[5:11], R[11:17], R[17:22]]
    for ci, ch in enumerate(chunks):
        rows = ''.join(f'<tr><td class="c">{p}</td><td><span style="font-size:.85em;color:#6b7280">{w}</span><br><b>{q}</b></td><td>{a}</td><td style="color:#b91c1c">{t}</td></tr>' for p, w, q, a, t in ch)
        top = NOTE if ci == 0 else ''
        page(ph('합본', '★ 수업답변 합본', f'질문 → 핵심 답 → 함정 ({ci + 1}/4)', f'합본 p.{ch[0][0]}~{ch[-1][0]}')
             + f'<div class="body col">{top}<table class="t"><tr><th style="width:9mm">쪽</th><th style="width:30%">질문</th><th>핵심 답</th><th style="width:24%">함정 ✗</th></tr>{rows}</table></div>', style=ST)
    qa_q.add()
