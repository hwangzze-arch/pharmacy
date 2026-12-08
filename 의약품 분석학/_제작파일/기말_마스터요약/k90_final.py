from parts import *
F = "시험 직전 10분"

pairs = dict(t="r", id="f-pairs", html=f"""
<div class="hd"><span class="bd">최종 정리 ①</span><div class="tt"><h1>혼동 쌍 총정리 — 보기에서 단어 하나 바꿔치기 당하는 곳</h1><div class="sb">Confusing pairs · mass spectrometry</div></div><span class="pt">{F}</span></div>
<div class="body"><div class="main"><table class="t">
<tr><th>헷갈리는 쌍</th><th>왼쪽</th><th>오른쪽</th></tr>
<tr><td>질량 vs m/z</td><td>MS가 재는 것 = <b>항상 m/z</b></td><td>질량은 직접 못 잼 (z를 알아야 환산)</td></tr>
<tr><td>분자량 vs 정밀질량</td><td>평균 (108.965, C₂H₅Br)</td><td>단일동위원소 (107.958) = MS 피크 위치</td></tr>
<tr><td>exact vs accurate mass</td><td>분자식으로 계산한 이론값</td><td>HRMS로 측정한 실측값</td></tr>
<tr><td>양성자 vs H 원자</td><td>1.007276 ([M+H]⁺ 계산용)</td><td>1.007825 (분자식 질량 계산용)</td></tr>
<tr><td>EI vs CI</td><td>70 eV · 분석물 직접 · M⁺• · 하드</td><td>100–200 eV · 시약 기체 · [M+H]⁺ · 소프트</td></tr>
<tr><td>분자이온 vs 준분자 이온</td><td>M⁺• (홀전자)</td><td>[M+H]⁺, [M−H]⁻ (짝전자)</td></tr>
<tr><td>기준 피크 vs 분자이온</td><td>가장 센 피크 = 100%</td><td>분자 그 자체 — 다를 때가 많음</td></tr>
<tr><td>RP vs Resolution(Δm)</td><td>m/Δm, m/FWHM — 클수록 좋음</td><td>Δm = m/RP — 작을수록 좋음 (현실에선 RP 의미)</td></tr>
<tr><td>10% valley vs FWHM</td><td>두 피크, 실험적으로 어려움</td><td>피크 하나, 현재 표준, 약 2배 큰 값</td></tr>
<tr><td>질소 규칙</td><td>M⁺•: N 홀 ↔ 질량 홀</td><td>[M±H]±·짝전자 조각: 뒤집힘</td></tr>
<tr><td>M+1 vs M+2</td><td>M+1 = 탄소 (1.08n)</td><td>M+2 = Cl(32n)·Br(97.3n)·S(4.52n)</td></tr>
<tr><td>Cl vs Br</td><td>3 : 1</td><td>1 : 1 (쌍둥이)</td></tr>
<tr><td>α-절단 vs McLafferty</td><td>라디칼 손실 → 짝전자 (43, 85)</td><td>중성 분자 손실 → 홀전자 (58)</td></tr>
<tr><td>HRMS vs MS/MS</td><td>같은 명목질량·다른 분자식 구별</td><td>같은 분자식(이성질체) 구별</td></tr>
</table></div><div class="side"><table class="t">
<tr><th>헷갈리는 쌍</th><th>정리</th></tr>
<tr><td>사중극자 극성</td><td><b>DC</b>가 결정 (RF는 극성 없음)</td></tr>
<tr><td>+ 전극 vs − 전극 (양이온)</td><td>+ = high-mass(무거운 것 <b>통과</b>) / − = low-mass</td></tr>
<tr><td>음이온 분석 시</td><td>두 전극 역할 <b>반대</b></td></tr>
<tr><td>기울기 ↑</td><td>분해능 ↑, 통과 구간 ↓</td></tr>
<tr><td>사중극자 vs TOF</td><td>단위 분해능 / 고분해능</td></tr>
<tr><td>TOF t vs m/z</td><td>m/z ∝ t² (t ∝ √(m/z))</td></tr>
<tr><td>리플렉트론</td><td>빠른 이온 = 깊이 = 긴 경로</td></tr>
<tr><td>GC vs LC 이온화</td><td>EI·CI / ESI·APCI·APPI</td></tr>
<tr><td>ESI vs APCI</td><td>용액 vs 기체 · 휘발성 No vs Yes · 단백질 O vs X</td></tr>
<tr><td>약산 vs 약염기 (ESI)</td><td>음이온 모드 / 양이온 모드</td></tr>
<tr><td>SIM vs EIC</td><td>측정 전 선택 / 측정 후 추출</td></tr>
<tr><td>Product vs Precursor scan</td><td>SIM-On-Scan / Scan-On-SIM</td></tr>
<tr><td>SRM vs MRM</td><td>같은 말 (SIM-On-SIM)</td></tr>
<tr><td>CID vs CAD</td><td>같은 말</td></tr>
<tr><td>SRM의 S/N↑</td><td>신호↑ 아님, <b>잡음↓</b></td></tr>
</table></div></div>""")

