# -*- coding: utf-8 -*-
"""기말 모의고사 11문제 (22·23·24장 각 3, 25장 2) — 통합본과 겹치지 않는 '같은 반응, 다른 분자'. 앞: 시험지 / 뒤: 정답·풀이."""
import os
from data import P, R, Q_, ROW, FP, HW, CHR, GLU, MAN, mirror
import importlib.util as _u
_s = _u.spec_from_file_location("qbuild", os.path.join(os.path.dirname(os.path.abspath(__file__)), "build.py")); B = _u.module_from_spec(_s); _s.loader.exec_module(B)

D = os.path.dirname(os.path.abspath(__file__))
ALO = [("H", "OH")] * 4

M = [
P(22, ["모의"], "LDA 할로젠화 → E2", "α-할로젠화 · E2",
  "사이클로펜탄온을 1. LDA, THF, −78 °C 2. Br₂로 처리해 A를 얻고, A를 피리딘과 가열해 B를 얻었다. A와 B의 구조를 쓰시오. (4점)",
  [R(('m', 'O=C1CCCC1', 45, 45), ('a', '1. LDA', '2. Br₂'), ('t', '<b>A</b>'), ('a', '피리딘', 'Δ'), ('t', '<b>B</b>'))],
  [R(('m', 'O=C1CCCC1', 45, 45), ('a', 'LDA', ''), ('m', '[O-]C1=CCCC1', 50, 45), ('a', 'Br₂', '−Br⁻'), ('m', 'O=C1CCCC1Br', 50, 45), ('t', 'A'), ('a', '피리딘, Δ', 'E2 (−HBr)'), ('m', 'O=C1C=CCC1', 50, 45), ('t', 'B'))],
  "A = 2-브로모사이클로펜탄온 · B = 2-사이클로펜텐온",
  ["LDA가 α-H를 떼어 엔올레이트를 한꺼번에 만든다 → Br₂ 한 번만 공격 → α-브로모 케톤.", "피리딘 + 가열 → Br 옆 β-H와 Br이 E2로 빠짐 → C=O와 콘쥬게이션된 엔온."],
  "통합 정답집 02 · 칠판2 22", 1),
P(22, ["모의"], "HVZ → 에탄올로 에스터", "HVZ · 아실 치환",
  "3-메틸뷰탄산을 1. PBr₃, Br₂ 2. CH₃CH₂OH로 처리한 생성물과 1단계 후의 중간체를 쓰시오. (4점)",
  [R(('m', 'CC(C)CC(=O)O', 65, 45), ('a', '1. PBr₃, Br₂', '2. EtOH'), Q_)],
  [R(('m', 'CC(C)CC(=O)O', 65, 45), ('a', 'PBr₃, Br₂', ''), ('m', 'CC(C)C(Br)C(=O)Br', 70, 50), ('a', 'EtOH', '−HBr'), ('m', 'CCOC(=O)C(Br)C(C)C', 80, 50))],
  "에틸 2-브로모-3-메틸뷰타노에이트 (중간체: 2-브로모-3-메틸뷰타노일 브로마이드)",
  ["PBr₃: –COOH → –COBr (엔올화 가능) → 엔올이 Br₂ 공격 → α-Br (CH₂였던 C2).", "EtOH가 –COBr C=O 공격 → 사면체 → Br⁻ 이탈 → 에틸 에스터."],
  "통합 정답집 07·08 · 칠판1 22②", 1),
P(22, ["모의", "시약"], "시약 a–c 채우기 — 말론산 에스터", "시약 채우기 · 말론산 에스터",
  "다음 반응 도식에서 빠진 시약 a, b, c를 쓰시오. (5점)",
  [R(('m', 'CCOC(=O)CC(=O)OCC', 85, 40), ('a', '<b class="blank">a</b>', ''), ('m', 'CCOC(=O)C(C)C(=O)OCC', 85, 45)), R(('a', '<b class="blank">b</b>', ''), ('m', 'CCOC(=O)C(C)(CC)C(=O)OCC', 95, 55), ('a', '<b class="blank">c</b>', ''), ('m', 'CCC(C)C(=O)O', 60, 45))],
  [R(('m', 'CCOC(=O)CC(=O)OCC', 85, 40), ('a', 'a: 1. NaOEt', '2. CH₃I'), ('m', 'CCOC(=O)C(C)C(=O)OCC', 85, 45)), R(('a', 'b: 1. NaOEt', '2. CH₃CH₂Br'), ('m', 'CCOC(=O)C(C)(CC)C(=O)OCC', 95, 55), ('a', 'c: H₃O⁺', '가열'), ('m', 'CCC(C)C(=O)O', 60, 45))],
  "a = 1. NaOEt 2. CH₃I · b = 1. NaOEt 2. CH₃CH₂Br · c = H₃O⁺, 가열",
  ["새로 붙은 기를 찾는다: a에서 α 탄소에 CH₃, b에서 에틸 → 각각 <b>NaOEt(엔올레이트) + 알킬 할라이드(S<sub>N</sub>2)</b>.", "에스터 두 개가 사라지고 COOH 하나만 남음 → <b>H₃O⁺, 가열</b> (가수분해 + 탈카복실화).", "NaOEt를 쓰는 이유: 에틸 에스터와 같은 알콕사이드라 에스터 교환이 일어나도 그대로."],
  "통합 정답집 11·12 · 과제 22-54 · 칠판2 22", 1),
P(23, ["모의"], "알돌 축합 (프로판알)", "알돌 · E1cB",
  "프로판알을 NaOH, 에탄올로 처리하고 가열했을 때 생기는 알돌 생성물과 최종 엔알을 쓰시오. (4점)",
  [R(('m', 'CCC=O', 45, 35), ('t', '× 2'), ('a', 'NaOH', 'Δ'), Q_)],
  [R(('m', 'CCC=O', 45, 35), ('t', '× 2'), ('a', 'NaOH', '알돌'), ('m', 'CCC(O)C(C)C=O', 70, 45), ('a', '−H₂O', 'E1cB'), ('m', 'CC/C=C(\\C)C=O', 65, 40), ('t', '2-메틸-2-펜텐알'))],
  "3-하이드록시-2-메틸펜탄알 → 2-메틸-2-펜텐알",
  ["엔올레이트(α 탄소 = CH₃가 붙은 C2)가 다른 프로판알 C=O 공격 → β-하이드록시 알데하이드.", "E1cB: α-H 제거 → 엔올레이트 → OH⁻ 이탈 → C=C가 CHO와 콘쥬게이션."],
  "통합 정답집 15·16·17 · 칠판2 23①", 1),
P(23, ["모의", "시약"], "합성 설계 — 2-벤질사이클로펜탄온", "시약 고르기 · 스토크/LDA",
  "사이클로펜탄온으로부터 2-벤질사이클로펜탄온을 만드는 방법을 시약과 중간체로 쓰시오. 스토크 엔아민 경로와 LDA 경로를 각각 쓰시오. (4점)",
  [R(('m', 'O=C1CCCC1', 45, 45), ('a', '?', ''), ('m', 'O=C1CCCC1Cc1ccccc1', 70, 50))],
  [R(('t', '스토크:'), ('m', 'O=C1CCCC1', 45, 45), ('a', '피롤리딘', 'H⁺, −H₂O'), ('m', 'C1=C(N2CCCC2)CCC1', 60, 50), ('a', '1. PhCH₂Br', '2. H₃O⁺'), ('m', 'O=C1CCCC1Cc1ccccc1', 70, 50)),
   R(('t', 'LDA:'), ('m', 'O=C1CCCC1', 45, 45), ('a', '1. LDA, THF', '−78 °C'), ('m', '[O-]C1=CCCC1', 50, 45), ('a', '2. PhCH₂Br', 'S<sub>N</sub>2'), ('m', 'O=C1CCCC1Cc1ccccc1', 70, 50))],
  "① 피롤리딘(H⁺) → PhCH₂Br → H₃O⁺ ② 1. LDA, THF, −78 °C 2. PhCH₂Br",
  ["새 결합 = 케톤 α 탄소 – 벤질 CH₂ → α 탄소를 친핵체로, 벤질 브로마이드를 친전자체(S<sub>N</sub>2)로.", "NaOEt를 쓰면 엔올레이트가 조금만 생겨 자기 알돌이 섞인다 → <b>엔아민</b>(중성 친핵체) 또는 <b>LDA</b>(100 % 엔올레이트).", "스토크는 마지막 H₃O⁺로 이미늄을 가수분해해 케톤 회복."],
  "통합 정답집 25 · 23-70(c) · 칠판2 23④", 1),
P(23, ["모의"], "로빈슨 고리 형성 (위랜드–미셔 케톤)", "마이클 + 분자 내 알돌",
  "2-메틸-1,3-사이클로헥세인다이온과 3-뷰텐-2-온을 염기로 처리하고 가열한 생성물은? 마이클 생성물도 쓰시오. (5점)",
  [R(('m', 'CC1C(=O)CCCC1=O', 55, 50), ('t', '+'), ('m', 'C=CC(C)=O', 45, 35), ('a', '염기', 'Δ'), Q_)],
  [R(('m', 'CC1C(=O)CCCC1=O', 55, 50), ('a', '① 마이클', ''), ('m', 'CC(=O)CCC1(C)C(=O)CCCC1=O', 85, 55), ('a', '② 분자 내 알돌', '③ −H₂O'), ('m', 'CC12CCC(=O)C=C1CCCC2=O', 70, 55))],
  "위랜드–미셔 케톤 (6-6 융합 엔온 다이온) · 마이클 생성물 2-메틸-2-(3-옥소뷰틸)-1,3-사이클로헥세인다이온",
  ["두 C=O 사이 탄소(CH₃ 붙은 C2) 엔올레이트 → MVK β 탄소 → 1,5-다이케톤.", "사슬 끝 CH₃ 엔올레이트 → 고리 C=O 공격 → 새 6원 고리 → E1cB 탈수 → 엔온."],
  "통합 정답집 27·28 · 칠판2 23⑤", 1),
P(24, ["모의"], "호프만 자리옮김", "NCO · −CO₂",
  "3-페닐프로판아마이드를 Br₂, NaOH, H₂O로 처리한 생성물과 핵심 중간체를 쓰시오. 탄소 수는 어떻게 변하는가? (4점)",
  [R(('m', 'NC(=O)CCc1ccccc1', 70, 40), ('a', 'Br₂, NaOH', 'H₂O'), Q_)],
  [R(('m', 'NC(=O)CCc1ccccc1', 70, 40), ('a', 'Br₂, NaOH', 'R 이동, −Br⁻'), ('m', 'O=C=NCCc1ccccc1', 75, 40), ('a', 'H₂O', '−CO₂'), ('m', 'NCCc1ccccc1', 60, 40), ('t', '2-페닐에틸아민'))],
  "2-페닐에틸아민 (+ CO₂) · 중간체 PhCH₂CH₂–N=C=O · 탄소 1개 감소 (C₉ → C₈)",
  ["N–H 떼기 → N–Br → N–H 떼기 → R(PhCH₂CH₂)이 C에서 N으로 이동하며 Br⁻ 이탈 → 아이소사이아네이트.", "물 → 카밤산 → CO₂ 빠짐 → 1차 아민. C=O 탄소가 CO₂로 사라진다."],
  "통합 정답집 35 · 칠판2 24 “NCO 기억”", 1),
P(24, ["모의", "시약"], "환원성 아미노화 — 출발물질과 시약 찾기", "역합성 · 이민",
  "N-벤질사이클로헥실아민을 환원성 아미노화로 만들 수 있는 출발물질과 시약을 두 가지 쓰시오. (4점)",
  [R(('m', 'C1CCC(NCc2ccccc2)CC1', 85, 45), ('t', '← ? + ?'))],
  [R(('t', '①'), ('m', 'O=C1CCCCC1', 45, 45), ('t', '+'), ('m', 'NCc1ccccc1', 55, 40), ('a', 'NaBH₄', '(이민 경유)'), ('m', 'C1CCC(NCc2ccccc2)CC1', 85, 45)),
   R(('t', '②'), ('m', 'O=Cc1ccccc1', 50, 40), ('t', '+'), ('m', 'NC1CCCCC1', 50, 40), ('a', 'NaBH₄', '(이민 경유)'), ('m', 'C1CCC(NCc2ccccc2)CC1', 85, 45))],
  "① 사이클로헥사논 + 벤질아민, NaBH₄ ② 벤즈알데하이드 + 사이클로헥실아민, NaBH₄",
  ["N에 붙은 C–N 결합 두 개를 각각 ‘C=O + H₂N–’로 되돌린다 (그 탄소에 H가 있어야 함).", "고리 쪽을 끊으면 사이클로헥사논 + 벤질아민, 벤질 쪽을 끊으면 벤즈알데하이드 + 사이클로헥실아민.", "C=O + 1차 아민 → 카비놀아민 → −H₂O → 이민 → NaBH₄로 C=N 환원 → 2차 아민."],
  "통합 정답집 32·33 · 칠판2 24", 1),
P(24, ["모의", "시약"], "시약 a–e 채우기 — 벤젠에서 벤질아민", "시약 채우기 · 산드마이어",
  "다음 도식에서 빠진 시약 a–e를 쓰시오. (5점)",
  [R(('m', 'c1ccccc1', 40, 40), ('a', '<b class="blank">a</b>', ''), ('m', 'O=[N+]([O-])c1ccccc1', 55, 40), ('a', '<b class="blank">b</b>', ''), ('m', 'Nc1ccccc1', 58, 40), ('a', '<b class="blank">c</b>', '')),
   R(('m', 'N#[N+]c1ccccc1', 55, 40), ('a', '<b class="blank">d</b>', ''), ('m', 'N#Cc1ccccc1', 55, 40), ('a', '<b class="blank">e</b>', ''), ('m', 'NCc1ccccc1', 50, 40))],
  [R(('m', 'c1ccccc1', 40, 40), ('a', 'a: HNO₃', 'H₂SO₄'), ('m', 'O=[N+]([O-])c1ccccc1', 55, 40), ('a', 'b: H₂, Pd/C', '(또는 SnCl₂, H₃O⁺)'), ('m', 'Nc1ccccc1', 58, 40), ('a', 'c: NaNO₂, HCl', '0–5 °C')),
   R(('m', 'N#[N+]c1ccccc1', 55, 40), ('a', 'd: CuCN', '−N₂'), ('m', 'N#Cc1ccccc1', 55, 40), ('a', 'e: 1. LiAlH₄', '2. H₂O'), ('m', 'NCc1ccccc1', 50, 40))],
  "a HNO₃, H₂SO₄ · b H₂, Pd/C (또는 SnCl₂, H₃O⁺ → NaOH) · c NaNO₂, HCl (0–5 °C) · d CuCN · e 1. LiAlH₄ 2. H₂O",
  ["벤젠에 –NH₂를 직접 붙일 수 없다 → <b>나이트로화 → 환원</b>.", "–NH₂ → 다른 기: <b>다이아조화(NaNO₂/산, 저온) → Cu 시약</b> (CN은 CuCN, 산드마이어).", "–CN → –CH₂NH₂: LiAlH₄ (H⁻ 두 번) → 물 처리. NaNO₂(아질산염)이지 NaNO₃가 아님."],
  "통합 정답집 31·37 · 과제 24-63 · 칠판1·2 24", 1),
P(25, ["모의"], "의자형 → 피셔 · 이름 · α/β (D-알로스)", "의자형 읽기 · 아노머",
  "다음 의자형 피라노스를 하스 투영과 피셔 투영(열린 사슬)으로 바꾸고, D/L · 이름 · α/β를 쓰시오. (힌트: 포도당과 C3만 다르다) (4점)",
  [ROW(CHR(('OH', ''), ('', 'OH'), ('', 'OH'), ('', 'OH')))],
  [ROW(CHR(('OH', ''), ('', 'OH'), ('', 'OH'), ('', 'OH'), cap="C3–OH만 액시얼(아래)"), ('a', '위/아래 읽기', ''), HW(('OH', ''), ('', 'OH'), ('', 'OH'), ('', 'OH'), cap="β-D-알로피라노스")),
   ROW(('a', '고리 열기', '아래 → 오른쪽'), FP(ALO, hl=(3,), cap="D-알로스 (C2–C5 OH 모두 오른쪽)"))],
  "β-D-알로피라노스 → 피셔: C2·C3·C4·C5 OH 모두 오른쪽 = D-알로스 · C1 OH 위(CH₂OH와 같은 쪽) = β",
  ["의자형 위/아래: 액시얼은 수직선, 에쿼토리얼은 살짝 기운 쪽. C2·C4 OH 에쿼토리얼(아래로 기움), <b>C3 OH 액시얼 아래</b>, C1 OH 에쿼토리얼(위로 기움), CH₂OH 위.", "하스 <b>아래 = 피셔 오른쪽</b>: C2·C3·C4 모두 아래 → 모두 오른쪽. CH₂OH 위 → C5 OH 오른쪽 = D.", "C1 OH가 CH₂OH와 같은 쪽(위) → β. 포도당(β = 전부 에쿼토리얼)과 C3만 반대 → 알로스."],
  "통합 정답집 40·44 · 칠판2 25", 1),
P(25, ["모의"], "D/L 판정과 L 당의 하스", "D/L · 거울상",
  "다음 피셔 투영의 당이 D인지 L인지 판정하고 이름을 쓰시오. 이 당의 β-피라노스를 하스 투영으로 그리시오. (4점)",
  [ROW(FP(mirror(GLU), cap="?"))],
  [ROW(FP(mirror(GLU), hl=(3,), cap="L-포도당 (C5 OH 왼쪽)"), ('a', '고리 닫기', ''), HW(('', 'OH'), ('OH', ''), ('', 'OH'), ('OH', ''), ('', 'CH₂OH'), cap="β-L-글루코피라노스"))],
  "L-포도당 (D-포도당의 거울상) · β-L: CH₂OH 아래, C1 OH 아래(CH₂OH와 같은 쪽)",
  ["맨 아래 카이랄 탄소(C5) OH 왼쪽 → <b>L</b>. 나머지도 D-포도당과 전부 반대 → L-포도당.", "하스: 왼쪽 OH → 위 (C2·C4 위, C3 아래), L 당은 CH₂OH 아래.", "β = C1 OH가 CH₂OH와 같은 쪽 → 아래."],
  "통합 정답집 41·45 · 25장 기초 ⑥", 1),
]

