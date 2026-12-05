# -*- coding: utf-8 -*-
"""실험6 나프록센나트륨 정 UV 정량 결과 엑셀 — 측정값 = 파란 글자, 나머지 수식"""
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
ws = wb.active
ws.title = "실험6 결과"
for col, w in zip("ABCDE", (34, 15, 15, 12, 50)):
    ws.column_dimensions[col].width = w


def title(r, t):
    ws.cell(row=r, column=1, value=t).font = Font(name=F, bold=True, size=12)


def head(r, cols):
    for j, h in enumerate(cols, 1):
        c = ws.cell(row=r, column=j, value=h); c.font = bold; c.fill = hdr; c.alignment = mid; c.border = box


def row(r, vals, fmts, inputs=()):
    for j, v in enumerate(vals, 1):
        if isinstance(v, str) and v.startswith("=") and j == len(vals):
            v = "식: " + v[1:].strip()
        c = ws.cell(row=r, column=j, value=v); c.border = box
        c.alignment = Alignment(horizontal="left" if j in (1, len(vals)) else "center", vertical="center", wrap_text=True)
        c.font = inp if j in inputs else blk
        if fmts[j - 1]:
            c.number_format = fmts[j - 1]


ws["A1"] = "실험 6. 자외가시부흡광도측정법에 의한 나프록센나트륨 정 중 나프록센나트륨의 정량 — 1조"; ws["A1"].font = Font(name=F, bold=True, size=13)
ws["A2"] = "시료: 아나프록스정(종근당), 1정 중 나프록센나트륨 275 mg · 파란 글자 = 측정값(입력), 검은 글자 = 수식"; ws["A2"].font = Font(name=F, italic=True, color="666666")

title(4, "Table I. 칭량")
head(5, ("항목", "값", "단위", "", "비고"))
row(6, ("2정 질량", 0.8941, "g", "", "실험자 기록"), (None, "0.0000", None, None, None), (2,))
row(7, ("평균 정중", "=B6/2", "g", "", "= 2정 질량 ÷ 2"), (None, "0.00000", None, None, None))
row(8, ("검액에 사용한 가루 T", 0.4490, "g", "", "실험자 기록"), (None, "0.0000", None, None, None), (2,))
row(9, ("표준품 S (순도 100% 가정)", 0.2749, "g", "", "실험자 기록"), (None, "0.0000", None, None, None), (2,))
row(10, ("표시량", 275, "mg/정", "", "제품 표시"), (None, "0", None, None, None), (2,))

title(12, "Table II. 흡광도 (블랭크 메탄올 = 0.000)")
head(13, ("파장", "A_S (표준액, 1번)", "A_T (검액, 2번)", "", "비고"))
row(14, ("332 nm (A1, 약전 파장)", 0.967, 0.895, "", "판정에 사용"), (None, "0.000", "0.000", None, None), (2, 3))
row(15, ("270 nm (A2, 비교)", 0.364, 0.338, "", "비교용"), (None, "0.000", "0.000", None, None), (2, 3))

title(17, "Table III. 함량 계산")
head(18, ("항목", "332 nm", "270 nm", "단위", "계산"))
row(19, ("A_T / A_S", "=C14/B14", "=C15/B15", "", "= A_T ÷ A_S"), (None, "0.0000", "0.0000", None, None))
row(20, ("T 중 나프록센나트륨", "=B9*1000*B19", "=B9*1000*C19", "mg", "= S(mg) × A_T/A_S"), (None, "0.00", "0.00", None, None))
row(21, ("가루 대비 함량 (유인물 식)", "=ROUND(B20/(B8*1000)*100,2)", "=ROUND(C20/(B8*1000)*100,2)", "%", "= T 중 mg ÷ T(mg) × 100"), (None, "0.00", "0.00", None, None))
row(22, ("1정 중 나프록센나트륨", "=B20*B7/B8", "=C20*B7/B8", "mg", "= T 중 mg × 평균 정중 ÷ T"), (None, "0.00", "0.00", None, None))
row(23, ("표시량 대비", "=ROUND(B22/B10*100,1)", "=ROUND(C22/B10*100,1)", "%", "= 1정 중 mg ÷ 275 × 100"), (None, "0.0", "0.0", None, None))

title(25, "Table IV. 대한약전 판정 (나프록센나트륨 정: 표시량의 90.0~110.0%)")
head(26, ("항목", "값", "", "", "비고"))
row(27, ("기준 하한", 90.0, "", "", "대한약전"), (None, "0.0", None, None, None), (2,))
row(28, ("기준 상한", 110.0, "", "", "대한약전"), (None, "0.0", None, None, None), (2,))
row(29, ("판정 (332 nm)", '=IF(AND(B23>=B27,B23<=B28),"적합","부적합")', "", "", ""), (None, "@", None, None, None))
wb.save(sys.argv[1])
