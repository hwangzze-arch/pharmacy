# 기말 마스터의 모든 예제 + 문제만 모은 「예제·문제 풀이」 (모의고사 해설과 같은 양식)
# - 개념 페이지의 ✍️ 예제(EX)는 사고의 흐름으로 새로 정리
# - 불포화도(DBE): 분자식 → 탄화수소 CₙHₘ으로 고쳐 (2n+2−m)÷2 / 구조식 → 고리 + 이중결합 + 삼중결합×2 눈으로 세기
# 실행: python3 final_book.py → final_book.html → render.js로 PDF
import os, re, sys, runpy, html as H
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
from xd import *
from struct_svg import nifedipine
from exam_util import subfix
import xd; xd.CIRC = "①②③④⑤⑥⑦⑧"

B = os.path.join(D, "..", "기말_마스터요약")
cwd = os.getcwd(); os.chdir(B); g = runpy.run_path("build.py"); os.chdir(cwd)
ENTRIES = g["ENTRIES"]

TOPIC.clear()
PART = [  # (master part 이름 앞부분, key, 표시 이름, 색)
    ("PART 1", "p1", "PART 1 · 원리·이온화 (Lecture 5)", "#c4571b"),
    ("PART 2", "p2", "PART 2 · 스펙트럼 해석 (Lecture 5)", "#12937a"),
    ("PART 3", "p3", "PART 3 · 질량분석관 (Lecture 5)", "#b83d78"),
    ("PART 4", "p4", "PART 4 · LC-MS·탠덤 MS (Lecture 5)", "#7a3fc4"),
    ("PART 5", "p5", "PART 5 · 크로마토그래피 기초 (Lecture 6)", "#2f6fc0"),
    ("PART 6", "p6", "PART 6 · GC (Lecture 7)", "#0b7f86"),
    ("PART 7", "p7", "PART 7 · HPLC (Lecture 8)", "#7048b8"),
]
SHORT = {"p1": "원리·이온화", "p2": "스펙트럼 해석", "p3": "질량분석관", "p4": "LC-MS·탠덤", "p5": "크로마토 기초", "p6": "GC", "p7": "HPLC"}
for pre, k, n, c in PART: TOPIC[k] = (SHORT[k], c)
def pkey(part): return next(k for pre, k, n, c in PART if part.startswith(pre))
def pname(part): return next(n for pre, k, n, c in PART if part.startswith(pre))

def ex(title, q, a, flow, one): return dict(title=title, q=q, a=a, flow=flow, one=one)

