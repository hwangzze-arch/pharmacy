# -*- coding: utf-8 -*-
"""기말 모의고사 11문제 (22·23·24장 각 3, 25장 2) — 통합본과 겹치지 않는 '같은 반응, 다른 분자'. 앞: 시험지 / 뒤: 정답·풀이."""
import os
from data import P, R, Q_, ROW, FP, HW, GLU, MAN, mirror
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
  "통합본 02 · 칠판2 22", 1),
P(22, ["모의"], "HVZ → 에탄올로 에스터", "HVZ · 아실 치환",
  "3-메틸뷰탄산을 1. PBr₃, Br₂ 2. CH₃CH₂OH로 처리한 생성물과 1단계 후의 중간체를 쓰시오. (4점)",
  [R(('m', 'CC(C)CC(=O)O', 65, 45), ('a', '1. PBr₃, Br₂', '2. EtOH'), Q_)],
  [R(('m', 'CC(C)CC(=O)O', 65, 45), ('a', 'PBr₃, Br₂', ''), ('m', 'CC(C)C(Br)C(=O)Br', 70, 50), ('a', 'EtOH', '−HBr'), ('m', 'CCOC(=O)C(Br)C(C)C', 80, 50))],
  "에틸 2-브로모-3-메틸뷰타노에이트 (중간체: 2-브로모-3-메틸뷰타노일 브로마이드)",
  ["PBr₃: –COOH → –COBr (엔올화 가능) → 엔올이 Br₂ 공격 → α-Br (CH₂였던 C2).", "EtOH가 –COBr C=O 공격 → 사면체 → Br⁻ 이탈 → 에틸 에스터."],
  "통합본 07·08 · 칠판1 22②", 1),
P(22, ["모의"], "말론산 에스터 — 두 번 알킬화", "말론산 에스터 · −CO₂",
  "말론산 다이에틸을 1. NaOEt 2. CH₃I 3. NaOEt 4. CH₃CH₂Br 5. H₃O⁺, 가열 순서로 처리한 최종 생성물은? (4점)",
  [R(('m', 'CCOC(=O)CC(=O)OCC', 90, 40), ('a', '1. NaOEt 2. CH₃I', '3. NaOEt 4. EtBr'), ('a', '5. H₃O⁺', 'Δ'), Q_)],
  [R(('m', 'CCOC(=O)CC(=O)OCC', 90, 40), ('a', 'CH₃I', 'EtBr'), ('m', 'CCOC(=O)C(C)(CC)C(=O)OCC', 95, 55), ('a', 'H₃O⁺, Δ', '−CO₂'), ('m', 'CCC(C)C(=O)O', 60, 45), ('t', '2-메틸뷰탄산'))],
  "2-메틸뷰탄산 CH₃CH₂CH(CH₃)COOH",
  ["말론산 α-H 2개 → 알킬화 두 번 가능 (CH₃, 에틸).", "가수분해 → 다이카복실산 → 가열로 CO₂ 하나 → α 탄소에 CH₃와 에틸이 붙은 카복실산."],
  "통합본 11·12 · 칠판2 22", 1),
P(23, ["모의"], "알돌 축합 (프로판알)", "알돌 · E1cB",
  "프로판알을 NaOH, 에탄올로 처리하고 가열했을 때 생기는 알돌 생성물과 최종 엔알을 쓰시오. (4점)",
  [R(('m', 'CCC=O', 45, 35), ('t', '× 2'), ('a', 'NaOH', 'Δ'), Q_)],
  [R(('m', 'CCC=O', 45, 35), ('t', '× 2'), ('a', 'NaOH', '알돌'), ('m', 'CCC(O)C(C)C=O', 70, 45), ('a', '−H₂O', 'E1cB'), ('m', 'CC/C=C(\\C)C=O', 65, 40), ('t', '2-메틸-2-펜텐알'))],
  "3-하이드록시-2-메틸펜탄알 → 2-메틸-2-펜텐알",
  ["엔올레이트(α 탄소 = CH₃가 붙은 C2)가 다른 프로판알 C=O 공격 → β-하이드록시 알데하이드.", "E1cB: α-H 제거 → 엔올레이트 → OH⁻ 이탈 → C=C가 CHO와 콘쥬게이션."],
  "통합본 15·16·17 · 칠판2 23①", 1),