nums = dict(t="r", html=f"""
<div class="hd"><span class="bd">최종 정리 ②</span><div class="tt"><h1>숫자 · 공식 카드 — 바로 꺼내 쓰기</h1><div class="sb">Numbers & formulas to memorize</div></div><span class="pt">{F}</span></div>
<div class="body"><div class="main">
<div class="cols">
<div class="card"><div class="ct">📐 공식</div>
M⁺• = M − 0.000549 · [M+H]⁺ = M + 1.007276<br>
RP = m/Δm = m/FWHM · Δm = m/RP<br>
필요 RP = m / (두 정밀질량 차)<br>
DBE = C − (H+X)/2 + N/2 + 1 (O·S 무시)<br>
M+1(%) ≈ 1.08·C + 0.012·H (+0.369·N + 0.038·O)<br>
C 수 ≈ M+1(%) ÷ 1.08<br>
C의 M+2 = 0.0058·n(n−1)<br>
Cl X+2 = 32.0n · Br X+2 = 97.3n, X+4 = 47.3n(n−1)<br>
자기장 섹터: m/z = B²r²e/2V<br>
TOF: ½mv² = zeV → m/z = (2eV/L²)·t²<br>
다가 이온: m/z = (M + n)/n</div>
<div class="card"><div class="ct">🔢 숫자 카드 ①</div>
EI: 70 eV · 분자에 12–15 eV · ~0.01%만 이온화<br>
이온화 에너지: n 11.0 &lt; π 14.1 &lt; σ 15.9 eV<br>
CI: 시약 기체 ~1 mbar · 전자 100–200 eV · CH₅⁺ · [M+29]⁺<br>
펜토바르비탈 226 → CI MH⁺ 227 · EI 기준 156<br>
솔라닌 868.5: RP 1,737 (FWHM 0.5) / 48,250 (0.018)<br>
C₅H₈O 84.0570 vs C₆H₁₂ 84.0934 → RP ≈ 2,300<br>
CO 27.995 · N₂ 28.006 · C₂H₄ 28.031<br>
벤젠 M+1 6.55% · 바이페닐 13.08% · 1-브로모뷰테인 M+1 4.4%, M+2 97.4%<br>
BSA ~66.5 kDa, C₂₉₃₄H₄₅₈₁N₇₈₂O₈₉₇S₃₉</div>
</div></div><div class="side">
<div class="card"><div class="ct">🔢 숫자 카드 ②</div>
사중극자: RF ~1 MHz (가정용 60 Hz) · 최대 ~0.3 Da<br>
TOF 가속 ~5,000 V · 소수점 셋째 자리<br>
진공: Orbitrap 10⁻¹⁰ &lt; TOF 10⁻⁹ &lt; Q 10⁻⁶ &lt; QIT 10⁻³ torr<br>
ESI: ±3,500 V (그림 −4,500 V) · 1984 개발 · 2002 노벨상<br>
APCI: ~500 °C · 코로나 니들 ~6,000 V · H₃O⁺<br>
부가 이온: +1, +18, +23, +39 / −1, +45, +59<br>
제초제 1 ppb · SIM m/z 312 · EIC m/z 202<br>
QQQ 모드: 3 × 2 × 3 = 18 → 실제 6<br>
EE2 [M−H]⁻ 295 → 159 + 145 · 3.6 ppt (ng/L)<br>
ppm 10⁻⁶ · ppb 10⁻⁹ · <b>ppt 10⁻¹²</b><br>
아세트아미노펜 151 · [M+H]⁺ 152 → 110 (−42 케텐) · [M−H]⁻ 150 → 107 (−43)<br>
니페디핀 346 · [M+H]⁺ 347 → 315 (−32 MeOH) · DBE 10</div>
<div class="card trap"><div class="ct">⚠️ 마지막 체크</div>m/z ≠ 질량 · 양성자 1.007276 · 질소 규칙 뒤집기 · Cl 3:1 / Br 1:1 · 기울기↑ = 분해능↑ · + 전극 = 고질량 <b>통과</b> · t² · ESI는 휘발성 X · SIM ≠ EIC · SRM = 잡음↓</div>
</div></div>""")