# ---- 개념 페이지 ✍️ 예제 → 사고의 흐름 ----
EX = {
"c-mass": [ex("니페디핀의 여러 가지 질량", "니페디핀 C₁₇H₁₈N₂O₆의 분자량은 346.33, 단일동위원소(정밀) 질량은 346.116486이다. M⁺•, [M+H]⁺, [M−H]⁻의 m/z를 구하고, MS 피크가 어느 질량 쪽에 나오는지 쓰시오. (양성자 1.007276, 전자 0.000549)",
 "M⁺• 346.115937 · [M+H]⁺ 347.123762 · [M−H]⁻ 345.109210 → 피크는 정밀질량 쪽",
 [("단서", "MS는 동위원소가 섞인 평균(분자량)이 아니라 한 분자 = 단일동위원소 질량을 잰다"),
  ("계산", "M⁺• = 346.116486 − 0.000549 = 346.115937 (전자 1개 빠짐)"),
  ("계산", "[M+H]⁺ = 346.116486 + 1.007276 = 347.123762 / [M−H]⁻ = 346.116486 − 1.007276 = 345.109210"),
  ("함정 체크", "분자량 346.33과 정밀질량 346.12는 0.2나 차이 → 분자량으로 계산하면 X")], "MS 피크 = 정밀질량 · [M+H]⁺엔 양성자(1.007276)")],
"c-ei": [ex("펜토바르비탈 EI 스펙트럼 읽기", "펜토바르비탈(명목질량 226)의 EI 스펙트럼에서 m/z 226은 거의 보이지 않고 기준 피크가 156, 그 옆에 141이 있다. 156과 141은 각각 무엇이 떨어진 것이고, 분자량을 확인하려면 어떻게 해야 하는가?",
 "156 = 226 − 70(C₅H₁₀) · 141 = 156 − 15(CH₃) → 분자이온이 약하므로 CI로 MH⁺ 227 확인",
 [("단서", "EI = 70 eV 하드 이온화 → 분자이온이 쉽게 깨진다"),
  ("계산", "226 − 156 = 70 → C₅H₁₀ 이탈 / 156 − 141 = 15 → CH₃"),
  ("함정 체크", "가장 오른쪽 큰 피크(197)를 분자이온으로 착각하기 쉬움"),
  ("결론", "분자량은 소프트 이온화(CI)로 → MH⁺ 227")], "EI에서 분자이온이 안 보이면 CI")],
"c-ci": [ex("펜토바르비탈 CI 스펙트럼 읽기", "펜토바르비탈(226)의 메테인 CI 스펙트럼에서 m/z 227, 255, 157이 보였다. 각 피크를 설명하시오.",
 "227 = MH⁺ · 255 = [M+C₂H₅]⁺ (226 + 29) · 157 = 227 − 70",
 [("단서", "CI = 시약 기체 이온(CH₅⁺, C₂H₅⁺)이 분석물에 양성자·알킬을 준다"),
  ("계산", "227 = 226 + 1 (MH⁺) · 255 = 226 + 29 (C₂H₅⁺ 부가) · 157 = 227 − 70 (EI의 156과 같은 C₅H₁₀ 이탈)"),
  ("함정 체크", "CI도 조각이 아예 없는 건 아님 — 덜 깨질 뿐")], "CI = MH⁺ + [M+29]⁺ · 조각은 적게")],
"c-rp": [ex("분해능으로 구별 가능한가", "RP = 10,000인 장비로 m/z 500.00과 500.03을 구별할 수 있는가? 구별하려면 RP가 얼마 이상이어야 하는가?",
 "구별 불가 (Δm 0.05 > 0.03) · 필요한 RP ≈ 16,700 이상",
 [("계산", "구별 가능한 Δm = m/RP = 500/10,000 = 0.05"),
  ("연결", "실제 차이 0.03 < 0.05 → 구별 불가"),
  ("계산", "필요 RP = 500/0.03 ≈ 16,700")], "Δm = m/RP · 필요 RP = m/차이")],
"c-hrms": [ex("고분해능이 필요한 경우", "(1) C₅H₈O⁺•(84.05696)와 C₆H₁₂⁺•(84.09335)를 구별할 최소 RP는? (2) m/z 31의 ³¹P⁺(30.974), ¹⁵N¹⁶O⁺(30.995), ¹⁴N¹⁶OH⁺(31.005)를 모두 가르려면?",
 "(1) ≈ 2,300 → 사중극자 불가, HRMS 필요 (2) ≈ 3,100 → RP 4,000이면 셋 다 분리",
 [("계산", "(1) Δm = 0.0364 → RP = 84/0.0364 ≈ 2,300"),
  ("연결", "사중극자 = 단위 분해능 → 같은 명목질량은 못 가름"),
  ("계산", "(2) 가장 가까운 두 개(30.995, 31.005) 차 ≈ 0.010 → RP ≈ 31/0.010 ≈ 3,100"),
  ("결론", "슬라이드의 m/Δm = 4,000이면 셋 다 분리 ✓")], "가장 가까운 두 개 기준으로 RP")],
"c-nrule": [ex("질소 규칙 확인", "펜토바르비탈 C₁₁H₁₈N₂O₃와 아세트아미노펜 C₈H₉NO₂에서 M, [M+H]⁺, 조각 이온의 홀짝을 질소 규칙으로 확인하시오. (아세트아미노펜 조각: [M+H]⁺ 152 → 110, [M−H]⁻ 150 → 107)",
 "펜토바르비탈 M 226(짝)·MH⁺ 227(홀) / 아세트아미노펜 M 151(홀)·152(짝)·110(짝전자)·107(홀전자)",
 [("단서", "M⁺•(홀전자): N 홀 ↔ 질량 홀 / [M±H]·짝전자 조각: 뒤집힘"),
  ("연결", "펜토바르비탈 N 2(짝) → M 226 짝 ✓, MH⁺ 227 홀 ✓"),
  ("연결", "아세트아미노펜 N 1(홀) → M 151 홀 ✓, [M+H]⁺ 152 짝 ✓, 110 짝 = 짝전자 ✓"),
  ("함정 체크", "107은 홀수 → 짝전자라면 짝수여야 하므로 라디칼 음이온(홀전자)")], "조각 m/z 홀짝으로 홀전자/짝전자 판별")],
"c-dbe": [
 ex("불포화도 — 탄화수소로 고쳐 풀기 ① 니페디핀", "니페디핀 C₁₇H₁₈N₂O₆의 불포화도(DBE)를 구하시오.",
 "10",
 [("단서", "분자식을 C와 H만 남은 탄화수소 CₙHₘ으로 먼저 고친다 → DBE = (최대 수소 2n+2 − m) ÷ 2"),
  ("연결", "① O·S는 그냥 지움: C₁₇H₁₈N₂O₆ → C₁₇H₁₈N₂", "O는 2가라 사슬 중간에 끼어도 H 수가 안 바뀜"),
  ("연결", "② 할로젠 없음 → 그대로"),
  ("연결", "③ N 1개 지울 때 H도 1개 같이 (NH 세트): N₂ 지우고 H 2개도 → C₁₇H₁₆", "N은 3가라 H를 하나 더 데려오니까 그 H까지 빼야 원래 탄화수소"),
  ("계산", "최대 H = 2 × 17 + 2 = 36 → 모자란 H = 36 − 16 = 20 → 20 ÷ 2 = 10"),
  ("결론", "구조로 확인: 고리 2 + C=C 5 + C=O 2 + N=O 1 = 10 ✓")], "O 지움 · NH 세트 지움 → C₁₇H₁₆ → (36 − 16)÷2 = 10"),
 ex("불포화도 — 탄화수소로 고쳐 풀기 ② 셀레콕시브", "셀레콕시브 C₁₇H₁₄F₃N₃O₂S의 불포화도(DBE)를 구하시오.",
 "11",
 [("연결", "① O·S 지움: C₁₇H₁₄F₃N₃O₂S → C₁₇H₁₄F₃N₃"),
  ("연결", "② 할로젠은 H로 바꿈: F₃ → H 3개 더함 → C₁₇H₁₇N₃", "F·Cl·Br·I는 1가 = H 자리 하나"),
  ("연결", "③ NH 세트 3개 지움: N₃와 H 3개 → C₁₇H₁₄"),
  ("계산", "최대 H = 36 → 36 − 14 = 22 → 22 ÷ 2 = 11"),
  ("함정 체크", "할로젠을 지우면 X(H로 바꿔 더해야) · N만 지우고 H를 안 지우면 X")], "할로젠 → H로 더하기 · N은 H와 세트로 빼기"),
 ex("불포화도 — 탄화수소로 고쳐 풀기 ③ 아세트아미노펜 · 클로로벤젠", "아세트아미노펜 C₈H₉NO₂와 클로로벤젠 C₆H₅Cl의 DBE를 각각 구하시오.",
 "아세트아미노펜 5 · 클로로벤젠 4",
 [("연결", "아세트아미노펜: O 지움 C₈H₉N → NH 세트 지움 C₈H₈"),
  ("계산", "최대 H = 18 → 18 − 8 = 10 → ÷2 = 5 (벤젠 4 + C=O 1 ✓)"),
  ("연결", "클로로벤젠: Cl → H로 바꿈 → C₆H₆"),
  ("계산", "최대 H = 14 → 14 − 6 = 8 → ÷2 = 4 (벤젠 고리 4 ✓)")], "CₙHₘ → (2n+2−m)÷2"),
 ex("불포화도 — 구조식만 보고 눈으로 세기 (니페디핀)", f"아래는 니페디핀의 구조식이다. <b>분자식을 쓰지 말고 구조식만 보고</b> DBE를 구하시오.{nifedipine(0.7)}",
 "10 (벤젠 4 + 고리 1 + 이중결합 5)",
 [("단서", "구조식을 주면 공식 불필요 → DBE = 고리 개수 + 이중결합 개수 + 삼중결합 개수 × 2 (C·H 개수는 셀 필요 없음)"),
  ("계산", "벤젠 고리 1개 = 무조건 4 (고리 1 + 이중결합 3) → 4", "벤젠은 통째로 4"),
  ("계산", "가운데 1,4-다이하이드로피리딘 고리 = 단일 고리 1 → 1"),
  ("계산", "그 고리 안의 C=C 2개 → 2", "‘다이하이드로’라 C=C가 2개만 남음 (위 탄소는 H 붙은 sp³, 아래는 N–H)"),
  ("계산", "에스터 C=O 2개 → 2 · 나이트로기 N=O 1개 → 1", "나이트로 N⁺(=O)O⁻는 이중결합 1개만. C–O, N–H, O–CH₃ 같은 단일결합은 0"),
  ("결론", "4 + 1 + 2 + 2 + 1 = 10 (분자식으로 푼 답 10과 같음 ✓)")],
 "벤젠 = 4 · 고리 = 1 · 이중결합 = 1 · 삼중결합 = 2 → 손가락으로 더하기")],
"c-iso2": [ex("Br·Cl 동위원소 패턴 계산", "(1) 1-브로모뷰테인 C₄H₉Br(M 136)의 M+1, M+2 세기(%)는? (2) Br₂Cl를 가진 이온의 M+2, M+4, M+6은? (Br X+2 = 97.3n, X+4 = 47.3n(n−1) · Cl X+2 = 32.0n · C의 M+2 = 0.0058n(n−1))",
 "(1) M+1 4.4 % · M+2 97.4 % (2) M+2 226.6 · M+4 156.9 · M+6 30.3",
 [("계산", "(1) M+1 = 1.08 × 4 + 0.012 × 9 = 4.4 %"),
  ("계산", "M+2 = 0.0058 × 4 × 3 + 97.3 × 1 = 97.4 % → 136과 138이 거의 같은 높이(1 : 1)"),
  ("계산", "(2) M+2 = 97.3 × 2 + 32 = 226.6"),
  ("계산", "M+4 = 47.3 × 2 × 1 + 2 × 0.973 × 0.32 × 100 = 94.6 + 62.3 = 156.9 · M+6 = 0.973² × 0.32 × 100 = 30.3"),
  ("함정 체크", "M+4엔 Br₂끼리 + (Br 하나 × Cl 하나) 두 경우를 모두 더한다")], "Br 1 : 1 · Cl 3 : 1 · 여러 개면 경우의 수 더하기")],
"c-ri": [ex("Kovats 머무름 지수", "t_m = 2.00 min, 헥세인(C₆) 6.50 min, 미지 물질 8.25 min, 헵테인(C₇) 11.50 min이다. 미지 물질의 머무름 지수 I는?",
 "I = 644",
 [("계산", "t′_r = t_r − t_m → 4.50, 6.25, 9.50"),
  ("계산", "x = 6 + (log 6.25 − log 4.50)/(log 9.50 − log 4.50) = 6 + (0.796 − 0.653)/(0.978 − 0.653) = 6 + 0.44 = 6.44"),
  ("결론", "I = 100 × 6.44 = 644 (가상 탄소수 6.44)"),
  ("함정 체크", "t_m을 안 빼거나 log 없이 직선 보간하면 X")], "t′_r의 log로 보간 · I = 100 × 가상 탄소수")],
}

