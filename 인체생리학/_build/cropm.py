"""기말 통합모의고사용 그림 각주(마스터에 없는 새 그림 4개). crop16.py와 같은 방식.
사용: 슬라이드를 220dpi PNG로 렌더한 폴더를 주고 python3 cropm.py 폴더
  pdftoppm -r 220 -png -f 9 -l 9 "Chapter 13_…pdf" 폴더/c13   (c13-09.png)
  c14-10.png(Ch14 10쪽) · c9-08.png(Ch9 8쪽) · c16-25.png(Ch16 25쪽) · c10-36.png(Ch10,11 36쪽)"""
import os, sys
from PIL import Image, ImageDraw, ImageFont
HI = sys.argv[1] if len(sys.argv) > 1 else 'hi'
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fig')
FONT = ImageFont.truetype(os.path.expanduser('~/.fonts/Pretendard-ExtraBold.ttf'), 40)

def T(off, sc, boxes, w=False):
    ox, oy = off
    return [tuple(int(v * sc) + (ox if i % 2 == 0 else oy) for i, v in enumerate(b)) + (('w',) if w else ()) for b in boxes]

def C(b):
    return ((b[0] + b[2]) // 2, (b[1] + b[3]) // 2)

Q = {}
# 13장 호흡기도 (슬라이드 9) — 배경이 그라데이션이라 주변 색으로 칠함
m = T((0, 250), 1.1, [(202, 432, 300, 465), (202, 504, 283, 538), (202, 549, 296, 583), (202, 805, 325, 839), (1147, 534, 1248, 568), (1675, 527, 1800, 588)])
Q['m13-09-q'] = ('c13-09', (170, 270, 2030, 1460), m, [C(b) + (t,) for b, t in zip(m, 'ABCDEF')])
Q['m13-09-q'][3][1] = (Q['m13-09-q'][2][1][0] + 30, C(Q['m13-09-q'][2][1])[1], 'B'); Q['m13-09-q'][3][2] = (Q['m13-09-q'][2][2][0] + 110, C(Q['m13-09-q'][2][2])[1], 'C')
# 14장 네프론 (슬라이드 10)
m = T((0, 700), 1.1, [(300, 124, 429, 149), (300, 158, 435, 201), (300, 257, 375, 300), (631, 314, 721, 356), (631, 355, 730, 377), (623, 63, 683, 105), (731, 63, 820, 105), (640, 718, 710, 761)], w=True)
L = [C(b) + (t,) for b, t in zip(m, 'ABCDEFGH')]
L[0] = (m[0][0] + 32, L[0][1], 'A'); L[1] = (m[1][0] + 105, L[1][1], 'B'); L[3] = (750, 1056, 'D'); L[4] = (705, 1105, 'E')  # E는 사구체 지시선 시작점에, D는 그 위로
Q['m14-10-q'] = ('c14-10', (310, 760, 925, 1595), m, L)
# 9장 심장 단면 (슬라이드 8)
m = T((1050, 250), 1, [(306, 573, 498, 623), (306, 637, 418, 665), (306, 680, 493, 730), (926, 369, 983, 396), (926, 586, 1027, 614), (926, 625, 1101, 675), (926, 687, 1101, 739), (926, 794, 1002, 822)], w=True)
Q['m9-08-q'] = ('c9-08', (1350, 540, 2160, 1230), m, [C(b) + (t,) for b, t in zip(m, 'ABCDEFGH')])
# 16장 위 (슬라이드 25)
m = T((1300, 700), 1, [(223, 135, 441, 193), (627, 97, 727, 129), (431, 303, 503, 333), (260, 389, 373, 449), (591, 733, 691, 767), (117, 759, 251, 791), (745, 633, 851, 693), (359, 731, 495, 793)], w=True)
L = [C(b) + (t,) for b, t in zip(m, 'ABCDEFGH')]
L[0] = (m[0][2] - 30, L[0][1] + 10, 'A')
Q['m16-25-q'] = ('c16-25', (1440, 760, 2180, 1500), m + [(1440, 1190, 1462, 1310, 'w')], L)

# 10장 MAP 결정 요인 총정리 (슬라이드 36, "그림 정도는 드리고 해석을 하라고") — 상자 안 글자를 상자 색으로 지움
mk = [((270, 240, 345, 282), (349, 290)), ((140, 358, 210, 397), (130, 356)), ((400, 358, 480, 397), (393, 356)), ((405, 478, 475, 518), (400, 469)),
      ((765, 232, 850, 287), (760, 229)), ((645, 358, 728, 397), (639, 356)), ((270, 610, 348, 650), (259, 601)), ((868, 608, 978, 652), (870, 600))]
m = [tuple(v * 2 for v in b) + (tuple(v * 2 for v in pt),) for b, pt in mk]
Q['m10-36-q'] = ('c10-36', (180, 250, 2010, 1600), m, [C(b) + (t,) for b, t in zip(m, 'ABCDEFGH')])

def badge(d, x, y, t, r=30):
    d.ellipse((x - r, y - r, x + r, y + r), fill='#1d2747', outline='white', width=5)
    d.text((x, y), t, fill='white', font=FONT, anchor='mm')

for k, (src, box, masks, labels) in Q.items():
    im = Image.open(os.path.join(HI, src + '.png')).convert('RGB'); d = ImageDraw.Draw(im)
    for mk in masks:
        if len(mk) == 5 and isinstance(mk[4], tuple):
            c = im.getpixel(mk[4])
        elif len(mk) == 5:
            c = (255, 255, 255)
        else:
            cs = [im.getpixel((x, y)) for x, y in ((mk[0] - 4, mk[1] - 4), (mk[2] + 4, mk[1] - 4), (mk[0] - 4, mk[3] + 4), (mk[2] + 4, mk[3] + 4))]
            c = tuple(sum(v[i] for v in cs) // 4 for i in range(3))
        d.rectangle(mk[:4], fill=c)
    for x, y, t in labels:
        badge(d, x, y, t)
    im.crop(box).save(os.path.join(OUT, k + '.jpg'), quality=86)
print('ok')