chrom = dict(t="r", html=f"""
<div class="hd"><span class="bd">최종 정리 ③</span><div class="tt"><h1>크로마토그래피 기초 — 혼동 쌍 · 숫자 · 공식</h1><div class="sb">Chromatography fundamentals</div></div><span class="pt">{F}</span></div>
<div class="body"><div class="main"><table class="t">
<tr><th>헷갈리는 쌍</th><th>왼쪽</th><th>오른쪽</th></tr>
<tr><td>추출 vs 크로마토그래피</td><td>두 상 모두 움직임</td><td>한 상은 <b>고정</b></td></tr>
<tr><td>eluent vs eluate</td><td>들어가는 이동상</td><td>나오는 용출액</td></tr>
<tr><td>이름 규칙</td><td>이동상이 결정 (GC/LC)</td><td>“기체-고체” = 앞 이동상, 뒤 고정상</td></tr>
<tr><td>칼럼 vs TLC 흐름 힘</td><td>중력</td><td>모세관</td></tr>
<tr><td>양이온 vs 음이온교환 수지</td><td>표면 <b>음전하</b>(–SO₃⁻), 양이온을 잡음</td><td>표면 <b>양전하</b>(–N(CH₃)₃⁺), 음이온을 잡음</td></tr>
<tr><td>크기배제 용출 순서</td><td><b>큰 분자 먼저</b></td><td>작은 분자(염)는 구멍 출입 → 늦게</td></tr>
<tr><td>t_m vs t′_r</td><td>이동상 시간 (공통)</td><td>고정상 시간 = t_r − t_m</td></tr>
<tr><td>α vs γ</td><td>t′_r 비 (중요)</td><td>t_r 비 (별로 안 씀)</td></tr>
<tr><td>H vs N</td><td>작을수록 좋음, <b>길이 단위</b></td><td>클수록 좋음, <b>단위 없음</b>, L에 비례</td></tr>
<tr><td>w vs w½</td><td>4σ (바닥폭) → R = Δt_r/w</td><td>2.35σ → R = 0.589Δt_r/w½</td></tr>
<tr><td>tailing vs fronting</td><td>A/B &gt; 1 (뒤로 꼬리, 흔함)</td><td>A/B &lt; 1 (앞으로)</td></tr>
<tr><td>B항 vs C항 (D↑)</td><td>B항 <b>나빠짐</b></td><td>C항 <b>좋아짐</b></td></tr>
<tr><td>u 느림 vs 빠름</td><td>B항이 H를 키움</td><td>C항이 H를 키움</td></tr>
<tr><td>개관 vs 충전</td><td>A = 0, 길게, 빠르게, 용량↓ (GC)</td><td>용량↑, 압력↑, N↓ (LC)</td></tr>
</table></div><div class="side">
<div class="card"><div class="ct">📐 공식</div>
K = [S]₂/[S]₁ · t′_r = t_r − t_m<br>
k′ = t′_r/t_m = K·V_s/V_m · α = t′_r2/t′_r1 = K₂/K₁ · γ = t_r2/t_r1<br>
V_r = t_r·u_v · u_x = u_v/πr² (개관)<br>
R = Δt_r/w_av = 0.589Δt_r/w½,av = (√N/4)(γ − 1)<br>
w = 4σ = 1.70w½ · w½ = 2.35σ<br>
J = −D dc/dx · σ = √(2Dt) · H = 2D/u_x = σ²/x<br>
N = L/H = 16t_r²/w² = 5.55t_r²/w½² · H = L/N<br>
N(비대칭) ≈ 41.7(t_r/w₀.₁)²/(A/B + 1.25)<br>
H = A + B/u + C·u · u_opt = √(B/C) · H_min = A + 2√(BC)<br>
Cₛ ∝ d²/Dₛ · Cₘ ∝ r²/Dₘ</div>
<div class="card"><div class="ct">🔢 숫자</div>
R 0.5/0.75/1.0/1.5 = 2σ/3σ/4σ/6σ · 목표 R ≥ 1.5<br>
비대칭 인자 허용 ~0.8–1.2 (우수 1.0–1.05, 불가 2)<br>
D: 기체 ~10⁻⁵ · 액체 ~10⁻⁹ · 단백질 ~10⁻¹¹ m²/s<br>
성적서: 30 mm, N 5335, H 5.6 μm, k′ 4.19<br>
온도: 30 ℃·1 mL/min ~10분 vs 100 ℃·5 mL/min &lt;1분<br>
표 22-3: 충전 2.4 m N 3 290 R 1.5 / 개관 100 m N 294 000 R 10.6</div>
<div class="card trap"><div class="ct">⚠️ 마지막 체크</div>α엔 t′_r · w인지 w½인지 · H에 단위 · N에 단위 X · L 2배 → R √2배 · 개관 = A가 0 (C 아님) · 크기배제 = 큰 것 먼저</div>
</div></div>""")

