# -*- coding: utf-8 -*-
from parts import *

F = "시험 직전"

cheat = dict(t="r", id="f-cheat", html=f"""
<div class="hd"><span class="bd">최종 정리 ①</span><div class="tt"><h1>시약 → 반응 → 생성물 치트키</h1><div class="sb">Reagent → reaction (25장 단당류)</div></div><span class="pt">{F}</span></div>
<div class="body"><div class="main full"><table class="t">
<tr><th>시약 / 조건</th><th>어디가</th><th>반응</th><th>생성물</th><th>개념</th></tr>
<tr><td>(물속 평형)</td><td>C5–OH → C1</td><td>분자 내 헤미아세탈</td><td>α/β 피라노스 (β 63 %)</td><td>{{CN:c-anomer}}</td></tr>
<tr><td>Ac₂O, 피리딘</td><td>OH 전부</td><td>에스터화</td><td>펜타-O-아세틸</td><td>{{CN:c-esteth}}</td></tr>
<tr><td>CH₃I, Ag₂O</td><td>OH 전부</td><td>에터화</td><td>펜타메틸 에터</td><td>{{CN:c-esteth}}</td></tr>
<tr><td>ROH, HCl</td><td>C1 OH만</td><td>글리코사이드 (아세탈)</td><td>α + β 혼합 (α 66 %)</td><td>{{CN:c-glyco}}</td></tr>
<tr><td>1. HBr 2. ROH, Ag₂O</td><td>C1 (아세틸 당)</td><td>쾨니히스-크노르</td><td><b>β</b>-글리코사이드만</td><td>{{CN:c-kk}}</td></tr>
<tr><td>NaBH₄</td><td>C1 CHO</td><td>환원</td><td>알디톨</td><td>{{CN:c-redox}}</td></tr>
<tr><td>Br₂, H₂O</td><td>C1 CHO</td><td>약한 산화</td><td>알돈산</td><td>{{CN:c-redox}}</td></tr>
<tr><td>톨렌스 · 베네딕트</td><td>C1</td><td>환원당 시험</td><td>Ag 거울 · Cu₂O</td><td>{{CN:c-redox}}</td></tr>
<tr><td>묽은 HNO₃, Δ</td><td>C1 + C6</td><td>강한 산화</td><td>알다르산</td><td>{{CN:c-redox}}</td></tr>
<tr><td>효소</td><td>C6만</td><td>산화</td><td>우론산</td><td>{{CN:c-redox}}</td></tr>
<tr><td>1. HCN 2. H₂/Pd 3. H₃O⁺</td><td>C1 위에 +1 C</td><td>킬리아니-피셔</td><td>C2 에피머 2개</td><td>{{CN:c-chain}}</td></tr>
<tr><td>1. NH₂OH 2. Ac₂O 3. NaOCH₃</td><td>C1 제거</td><td>볼 분해</td><td>−1 C 알도스</td><td>{{CN:c-chain}}</td></tr>
</table></div></div>""")

pairs = dict(t="r", id="f-pairs", html=f"""
<div class="hd"><span class="bd">최종 정리 ②</span><div class="tt"><h1>혼동 쌍 총정리 · 시험 직전 10줄</h1><div class="sb">Confusing pairs · last 10 lines</div></div><span class="pt">{F}</span></div>
<div class="body"><div class="main"><table class="t">
<tr><th>헷갈리는 쌍</th><th>왼쪽</th><th>오른쪽</th></tr>
<tr><td>피셔 가로 vs 세로</td><td>가로 = 앞 (쐐기)</td><td>세로 = 뒤 (점선)</td></tr>
<tr><td>180° vs 90° 회전</td><td>같은 분자</td><td>거울상</td></tr>
<tr><td>D/L vs R/S</td><td>맨 아래 OH 좌우</td><td>우선순위 회전 방향</td></tr>
<tr><td>D/L vs (+)/(−)</td><td>구조 표기</td><td>실험값 — 무관</td></tr>
<tr><td>피셔 오른쪽 vs 왼쪽 OH</td><td>고리 아래</td><td>고리 위</td></tr>
<tr><td>α vs β</td><td>C1 OH가 CH₂OH와 반대 (아래)</td><td>같은 쪽 (위)</td></tr>
<tr><td>헤미아세탈 vs 아세탈</td><td>고리 당 (변광회전 ○)</td><td>글리코사이드 (변광회전 ✗)</td></tr>
<tr><td>글리코사이드 (ROH, H⁺) vs 쾨니히스-크노르</td><td>α + β 혼합</td><td>β만 (C2 이웃기)</td></tr>
<tr><td>알돈산 vs 알다르산 vs 우론산</td><td>C1 / C1+C6</td><td>C6만 (효소)</td></tr>
<tr><td>환원 생성물 vs 환원당</td><td>알디톨</td><td>시약을 환원시키는 당</td></tr>
<tr><td>킬리아니-피셔 vs 볼</td><td>+1 C, 생성물 2개</td><td>−1 C, 생성물 1개</td></tr>
<tr><td>갈락토스 vs 만노스</td><td>C4 에피머</td><td>C2 에피머</td></tr>
</table></div><div class="side">
<div class="card tip"><div class="ct">🧠 시험 직전 10줄</div><ol style="margin:0;padding-left:1.2em">
<li>피셔: CHO 위, CH₂OH 아래, 가로 = 앞.</li>
<li>D/L = 맨 아래 OH (오른쪽 D).</li>
<li>L 당 = OH 전부 반대.</li>
<li>고리: 고리 O 옆이 C1, 오른쪽 OH → 아래.</li>
<li>C1 OH 아래 α, 위 β (물결 = 둘 다).</li>
<li>고리 ⇌ 열린 사슬 — 제일 중요.</li>
<li>산 + ROH → C1만 (고리 O 덕분).</li>
<li>쾨니히스-크노르 → β (C2 OAc가 아래를 막음).</li>
<li>NaBH₄ 알디톨 · Br₂ 알돈산 · HNO₃ 알다르산.</li>
<li>HCN +1 C (2개) · NH₂OH −1 C.</li></ol></div>
<div class="card rec"><div class="ct">🎯 일정</div>12/4 휴강 · <b>12/11 기말 대비 문제 풀이</b> · <b>12/18 기말고사</b>. 25장은 과제 없음 — 12/11 풀이 후 이 요약을 갱신.</div>
</div></div>""")

E = [cheat, pairs]
