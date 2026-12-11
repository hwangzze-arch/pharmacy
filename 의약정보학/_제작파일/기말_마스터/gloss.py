# -*- coding: utf-8 -*-
"""문서 작성 규칙 1~3: 약어·영어·어려운 용어를 페이지마다 처음 나올 때 한 번 풀어 준다."""
import re

G = [
    ("PubMed", "펍메드: 미국 국립의학도서관의 무료 의학 논문 검색 사이트"),
    ("EndNote", "엔드노트: 논문 정보를 모아 인용·참고문헌을 자동으로 달아 주는 프로그램"),
    ("MeSH", "Medical Subject Headings, 메쉬: 의학 표준 주제어 사전"),
    ("PMID", "PubMed ID: 펍메드가 논문마다 붙인 고유 번호"),
    ("NLM", "National Library of Medicine, 미국 국립의학도서관"),
    ("NCBI", "National Center for Biotechnology Information, 미국 국립생물정보센터"),
    ("DLE", "Drug Literature Evaluation, 약물 문헌 평가 [즉, 논문을 비판적으로 읽고 가치를 판단하는 것]"),
    ("RCT", "Randomized Controlled Trial, 무작위 대조 시험 [즉, 제비뽑기로 군을 나눠 비교하는 실험]"),
    ("ITT", "Intention-To-Treat, 치료 의향 분석 [즉, 처음 배정된 사람을 모두 분석]"),
    ("PP", "Per-Protocol, 계획 준수 분석 [즉, 규칙을 끝까지 지킨 사람만 분석]"),
    ("ARR", "Absolute Risk Reduction, 절대위험감소"),
    ("RRR", "Relative Risk Reduction, 상대위험감소"),
    ("RR", "Relative Risk, 상대위험도"),
    ("NNT", "Number Needed to Treat, 치료필요수 [즉, 1명이 효과를 보려면 몇 명을 치료해야 하나]"),
    ("NNH", "Number Needed to Harm, 위해필요수 [즉, 몇 명을 치료하면 1명에게 부작용이 생기나]"),
    ("HR", "Hazard Ratio, 위험비: 시간에 따른 사건 발생 속도 비교"),
    ("CI", "Confidence Interval, 신뢰구간"),
    ("COI", "Conflict Of Interest, 이해 상충 [즉, 연구 결과에 이해관계가 걸린 상태]"),
    ("IRB", "Institutional Review Board, 기관생명윤리위원회"),
    ("ADR", "Adverse Drug Reaction, 이상약물반응"),
    ("QALY", "Quality-Adjusted Life Year, 질보정수명 [즉, 삶의 질까지 반영한 생존 기간]"),
    ("PICO", "Patient·Intervention·Comparison·Outcome, 피코: 임상 질문의 4요소"),
    ("NCI", "National Cancer Institute, 미국 국립암연구소 — 부작용 등급 기준을 만듦"),
    ("EGF", "Epidermal Growth Factor, 상피세포 성장인자"),
    ("CSV", "Comma-Separated Values: 쉼표로 칸을 나눈 표 파일"),
    ("Clarivate", "클래리베이트: EndNote 제작사"),
    ("Output Style", "출력 양식 [즉, 참고문헌을 적는 서지 형식]"),
    ("Field Code", "필드 코드 [즉, Word 문서 속 EndNote와 연결된 숨은 코드]"),
    ("Smart Group", "스마트 그룹 [즉, 조건에 맞는 문헌을 자동으로 모아 주는 그룹]"),
    ("Vancouver", "밴쿠버: 본문에 번호로 인용하는 양식"),
    ("Hawthorne effect", "호손 효과 [즉, 관찰받는다는 걸 의식해 행동이 달라지는 것]"),
    ("funnel plot", "퍼널 플롯 [즉, 출판 비뚤림을 확인하는 깔때기 모양 그림]"),
    ("Type I", "제1종 오류 [즉, 효과가 없는데 있다고 하는 실수, 위양성]"),
    ("Type II", "제2종 오류 [즉, 효과가 있는데 없다고 하는 실수, 위음성]"),
    ("검정력", "power, 1−β [즉, 진짜 차이가 있을 때 잡아낼 확률]"),
    ("PS matching", "Propensity Score matching, 성향점수 매칭 [즉, 특성이 비슷한 환자끼리 짝지어 비교]"),
    ("Kaplan-Meier", "카플란-마이어: 계단 모양 생존 곡선을 그리는 방법"),
    ("log-rank", "로그순위 검정: 두 생존 곡선 비교"),
    ("ClinicalTrials.gov", "클리니컬트라이얼즈: 미국 임상시험 사전 등록 사이트"),
    ("AGREE II", "아그리 투: 진료지침(가이드라인) 질 평가 도구"),
    ("GRADE", "그레이드: 근거 수준·권고 강도 평가 체계"),
    ("Clipboard", "클립보드 [즉, 검색 결과 임시 보관함]"),
    ("Citation manager", "사이테이션 매니저 [즉, 서지 관리 프로그램용 파일로 내보내기]"),
    ("OpenURL", "오픈 유알엘: 학교 구독 권한으로 원문을 찾게 하는 주소 설정"),
    ("Find Duplicates", "중복 문헌 찾기"),
    ("Find Full Text", "원문 PDF 자동 찾기"),
    ("Plain Text", "일반 텍스트 [즉, 필드 코드를 없애 글자로 고정한 문서]"),
    ("peer review", "동료 심사 [즉, 같은 분야 전문가가 출판 전에 검토]"),
    ("placebo", "위약 [즉, 약효 성분이 없는 가짜 약]"),
    ("crossover", "교차 설계 [즉, 한 사람이 두 약을 순서를 바꿔 모두 복용]"),
    ("censored", "중도절단 [즉, 연구가 끝날 때까지 사건이 안 생겨 관찰이 끊긴 자료]"),
    ("compliance", "순응도 [즉, 처방대로 약을 먹었는지]"),
    ("PDF import", "PDF 파일에서 서지 정보를 읽어 반입"),
    ("Filter import", "필터 반입 [즉, 데이터베이스에서 받은 파일을 형식(필터)을 지정해 가져오기]"),
    ("Direct input", "직접 입력"),
    ("Online search", "온라인 검색 [즉, EndNote 안에서 데이터베이스를 바로 검색]"),
    ("My NCBI", "마이 엔씨비아이: PubMed 개인 계정 — 검색 저장·알림"),
    ("overstate", "과장하다"),
    ("hallucination", "할루시네이션 [즉, AI가 그럴듯한 거짓을 만들어 내는 것]"),
]

