# 14주차(2026-12-02) 전임상연구 — 길어서 여러 파일로 나눔
# 8~13·16~31번 슬라이드는 12·13주차와 같아서 content_r.reuse()로 그 설명을 옮겨 옴
from content_r import W12, W13, reuse, renum
from content_a import PAGES as A   # 1~7
from content_b import PAGES as B   # 14~18
from content_c import PAGES as C   # 32~37
from content_d import PAGES as D   # 38~42
from content_e import PAGES as E   # 43~45
from content_f import PAGES as F   # 46~47
from content_g import PAGES as G   # 48~50
from content_h import PAGES as H   # 51~52


def r12(i, slide, imgs, old, mp, **o):
    return renum(reuse(W12, i, slide, imgs, "12주차", old, **o), mp)


def r13(i, slide, imgs, old, mp, **o):
    return renum(reuse(W13, i, slide, imgs, "13주차 보강", old, **o), mp)


p19 = r12(17, "19", ["s19.jpg"], "37", {36: 5, 37: 19}, title="전임상 동물연구 — 동물독성 실험")
p19["ex"] = p19["ex"].replace("앞의 PK 복습(14~35)", "지난 시간 PK 요약(6)")

PAGES = (A
         + [r13(5, "8", ["s08.jpg"], "9", {9: 8}),
            r13(6, "9·10", ["s09.jpg", "s10.jpg"], "10·11", {10: 9, 11: 10}),
            r13(19, "11", ["s11.jpg"], "33", {33: 11}),
            r13(21, "12·13", ["s12.jpg", "s13.jpg"], "36·37", {36: 12, 37: 13})]
         + B
         + [p19,
            r12(18, "20", ["s20.jpg"], "38", {38: 20}),
            r12(19, "21·22·23", ["s21.jpg", "s23.jpg"], "39~41", {39: 21, 40: 22, 41: 23}),
            r12(20, "24·25·26", ["s24.jpg", "s25.jpg"], "42·43", {42: 24, 43: 25}),
            r12(21, "27·28", ["s27.jpg", "s28.jpg"], "44·45", {44: 27, 45: 28}),
            r12(22, "29", ["s29.jpg"], "46", {46: 29, 47: 30}),
            r12(23, "30·31", ["s30.jpg", "s31.jpg"], "47·48", {47: 30, 48: 31})]
         + C + D + E + F + G + H)