gcf = dict(t="r", html=f"""
<div class="hd"><span class="bd">최종 정리 ④</span><div class="tt"><h1>GC — 혼동 쌍 · 숫자 · 검출기 고르기</h1><div class="sb">Gas chromatography</div></div><span class="pt">{F}</span></div>
<div class="body"><div class="main"><table class="t">
<tr><th>헷갈리는 쌍</th><th>왼쪽</th><th>오른쪽</th></tr>
<tr><td>GC vs LC 칼럼</td><td>GC = <b>개관</b> (A = 0, 15–100 m)</td><td>LC = <b>충전</b> (액체 Dₘ 작아 개관 불가)</td></tr>
<tr><td>WCOT / SCOT / PLOT</td><td>벽 직접 / 지지체 위 액체</td><td>다공성 <b>고체</b>층 (흡착)</td></tr>
<tr><td>길이 4배</td><td>분리도 <b>2배</b> (√L)</td><td>시간 <b>4배</b> (L)</td></tr>
<tr><td>안지름↓</td><td>분리도↑</td><td>압력↑ · 용량↓</td></tr>
<tr><td>막 두께</td><td>잘 머무는 물질: 얇게 (C↓)</td><td>잘 안 머무는 물질(k′ ≤ 5): <b>두껍게</b></td></tr>
<tr><td>최적 유속</td><td>N₂ &lt; He &lt; H₂</td><td>최소 H는 비슷 (0.2–0.3 mm)</td></tr>
<tr><td>가장 좋은 기체 vs 가장 흔한 기체</td><td>H₂ (빠르고 평평)</td><td><b>He</b> (H₂ 폭발 4%·수소화·MS)</td></tr>
<tr><td>t′_r vs k′ (Kovats)</td><td>t′_r = t_r − t_m</td><td>k′ = t′_r/t_m → log 차라 결과 같음</td></tr>
<tr><td>범용 vs 선택</td><td>TCD: 모든 물질, <b>둔감</b></td><td>ECD 등: 일부만, <b>예민</b></td></tr>
<tr><td>FID 대상</td><td>산화될 수 있는 C (벤젠 O)</td><td>카보닐·카복실 C X (옥살산 X)</td></tr>
<tr><td>ECD 전자</td><td>β 전자 = 빠름 → 포획 X</td><td>N₂에서 나온 <b>느린 전자</b> 포획 → 전류↓</td></tr>
<tr><td>NPD vs NCD</td><td>NPD = N·P (알칼리 구슬)</td><td>NCD = N만 (NO + O₃)</td></tr>
<tr><td>FPD 파장</td><td>P <b>536</b> nm</td><td>S <b>394</b> nm</td></tr>
<tr><td>GC ECD vs HPLC ECD</td><td>전자 포획</td><td>전기화학</td></tr>
<tr><td>파괴 vs 비파괴</td><td>FID·NPD·FPD·SCD·NCD·MS·AED·ICP</td><td><b>TCD·ECD·PID·IRD</b> (앞에 직렬)</td></tr>
</table></div><div class="side">
<div class="card"><div class="ct">🔎 이 물질엔 이 검출기</div>
모든 성분·무기 기체(H₂O, CO₂) → <b>TCD</b><br>
일반 유기물 정량 → <b>FID</b> (10⁷)<br>
할로젠·나이트로 → <b>ECD</b> (fg)<br>
유기인 농약·신경가스 → <b>NPD</b> (FPD도 P)<br>
황 화합물 → <b>SCD</b> / <b>FPD</b> 394<br>
질소 화합물 → <b>NCD</b> / NPD<br>
방향족·불포화, 불꽃 X → <b>PID</b><br>
원소별 동시 → <b>AED</b>, <b>GC-ICP-MS</b><br>
구조 확인 → <b>MS(MSD)</b></div>
<div class="card"><div class="ct">🔢 숫자 · 공식</div>
개관: 안지름 0.1–0.53 mm · 막 0.1–5 μm · 길이 15–100 m<br>
R = (√N/4)(γ − 1) → R ∝ √L<br>
I = 100[n + (N−n)(log t′_r(x) − log t′_r(n))/(log t′_r(N) − log t′_r(n))]<br>
슬라이드 예 I = 644 · 노말 알케인 I = 100 × C<br>
운반 기체: N₂ 10 · He 32 · H₂ 60 cm/s (R 0.87 → 1.78)<br>
⁶³Ni 반감기 ~101년 · TCD ≈ FID의 1/100<br>
약전: × Q_T/Q_S × 1.097 · 칼럼 200 ℃ · 주입부·검출기 225 ℃ · N₂ · R ≥ 2.3 · 대칭 ≤ 2.0 · RSD ≤ 1.5%</div>
<div class="card trap"><div class="ct">⚠️ 마지막 체크</div>√L · He가 흔함 · TCD 둔감 · FID 옥살산 X · ECD 느린 전자·전류↓ · NCD는 P X · PID 비파괴 · FID 운반 기체 N₂(H₂는 연료)</div>
</div></div>""")