P(23, ["모의"], "스토크 엔아민 알킬화", "엔아민 · S_N2",
  "사이클로펜탄온과 피롤리딘(H⁺ 촉매)으로 엔아민을 만든 뒤 벤질 브로마이드와 반응시키고 H₃O⁺로 처리한 생성물은? 엔아민 구조도 쓰시오. (4점)",
  [R(('m', 'O=C1CCCC1', 45, 45), ('t', '+'), ('m', 'C1CCNC1', 40, 35), ('a', 'H⁺', '−H₂O'), Q_, ('a', '1. PhCH₂Br', '2. H₃O⁺'), Q_)],
  [R(('m', 'O=C1CCCC1', 45, 45), ('a', '피롤리딘', 'H⁺'), ('m', 'C1=C(N2CCCC2)CCC1', 60, 50), ('a', 'PhCH₂Br', 'S<sub>N</sub>2'), ('m', 'C(c1ccccc1)C1CCCC1=[N+]1CCCC1', 85, 55), ('a', 'H₃O⁺', ''), ('m', 'O=C1CCCC1Cc1ccccc1', 70, 50))],
  "2-벤질사이클로펜탄온 (+ 피롤리딘 회수)",
  ["2차 아민 + 케톤 → 이미늄 → α-H 제거 → 엔아민 (중성 탄소 친핵체).", "엔아민 C=C가 벤질 브로마이드를 S<sub>N</sub>2 → 이미늄 → 가수분해로 케톤 회복."],
  "통합본 23·24 · 칠판2 23④", 1),
P(23, ["모의"], "로빈슨 고리 형성 (위랜드–미셔 케톤)", "마이클 + 분자 내 알돌",
  "2-메틸-1,3-사이클로헥세인다이온과 3-뷰텐-2-온을 염기로 처리하고 가열한 생성물은? 마이클 생성물도 쓰시오. (5점)",
  [R(('m', 'CC1C(=O)CCCC1=O', 55, 50), ('t', '+'), ('m', 'C=CC(C)=O', 45, 35), ('a', '염기', 'Δ'), Q_)],
  [R(('m', 'CC1C(=O)CCCC1=O', 55, 50), ('a', '① 마이클', ''), ('m', 'CC(=O)CCC1(C)C(=O)CCCC1=O', 85, 55), ('a', '② 분자 내 알돌', '③ −H₂O'), ('m', 'CC12CCC(=O)C=C1CCCC2=O', 70, 55))],
  "위랜드–미셔 케톤 (6-6 융합 엔온 다이온) · 마이클 생성물 2-메틸-2-(3-옥소뷰틸)-1,3-사이클로헥세인다이온",
  ["두 C=O 사이 탄소(CH₃ 붙은 C2) 엔올레이트 → MVK β 탄소 → 1,5-다이케톤.", "사슬 끝 CH₃ 엔올레이트 → 고리 C=O 공격 → 새 6원 고리 → E1cB 탈수 → 엔온."],
  "통합본 25·26 · 칠판2 23⑤", 1),
P(24, ["모의"], "호프만 자리옮김", "NCO · −CO₂",
  "3-페닐프로판아마이드를 Br₂, NaOH, H₂O로 처리한 생성물과 핵심 중간체를 쓰시오. 탄소 수는 어떻게 변하는가? (4점)",
  [R(('m', 'NC(=O)CCc1ccccc1', 70, 40), ('a', 'Br₂, NaOH', 'H₂O'), Q_)],
  [R(('m', 'NC(=O)CCc1ccccc1', 70, 40), ('a', 'Br₂, NaOH', 'R 이동, −Br⁻'), ('m', 'O=C=NCCc1ccccc1', 75, 40), ('a', 'H₂O', '−CO₂'), ('m', 'NCCc1ccccc1', 60, 40), ('t', '2-페닐에틸아민'))],
  "2-페닐에틸아민 (+ CO₂) · 중간체 PhCH₂CH₂–N=C=O · 탄소 1개 감소 (C₉ → C₈)",
  ["N–H 떼기 → N–Br → N–H 떼기 → R(PhCH₂CH₂)이 C에서 N으로 이동하며 Br⁻ 이탈 → 아이소사이아네이트.", "물 → 카밤산 → CO₂ 빠짐 → 1차 아민. C=O 탄소가 CO₂로 사라진다."],
  "통합본 33 · 칠판2 24 “NCO 기억”", 1),
