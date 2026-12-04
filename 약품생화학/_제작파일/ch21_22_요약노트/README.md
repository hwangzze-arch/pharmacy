# Chap21_22 시험대비 요약노트(TB추가) 제작 파일

결과물: `약품생화학/Chap21_22_시험대비 요약노트(TB추가).pdf` (A4 가로, 121쪽)
엔진은 `ch19_20_요약노트`와 같음 (표지 분홍→보라, “Ch. 21–22장”).

## 구성
- 표지 → 시험 형식·사용법(주의 TB 목록) → 🎤 수업 5·6·8·9 + 플립드 강조 → 스토리 → 한 장 큰 그림 → 플립드 클래스 10주제
- PART 1–7마다: 개념 페이지(📍몸속 어디? 💡📖📐✍️🧠 🎤) → 개념확인 → 교수님 테스트뱅크
- 문제 쪽: 문제 바로 밑에 정답·해설, 한 쪽에 두 문제씩 (너무 긴 문제나 PART 끝에 남는 문제는 한 쪽에 하나)
  - P1 21.1 지방산·에이코사노이드 / P2 21.2 중성지방 / P3 21.3 막 인지질 / P4 21.4 콜레스테롤·지질 운반
  - P5 22.1–22.2 질소 고정·아미노산 합성 / P6 22.3 아미노산 유래 분자 / P7 22.4 뉴클레오타이드
- FINAL: 혼동 쌍 · 숫자 카드 · 약물 표적 총정리

## 파일
| 파일 | 내용 |
|---|---|
| `build.py` | CSS·페이지 틀, 테스트뱅크를 각 PART 끝에 끼워 넣음 → `index.html` |
| `parts.py` | PART 이름, 보기·O/X 헬퍼, 테스트뱅크 헬퍼 `tbm`·`tbs` |
| `c00_front.py` / `c90_final.py` | 앞쪽 페이지 / FINAL |
| `c10_fa.py` … `c70_nucl.py` | PART별 개념(38개)과 개념확인 문제 |
| `lecture.py`, `loc.py` | 🎤 수업 강조, 📍 몸속 위치 |
| `tb21a.py`, `tb21b.py`, `tb22a.py`, `tb22b.py` | 교수님 테스트뱅크 (ch21 59문제, ch22 69문제) |
| `measure.js` → `fit.json` | 문제 블록(반쪽 너비) 높이를 재서 저장 → `build.py`가 두 문제씩 짝지음 |
| `make_img.sh`, `render.js` | 슬라이드 그림(Ch21 → S-001…, Ch22 → S-101…), PDF 출력 |

## 규칙
- 정답이 의심스러운 문항은 `warn=`으로 ⚠️ 상자 (21-5, 21-16, 21-29, 21-34, 22-21, 22-30, 22-31)

## 다시 만들기
```sh
cd "약품생화학/_제작파일/ch21_22_요약노트"
sh make_img.sh
python3 build.py        # index.html + measure.html
NODE_PATH=$(npm root -g) node measure.js   # 문제 높이 → fit.json (문제 내용을 바꿨을 때만)
python3 build.py        # 짝지은 결과로 다시
NODE_PATH=$(npm root -g) node render.js "$PWD/out.pdf"
```