TRAP = ("✗", "함정", "잊", "빼먹", "주의", "반대", "아니", "→ X", "바꿔치기", "틀림", " X ", "X —")
LBL_CALC = re.compile(r"(=\s*[−\d(]|[\d)]\s*[×÷/]\s*[\d(]|\d\s*[−+]\s*\d)")
DBE_FIX = {  # q-nrule의 DBE 풀이 → 탄화수소 방법
    "DBE:": ("<b>DBE</b> — 탄화수소로 고쳐 풀기: 아세트아미노펜 C₈H₉NO₂ → O 지움 C₈H₉N → NH 세트 지움 C₈H₈ → (18 − 8) ÷ 2 = <b>5</b> / 니페디핀 C₁₇H₁₈N₂O₆ → O 지움 C₁₇H₁₈N₂ → NH 세트 2개 지움 C₁₇H₁₆ → (36 − 16) ÷ 2 = <b>10</b>",
             "O·S는 지우고, 할로젠은 H로 바꾸고, N은 H와 세트로 지운 뒤 (2n+2−m)÷2"),
}

def conv_steps(steps, has_opts=True):
    fl = []
    for i, s in enumerate(steps):
        main = s[0]; why = s[1] if len(s) > 1 else ""
        for k, (m2, w2) in DBE_FIX.items():
            if re.sub("<[^>]+>", "", main).startswith(k): main, why = m2, w2
        t = re.sub("<[^>]+>", "", main).strip()
        if has_opts and re.match(r"^[①②③④⑤⑥⑦⑧]", t): lab = "보기"
        elif any(k in t for k in TRAP): lab = "함정 체크"
        elif LBL_CALC.search(t): lab = "계산"
        elif i == 0: lab = "단서"
        elif i == len(steps) - 1 and len(steps) > 2: lab = "결론"
        else: lab = "연결"
        fl.append((lab, main, why))
    return fl