P(24, ["모의"], "환원성 아미노화", "이민 → NaBH₄",
  "사이클로헥사논과 벤질아민을 산 촉매로 반응시킨 뒤 NaBH₄로 처리한 생성물과 중간체를 쓰시오. (4점)",
  [R(('m', 'O=C1CCCCC1', 45, 45), ('t', '+'), ('m', 'NCc1ccccc1', 55, 40), ('a', '1. H⁺, −H₂O', '2. NaBH₄'), Q_)],
  [R(('m', 'O=C1CCCCC1', 45, 45), ('t', '+'), ('m', 'NCc1ccccc1', 55, 40), ('a', '', '−H₂O'), ('m', 'C1CCC(=NCc2ccccc2)CC1', 85, 45), ('t', '이민'), ('a', 'NaBH₄', ''), ('m', 'C1CCC(NCc2ccccc2)CC1', 85, 45))],
  "N-벤질사이클로헥실아민 (2차 아민) · 중간체 이민",
  ["1차 아민 N이 C=O 첨가 → 카비놀아민 → −H₂O → 이민(C=N).", "NaBH₄의 H⁻가 C=N 탄소에 → 2차 아민."],
  "통합본 30·31 · 칠판2 24", 1),
P(24, ["모의"], "산드마이어 → 니트릴 환원", "다이아조늄 · CuCN · LiAlH₄",
  "p-클로로아닐린을 1. NaNO₂, HCl (0–5 °C) 2. CuCN 3. LiAlH₄ 후 H₂O로 처리했다. 각 단계 생성물을 쓰시오. (5점)",
  [R(('m', 'Nc1ccc(Cl)cc1', 55, 40), ('a', '1. NaNO₂, HCl', '0–5 °C'), Q_, ('a', '2. CuCN', ''), Q_, ('a', '3. LiAlH₄', 'H₂O'), Q_)],
  [R(('m', 'Nc1ccc(Cl)cc1', 55, 40), ('a', 'NaNO₂, HCl', '0–5 °C'), ('m', 'N#[N+]c1ccc(Cl)cc1', 65, 40), ('a', 'CuCN', '−N₂'), ('m', 'N#Cc1ccc(Cl)cc1', 65, 40), ('a', 'LiAlH₄', 'H₂O'), ('m', 'NCc1ccc(Cl)cc1', 65, 40))],
  "p-클로로벤젠다이아조늄 → p-클로로벤조나이트릴 → p-클로로벤질아민",
  ["NaNO₂ + 산 → NO⁺ → 아닐린 N 공격 → Ar–N₂⁺ (저온에서만 안정).", "CuCN: N₂가 떠난 자리에 CN (산드마이어). Cl은 그대로.", "LiAlH₄: C≡N에 H⁻ 두 번 → –CH₂NH₂ (탄소 +1)."],
  "통합본 29·35 · 칠판1·2 24", 1),
P(25, ["모의"], "피셔 → 하스 (D-알로스)", "오른쪽 아래 · 아노머",
  "D-알로스(피셔 투영에서 C2–C5의 OH가 모두 오른쪽)를 하스 투영으로 그리고, α와 β 아노머를 구분해 그리시오. (4점)",
  [ROW(FP(ALO, cap="D-알로스"), ('a', '?', ''), ('t', '하스 (α · β)'))],
  [ROW(FP(ALO, hl=(3,), cap="D-알로스 (C5 OH 오른쪽 = D)"), ('a', '고리 닫기', 'C5–O → C1')), ROW(HW(('', 'OH'), ('', 'OH'), ('', 'OH'), ('', 'OH'), cap="α-D-알로피라노스"), HW(('OH', ''), ('', 'OH'), ('', 'OH'), ('', 'OH'), cap="β-D-알로피라노스"))],
  "C2·C3·C4 OH 모두 아래, CH₂OH 위 · α = C1 OH 아래, β = C1 OH 위",
  ["피셔 <b>오른쪽 OH → 하스 아래</b>: 알로스는 전부 오른쪽 → C2·C3·C4 모두 아래.", "C5 OH 오른쪽 = D → CH₂OH는 위.", "C1(아노머): CH₂OH와 반대(아래) α, 같은 쪽(위) β."],
  "통합본 38·39 · 칠판2 25", 1),