_TERMS = sorted(G, key=lambda x: -len(x[0]))


def _pat(t):
    if re.fullmatch(r"[A-Za-z][A-Za-z0-9 .\-]*", t):
        return re.compile(r"(?<![A-Za-z0-9])" + re.escape(t) + r"(?![A-Za-z0-9])(?!\s*\()")
    return re.compile(re.escape(t) + r"(?!\s*\()")


_P = [(t, g, _pat(t)) for t, g in _TERMS]
SKIP_CLS = ("gl", "nogl")


def apply(page_html):
    used = set()
    tok = []
    parts = re.split(r"(<[^>]+>)", page_html)
    skip = 0
    stack = []
    for k, seg in enumerate(parts):
        if seg.startswith("<"):
            m = re.match(r"<(/?)(\w+)", seg)
            if m:
                closing, tag = m.group(1), m.group(2)
                if tag in ("style", "script", "title"):
                    skip += -1 if closing else 1
                elif not closing and not seg.endswith("/>") and tag not in ("br", "img", "meta", "link"):
                    cm = re.search(r'class=["\']([^"\']*)', seg)
                    s = bool(cm and set(cm.group(1).split()) & set(SKIP_CLS)) or tag in ("h1",)
                    stack.append(s)
                elif closing and stack:
                    stack.pop()
            continue
        if skip or any(stack):
            continue
        for t, g, p in _P:
            if t in used:
                continue
            m = p.search(seg)
            if not m:
                continue
            idx = len(tok)
            tok.append(f'{m.group(0)}<span class="gl">({g})</span>')
            seg = seg[:m.start()] + f"\x00{idx}\x00" + seg[m.end():]
            used.add(t)
        parts[k] = seg
    out = "".join(parts)
    return re.sub(r"\x00(\d+)\x00", lambda m: tok[int(m.group(1))], out)
