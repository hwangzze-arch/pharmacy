#!/bin/sh
# 강의 PDF 두 개에서 슬라이드 그림을 만든다. 이 폴더에서 실행.
# Ch21 슬라이드 n → img/S-0nn.jpg (1–96), Ch22 슬라이드 n → img/S-(100+n).jpg (101–194)
mkdir -p img tmp
pdftoppm -r 100 -jpeg -jpegopt quality=80 "../../Chap21_note.pdf" tmp/A
pdftoppm -r 100 -jpeg -jpegopt quality=80 "../../Chap22_note.pdf" tmp/B
for f in tmp/A-*.jpg; do n=$(basename "$f" .jpg | sed 's/A-0*//'); mv "$f" "img/S-$(printf %03d "$n").jpg"; done
for f in tmp/B-*.jpg; do n=$(basename "$f" .jpg | sed 's/B-0*//'); mv "$f" "img/S-$(printf %03d $((n + 100))).jpg"; done
rm -rf tmp
mogrify -fuzz 4% -trim +repage img/S-*.jpg
mogrify -resize "760x760>" -quality 76 img/S-*.jpg