P(25, ["모의"], "D/L 판정과 L 당의 하스", "D/L · 거울상",
  "다음 피셔 투영의 당이 D인지 L인지 판정하고 이름을 쓰시오. 이 당의 β-피라노스를 하스 투영으로 그리시오. (4점)",
  [ROW(FP(mirror(GLU), cap="?"))],
  [ROW(FP(mirror(GLU), hl=(3,), cap="L-포도당 (C5 OH 왼쪽)"), ('a', '고리 닫기', ''), HW(('', 'OH'), ('OH', ''), ('', 'OH'), ('OH', ''), ('', 'CH₂OH'), cap="β-L-글루코피라노스"))],
  "L-포도당 (D-포도당의 거울상) · β-L: CH₂OH 아래, C1 OH 아래(CH₂OH와 같은 쪽)",
  ["맨 아래 카이랄 탄소(C5) OH 왼쪽 → <b>L</b>. 나머지도 D-포도당과 전부 반대 → L-포도당.", "하스: 왼쪽 OH → 위 (C2·C4 위, C3 아래), L 당은 CH₂OH 아래.", "β = C1 OH가 CH₂OH와 같은 쪽 → 아래."],
  "통합본 39·43 · 25장 기초 ⑥", 1),
]

EX = """
.ex .body{grid-template-columns:1fr}
.ex .card.q{flex-direction:row;gap:16px}
.ex .qcol{flex:1.05;display:flex;flex-direction:column;min-width:0}
.ex .wcol{flex:1;border:2px dashed #d0c8f5;border-radius:12px;padding:10px 14px;color:#9775fa;font-size:14px;font-weight:600}
.pts{font-size:13px;font-weight:700;color:#e8590c}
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
<div class="grid"><div class="box"><h3>푸는 법</h3>① p.2–{n + 1} 시험지를 시간을 재고 풀기 (정답 쪽은 덮기)<br>② p.{n + 3}부터 정답·풀이로 채점<br>③ 틀린 문제는 🔗에 적힌 통합본 문제로 복습<br><br>
<h3>출제 방침</h3>교수님 말씀 “똑같은 문제가 나온다는 건 아니고 예시” → 칠판에서 다룬 반응을 <b>출발물질만 바꿔</b> 새로 만든 문제예요. 통합본 44문제와 겹치지 않아요.<br><br><h3>시험</h3>12월 18일(금) 10:00 · 과기 2관</div>
<div class="box"><h3>문항</h3><table class="sumt"><tr><th>#</th><th>장</th><th>문제</th><th>배점</th></tr>{"".join(f'<tr><td class="n" style="color:{B.CHC[p["ch"]]}">{i:02d}</td><td>CH{p["ch"]}</td><td>{p["title"]}</td><td>{pts[i - 1]}</td></tr>' for i, p in enumerate(M, 1))}</table></div></div>
<div class="ft"><span>약품유기화학 2 · 기말 모의고사 (11문제)</span><span>1 / {total}</span></div></section>'''
    sep = f'''<section class="page cv" style="justify-content:center;align-items:center"><h1 style="font-size:60px">정답 · <em>풀이</em></h1><div class="sb">여기부터 채점하세요 · 문제마다 🔗 통합본 연결</div>
<div class="ft"><span>약품유기화학 2 · 기말 모의고사 (11문제)</span><span>{n + 2} / {total}</span></div></section>'''
    exam = "".join(exam_page(i, p, total) for i, p in enumerate(M, 1))
    ans = "".join(B.page(i, p, total).replace(f'<span class="ft"', '<span class="ft"').replace(f'{i + 1} / {total}', f'{n + 2 + i} / {total}') for i, p in enumerate(M, 1))
    ans = ans.replace("기말 대비 칠판·유사·예상 문제 통합 정답집", "기말 모의고사 정답·풀이")
    open(os.path.join(D, "index.html"), "w").write(f'<!doctype html><html lang="ko"><head><meta charset="utf-8"><title>기말 모의고사</title><style>{B.CSS}{EX}</style></head><body>{cover}{exam}{sep}{ans}</body></html>')
    print("mock", n, "pages", total, "points", sum(pts))


if __name__ == "__main__":
    main()
