# -*- coding: utf-8 -*-
from parts import *

# 표지: 24장 표지 그대로(분홍→자주 판) — 글자만 25장
_src = open("../마스터요약24/c00_front.py").read()
_html = _src.split('cover = dict(t="r", cls="cv21", html="""', 1)[1].split('""")', 1)[0]
_html = _html.replace('<b>24</b>', '<b>25</b>').replace('<h1>아민과<br>헤테로고리</h1><div class="en">Amines and Heterocycles</div>',
                      '<h1>생체분자:<br>탄수화물</h1><div class="en">Biomolecules: Carbohydrates</div>')
_html = _html.replace('<span>염기성 · 아릴아민 · 치환기 효과</span><span>아민 합성 · 가브리엘 · 호프만/커티어스</span><span>호프만 제거 · 다이아조늄 · 헤테로고리</span>',
                      '<span>피셔 투영 · R/S · D/L</span><span>고리 구조 · α/β 아노머</span><span>글리코사이드 · 쾨니히스-크노르 · 환원·산화</span><span>킬리아니-피셔 · 볼 분해 · 필수 단당류</span>')
cover = dict(t="r", cls="cv21", html=_html)

MAPR = [
 ROW(FP(GLU, cap="D-포도당 (피셔)"), ('a', 'C5–OH가', 'C1 공격'), HW(('OH', ''), ('', 'OH'), ('OH', ''), ('', 'OH'), cap="β-D-글루코피라노스"),
     ('t', '·'), HW(('', 'OCH₃'), ('', 'OH'), ('OH', ''), ('', 'OH'), cap="CH₃OH, H⁺ → 글리코사이드"),
     ('t', '·'), HW(('OAr', ''), ('', 'OAc'), ('OAc', ''), ('', 'OAc'), ("CH₂OAc", ""), cap="쾨니히스-크노르 → β")),
 ROW(FP(GLU, cap="알도스"), ('a', 'NaBH₄', '환원'), FP(GLU, bot="CH₂OH", top="CH₂OH", cap="알디톨"), ('a', 'Br₂, H₂O', '산화 (C1)'), FP(GLU, top="COOH", cap="알돈산"),
     ('a', 'HNO₃, Δ', '양 끝'), FP(GLU, top="COOH", bot="COOH", cap="알다르산"), ('t', '· 킬리아니-피셔 +1 C · 볼 −1 C')),
]
MAP = ''.join(MAPR)

mp = dict(t="r", id="f-map", html=f"""
<div class="hd"><span class="bd">25장</span><div class="tt"><h1>25장 한 장 지도 — 당 = 알데하이드 + OH 여러 개</h1><div class="sb">Reaction map · 투영법 / 고리 / 반응 / 필수 단당류 (CH25_2 슬라이드 기준)</div></div><span class="pt">{P0}</span></div>
<div class="main full" style="flex:none;margin-top:8px">
<div class="sec">🗺 지도 — 피셔 → 고리(하스) → 고리에서의 반응 / 열린 사슬에서의 반응</div>
<div class="mz">{MAP}</div></div>
<div class="body"><div class="main">
<table class="t"><tr><th>주제</th><th>핵심</th><th>개념</th></tr>
<tr><td>투영법</td><td>피셔 = 가로선은 앞, 세로선은 뒤 · 180° 회전 ○, 90° ✗ · R/S는 H를 세로에</td><td>{{CN:c-fischer}}–{{CN:c-haworth}}</td></tr>
<tr><td>D/L</td><td><b>맨 아래 카이랄 탄소의 OH</b> 오른쪽 = D, 왼쪽 = L</td><td>{{CN:c-dl}}</td></tr>
<tr><td>고리</td><td>C5–OH가 C1 알데하이드 공격 → 헤미아세탈 · C1 = 아노머 탄소 · α(아래)/β(위)</td><td>{{CN:c-anomer}}</td></tr>
<tr><td>반응</td><td>에스터·에터(모든 OH) · 글리코사이드(C1만) · 쾨니히스-크노르(β) · 환원·산화 · 사슬 ±1</td><td>{{CN:c-esteth}}–{{CN:c-chain}}</td></tr>
<tr><td>필수 단당류</td><td>갈락토스 C4 · 만노스 C2 · 자일로스 C5 · 푸코스 6-데옥시-L-갈락토스</td><td>{{CN:c-ess}}</td></tr></table>
</div><div class="side">
<div class="card tip"><div class="ct">📌 당 그리기 규칙 (11/27 칠판)</div>
<ul style="margin:0;padding-left:1.2em"><li>피셔: 맨 위 <b>CHO</b>, 맨 아래 <b>CH₂OH</b></li>
<li>고리: 고리 O 옆이 <b>1번</b>(아노머 탄소)</li>
<li>피셔 <b>오른쪽 OH → 아래</b>, <b>왼쪽 OH → 위</b></li>
<li>D 당이면 CH₂OH는 <b>위</b></li>
<li>1번 OH는 위·아래 둘 다(α/β, 물결선)</li></ul></div>
<div class="card rec"><div class="ct">🎯 녹취 — 교수님 말씀</div>“당은 <b>고리 형태만 존재하는 게 아니라 풀린 형태로도</b> 존재 — 이게 제일 중요” (11/20) · “D/L은 <b>마지막 것만</b>” · “α/β는 이성질체가 있고 <b>물결</b>로 표시한다 이 정도만” (11/27) · <b>기말 12월 18일</b> · 12/11 문제 풀이.</div>
</div></div>""")

E = [cover, mp]
