# -*- coding: utf-8 -*-
"""통합본 앞 목차 1쪽 → out.html (render.js로 PDF) — 본문은 각 편 PDF를 내용 수정 없이 그대로 이어 붙임(pdfunite)"""
import os, subprocess
D = os.path.join(os.path.dirname(__file__), "..")
VOLS = [("바이러스", "바이러스 끝부분 (파라믹소~HBV)"), ("항생제1", "페니실린 · β-락타메이스 억제제"),
        ("항생제2", "세팔로스포린 · 세파마이신"), ("항생제3", "카바페넴 · 모노박탐 · 반코마이신"),
        ("항생제4", "세포막 파괴제 · 단백질 합성 저해제 · 정균"), ("항생제5", "핵산 합성 · 항암제 · 항대사물질 · 항진균제"),
        ("진핵미생물", "원충 · 진균")]
rows, start = "", 2
for key, desc in VOLS:
    pdf = os.path.join(D, f"약품미생물학_기말_{key}_학습자료.pdf")
    n = int([l for l in subprocess.run(["pdfinfo", pdf], capture_output=True, text=True).stdout.splitlines()
             if l.startswith("Pages:")][0].split()[1])
    name = key.replace("항생제", "항생제 ").replace("진핵미생물", "진핵 미생물")
    rows += f"<tr><td><b>{name}</b></td><td>{desc}</td><td>{n}쪽</td><td><b>{start}</b>~{start + n - 1}</td></tr>"
    start += n
css = open(os.path.join(os.path.dirname(__file__), "style.css"), encoding="utf-8").read()
extra = """.bookcover{display:flex;flex-direction:column;justify-content:center;padding:16mm 22mm;background:#fbf8fd}
.bookcover .k{color:#7a1fb0;font-weight:700;font-size:13px;letter-spacing:.08em}
.bookcover h1{font-size:60px;color:#7a1fb0;margin:2mm 0 2mm;line-height:1.1}.bookcover h1 span{color:#d61f7a}
.bookcover .sub{font-size:17px;color:#333;margin-bottom:5mm}.bookcover .t th{background:#7a1fb0;color:#fff}
.bookcover .t td{font-size:14px;padding:1.6mm 2.4mm}"""
html = f'''<!doctype html><html lang="ko"><head><meta charset="utf-8"><title>약품미생물학 기말 통합본</title><style>{css}{extra}</style></head><body>
<section data-pn="1" class="page bookcover"><div class="k">PHAR · MEDICAL MICROBIOLOGY · 기말고사 12/11(금) 17시 · 217호</div>
<h1>기말 <span>통합본</span></h1>
<div class="sub">바이러스 끝부분 + 항생제 1~5편 + 진핵 미생물 — 각 편 PDF를 <b>내용 수정 없이 그대로</b> 이어 붙임 (총 {start - 1}쪽)</div>
<table class="t"><thead><tr><th>편</th><th>내용</th><th>분량</th><th>이 파일 쪽</th></tr></thead><tbody>{rows}</tbody></table>
<p style="margin-top:4mm;font-size:13px">각 편 = 표지 → 공부법 → 요약 → 실전 세트(문제·해설) → 암기 공식 → 종합표. 문제만 모아 풀려면 <b>문제만 통합본</b>을 쓰기.</p>
</section></body></html>'''
open(os.path.join(os.path.dirname(__file__), "out.html"), "w", encoding="utf-8").write(html)
print("total pages", start - 1)
