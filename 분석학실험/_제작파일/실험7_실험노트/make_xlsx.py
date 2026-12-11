# -*- coding: utf-8 -*-
"""실험7 HPLC 결과 엑셀 — 측정값 = 파란 글자, 나머지 수식 (Ⅰ 1조, Ⅱ 합성 4조)"""
import sys
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, Border, Side, PatternFill

F = "Arial"
thin = Side(style="thin", color="999999")
box = Border(left=thin, right=thin, top=thin, bottom=thin)
hdr = PatternFill("solid", fgColor="EEF0F8")
inp, blk, bold = Font(name=F, color="0000FF"), Font(name=F), Font(name=F, bold=True)
mid = Alignment(horizontal="center", vertical="center", wrap_text=True)
wb = Workbook()


def sheet(name, widths):
    ws = wb.active if wb.active.title == "Sheet" else wb.create_sheet()
    ws.title = name
    for i, w in enumerate(widths):
        ws.column_dimensions[chr(65 + i)].width = w
    return ws


def put(ws, r, c, v, fmt=None, font=None, left=False):
    if isinstance(v, str) and v.startswith("=") is False and v.startswith("식"):
        pass
    cell = ws.cell(row=r, column=c, value=v)
    cell.border = box
    cell.alignment = Alignment(horizontal="left" if left else "center", vertical="center", wrap_text=True)
    cell.font = font or blk
    if fmt:
        cell.number_format = fmt
    return cell


def head(ws, r, cols):
    for j, h in enumerate(cols, 1):
        c = put(ws, r, j, h, font=bold); c.fill = hdr


def title(ws, r, t, size=12):
    ws.cell(row=r, column=1, value=t).font = Font(name=F, bold=True, size=size)


# ── 시스템적합성
ws = sheet("시스템적합성", (10, 9, 10, 9, 9, 10, 9, 12, 11))
title(ws, 1, "실험 7. HPLC — 시스템적합성 (표준액 20 μL 6회 반복)", 13)
ws["A2"] = "YL9100 Plus · ZORBAX Eclipse XDB-C18 (4.6 × 250 mm, 5 μm) · 254 nm · ACN:물:TFA = 50:50:0.1 · 1.2 mL/분 · 40 °C · 파란 글자 = 측정값"
ws["A2"].font = Font(name=F, italic=True, color="666666")
head(ws, 4, ("No.", "N t_R", "N Area", "N W½", "IS t_R", "IS Area", "IS W½", "면적비 N/IS", "분리도 Rs"))
SST = [(3.62, 970.37, 0.117, 5.43, 708.11, 0.150), (3.63, 953.55, 0.117, 5.43, 702.86, 0.150), (3.65, 978.60, 0.133, 5.48, 713.62, 0.167),
       (3.65, 990.44, 0.117, 5.47, 718.34, 0.150), (3.62, 960.02, 0.133, 5.42, 710.51, 0.150), (3.65, 969.87, 0.117, 5.47, 695.56, 0.133)]
FM = ("0.00", "0.00", "0.000", "0.00", "0.00", "0.000")
for i, row in enumerate(SST):
    r = 5 + i
    put(ws, r, 1, i + 1)
    for j, v in enumerate(row):
        put(ws, r, 2 + j, v, FM[j], inp)
    put(ws, r, 8, f"=C{r}/F{r}", "0.0000")
    put(ws, r, 9, f"=1.18*(E{r}-B{r})/(D{r}+G{r})", "0.00")
for k, (lab, fn, fm) in enumerate((("평균", "AVERAGE", "0.0000"), ("표준편차", "STDEV", "0.0000"))):
    r = 11 + k
    put(ws, r, 1, lab, font=bold)
    for c in range(2, 10):
        L = chr(64 + c)
        put(ws, r, c, f"={fn}({L}5:{L}10)", fm)
put(ws, 13, 1, "RSD (%)", font=bold)
for c in range(2, 10):
    L = chr(64 + c)
    put(ws, 13, c, f"={L}12/{L}11*100", "0.00")
head(ws, 15, ("항목", "", "기준", "", "결과", "", "판정", "", ""))
put(ws, 16, 1, "재현성 (면적비 RSD %)", left=True); put(ws, 16, 3, 1.5, "0.0", inp); put(ws, 16, 5, "=H13", "0.00")
put(ws, 16, 7, '=IF(E16<=C16,"적합","부적합")')
put(ws, 17, 1, "성능 (분리도 평균)", left=True); put(ws, 17, 3, 11.5, "0.0", inp); put(ws, 17, 5, "=I11", "0.00")
put(ws, 17, 7, '=IF(E17>=C17,"적합","부적합")')

# ── 1조 함량
ws = sheet("Ⅰ 1조 함량", (34, 12, 12, 12, 46))
title(ws, 1, "실험 7 Ⅰ. 나프록센나트륨 정 HPLC 내부표준법 — 1조", 13)
head(ws, 3, ("항목", "t_R (min)", "Area", "W½ (min)", "비고"))
D1 = [("표준액 나프록센", 3.63, 474.83, 0.100), ("표준액 부티로페논(IS)", 5.40, 793.19, 0.117),
      ("검액 나프록센", 3.62, 471.40, 0.100), ("검액 부티로페논(IS)", 5.38, 1350.40, 0.117)]