EX = """
.ex .body{grid-template-columns:1fr}
.ex .card.q{flex-direction:row;gap:16px}
.ex .qcol{flex:1.05;display:flex;flex-direction:column;min-width:0}
.ex .wcol{flex:1;border:2px dashed #d0c8f5;border-radius:12px;padding:10px 14px;color:#9775fa;font-size:14px;font-weight:600}
.pts{font-size:13px;font-weight:700;color:#868e96}
"""


def exam_page(i, p, total):
    return f'''<section class="page ex qpage" style="--c:{B.CHC[p["ch"]]};--cs:{B.CHS[p["ch"]]}"><div class="hd"><span class="ch">CH{p["ch"]}</span><span class="no">{i:02d}</span><h1>{p["title"]}</h1><span class="tag">{p["tags"]}</span></div>
<div class="body"><div class="card q"><div class="qcol"><span class="lb">문제 {i}</span><div class="qt">{p["q"]}</div><div class="zone"><div class="mz">{"".join(p["qr"])}</div></div></div><div class="wcol">✎ 답안 · 메커니즘</div></div></div>
<div class="ft"><span>약품유기화학 2 · 기말 모의고사 (11문제)</span><span>{i + 1} / {total}</span></div></section>'''


def main():
    n = len(M)
    total = 1 + n + 1 + n
    pts = [int(p["q"].split("(")[-1].split("점")[0]) for p in M]
    cover = f'''<section class="page cv"><span class="lt">약품유기화학 2 · CH22 – CH25 · 기말 모의고사</span>
<div class="top"><div><h1>기말 <em>모의고사</em></h1><div class="sb">실제 배분 그대로 22·23·24장 각 3문제 · 25장 2문제 · 총 {n}문제 · {sum(pts)}점 · 권장 시간 60분</div></div>
<div class="chips">{"".join(f'<div class="chip" style="background:{B.CHC[c]}"><b>{sum(1 for q in M if q["ch"] == c)}</b>{c}장</div>' for c in (22, 23, 24, 25))}</div></div>
<div class="grid"><div class="box"><h3>푸는 법</h3>① p.2–{n + 1} 시험지를 시간을 재고 풀기 (정답 쪽은 덮기)<br>② p.{n + 3}부터 정답·풀이로 채점<br>③ 틀린 문제는 🔗에 적힌 통합 정답집 문제로 복습<br><br>
<h3>출제 방침</h3>교수님 말씀 “똑같은 문제가 나온다는 건 아니고 예시” → 칠판에서 다룬 반응을 <b>출발물질만 바꿔</b> 새로 만든 문제예요. 생성물 쓰기 7문제 + <b>시약·출발물질 쓰기 4문제</b>(03 · 05 · 08 · 09, 과제 22-54 · 23-69 · 24-63 유형).<br><br><h3>시험</h3>12월 18일(금) 10:00 · 과기 2관</div>
<div class="box"><h3>문항</h3><table class="sumt"><tr><th>#</th><th>장</th><th>문제</th><th>배점</th></tr>{"".join(f'<tr><td class="n" style="color:{B.CHC[p["ch"]]}">{i:02d}</td><td>CH{p["ch"]}</td><td>{p["title"]}</td><td>{pts[i - 1]}</td></tr>' for i, p in enumerate(M, 1))}</table></div></div>
<div class="ft"><span>약품유기화학 2 · 기말 모의고사 (11문제)</span><span>1 / {total}</span></div></section>'''
    sep = f'''<section class="page cv" style="justify-content:center;align-items:center"><h1 style="font-size:60px">정답 · <em>풀이</em></h1><div class="sb">여기부터 채점하세요 · 문제마다 🔗 통합 정답집 연결</div>
<div class="ft"><span>약품유기화학 2 · 기말 모의고사 (11문제)</span><span>{n + 2} / {total}</span></div></section>'''
    exam = "".join(exam_page(i, p, total) for i, p in enumerate(M, 1))
    ans = "".join(B.page(i, p, total).replace(f'<span class="ft"', '<span class="ft"').replace(f'{i + 1} / {total}', f'{n + 2 + i} / {total}') for i, p in enumerate(M, 1))
    ans = ans.replace("기말 대비 칠판·유사·예상 문제 통합 정답집", "기말 모의고사 정답·풀이")
    open(os.path.join(D, "index.html"), "w").write(f'<!doctype html><html lang="ko"><head><meta charset="utf-8"><title>기말 모의고사</title><style>{B.CSS}{EX}</style></head><body>{cover}{exam}{sep}{ans}</body></html>')
    print("mock", n, "pages", total, "points", sum(pts))


if __name__ == "__main__":
    main()