def split_opts(q):
    """보기 목록을 제자리에서 모의고사 양식 보기로 바꿈 (뒤에 (2) 소문항이 있어도 순서 유지)"""
    found = [False]
    def conv(m):
        found[0] = True
        opts = [re.sub(r"^\s*[①②③④⑤⑥⑦⑧]\s*", "", x).strip() for x in re.findall(r"<li>(.*?)</li>", m.group(1), re.S)]
        return opts_html(opts)
    q = re.sub(r'<[uo]l class="opts">(.*?)</[uo]l>', conv, q, flags=re.S)
    return q, found[0]

def clean(s):  # 마스터 전용 참조 표시 제거
    s = re.sub(r"\s*\(\{REF:[^}]+\}\)", "", s)
    return re.sub(r"\{REF:[^}]+\}", "", s)

QFIX = {  # 이 모음만 봐도 풀 수 있게 조건 보충
    "q-pento": ("(1) 펜토바르비탈 표준품", "(1) [식] 펜토바르비탈나트륨(mg) = 표준품(mg) × Q<sub>T</sub>/Q<sub>S</sub> × 1.097 (1.097 = 나트륨염 248.25 / 자유산 226.27)<br>펜토바르비탈 표준품"),
}

items = []
for e in ENTRIES:
    if e["t"] == "c" and e.get("id") in EX:
        for x in EX[e["id"]]:
            items.append(dict(part=pname(e["part"]), t=pkey(e["part"]), src="예제", title=x["title"], q=x["q"], opts=None,
                              a=x["a"], flow=x["flow"], one=x["one"], ex=True))
    if e["t"] == "q":
        q0 = clean(e["q"])
        if e["id"] in QFIX: q0 = q0.replace(*QFIX[e["id"]], 1)
        q, has_opts = split_opts(q0); opts = None
        items.append(dict(part=pname(e["part"]), t=pkey(e["part"]), src=re.sub("<[^>]+>", "", e.get("src", "")).strip(),
                          title=e["title"], q=q, opts=opts, a=clean(e["a"]), flow=[(l, clean(m), clean(w)) for l, m, w in conv_steps(e.get("steps", []), has_opts)],
                          one=clean(e["one"]), ex=False))