for i, (lab, t, a, w) in enumerate(D1):
    r = 4 + i
    put(ws, r, 1, lab, left=True); put(ws, r, 2, t, "0.00", inp); put(ws, r, 3, a, "0.00", inp); put(ws, r, 4, w, "0.000", inp); put(ws, r, 5, "LMS 데이터", left=True)
head(ws, 9, ("항목", "값", "", "단위", "계산"))
rows = [
    ("2정 질량 (실험 6)", 0.8941, "0.0000", "g", "측정값", True),
    ("평균 정중", "=B10/2", "0.00000", "g", "식: 2정 ÷ 2", False),
    ("가루 T (실험 6)", 0.4490, "0.0000", "g", "측정값", True),
    ("표준품 S (실험 6)", 0.2749, "0.0000", "g", "측정값, 순도 100% 가정", True),
    ("표시량", 275, "0", "mg/정", "제품 표시", True),
    ("Q_S", "=C4/C5", "0.0000", "", "식: 표준액 나프록센 ÷ IS", False),
    ("Q_T", "=C6/C7", "0.0000", "", "식: 검액 나프록센 ÷ IS", False),
    ("(A) T 중 나프록센나트륨", "=B13*1000*B16/B15", "0.00", "mg", "식: S(mg) × Q_T/Q_S", False),
    ("(B) T 중 표시량", "=B14*B12/B11", "0.00", "mg", "식: 275 × T/1정 무게", False),
    ("표시량에 대한 함량", "=ROUND(B17/B18*100,1)", "0.0", "%", "식: (A)/(B) × 100", False),
    ("판정 (90.0~110.0%)", '=IF(AND(B19>=90,B19<=110),"적합","부적합")', "@", "", "대한약전", False),
    ("참고: IS 면적비 검액/표준액", "=C7/C5", "0.00", "", "같으면 1 → 1조 검액에 IS가 더 들어감", False),
    ("참고: 나프록센 면적만 비교", "=ROUND(B13*1000*C6/C4/B18*100,1)", "0.0", "%", "IS 보정 없이", False),
    ("참고: 실험 6 UV (332 nm)", 92.1, "0.0", "%", "실험 6 결과", True),
]
for i, (lab, v, fm, u, note, isin) in enumerate(rows):
    r = 10 + i
    put(ws, r, 1, lab, left=True); put(ws, r, 2, v, fm, inp if isin else None); put(ws, r, 3, ""); put(ws, r, 4, u); put(ws, r, 5, note, left=True)
head(ws, 25, ("과제 (표준액 나프록센 피크)", "값", "", "단위", "계산"))
task = [("분리도 Rs", "=1.18*(B5-B4)/(D4+D5)", "0.00", "", "1.18(t_IS − t_N)/(W½N + W½IS)"),
        ("이론단수 N", "=5.54*(B4/D4)^2", "0", "plates/column", "5.54 (t_R/W½)²"),
        ("칼럼 길이 L", 250, "0", "mm", "측정 조건"),
        ("이론단 높이 H", "=B28/B27", "0.0000", "mm", "L / N")]
for i, (lab, v, fm, u, note) in enumerate(task):
    r = 26 + i
    put(ws, r, 1, lab, left=True); put(ws, r, 2, v, fm, inp if lab == "칼럼 길이 L" else None); put(ws, r, 3, ""); put(ws, r, 4, u); put(ws, r, 5, note, left=True)

# ── 아세트아미노펜
ws = sheet("Ⅱ 아세트아미노펜", (30, 12, 12, 12, 40))
title(ws, 1, "실험 7 Ⅱ. Acetaminophen 합성시료 순도 및 함량 — 합성 4조 (243 nm, MeOH:물:TFA = 5:95:0.1)", 13)
head(ws, 3, ("시료", "t_R (min)", "Area", "W½ (min)", "비고"))
for i, (lab, t, a, w, n) in enumerate((("표준액 (0.1 mg/mL)", 8.76, 6458.92, 0.247, "피크 1개"), ("합성 4조 검액 (0.1 mg/mL)", 8.31, 7155.74, 0.228, "피크 1개 (solvent front 제외)"))):
    r = 4 + i
    put(ws, r, 1, lab, left=True); put(ws, r, 2, t, "0.00", inp); put(ws, r, 3, a, "0.00", inp); put(ws, r, 4, w, "0.000", inp); put(ws, r, 5, n, left=True)
head(ws, 7, ("항목", "값", "", "단위", "계산"))
put(ws, 8, 1, "4조 모든 피크 면적 합 A_all", left=True); put(ws, 8, 2, "=C5", "0.00"); put(ws, 8, 3, ""); put(ws, 8, 4, ""); put(ws, 8, 5, "피크 1개뿐", left=True)
put(ws, 9, 1, "순도", left=True); put(ws, 9, 2, "=ROUND(C5/B8*100,1)", "0.0"); put(ws, 9, 3, ""); put(ws, 9, 4, "%"); put(ws, 9, 5, "식: A_APAP / A_all × 100", left=True)
put(ws, 10, 1, "함량", left=True); put(ws, 10, 2, "=ROUND(C5/C4*100,1)", "0.0"); put(ws, 10, 3, ""); put(ws, 10, 4, "%"); put(ws, 10, 5, "식: A_T / A_S × 100", left=True)
wb.save(sys.argv[1])
