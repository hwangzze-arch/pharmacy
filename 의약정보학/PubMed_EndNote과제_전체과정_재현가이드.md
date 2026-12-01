# PubMed & EndNote 과제 — 전체 과정 재현 가이드

> 우리가 실제로 했던 순서 그대로야. 각 단계마다 **할 일 → 그때 나온 결과 → 양식에 쓴 내용** 순서로 적었어.
> 실제로 겪은 실수와 해결 방법도 ⚠️로 표시해 뒀어. 연습할 때는 처음부터 그 실수를 피하면 돼.
> 제출본: `의약정보학과제_전진우(2025290026)_원본.docx` · 과제 양식: `[의약정보학] EndNote를 이용한 문서 작성_2026.docx`

> ❗ **다시 해 볼 때 주의**: PubMed는 매일 새 논문이 추가돼서, 지금 검색하면 결과 수가 11월 과제 때보다 **조금 많을 수 있어.** 숫자가 몇 건 달라도 정상이야. 흐름(늘었다/줄었다)이 같으면 돼.

---

## 0단계. 준비

1. 과제 양식 `[의약정보학] EndNote를 이용한 문서 작성_2026.docx`를 열고 이름·학번을 채운 뒤, **다른 이름으로 저장** → `의약정보학과제_전진우(2025290026)_원본.docx`
2. EndNote 실행 → `File` → `New` → 바탕화면에 `Melatonin_Delirium`으로 저장
   - 바탕화면에 **Melatonin_Delirium.enl** 파일과 **Melatonin_Delirium.Data** 폴더가 둘 다 생겼는지 확인 (둘은 항상 같은 위치·같은 이름이어야 작동)
3. 크롬으로 PubMed 접속 (학교 도서관 경유하면 원문 찾기가 잘 됨)

---

## 1단계. 양식 1번 — 관심 주제(PICO)

**주제 고르기**: 처음에는 다른 주제도 고민했지만, **입원 노인의 섬망 예방에 멜라토닌/라멜테온**으로 정했어. 질문이 분명하고, RCT와 메타분석이 적당히 있어서 검색을 좁혀 가기에 좋았거든.

양식에 쓴 내용:
- **선정 배경**: 입원한 노인 환자에게 섬망은 흔하고, 발생하면 입원 기간이 길어지고 예후가 나빠진다. 항정신병약 같은 약물로 예방하는 것은 부작용 부담이 있어, 수면-각성 리듬을 조절하는 멜라토닌(또는 멜라토닌 수용체 작용제인 라멜테온)이 섬망을 예방할 수 있는지 근거를 확인하고 싶었다.
- **P**: 입원한 노인 환자 (수술 후 환자 포함)
- **I**: 멜라토닌 또는 멜라토닌 수용체 작용제(라멜테온) 투여
- **C**: 위약 또는 비투여
- **O**: 섬망 발생률 감소 (부차: 입원 기간, 이상반응)
- **PICO 질문**: 입원한 노인 환자(P)에서 멜라토닌 또는 라멜테온 투여(I)는 위약(C)에 비해 섬망 발생을 줄이는가(O)?

---

## 2단계. 양식 2번 — PubMed 검색 6회

**각 차수마다 똑같이 반복해:**
1. 검색창을 비우고 → 아래 검색식을 **그대로 복사해 붙여 넣기** → `Search`
2. 화면 위 **"○○ results"** 숫자 메모
3. 검색창 아래 `Advanced` → 맨 아래 **History and Search Details**에서 방금 검색한 줄의 **▸**를 눌러 펼치기 → **Search Details**(Query·Translations) 전체 복사
4. 메모장에 `차수 / 검색어 / 결과 수 / Search Details`로 모아 두기

| 차수 | 검색식 (그대로 복사) | 그때 결과 | 확인한 점 (양식 리뷰에 쓴 내용) |
|---|---|---|---|
| 1차 | `melatonin delirium` | **380** | 자동 용어 매핑(Automatic Term Mapping): melatonin → MeSH Terms + Supplementary Concept + All Fields, 단수·복수·소유격 변형도 포함. 공백은 AND로 처리 |
| 2차 | `"Melatonin"[mh] AND "Delirium"[mh]` | **153** | MeSH만 지정 → 정확도(특이도)↑, 하지만 색인 안 된 최신 논문·라멜테온 연구가 빠질 수 있음 |
| 3차 | `("Melatonin"[mh] OR melatonin[tiab] OR ramelteon[tiab]) AND ("Delirium"[mh] OR delirium[tiab])` | **411** | MeSH OR 제목·초록 자연어 + 라멜테온 추가 → 1차보다 늘어남(재현율·민감도↑). [tiab] 단어는 자동 매핑 안 됨 |
| 4차 | 3차 검색식 + ` AND ("Aged"[mh] OR elderly[tiab] OR "older adults"[tiab])` | **161** | P(노인) 추가. "Aged" MeSH는 하위 용어(Aged, 80 and over)까지 포함. 큰따옴표 = 어구검색 |
| 5차 | 4차 검색식 + ` AND (prevent*[tiab] OR prophyla*[tiab] OR incidence[tiab])` | **107** | O(예방) 추가. 별표(\*) = 절단검색. Details에서 `prevent*`가 변형어로 풀리지 않음(자동 매핑 안 됨) |
| 6차 | 5차 검색식 그대로 + 왼쪽 **필터를 하나씩** 체크 | **43** | RCT만 27 → + Meta-Analysis 44 → + Humans 44 → + English **43**. Details 끝에 `meta-analysis[Filter] OR randomizedcontrolledtrial[Filter]` 등이 붙음 |

