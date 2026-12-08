"""16장 그림 자르기 + 그림 각주 문제용 라벨. crop9.py와 같은 방식.
사용: 슬라이드를 220dpi PNG(c16-NN.png)로 렌더한 폴더를 주고 python3 crop16.py 폴더
  pdftoppm -r 220 -png "Chapter 16_The Digestive System.pdf" 폴더/c16"""
import os, sys
from PIL import Image, ImageDraw, ImageFont
HI = sys.argv[1] if len(sys.argv) > 1 else 'hi'
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fig')
FONT = ImageFont.truetype(os.path.expanduser('~/.fonts/Pretendard-ExtraBold.ttf'), 40)
B = {  # 요약 페이지용
     'c16-12': (.15, .18, .85, .88), 'c16-15': (0.18, 0.135, 0.82, 0.975), 'c16-26': (0, 0.135, 1, 0.975), 'c16-28': (0, 0.135, 0.567, 0.975),
     'c16-31': (0, 0.14, 0.695, 0.95), 'c16-34': (0.15, 0.135, 0.85, 0.975), 'c16-35': (0.55, 0.135, 0.995, 0.43), 'c16-39': (0, 0.135, 1, 0.975),
     'c16-40': (0.75, 0.135, 1, 0.975), 'c16-41': (0, .25, 1, .85), 'c16-43': (0.24, 0.18, 0.77, 0.975)}
Q = {
 'c16-12-q': ('c16-12', (330, 300, 1870, 1450),
   [(405, 668, 500, 712), (405, 836, 552, 880), (1345, 598, 1625, 644), (1395, 660, 1625, 706), (1410, 1156, 1660, 1200), (1410, 1244, 1690, 1290)],
   [(452, 690, 'A'), (478, 858, 'B'), (1485, 621, 'C'), (1510, 683, 'D'), (1535, 1178, 'E'), (1550, 1267, 'F')]),
 'c16-34-q': ('c16-34', (390, 278, 1120, 1518),
   [(486, 647, 519, 679, 'w'), (533, 638, 664, 666, 'w'), (698, 636, 802, 692, 'w'), (910, 678, 994, 732, 'w'), (412, 1056, 524, 1112, 'w'), (412, 1188, 512, 1244, 'w'), (855, 856, 899, 888, 'w'), (680, 980, 722, 1012, 'w')],
   [(598, 652, 'A'), (750, 664, 'B'), (952, 705, 'C'), (468, 1084, 'D'), (462, 1216, 'E')]),
}

def badge(d, x, y, t, r=30):
    d.ellipse((x - r, y - r, x + r, y + r), fill='#1d2747', outline='white', width=5)
    d.text((x, y), t, fill='white', font=FONT, anchor='mm')

for k, b in B.items():
    im = Image.open(os.path.join(HI, k + '.png')).convert('RGB'); W, H = im.size
    if b[2] <= 1:
        b = (int(b[0] * W), int(b[1] * H), int(b[2] * W), int(b[3] * H))
    if k == 'c16-31':  # 오른쪽 본문 글머리표 지우기
        ImageDraw.Draw(im).rectangle((int(.672 * W), 0, W, int(.40 * H)), fill='white')
        ImageDraw.Draw(im).rectangle((int(.705 * W) - 30, int(.40 * H), W, H), fill='white')
        ImageDraw.Draw(im).rectangle((int(.672 * W), int(.70 * H), W, H), fill='white')
        ImageDraw.Draw(im).rectangle((int(.672 * W), int(.44 * H), W, int(.487 * H)), fill='white')
    im.crop(b).save(os.path.join(OUT, k + '.jpg'), quality=84)
for k, (src, box, masks, labels) in Q.items():
    im = Image.open(os.path.join(HI, src + '.png')).convert('RGB'); d = ImageDraw.Draw(im)
    for m in masks:
        if len(m) == 5 and m[4] == 'w':
            c = (255, 255, 255)
        elif len(m) == 5:
            c = im.getpixel((m[0] + 6, m[1] + 6))
        else:
            cs = [im.getpixel((x, y)) for x, y in ((m[0] - 4, m[1] - 4), (m[2] + 4, m[1] - 4), (m[0] - 4, m[3] + 4), (m[2] + 4, m[3] + 4))]
            c = tuple(sum(v[i] for v in cs) // 4 for i in range(3))
        d.rectangle(m[:4], fill=c)
    for x, y, t in labels:
        badge(d, x, y, t)
    im.crop(box).save(os.path.join(OUT, k + '.jpg'), quality=86)
print('ok')