lcf = dict(t="r", html=f"""
<div class="hd"><span class="bd">최종 정리 ⑤</span><div class="tt"><h1>HPLC — 혼동 쌍 · 숫자 · 검출기 고르기</h1><div class="sb">High-performance liquid chromatography</div></div><span class="pt">{F}</span></div>
<div class="body"><div class="main"><table class="t">
<tr><th>헷갈리는 쌍</th><th>왼쪽</th><th>오른쪽</th></tr>
<tr><td>GC vs LC 칼럼</td><td>GC = 개관 (기체 Dₘ 큼)</td><td>LC = <b>충전</b> (액체 Dₘ ~10⁴배 작아 C항 폭발)</td></tr>
<tr><td>입자↓</td><td>A↓ C↓ H↓ N↑(∝1/d_p) · u_opt↑ · 평평</td><td><pk>압력↑ (∝ 1/d_p²)</pk> → UHPLC 1,000 bar</td></tr>
<tr><td>실라놀</td><td>pH 2–3 Si–OH</td><td>pH &gt; 3 <b>Si–O⁻</b> → 아민 약물 tailing</td></tr>
<tr><td>pH 한계</td><td>pH &lt; 2: 실록산 <b>가수분해</b> (아이소부틸로 보호)</td><td>pH &gt; 8: 실리카 <b>용해</b> (에틸렌 브리지 → 12)</td></tr>
<tr><td>흡착 vs 분배</td><td>실리카 그 자체 = 흡착 (학부 실험)</td><td><b>결합상 = 분배</b> (HPLC)</td></tr>
<tr><td>실란화 vs 엔드캡</td><td>Cl–Si(CH₃)₂–R → C18 붙이기</td><td><b>ClSi(CH₃)₃</b> → 남은 실라놀 막기</td></tr>
<tr><td>극성 vs 비극성 결합상</td><td>아미노·시아노·다이올</td><td><b>C18 = ODS</b> · C8 · 페닐</td></tr>
<tr><td>순상 vs 역상 — 센 용매</td><td>순상: <b>더 극성</b> (EtOAc↑)</td><td>역상: <b>덜 극성</b> (ACN·MeOH↑)</td></tr>
<tr><td>순상 vs 역상 — 기전</td><td>순상: <b>극성 상호작용</b></td><td>역상: <b>소수성 상호작용</b> (옛 슬라이드 22 오기)</td></tr>
<tr><td>등용매 vs 기울기 — 장점</td><td>시간 손실 없음 · 단순·저렴·신뢰</td><td>분리↑ · 늦은 피크 날카로움 · 감도↑ · 세척</td></tr>
<tr><td>등용매 vs 기울기 — 단점</td><td>성분 수 제한 · 불순물 축적</td><td>재평형 · 검출기 제한 · 드리프트 · 복잡</td></tr>
<tr><td>He 퍼징 vs 진공 탈기</td><td>He는 거의 안 녹음 → 쫓아냄 (옛날)</td><td>미세 구멍 관 → 기체만 빠짐 (요즘)</td></tr>
<tr><td>로드 vs 주입</td><td>펌프 → 칼럼 직행, 대기압에서 루프 채움</td><td>60° → 펌프 용매가 루프 시료를 칼럼으로</td></tr>
<tr><td>VWD vs PDA</td><td>파장 선택 → 셀, <b>한 파장</b>, 크로마토그램</td><td>셀 → 분광, <b>전 파장</b>, + 스펙트럼 (정성)</td></tr>
<tr><td>범용 검출기</td><td><b>ELSD</b>: 기울기 ○, 드리프트 없음</td><td><b>RI</b>: 기울기 ×, 감도 1/1000</td></tr>
<tr><td>HPLC ECD vs GC ECD</td><td>전기화학 (산화·환원 전류)</td><td>전자 포획 (할로젠)</td></tr>
</table></div><div class="side">
<div class="card"><div class="ct">🔎 이 상황엔 이 검출기</div>
발색단 있는 약 반복 정량 → <b>UV(VWD)</b><br>
피크 정체 확인(스펙트럼) → <b>PDA(DAD)</b><br>
형광 약물 (드묾) → <b>FLD</b><br>
발색단 없음 + 기울기 → <b>ELSD</b><br>
발색단 없음 + 등용매·고농도 → <b>RI</b><br>
당·페놀 등 산화·환원 → <b>ECD</b><br>
감도·선택성·구조 최고 → <b>MS</b><br>
<b>기울기 ×: ECD, RI</b></div>
<div class="card"><div class="ct">🔢 숫자 · 공식</div>
N ≈ 3000·L(cm)/d_p(μm) · P ∝ u·η·L/(r²·d_p²) (u = 부피 유속, 방향성만)<br>
HPLC 70–400 bar (학부 400) · UHPLC ~1,000 bar · 1.5–2.0 μm<br>
4 μm N ≈ 2,000 vs 1.7 μm N ≈ 7,500 · 1 μm면 ~2,300 bar<br>
칼럼 1–5 mm × 2–30 cm · 예: 4.6 × 250 mm 5 μm ODS<br>
가열: 실온 + 10 ℃ · 실라놀 pKa 2–3 · 실리카 pH 2–8<br>
O₂ UV 흡수 200–250 nm · 펌프 400 bar · 피스톤 100/50 μL · 사파이어<br>
루프 2–1000 μL (실험 20 μL) · 플로우 셀 1 cm 8 μL · 검출기 부피 &lt; 띠의 20%<br>
RI 검출 한계 UV의 ~1,000배 나쁨</div>
<div class="card trap"><div class="ct">⚠️ 마지막 체크</div>LC = 충전 · d_p² · Si–O⁻ ↔ 아민 · 결합상 = 분배 · 엔드캡 = 트라이메틸실릴 · 역상은 덜 극성이 셈 · 기울기는 약 → 강 · 재평형 · ECD·RI 기울기 × · PDA = 정성 · ELSD 드리프트 없음 · <b>IR·라만은 시험 범위 밖</b></div>
</div></div>""")

E = [pairs, nums, chrom, gcf, lcf]