**5차 검색식 전체** (복사용):
```
("Melatonin"[mh] OR melatonin[tiab] OR ramelteon[tiab]) AND ("Delirium"[mh] OR delirium[tiab]) AND ("Aged"[mh] OR elderly[tiab] OR "older adults"[tiab]) AND (prevent*[tiab] OR prophyla*[tiab] OR incidence[tiab])
```

**6차 필터 위치**: ARTICLE TYPE → `Randomized Controlled Trial`, `Meta-Analysis` (안 보이면 `Additional filters`에서 추가) / SPECIES → `Humans` / LANGUAGE → `English`
필터를 **하나 체크할 때마다 결과 수를 메모**해 두는 게 포인트야 (27 → 44 → 44 → 43).

> ⚠️ **PubMed 창을 닫지 마.** 3단계에서 6차 결과를 그대로 써.

---

## 3단계. 양식 3번 — 문헌 선택

### 3-1. 제목으로 1차 선택 (43편 → 24편)

1. 6차 결과 화면에서 `Save` → Selection: **All results** / Format: **Summary (text)** → `Create file`
2. 받은 txt로 43편의 **제목**을 읽으며 아래 기준으로 판정

**포함 기준**: 체계적 문헌고찰·메타분석 또는 RCT이면서, 중재가 멜라토닌·라멜테온이고 결과가 섬망 예방·발생인 연구 (RCT는 제목에서 입원 노인 대상이 드러나는 연구, 메타분석은 대상 연령을 초록에서 확인)

**제외 19편 (사유별)**:
- 프로토콜(결과 없음) 4편
- 노인으로 한정되지 않은 연구(중환자 성인·특정 수술 성인·진행암) 6편
- 멜라토닌·라멜테온 이외 중재(수보렉산트·비약물 중재·트립토판 등) 중심 5편
- 섬망 예방 이외의 결과(ICU 재원 기간) 1편
- 원저가 아닌 글(응급실 전반 리뷰·2차 분석·전문가 리뷰) 3편

→ 양식: **1차 선정 ( 24 )개**

### 3-2. 초록으로 2차 선택 (24편 → 8편)

> ⚠️ **우리가 겪은 실수**: 처음에 24편을 하나씩 체크해서 저장했더니, ① 이전에 체크한 항목이 남아 있어 **제외했던 논문이 섞였고** ② Format이 **Summary**로 저장되거나 ③ 범위가 "이 페이지만"이라 **10편만** 저장됐어.
> **해결 = PMID로 검색하기.** 체크할 필요 없이 정확히 24편만 나와.

1. 화면 위에 "○ selected"가 보이면 **Clear**를 눌러 체크를 모두 지우고, 왼쪽 필터도 **Reset all filters**로 해제
2. 검색창에 아래 PMID 24개를 **그대로 붙여 넣고** Search → **24 results** 확인
```
41690769 31801100 39587681 29729237 35524672 26189834 41702325 34092473 31619178 36726202 35238305 38869264 39998812 32682169 37776484 37567839 32532654 34730495 41540856 24554232 41592826 42061277 31595489 25183726
```
3. `Save` → Selection: **All results** / Format: **Abstract (text)** → `Create file`
4. 초록을 읽으며 아래 원칙으로 판정

**판정 원칙**:
1. 대상이 노인(60세 또는 65세 이상)으로 한정될 것
2. 멜라토닌·라멜테온 vs 위약에서 섬망 발생을 일차 결과로 볼 것
3. 메타분석이 겹치면 더 최신·포괄적인 것을 선택
4. RCT는 상황(내과·수술)과 약물(멜라토닌·라멜테온)별 대표 연구를 선택