def chip_src(it):
    s = it["src"]
    if it["ex"]: return '<span class="chip" style="color:#7048b8;border-color:#7048b8">예제</span>'
    col = "#c4571b" if "족보" in s else "#1f6fb8" if "녹음" in s else "#127a76"
    lab = "족보" if "족보" in s else "녹음 강조" if "녹음" in s else "문제"
    return f'<span class="chip" style="color:{col};border-color:{col}">{lab}</span>'

rows = []
for i, it in enumerate(items, 1):
    it["num"] = i
    rows.append(prob_row(it, "문제", chip_src(it)))

nex = sum(1 for i in items if i["ex"])
legend = "".join(f'<span style="color:{c}">{n}</span>' for n, c in TOPIC.values())
intro = f'''<div data-kind="정리" data-title="의약품분석학 II 기말 — 마스터 예제·문제 모음" data-meta="Lecture 5–8 · 예제 {nex} + 문제 {len(items)-nex} = {len(items)}개 · 사고의 흐름 풀이" data-mode="raw">
<div class="legend">{legend}</div>
<div class="bar" style="background:#1f6fb8"><span class="lb">📖 쓰는 법</span>왼쪽 문제를 ‘내 풀이’ 칸에 먼저 풀고 → 오른쪽 정답·사고의 흐름 확인. 순서는 마스터와 같음(PART 1 → 7, 개념 예제 → 그 개념 문제).</div>
<div class="bar" style="background:#12937a"><span class="lb">🧮 불포화도(DBE) 두 가지 방법</span><b>분자식을 줄 때</b> → C와 H만 남은 탄화수소 CₙHₘ으로 고친 뒤 (2n + 2 − m) ÷ 2 · O·S는 지움 · F·Cl·Br·I는 H로 바꿔 더함 · N·P는 1개 지울 때 H도 1개 같이 지움(NH 세트)<br><b>구조식을 줄 때</b> → 공식 없이 눈으로: 고리 개수 + 이중결합 개수 + 삼중결합 × 2 · 벤젠 고리 = 무조건 4 · 단일 고리 = 1 · C=C·C=O·C=N(·N=O) = 1 · C≡C·C≡N = 2</div>
<div class="bar" style="background:#b42318"><span class="lb">⚠️ 칩 보는 법</span>예제 = 마스터 개념 페이지의 예제 · 족보 = 작년 기출 주제 · 녹음 강조 = 교수님이 수업에서 강조 · 다답형은 보기마다 O/X 따로 판단</div></div>'''

TCSS = "<style>table.t{border-collapse:collapse;width:100%;margin:3px 0 6px 0;font-size:.93em;background:#fff}table.t th{background:#eef0f8;color:#2f3a8f;font-weight:700;text-align:left}table.t th,table.t td{border:1px solid #dcdfe8;padding:2px 6px;vertical-align:top;word-break:keep-all;overflow-wrap:break-word}</style>"
stage = TCSS + intro + f'<div data-kind="문제" data-mode="rows" data-per="3">{"".join(rows)}</div>'
DOC = "의약품분석학 II 기말 · 마스터 예제·문제 풀이"
stage = subfix(stage)
open(os.path.join(D, "final_book.html"), "w").write(document(DOC, stage))
print("items", len(items), "examples", nex)
