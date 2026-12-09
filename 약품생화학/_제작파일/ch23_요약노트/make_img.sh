#!/bin/sh
# 강의 PDF에서 슬라이드 그림을 만든다. 이 폴더에서 실행. Ch23 슬라이드 n → img/S-0nn.jpg (1–107)
mkdir -p img tmp
pdftoppm -r 100 -jpeg -jpegopt quality=80 "../../Chap23_note.pdf" tmp/A
for f in tmp/A-*.jpg; do n=$(basename "$f" .jpg | sed 's/A-0*//'); mv "$f" "img/S-$(printf %03d "$n").jpg"; done
rm -rf tmp
mogrify -fuzz 4% -trim +repage img/S-*.jpg
mogrify -resize "760x760>" -quality 76 img/S-*.jpg