**제외 16편**:
- 노인으로 한정되지 않음 6편: Maneeton 2022, Wang 2022, Campbell 2019, Yu 2023, de Oliveira 2026, Ford 2020
- 더 최신·포괄적인 메타분석과 중복 3편: Yang 2020, Chen 2016, Jiang 2023
- 멜라토닌 근거가 매우 제한적 2편: León-Salas 2020, Qin 2026
- 일차 결과가 섬망이 아님 1편: Khaled 2025 (타당성 연구)
- 같은 상황의 대표 연구와 중복되거나 소규모인 RCT 4편: Jaiswal 2018, Oh 2021, Shi 2021, Elbakry 2024

**최종 8편**:

| 종류 | 논문 | 상황·약물 |
|---|---|---|
| 메타분석 | Luney 2026 (BMJ, 네트워크 메타분석) | 노인 수술 후 섬망 예방 약물 52개 비교 |
| 메타분석 | Liu 2024 (BMC Pharmacol Toxicol) | 입원 노인 멜라토닌 |
| 메타분석 | Borges 2026 (J Clin Anesth) | 노인 수술 멜라토닌·라멜테온 |
| RCT | Hatta 2014 (JAMA Psychiatry) | 라멜테온, 내과 |
| RCT | Yin 2022 (Heart Surg Forum) | 멜라토닌, 급성 심부전 |
| RCT | Al Alawi 2026 (BMJ Open) | 멜라토닌, 내과 병동 |
| RCT | de Jonghe 2014 (CMAJ) | 멜라토닌, 고관절 골절 수술 |
| RCT | Kinouchi 2023 (Am J Geriatr Psychiatry) | 라멜테온, 전신마취 수술 |

→ 양식: **2차 선정 ( 8 )개** + 판정 원칙, 제외 사유, 최종 목록

---

## 4단계. 양식 4번 — EndNote (캡처 3장)

### 4-1. 반입 → 📸 그림 1

1. PubMed 검색창에 최종 8편의 PMID를 붙여 넣고 Search → **8 results** 확인
```
41690769 39587681 41702325 24554232 35238305 41592826 25183726 37567839
```
2. `Send to` → `Citation manager` → Selection **All results** → `Create file` → .nbib 파일 저장
3. EndNote → `File` → `Import` → `File...`
   - Import File: `Choose...` → 방금 받은 .nbib
   - Import Option: **PubMed (NLM)** (목록에 없으면 `Other Filters...`에서 찾기)
   - Duplicates: **Discard Duplicates** ← 꼭 이걸로!
   - `Import`

> ⚠️ **우리가 겪은 실수**: 같은 파일을 두 번 반입해서 **16건**이 됐어.
> **해결**: `Library` → `Find Duplicates` → 중복 8건을 하나씩 확인하며 `Keep This Record` → 남은 중복은 Trash로 → **8편**만 남김.
> ⚠️ 중복 정리 후 왼쪽 **Imported References**가 비어 보였어. 이건 정상이고, **Recently Added**를 누르면 8편이 보여.

4. 8편이 보이는 **Recently Added** 화면 캡처 → 양식 4번 첫 칸 (그림 1)

### 4-2. 원문 찾기 → 📸 그림 2

1. **All References**에서 `Ctrl+A`로 **8편 모두 선택** → `References` → `Find Full Text` (또는 우클릭 → Find Full Text)
2. 왼쪽 **FIND FULL TEXT** 아래 결과가 나올 때까지 기다리기
   - 그때 결과: **Found PDF 1편**(Yin 2022, 목록에 클립 아이콘), **Found URL 4편**, **Not found 3편**
3. 결과 화면 캡처 → 양식 4번 둘째 칸 (그림 2)

> ⚠️ **우리가 겪은 실수**: 처음에 1편만 선택된 상태로 실행해서 **1편만** 검색됐어. 반드시 전체 선택 후 실행!
> 💡 학교 네트워크 밖에서 하면 구독 저널 PDF를 거의 못 가져와. 교내망에서, 또는 `Edit` → `Preferences` → `Find Full Text` → **OpenURL Path**에 학교 주소를 넣고 하면 더 잘 찾아.

### 4-3. 그룹 분류 → 📸 그림 3

1. 왼쪽 `MY GROUPS` 우클릭 → `Create Group` → 이름 **Meta-analysis**
2. 한 번 더 → 이름 **RCT**
3. 논문을 해당 그룹으로 드래그
   - Meta-analysis (3): Borges 2026, Liu 2024, Luney 2026
   - RCT (5): Al Alawi 2026, de Jonghe 2014, Hatta 2014, Kinouchi 2023, Yin 2022
4. 그룹이 펼쳐진 화면 캡처 → 양식 4번 셋째 칸 (그림 3)

---

## 5단계. 양식 5번 — 조사 결과 정리 + EndNote 인용

### 5-1. 문단 구성 (우리가 쓴 순서)

