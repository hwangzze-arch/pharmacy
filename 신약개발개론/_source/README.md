# 노트 빌드 소스
주차별 HTML/CSS → Chromium(Playwright)으로 PDF 변환. 폰트(Noto Sans KR, 나눔펜)는 용량 때문에 커밋하지 않음 — 빌드 시 Google Fonts에서 받아 `_fonts/`에 둘 것.

9주차(`week9/`, 7주차 휴강·8주차 중간고사)는 슬라이드 5~32가 6주차 31~58과 같아서 6주차 요약정리 PDF 페이지를 재사용함: `python3 build.py && node build.js && python3 merge.py` (6주차 요약정리 PDF 필요).

11주차(`week11/`, 10주차 휴강)는 슬라이드 7·9~24가 6주차와 같아서 같은 방식으로 재사용(번호는 띄엄띄엄 — `content.py`의 reuse 표 참고)하고, 새 내용(Q&A·Chapter 4 약물대사)은 `content.py`에 작성: `python3 build.py && node build.js && python3 merge.py`.

12주차(`week12/`)는 슬라이드 14~35가 11주차 44~65와 같아서 11주차 요약정리 PDF를 재사용하고, 새 내용(Q&A·PD 심화·Chapter 5 전임상·GLP)은 `content_a/b/c.py`에 작성: `python3 build.py && node build.js && python3 merge.py` (11주차 요약정리 PDF 필요).

`final/` = 기말 통합 상세요약+문제. 주차가 추가되면 `pN_*.py`를 더해 `gen.py`에서 이어 붙임: `python3 gen.py && node build.js` → `final.pdf`를 `신약개발개론_기말_통합 상세요약+문제.pdf`로 복사. 표지는 밝은 보라 톤(삼성노트는 기말 완성 후 한 번에 이전).

13주차 보강(`week13/`, 10·13주차 휴강 보강 녹화 강의)은 재사용 페이지 없이 `content_a~d.py`에 작성: `python3 build.py && node build.js && python3 merge.py`.

14주차(`week14/`, 2026-12-02 전임상연구)는 슬라이드 8~13·16~31이 12·13주차와 같아서, 겹치는 페이지는 PDF를 덮어쓰지 않고 `content_r.py`가 그 주차 content의 설명을 가져와 이번 슬라이드 번호·그림으로 새로 렌더링함(번호는 `renum`으로 바꿈). 새 내용(Q&A·CMC/CRO/CDMO·독성실험 종류·FDA 비임상 리뷰)은 `content_a~h.py`: `python3 build.py && node build.js && python3 merge.py`.

15주차(`week15/`, 2026-12-09 GLP to Clinic 2)는 재사용 페이지 없이 `content_a~g.py`에 작성(NOAEL → HED → MRSD 계산 예제 포함): `python3 build.py && node build.js && python3 merge.py`.

`mock/` = 기말 통합 모의고사(문제지 + 정답·해설 분리, 45점: 객관식 25 · 단답 15 · 계산 서술 1). 문항은 `q_*.py`, 정답 위치는 gen.py가 ①~⑤ 각 5개로 맞춤: `python3 gen.py && node build.js` → `신약개발개론_기말_통합모의고사.pdf`.

※ 2026-12-13 (최종본): `신약개발개론_기말_통합 상세요약+문제.pdf`(59쪽)와 `신약개발개론_기말_통합모의고사.pdf`는 사용자가 외부 도구(Gemini)로 검수·재편집한 PDF로 교체함. `final/`·`mock/` 소스는 그 이전 버전 기준이라 다시 빌드하면 이 변경(합본 표 보강·합본 12문제·모의고사 7·11·15·21·23·24번 교체 등)이 사라짐 — 소스로 다시 만들 땐 이 변경을 먼저 소스에 옮길 것.
