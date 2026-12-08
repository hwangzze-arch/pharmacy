# -*- coding: utf-8 -*-
"""통합본 앞 목차 1쪽 → out.html (render.js로 PDF) — 본문은 각 편 PDF를 내용 수정 없이 그대로 이어 붙임(pdfunite)"""
import os, subprocess
D = os.path.join(os.path.dirname(__file__), "..")
VOLS = [("바이러스", "바이러스 끝부분 (파라믹소~HBV)"), ("항생제1", "페니실린 · β-락타메이스 억제제"),
        ("항생제2", "세팔로스포린 · 세파마이신"), ("항생제3", "카바페넴 · 모노박탐 · 반코마이신"),
        ("항생제4", "세포막 파괴제 · 단백질 합성 저해제 · 정균"), ("항생제5", "핵산 합성 · 항암제 · 항대사물질 · 항진균제"),
        ("진핵미생물", "원충 · 진균")]
rows, start, toc = "", 2, []
for key, desc in VOLS:
    pdf = os.path.join(D, f"약품미생물학_기말_{key}_학습자료.pdf")
    n = int([l for l in subprocess.run(["pdfinfo", pdf], capture_output=True, text=True).stdout.splitlines()
             if l.startswith("Pages:")][0].split()[1])
    name = key.replace("항생제", "항생제 ").replace("진핵미생물", "진핵 미생물")
    rows += f"<tr><td><b>{name}</b></td><td>{desc}</td><td>{n}쪽</td><td><b>{start}</b>~{start + n - 1}</td></tr>"
    toc.append((str(len(toc) + 1), name, desc, str(start)))
    start += n
css = open(os.path.join(os.path.dirname(__file__), "style.css"), encoding="utf-8").read()
extra = """.bookcover{display:flex;flex-direction:column;justify-content:center;padding:16mm 22mm;background:#fbf8fd}
.bookcover .k{color:#7a1fb0;font-weight:700;font-size:13px;letter-spacing:.08em}
.bookcover h1{font-size:60px;color:#7a1fb0;margin:2mm 0 2mm;line-height:1.1}.bookcover h1 span{color:#d61f7a}
.bookcover .sub{font-size:17px;color:#333;margin-bottom:5mm}.bookcover .t th{background:#7a1fb0;color:#fff}
.bookcover .t td{font-size:14px;padding:1.6mm 2.4mm}"""
from bookcover import cover2v
cov = cover2v("기말 대비", "통합본", "각 편 PDF를 내용 수정 없이 그대로 이어 붙임",
    "바이러스 → 페니실린 → 세팔로스포린 → 카바페넴 → 단백질 합성 → 핵산·항진균 → 진핵 미생물",
    [f"7개 편 · {start - 1}쪽", "요약 + 세트 + 암기 공식", "각 편 = 표지부터 종합표까지", "문제만 → 문제만 통합본"],
    ['<span class="r">범위 = 바이러스 뒤 부분 + 항생제 + 진핵 미생물</span> · 시험 <b>12/11(금) 17시, 217호</b>.',
     "각 편 = 표지 → 공부법 → 요약 → 실전 세트(문제·해설) → 암기 공식 → 종합표.",
     "오른쪽 목차 쪽수 = 이 파일 기준 시작 쪽.",
     "교수님 녹취에서 강조한 건 🎯, 출제 유력은 ★."],
    toc + [("✓", "문제만 풀려면 → 문제만 통합본", "Problems only", "")],
    [("7", "편<br>바이러스·항생제·진핵"), (start - 1, "쪽<br>전체"), ("379", "세트 문항<br>54세트"), ("12/11", "시험<br>금 17시")],
    [("바이러스 · β-락탐", "바이러스 끝부분 · 1~3편"), ("단백질 합성 · 정균", "4편"),
     ("핵산 · 항암 · 항진균", "5편"), ("진핵 미생물", "원충 · 진균")],
    "각 편 학습자료 PDF 원본 그대로 · 근거: 각 편 사실 목록 · 녹취록 수업1~17", t2_size=96)
html = f'''<!doctype html><html lang="ko"><head><meta charset="utf-8"><title>약품미생물학 기말 통합본</title><style>{css}</style></head><body>
{cov.replace('<section class="page', '<section data-pn="1" class="page', 1)}</body></html>'''
open(os.path.join(os.path.dirname(__file__), "out.html"), "w", encoding="utf-8").write(html)
print("total pages", start - 1)