1. **배경**: 섬망의 중요성(이환율·사망률·재원 기간·의료비), 수술 후 섬망 발생률 14.5%, 수면-각성 주기와 멜라토닌의 관계
2. **메타분석 결과**: Liu 2024 (OR 0.59), Borges 2026 (멜라토닌 RR 0.67 효과 있음 / 라멜테온 RR 0.98 효과 없음), Luney 2026 (OR 0.54, 근거 수준 낮음)
3. **내과 입원 노인 RCT**: Hatta 2014 (3% vs 32%), Yin 2022 (27.0% vs 36.9%), Al Alawi 2026 (차이 없음, 조기 종료)
4. **수술 노인 RCT**: de Jonghe 2014 (29.6% vs 25.5%, 차이 없음), Kinouchi 2023 (HR 1.40, 효과 없음)
5. **결론**: "입원 노인에서 멜라토닌은 위약에 비해 섬망 발생을 줄일 가능성이 있으나 근거가 일관되지 않아 확정적이지 않으며, 라멜테온의 효과는 불확실하다."

> 숫자(OR, RR, CI 등)는 각 논문 **초록에 보고된 값**을 그대로 인용한 거야.

### 5-2. Word에서 인용 달기

1. Word 상단 **EndNote 탭** → `Style`을 **Vancouver**로
2. 근거가 필요한 문장 끝에 커서 → `Go to EndNote` → 해당 논문 클릭 → 다시 Word → `Insert Citation` → `Insert Selected Citation(s)`
3. 문서 **맨 끝에 참고문헌 목록이 자동으로** 생기는지 확인 (8편, 1~8번)
   - 목록이 안 생기면 EndNote 탭의 `Update Citations and Bibliography`를 눌러

> ⚠️ **우리가 겪은 실수**: 이름이 비슷한 **Liu(4)**를 **Luney(2)** 자리에 잘못 넣었어.
> **해결**: 인용 번호를 Delete로 지우지 말고, EndNote 탭 → `Edit & Manage Citation(s)`에서 잘못된 것을 `Remove`하고 맞는 논문을 `Insert`했어.

---

## 6단계. 양식 6번 — 전체 과정 평가

네 경험을 아래 틀로 정리했어:
1. **검색 과정**: 380 → 153 → 411 → 161 → 107 → 43건으로 바뀐 이유, Details에서 배운 점(자동 매핑, 필드 태그·절단·어구검색은 매핑 안 됨)
2. **문헌 선별 과정**: 기준을 먼저 정하고 24 → 8편, 초록에서 대상 연령·일차 결과 확인, 효과 있음/없음 연구를 함께 포함
3. **EndNote 활용 과정**: PMID 반출 → 반입, 중복 16건 정리, Recently Added, Find Full Text 재실행, 그룹 분류, Vancouver 인용, Liu/Luney 인용 수정
4. **자체 평가**
   - 잘한 점: 차수마다 Details를 확인하며 검색식 수정, 미리 정한 기준으로 일관되게 선별
   - 아쉬운 점: 저장 시 이전 체크·형식·범위 실수, 중복 반입·선택 누락, PDF 1편만 확보
   - 개선할 점: 처음부터 PMID로 반출, Discard Duplicates 지정, OpenURL 설정 후 교내망에서 Find Full Text

---

## 7단계. 제출

1. 원본(`_원본.docx`)은 그대로 보관
2. Word **EndNote 탭** → `Convert Citations and Bibliography` → **`Convert to Plain Text`** → `확인`
3. **새로 열린 파일**을 `의약정보학과제_전진우(2025290026).docx`로 저장
4. 그 파일을 LMS에 업로드

> 💡 **왜 Plain Text로 바꾸나?** 원본에는 EndNote와 연결된 숨은 코드(필드 코드)가 들어 있어. 교수님 컴퓨터에는 네 EndNote 라이브러리가 없으니까, 코드가 깨지거나 인용이 이상하게 보일 수 있어. Plain Text로 바꾸면 겉보기는 똑같지만 **그냥 글자로 고정**돼서 어디서 열어도 안전해. 대신 더 이상 EndNote로 수정할 수 없으니까 원본을 따로 보관하는 거야.

---

## 부록. 역할 분담 (발표·질문 대비)

| 네가 직접 한 것 | AI(Claude) 도움을 받은 것 |
|---|---|
| 주제 결정, PubMed 검색 6회 실행과 결과·Details 수집 | 검색식 설계, 차수별 리뷰 문장 정리 |
| 제목·초록 저장, 최종 판정 확인 | 포함·제외 기준과 판정 초안 |
| EndNote 반입·중복 정리·원문 찾기·그룹 분류·캡처 | 실수 원인 진단과 해결 방법 안내 |
| Word 인용 삽입·수정, Plain Text 변환, 제출 | 조사 결과 정리와 평가 문장 초안 |
