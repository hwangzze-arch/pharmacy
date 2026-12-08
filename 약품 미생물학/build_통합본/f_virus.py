# -*- coding: utf-8 -*-
"""기말 바이러스 학습자료 (제10장 병원성 바이러스 · (−)ssRNA ~ HBV)
강의 슬라이드(Viruses_2026 120쪽~끝) + 녹취록 5개(수업2~6) 반영.
실제 기말 형식: 보기 ①~⑪ 세트 + 문항별 지정 개수 고르기."""
from core import RAW, S, SEC, card, ul, table, img, MARKS, PAGES
import svgs

P = "vr"
CIR = MARKS["circle"]
SETS = []   # 세트 문제 모음 (렌더링은 맨 끝)
TOC = []    # (badge, title) — 표지 목차


def add_toc(badge, title):
    TOC.append((badge, title))


# 페이지별 '안 보고 답하기' 셀프테스트 (답은 그 페이지 위쪽 내용이 정답지)
SELFTEST = {
    "기말 범위 한눈에 — (−)ssRNA · 레트로 · HBV": [
        "V·VI·VII군 중 <b>역전사</b>를 하는 군 2개는? 각각 유전체는 RNA? DNA?",
        "필로(에볼라)·아레나는 올해 시험 범위에 포함?"],
    "파라믹소바이러스과 개요 + 뉴캐슬병(NDV)": [
        "파라믹소는 분절? 비분절? (인플루엔자와 반대)",
        "NDV 자연숙주는? 가금류 치사율은?"],
    "헨니파(니파·헨드라) · 홍역 · 파라인플루엔자 · 볼거리": [
        "니파·헨드라의 <b>중간숙주</b>는 각각?",
        "홍역 R0 범위는? Koplik 반점은 언제 나타나나?",
        "MMR 백신 3가지는? 그중 파라믹소가 아닌 것은?"],
    "RSV · 메타뉴모 (뉴모바이러스과) + 리바비린": [
        "syncytial의 뜻은? RSV 치료제·예방약은?",
        "리바비린 공식 적응증 2개 + 효과 보고되는 출혈열 바이러스는?"],
    "랍도(광견병) · 번야(한타)": [
        "광견병 진단에 쓰는 봉입체 이름은? 왜 '물린 뒤 백신'이 치료가 되나?",
        "한타 자연숙주(매개체)·최초 분리자·백신 이름은?"],
    "오르토믹소바이러스과 — 인플루엔자 구조·8분절": [
        "HA와 NA의 역할은 각각? (부착/방출)",
        "A형 아형 분류 기준 단백질 2개는? B형 계열 2개는?"],
    "인플루엔자 — 소변이/대변이 · 팬데믹 · 조류독감 · 백신": [
        "소변이(drift)와 대변이(shift)의 기전 차이는?",
        "돼지가 '혼합용기'인 이유는? 2009 신종플루 재편성 3종은?"],
    "인플루엔자 항바이러스제 6종 — ★약물↔기전 매칭": [
        "타미플루의 표적과 막는 단계는? 아만타딘이 현재 안 쓰이는 이유는?",
        "발록사비르·파비피라비르·잉가비린·우미페노비르의 표적은 각각?"],
    "레트로바이러스 — 유전자·효소·생활사 + HTLV": [
        "pol 유전자가 만드는 <b>3대 효소</b>는? (약물 표적)",
        "HTLV-1이 일으키는 병 2개는?"],
    "HIV — 수용체 · 케모카인 · 임상 · 치료제": [
        "HIV 침투에 필요한 수용체 + 보조수용체 2종은?",
        "gp120과 gp41의 역할은 각각?"],
    "그룹7 — B형 간염 바이러스(HBV) + 간염 종합": [
        "데인 입자와 HBsAg 입자의 차이는? (감염성/백신)",
        "HIV와 HBV 양쪽에 쓰는 약 2개는? (별명은?)"],
    "인플루엔자 — 유행 용어 · 감기 vs 독감 (녹취 보충)": [
        "에피데믹·엔데믹·팬데믹의 차이는? 팬데믹은 누가 선언?",
        "독감과 감기의 차이는? 감기에 항생제를 주는 이유는?",
        "한국에서 닭 백신이 허용되는 조류독감 아형은?"],
    "레트로바이러스 — 구조·분류 (녹취 보충)": [
        "gag·env가 만드는 구조단백질 이름(MA·CA·NC / SU·TM)은?",
        "사람 질병을 일으키는 레트로 속 2개와 각각의 바이러스는? 약자 RSV 함정은?"],
}


def SS(kicker, title, body, sub=""):
    add_toc("s", title)
    qs = SELFTEST.get(title)
    if qs:
        lis = "".join(f'<li><b class="qn">Q{i}</b> {q}</li>' for i, q in enumerate(qs, 1))
        body += (f'<div class="selftest"><span class="stlabel">✋ 위 가리고 답하기</span>'
                 f'<ul class="stq">{lis}</ul></div>')
    S(P, kicker, title, body, sub)


# ============================================================ 요약
SEC("바이러스 요약", "요약")

SS("범위", "기말 범위 한눈에 — (−)ssRNA · 레트로 · HBV",
   '<div class="row c2">' +
   card("볼티모어로 보는 기말 범위",
        table(["군", "유전체", "과 (기말)", "대표"], [
            ["<b>V</b>", "(−)ssRNA", "파라믹소 · 랍도 · 번야 · 오르토믹소", "홍역·볼거리·RSV / 광견병 / 한타 / 인플루엔자"],
            ["<b>VI</b>", "ssRNA-RT", "레트로", "HTLV · HIV"],
            ["<b>VII</b>", "dsDNA-RT", "헤파드나", "HBV(B형 간염)"]]) +
        "<p style='margin-top:1.4mm'>V·VI·VII 모두 <b>외피 O</b>. VI·VII은 <b>역전사</b>를 함(공통). VI=RNA, VII=DNA.</p>", "soft") +
   card("녹취록에서 꼭 나온 포인트 <span class='mt'>🎯</span>",
        ul(["<b>옛 이름 병기</b> → 옛 속명(Morbillivirus, Rubulavirus 등)으로 외워도 됨",
            "필로(에볼라)·아레나는 <b>올해 범위 아님</b>, 한 번 읽기만",
            "홍역 R0 12~18 <b>가장 전파력 강함</b> / 공기(비말핵) 전파",
            "타미플루 = NA 억제 → <b>방출 차단</b> (국시 빈출)",
            "광견병 = <b>잠복기 길어 물린 뒤 백신이 치료</b> (국시 빈출)",
            "리바비린 = HCV·RSV(+한타) / HIV·HBV 겸용 = <b>라미부딘·테노포비어</b>"]), "warm") +
   '</div>' +
   '<div class="one-line">시험 형식: 보기 ①~⑪ 제시 → 문항마다 <b>지정 개수</b>만큼 고르기 · 45문항 · 각 1점 · 서술형 없음 &nbsp;|&nbsp; 표시: 🎯 교수님 녹취 강조 · <b>★</b> 출제 유력</div>')

SS("V-1", "파라믹소바이러스과 개요 + 뉴캐슬병(NDV)",
   '<div class="row c2">' +
   card("파라믹소바이러스과 공통",
        ul(["<b>myxo=점액(호흡기)</b>, <b>para=beyond(오르토믹소 옆 다른 그룹)</b>",
            "<b>외피 O</b>, <b>비분절</b> (−)ssRNA (← 인플루엔자는 분절!)",
            "분류 개정: 서브패밀리 Pneumovirinae → <b>패밀리 Pneumoviridae로 승격</b> (뉴모=폐렴)",
            "새 서브패밀리 이름(Avula-, Ortho-, Meta-, Rubula-)은 <b>외울 필요 없음</b> → 바이러스 '이름'을 외우기",
            "옛 속↔바이러스: Morbilli=홍역, Rubula=볼거리·파라인플루 2·4, Respiro=파라인플루 1·3"]), "soft") +
   card("뉴캐슬병 바이러스 (NDV) — 국시 가능성 거의 0, 상식",
        ul(["자연숙주 = <b>야생 철새</b> (철새 분변에서 가장 많이 분리, 그다음 인플루엔자)",
            "가금류에서 <b>치사율 90%</b> (고병원성 조류독감 H5N1은 ~100%)",
            "증상: 호흡기 + <b>신경(보행장애·발작·고개 젖힘)</b> → 고병원성 AI와 유사",
            "<b>1926년 영국 뉴캐슬</b>에서 분리",
            "인수공통이나 사람은 <b>가벼운 결막염·독감 유사</b> (H5N1 사람 치사율 50~60%와 대비)",
            "백신: 사람용 X, <b>가금류용 O</b> / 치료제 X"]), "") +
   '</div>')

SS("V-1", "헨니파(니파·헨드라) · 홍역 · 파라인플루엔자 · 볼거리",
   table(["바이러스", "숙주·전파", "핵심 증상", "백신", "치료제"], [
       ["<b>니파</b> (헨니파)", "자연숙주 <b>박쥐</b> → 중간숙주 <b>돼지</b> → 사람, 호흡기", "뇌염(치명률 74.5%, 최대 100%), 동남아, <b>BSL-4</b>, 별명 'barking pig'", "X", "X"],
       ["<b>헨드라</b> (헨니파)", "박쥐 → 중간숙주 <b>말</b> → 사람, 호흡기", "뇌염·수막염(~70%), 호주", "X", "X"],
       ["<b>홍역</b> (Morbillivirus)", "<b>공기(비말핵) 전파</b>, R0 <b>12~18</b>(최고)<span class='mt'>🎯</span>", "<b>Koplik 반점</b>(발진 2~3일 전), 발진(반구진·홍반), 폐렴·뇌염, 실명", "<b>MMR(생)</b>", "X"],
       ["<b>파라인플루엔자</b> 1~4", "감기 바이러스(인플루엔자 아님!)<span class='mt'>🎯</span>", "<b>1·2형=크룹</b> / <b>3형=세기관지염·폐렴</b> (1·3=Respiro, 2·4=Rubula)", "X", "X"],
       ["<b>볼거리</b> (Rubulavirus)", "호흡기, R0 5~7", "<b>이하선(귀밑샘) 부종</b>, 고환염·수막염·난청, <b>임신초기 자연유산</b>, 이환율↑ <b>치사율 0.001%</b><span class='mt'>🎯</span>, '항아리 손님'", "<b>MMR(생)</b>", "X"],
   ]) +
   '<div class="row c2">' +
   card("홍역 꼭 기억", ul(["어릴 때 안 걸리고 <b>성인이 처음 걸리면 더 심함</b><span class='mt'>🎯</span> (A형 간염과 같은 특성)",
                         "치사율 3~6%(백신 전 25~50%)", "대학 1~2학년 항체 저하 → 집단생활 중 유행"]), "soft") +
   card("MMR = 3가지 (모두 생백신)", ul(["<b>M</b>easles 홍역(파라믹소)", "<b>M</b>umps 볼거리(파라믹소)", "<b>R</b>ubella 풍진(토가, 중간범위)"]), "warm") +
   '</div>')

SS("V-1", "RSV · 메타뉴모 (뉴모바이러스과) + 리바비린",
   '<div class="row c2">' +
   card("RSV / 메타뉴모 — 쌍둥이",
        ul(["둘 다 넓게 보면 <b>감기 바이러스</b>, <b>영유아(생후 2~3개월~돌)·65세↑</b>에서 세기관지염·폐렴",
            "메타뉴모는 <b>2001 네덜란드</b>에서 첫 인지 → 그 전엔 다 RSV로 봄",
            "<b>syncytial=세포융합(syncytia)</b>: F 단백질로 숙주세포 융합 → 거대세포 = 전형적 <b>CPE</b>",
            "<b>백신 없음</b>"]), "soft") +
   card("리바비린 (ribavirin) <span class='mt'>🎯</span>",
        ul(["뉴클레오사이드 유사체",
            "공식 적응증 = <b>RSV + C형 간염(HCV)</b> (+ 일부 출혈열: 라싸, <b>한타는 효과 보고</b>)",
            "중증 RSV(심한 기관지폐렴)엔 <b>흡입</b> 형태 사용",
            "⚠ 보기에 리바비린 대상으로 <b>한타바이러스</b> 있으면 맞는 것으로<span class='mt'>🎯</span><span class='ms'>★</span>"]), "warm") +
   '</div>' +
   '<div class="one-line">RSV 예방 = <b>팔리비주맙(palivizumab)</b> 등 항체(예방 목적) · 치료 = 리바비린 · <b>백신은 없음</b></div>')

SS("V-2", "랍도(광견병) · 번야(한타)",
   '<div class="row c2">' +
   card("광견병 (Rhabdoviridae) <span class='ms'>★</span> 국시 빈출",
        ul(["<b>rhabdo=막대 → 총알 모양</b>, 캡시드 <b>나선형</b>(정이십면체 아님), 외피 O",
            "<b>신경친화성</b>: 중추신경계 복제. 감염동물 <b>침(물림)</b>으로 전파(인수공통)",
            "임상 2형: <b>광폭형</b>(대뇌변연계) / <b>마비형</b>(신피질)",
            "초기 <b>flu-like</b>(인플루엔자 '유사', 인플루엔자 아님!)<span class='mt'>🎯</span><span class='ms'>★</span> → 공포→<b>공수병</b>, 환각·마비",
            "진단: <b>Negri 소체</b>(감염세포 세포질 봉입체)",
            "<span class='hl'>잠복기 ~4주로 길어, 물린 뒤 백신이 치료가 됨</span><span class='mt'>🎯</span><span class='ms'>★</span> (백신 후 항체 1주 80~90%, 2주 최대) · 사백신, 치료제 X(면역글로불린만)"]), "soft") +
   card("한타바이러스 (Bunyaviridae → Hantaviridae)",
        ul(["분절 암기 <b>ABO</b>(Arena·Bunya·Ortho)<span class='mt'>🎯</span>, 번야=<b>3분절(L·M·S)</b> — 대문자 B에서 기둥 빼면 3",
            "매개체=절지동물 또는 설치류 / 한타 자연숙주=매개체 = <b>등줄쥐(Apodemus agrarius)</b>, 소변·배설물 분말 흡입·물림",
            "<b>유라시아=신증후군출혈열(HFRS)</b>: 발열·출혈(<b>혈소판↓</b>)·신장(<b>단백뇨</b>)·빈혈",
            "<b>아메리카=한타 폐증후군(HPS)</b>: 호흡곤란·심혈관 쇼크",
            "치사율 과거 20~40% → <b>현재 ~7%</b>",
            "<b>1976 이호왕, 한탄강</b> 분리 / 백신 <b>한타박스</b>(사백신, 한국·중국) / 리바비린"]), "") +
   '</div>')

SS("V-3", "오르토믹소바이러스과 — 인플루엔자 구조·8분절",
   f'<div class="card2 mid">{svgs.FLU}</div>' +
   '<div class="row c2">' +
   card("8개 분절 · 단백질 (A·B형 8, C형 7)",
        table(["분절", "단백질", "역할 / 약물"], [
            ["1·2·3", "PB2·PB1·PA", "중합효소 복합체 (PB2=cap 인지, <b>PB1=중합</b>, PA=cap 절단)"],
            ["4", "<b>HA</b>", "HA1=시알산 결합 / HA2=막 융합"],
            ["5", "NP", "RNA 안정화"],
            ["6", "<b>NA</b>", "시알산 잘라 <b>방출</b>"],
            ["7", "M (M1·M2)", "M2=<b>이온 채널</b>"],
            ["8", "NS", "비구조"]])) +
   card("타입 · 아형",
        ul(["<b>D형</b>=소만, 인수공통 X / <b>C형</b>=사람·돼지·개, 산발·경미 / <b>A·B형</b>이 겨울 독감 주원인, 대표=A형",
            "<b>A형 아형</b> = HA(H1~18) × NA(N1~11) 조합 (예 H1N1·H3N2·H5N1)",
            "<b>B형</b> = 숙주 사람·물개·페럿, 아형 없이 계열 2개: <b>야마가타 / 빅토리아</b>",
            "A형 자연숙주 = <b>야생 물새</b>, A형 공통조상 = 조류 인플루엔자",
            "현재 계절 독감 = B형 + A형 H1N1·H3N2"]), "soft") +
   '</div>')

SS("V-3", "인플루엔자 — 소변이/대변이 · 팬데믹 · 조류독감 · 백신",
   '<div class="row c2">' +
   card("소변이 vs 대변이",
        ul(["<b>소변이(drift)</b> = 점돌연변이 축적(RNA라 <b>교정 없음</b>) → 매년 계절 유행 → 매년 백신",
            "<b>대변이(shift)</b> = <b>분절 재편성(reassortment)</b> → 완전 신종 → 팬데믹 (A형만)",
            "<b>돼지=혼합용기(mixing vessel)</b>: 조류형+사람형 수용체 모두 보유"]), "soft") +
   card("팬데믹 역사",
        table(["연도", "이름", "아형", "기전"], [
            ["1918", "스페인 독감", "<b>H1N1</b>", "조류가 직접 사람에 (이례)"],
            ["1957", "아시아 독감", "H2N2", "조류+사람 대변이"],
            ["1968", "홍콩 독감", "H3N2", "조류+사람 대변이"],
            ["2009", "신종플루", "H1N1", "<b>조류+사람+돼지</b> 대변이"]]) +
        "<p style='margin-top:1mm'>스페인 독감: 치사율 10~20%, 사망 5천만~1억. 중립국 스페인만 보도 자유로워 붙은 이름</p>", "") +
   '</div>' +
   '<div class="row c2">' +
   card("고병원성 조류독감",
        table(["계열", "사람 감염", "사람 간 전파", "치명률"], [
            ["<b>H5</b> (H5N1·N6·N8)", "O", "<b>X</b>", "50~60%"],
            ["<b>H7</b> (H7N9, 중국 동해안)", "O", "<b>제한적 O</b>", "~20%"]]), "warm") +
   card("백신 · 방역",
        ul(["동물 = 이동제한+<b>살처분</b> / 한국은 고병원성 AI 가금류 백신 <b>금지(트로이 목마 효과)</b><span class='mt'>🎯</span>",
            "사람 = 주로 <b>근육주사 사백신</b>, 일부 비강 생백신",
            "3가(H1N1+H3N2+B 1종) → 4가(B 둘) → <b>2020 이후 야마가타 소멸 → 다시 3가</b>(빅토리아)<span class='mt'>🎯</span>",
            "WHO 3~4월 예측 → 10월 출시 → 예측 틀리면 <b>미스매치('물백신')</b>"]), "") +
   '</div>')

SS("V-3", "인플루엔자 — 유행 용어 · 감기 vs 독감 (녹취 보충)",
   '<div class="row c2">' +
   card("유행 용어 (수업3)",
        table(["용어", "뜻"], [
            ["<b>에피데믹</b> (epidemic, 유행병)", "계절을 타고 특정 시기에 유행 (예: 겨울 독감)"],
            ["<b>엔데믹</b> (endemic, 풍토병)", "계절 무관, 특정 지역에 1년 내내 상존"],
            ["<b>팬데믹</b> (pandemic)", "여러 대륙·국가 동시 대유행, <b>WHO(1948 설립)</b>가 선언 (예: 2009 신종플루·코로나19)"]]) +
        "<p style='margin-top:1.2mm'>influenza ← 라틴어 <b>influentia = 유행</b> → 계절성</p>", "soft") +
   card("감기 vs 독감 (수업3·4)",
        ul(["<b>독감</b> = 인플루엔자 바이러스만. <b>38℃↑ 갑작스러운 고열 + 심한 근육통</b>",
            "<b>감기</b> = 바이러스뿐 아니라 세균·원충·진균의 호흡기 감염까지 통칭",
            "감기에 항생제 = <b>2차 세균감염 예방</b> 목적. 초기부터 무조건 처방은 <b>오남용</b>",
            "계절 독감 치명률 <b>~0.1%</b>(주로 65세↑ 폐렴)",
            "한국: 고병원성 AI 백신 금지지만 <b>저병원성 H9N2는 닭 백신 허용</b>(산란율만 저하)"]), "warm") +
   '</div>')

SS("V-3", "인플루엔자 항바이러스제 6종 — ★약물↔기전 매칭",
   table(["약물", "표적", "막는 단계", "비고"], [
       ["<b>오셀타미비르(타미플루)</b>·자나미비르·페라미비르", "<b>NA</b>", "자손 바이러스 <b>방출(release)</b><span class='ms'>★</span>", "현재 표준"],
       ["<b>아만타딘·리만타딘</b>", "<b>M2 이온채널</b>", "산성화 → <b>탈외피·유전체 방출</b>", "<b>전부 내성 → WHO 사용중지</b>"],
       ["<b>발록사비르 (baloxavir)</b>", "<b>PA</b> (cap-dependent endonuclease)", "<b>캡 스내칭</b>(전사 개시)", "신규"],
       ["<b>파비피라비르 (favipiravir)</b>", "<b>RdRp = PB1</b>", "RNA 중합", "신규"],
       ["<b>잉가비린 (ingavirin)</b>", "<b>NP</b>", "NP가 RNA에 결합 못 함", "신규"],
       ["<b>우미페노비르 (umifenovir)</b>", "<b>HA2</b>", "막 융합(membrane fusion)", "신규"],
   ]) +
   '<div class="one-line">타미플루=NA=방출 · 아만타딘=M2=탈외피 · <b>발록사비르=PA(캡) · 파비피라비르=PB1(중합) · 잉가비린=NP · 우미페노비르=HA2(융합)</b></div>')

SS("VI", "레트로바이러스 — 유전자·효소·생활사 + HTLV",
   f'<div class="card2 mid">{svgs.RETRO}</div>' +
   '<div class="row c2">' +
   card("유전자 · 3대 효소(모두 바이러스제 → 약물 표적) <span class='mt'>🎯</span>",
        table(["유전자", "산물"], [
            ["<b>gag</b>", "구조 (MA·CA·NC)"],
            ["<b>pol</b>", "효소: <b>PR</b>(프로테이스)·<b>RT</b>(역전사효소)·<b>IN</b>(인테그레이스)"],
            ["<b>env</b>", "외피 (SU·TM)"]]) +
        "<p style='margin-top:1mm'>(+)ssRNA <b>2개(dimer)</b> → (−)DNA → dsDNA → (+)mRNA. <b>RT = RNA 의존 DNA 중합효소</b>, IN은 숙주 DNA 삽입(provirus), PR은 폴리단백질 절단</p>", "soft") +
   card("HTLV (Deltaretrovirus)",
        ul(["<b>HTLV-1</b>이 중요 → <b>ATLL</b>(성인 T세포 백혈병/림프종), <b>HAM/TSP</b>(탈수초)",
            "HAM/TSP는 길랭-바레(자가면역)와 달리 <b>바이러스 매개</b><span class='mt'>🎯</span>",
            "<b>STI(성접촉)</b>·체액·모유 / 대부분 무증상, ~5% 발병, <b>30~50년 잠복</b>, ATLL 발병 시 1년 내 사망",
            "일본 남부·카리브·아프리카·미국 남동부",
            "백신 X, <b>오프라벨 AZT+IFN-α</b>"]), "") +
   '</div>')

SS("VI", "레트로바이러스 — 구조·분류 (녹취 보충)",
   '<div class="row c2">' +
   card("구조와 생활사",
        ul(["외피 O / 유전체 = <b>(+)ssRNA 2개(dimer)</b> → dsDNA처럼 보이나 상보결합 X",
            "발현: (+)ssRNA → (−)ssDNA → (±)dsDNA → (+)mRNA → 단백질 (부호가 계속 교대)",
            "구조단백질: gag → <b>MA</b>(matrix)·<b>CA</b>(capsid)·<b>NC</b>(RNA 안정화) / env → <b>SU</b>(바깥)·<b>TM</b>(막관통)",
            "<b>폴리단백질</b>(Gag/Gag-Pol/Env)로 만들어짐 → <b>프로테이스가 못 자르면 복제 불가</b><span class='mt'>🎯</span>",
            "생활사: 부착 → 침투·탈외피 → <b>역전사</b> → dsDNA → <b>통합(provirus)</b> → 복제 → 조립·방출"]), "soft") +
   card("분류 — 사람 질병은 2속만",
        table(["속", "바이러스"], [
            ["<b>Deltaretrovirus</b>", "<b>HTLV</b> (사람 T세포 백혈병 바이러스)"],
            ["<b>Lentivirus</b> (lenti=느린)", "<b>HIV</b> (에이즈 바이러스)"]]) +
        ul(["용어 관계: <b>Retroviridae(과) ⊃ Lentivirus(속) ⊃ HIV(종)</b>",
            "<b>Rous sarcoma virus</b>도 약자가 <b>RSV</b> → 호흡기 RSV와 <b>약자만 같고 다름</b><span class='mt'>🎯</span> (닭 육종, 수업에서 따로 안 다룸)",
            "기억할 과는 <b>Retroviridae</b> 하나"])) +
   '</div>')

SS("VI", "HIV — 수용체 · 케모카인 · 임상 · 치료제",
   '<div class="row c2">' +
   card("HIV 기본",
        ul(["<b>AIDS=후천성 면역결핍 증후군</b> (HIV 감염 ≠ AIDS, 잠복 <b>8~10년</b> 뒤 CD4+ 급감→합병증) · 진단 <b>CD4+ 수</b>",
            "<b>HIV-1</b>(전 세계·병원성↑) / HIV-2(서아프리카·↓) · 전파 STI·체액",
            "<b>수용체=CD4</b> + <b>보조수용체=CCR5 또는 CXCR4</b> (둘 다 결합해야 침투)",
            "gp160 → <b>gp120</b>(결합) + <b>gp41</b>(융합) / 트로피즘 <b>R5(CCR5)·X4(CXCR4)</b>",
            "기회감염: 칸디다증·<b>CMV</b>·폐렴·<b>카포시 육종</b>, CNS(치매·운동실조)<span class='mt'>🎯</span>"]), "soft") +
   card("케모카인 분류 (시스테인 모티프)",
        table(["종류", "모티프", "수용체"], [
            ["C(XC)", "C 하나", "XCR1"],
            ["<b>CC</b>", "C 연속", "CCR1~10 (<b>5=CCR5</b>)"],
            ["<b>CXC</b>", "C-X-C", "CXCR1~7 (<b>4=CXCR4</b>)"],
            ["CX3C", "C-XXX-C", "CX3CR1"]]), "warm") +
   '</div>' +
   '<div class="row c2">' +
   card("항-HIV 치료제 5그룹 (칵테일 요법) <span class='ms'>★</span>",
        table(["그룹", "대표 약"], [
            ["<b>NRTI</b> (뉴클레오사이드+RT)", "<b>AZT(지도부딘)</b>, 라미부딘(3TC), 테노포비어(뉴클레오타이드)"],
            ["<b>NNRTI</b> (논뉴클레오+RT)", "—"],
            ["<b>PI</b> (프로테이스)", "<b>리토나비어</b>, 로피나비어"],
            ["부착/융합 억제", "gp120·gp41"],
            ["인테그레이스 억제", "—"]]), "") +
   card("약 접미사 · 리토나비어",
        ul(["<b>-부딘(-vudine)=뉴클레오사이드</b> / <b>-포비어(-fovir)=뉴클레오타이드</b><span class='mt'>🎯</span>",
            "<b>리토나비어</b>=원래 HIV PI, 팍스로비드(+니르마트렐비르)에선 <b>CYP3A4 억제 PK 인핸서</b><span class='mt'>🎯</span>",
            "로피나비어=사스(2002~03) 때 PI"]), "soft") +
   '</div>')

SS("VII", "그룹7 — B형 간염 바이러스(HBV) + 간염 종합",
   '<div class="row c32">' +
   card("HBV (Hepadnaviridae)",
        ul(["<b>Hepadna = hepa(간)+dna(DNA)</b>. DNA 바이러스지만 <b>역전사함</b>",
            "<b>외피 O, 정이십면체 캡시드</b>",
            "<b>데인 입자</b>=완전체(감염성 O) / <b>HBsAg</b>=껍데기(감염성 X)→<b>백신 항원</b>",
            "<b>DNA 폴리머레이스 자체가 역전사 활성</b>(올인원) — 레트로는 RT 별도",
            "지놈=<b>부분 이중가닥 DNA</b>: 전장=(−), 상보=(+) 50~60%만",
            "복제: (−)→<b>(+) pregenomic RNA</b>→역전사→(−)DNA→부분 dsDNA (→항-HIV RT억제제가 HBV에도 적용)",
            "만성화: 성인 5~10% · 소아 30~50% · <b>영아 80~90%</b>"]), "soft") +
   f'<div class="card2 short">{svgs.HEP}</div>' +
   '</div>' +
   '<div class="row c2">' +
   card("만성 B형 간염 치료제 5종 <span class='mt'>🎯</span>",
        table(["약", "종류", "현황"], [
            ["라미부딘", "뉴클레오사이드", "내성→중단"],
            ["아데포비어", "뉴클레오타이드", "<b>신독성</b>→중단"],
            ["텔비부딘", "뉴클레오사이드", "내성→중단"],
            ["<b>엔테카비어</b>", "뉴클레오사이드", "<b>현재 표준</b>"],
            ["<b>테노포비어</b>", "뉴클레오타이드", "<b>현재 표준</b>"]]), "warm") +
   card("꼭 기억",
        ul(["<b>HIV+HBV 겸용 = 라미부딘·테노포비어</b> ('라테')<span class='mt'>🎯</span><span class='ms'>★</span> / 나머지는 HBV만",
            "급성 치료제 X, 노출 1주 내·신생아엔 <b>면역글로불린</b>",
            "백신 = 재조합 HBsAg",
            "팜시클로비어는 <b>빼기</b>(교수님)"]), "") +
   '</div>')


# ============================================================ 세트 문제
def SET(title, box, qs, cols=2):
    """box: 보기 리스트(최대 11) / qs: [dict(q, n, ans=[0-based idx], exp=[...])]"""
    SETS.append(dict(title=title, box=box, qs=qs, cols=cols))
    add_toc("p", "세트 " + title.split("·")[0].strip())


SET("세트 1 · 파라믹소바이러스과",
    ["뉴캐슬병 바이러스(NDV)", "니파 바이러스", "헨드라 바이러스", "홍역 바이러스", "볼거리 바이러스",
     "파라인플루엔자 1형", "파라인플루엔자 3형", "RSV", "메타뉴모바이러스", "풍진 바이러스", "에볼라 바이러스"],
    [
     dict(q="자연숙주가 박쥐이고 중간숙주(돼지·말)를 거쳐 사람에게 뇌염을 일으키는 것을 모두 고르시오.", n=2, ans=[1, 2],
          exp=["O|②::니파 — 중간숙주 <b>돼지</b>, 동남아, 치명률 74.5%.", "O|③::헨드라 — 중간숙주 <b>말</b>, 호주.",
               "KEY|둘 다 자연숙주 박쥐, 호흡기 전파, BSL-4, 백신·치료제 없음"]),
     dict(q="보기 중 파라믹소바이러스과에 속하면서 MMR 백신으로 예방하는 것을 모두 고르시오.", n=2, ans=[3, 4],
          exp=["O|④::홍역(Measles) — 파라믹소, MMR의 M.", "O|⑤::볼거리(Mumps) — 파라믹소, MMR의 M.",
               "X|⑩::풍진(Rubella)은 MMR의 R이지만 <b>토가바이러스</b> — 파라믹소 아님.",
               "TIP|MMR = 홍역·볼거리(파라믹소) + 풍진(토가). 조건이 두 개면 둘 다 맞는 것만 고른다"]),
     dict(q="파라인플루엔자 바이러스 중 크룹의 가장 흔한 원인과 세기관지염·폐렴의 원인을 순서대로 고르시오(2개).", n=2, ans=[5, 6],
          exp=["O|⑥::파라인플루엔자 1형 = <b>크룹</b>의 가장 흔한 원인.", "O|⑦::파라인플루엔자 3형 = <b>세기관지염·폐렴</b>.",
               "KEY|인플루엔자가 아니라 감기 바이러스! 1·3형=Respirovirus, 2·4형=Rubulavirus"]),
     dict(q="뉴모바이러스과에 속하며 영유아·65세 이상에서 세기관지염·폐렴을 잘 일으키고 백신이 없는 것을 모두 고르시오.", n=2, ans=[7, 8],
          exp=["O|⑧::RSV — syncytial(F 단백질로 세포융합), 치료 리바비린·예방 팔리비주맙.", "O|⑨::메타뉴모 — RSV의 '쌍둥이', 2001 네덜란드에서 처음 인지.",
               "KEY|뉴모바이러스과(파라믹소에서 승격) = RSV·메타뉴모, 둘 다 백신 없음"]),
     dict(q="Koplik 반점과 공기(비말핵) 전파가 특징이며 R0가 가장 높은 것을 1개 고르시오.", n=1, ans=[3],
          exp=["O|④::홍역 — <b>Koplik 반점</b>(발진 2~3일 전 입 안 흰 점), <b>R0 12~18</b> 최고, 공기 전파.",
               "TIP|성인 첫 감염이 더 심함 / 합병증 폐렴·뇌염"]),
     dict(q="이하선(귀밑샘) 부종이 특징이고 '항아리 손님'이라 불리며 이환율은 높지만 치사율이 매우 낮은 것을 1개 고르시오.", n=1, ans=[4],
          exp=["O|⑤::볼거리 — 이하선염, 고환염·수막염·난청, <b>치사율 0.001%</b>, R0 5~7.",
               "TIP|morbidity(이환율)↑ mortality(치사율)↓"]),
    ])

SET("세트 2 · 랍도 · 번야 · 봉입체/소체",
    ["광견병 바이러스", "한타바이러스", "홍역 바이러스", "천연두 바이러스", "CMV",
     "Negri 소체", "Guarnieri 소체", "Koplik 반점", "부엉이 눈 봉입체", "등줄쥐(Apodemus agrarius)", "박쥐"],
    [
     dict(q="총알(막대) 모양이고 나선형 캡시드를 가지며 중추신경계에 친화성을 보이는 것을 1개 고르시오.", n=1, ans=[0],
          exp=["O|①::광견병 — rhabdo=막대, <b>총알 모양·나선형</b>, 신경친화성, 침(물림) 전파.",
               "KEY|잠복기 길어 물린 뒤 백신이 치료가 됨(국시 빈출)"]),
     dict(q="등줄쥐가 자연숙주이자 매개체이며 신증후군 출혈열 또는 폐증후군을 일으키는 것을 1개 고르시오.", n=1, ans=[1],
          exp=["O|②::한타 — 유라시아 HFRS(출혈·혈소판↓·단백뇨) / 아메리카 HPS. 1976 이호왕 분리, 백신 한타박스.",
               "TIP|분절 암기 ABO, 번야=3분절"]),
     dict(q="광견병 진단에 쓰이는, 감염세포 세포질에서 관찰되는 봉입체를 1개 고르시오.", n=1, ans=[5],
          exp=["O|⑥::<b>Negri 소체</b> — 광견병 감염세포 <b>세포질</b>의 봉입체. 검체를 감수성 세포에 넣어 배양한 뒤 관찰.",
               "X|⑦⑨::Guarnieri 소체(천연두)·부엉이 눈 봉입체(CMV)는 중간고사 범위 바이러스.",
               "X|⑧::Koplik 반점은 <b>홍역</b>에서 입 안 점막에 보이는 반점 — 봉입체가 아님."]),
     dict(q="리바비린이 (공식 적응증은 아니지만) 효과가 보고되어 보기에 포함되면 맞는 것으로 보는 것을 1개 고르시오.", n=1, ans=[1],
          exp=["O|②::한타바이러스 — 리바비린 공식 적응증은 HCV·RSV지만 <b>한타에도 효과 보고</b>.",
               "TIP|보기에 리바비린+한타 → 맞는 것으로 (교수님)"]),
     dict(q="홍역에서 발진이 나기 2~3일 전 입 안 점막에 나타나는 특징적 소견을 1개 고르시오.", n=1, ans=[7],
          exp=["O|⑧::Koplik 반점 — 홍역의 조기 진단 단서(입 안 흰 점).",
               "참고|광견병=Negri(세포질), 천연두=Guarnieri, CMV=부엉이 눈 → 세트에서 자주 섞어 냄."]),
    ])

SET("세트 3 · 인플루엔자 (구조·분절·변이)",
    ["PB2", "PB1", "PA", "HA", "NP", "NA", "M2", "NS", "항원 소변이(drift)", "항원 대변이(shift)", "돼지(mixing vessel)"],
    [
     dict(q="인플루엔자 중합효소 복합체를 이루는 것을 모두 고르시오.", n=3, ans=[0, 1, 2],
          exp=["O|①②③::PB2·PB1·PA = 중합효소 복합체.", "KEY|PB2=cap 인지, PB1=중합(RdRp), PA=cap 절단(endonuclease)"]),
     dict(q="바이러스 표면에 있으며 각각 '세포 부착'과 '자손 방출'을 담당하는 것을 순서대로 고르시오(2개).", n=2, ans=[3, 5],
          exp=["O|④::HA — 시알산에 <b>부착</b>(HA1), 막 융합(HA2).", "O|⑥::NA — 시알산 잘라 <b>방출</b>.",
               "TIP|HA=들어감, NA=나감. NA 억제=타미플루"]),
     dict(q="항원 대변이(shift)와 직접 관련된 것을 모두 고르시오.", n=2, ans=[9, 10],
          exp=["O|⑩::대변이 = <b>분절 재편성</b> → 신종 → 팬데믹(A형만).", "O|⑪::<b>돼지</b> = 조류형+사람형 수용체 모두 보유 → 혼합용기.",
               "X|⑨::소변이(drift)는 점돌연변이(교정 없음) → 매년 계절유행."]),
     dict(q="중합효소 복합체(PB2·PB1·PA) 중 신규 항바이러스제의 표적이 되는 것을 모두 고르시오.", n=2, ans=[1, 2],
          exp=["O|②::PB1 ← 파비피라비르(RNA 중합 억제).", "O|③::PA ← 발록사비르(엔도뉴클레아제·캡 스내칭 억제).",
               "X|①::PB2 = 숙주 mRNA의 cap 인지 — 이를 표적으로 하는 약은 수업에 없음.",
               "KEY|표적 전체: PB1(파비피라비르)·PA(발록사비르)·NP(잉가비린)·HA2(우미페노비르)·NA(타미플루)·M2(아만타딘)"]),
     dict(q="A형 인플루엔자의 아형(예: H1N1·H3N2)을 나누는 기준이 되는 표면 단백질을 2개 고르시오.", n=2, ans=[3, 5],
          exp=["O|④⑥::<b>HA(H1~18) × NA(N1~11)</b>의 조합으로 A형 아형을 나눈다.",
               "TIP|B형도 HA·NA가 있지만 아형으로 나누지 않고 야마가타/빅토리아 <b>계열</b>로만 나눈다"]),
    ], cols=3)

SET("세트 4 · 인플루엔자 약물·팬데믹·조류독감",
    ["오셀타미비르", "아만타딘", "발록사비르", "파비피라비르", "잉가비린",
     "우미페노비르", "H1N1(1918)", "H2N2(1957)", "H3N2(1968)", "H5N1", "H7N9"],
    [
     dict(q="뉴라미니다아제(NA)를 억제해 바이러스 방출을 막는 것을 1개 고르시오.", n=1, ans=[0],
          exp=["O|①::오셀타미비르(타미플루) = NA 억제 → 방출 차단.", "참고|아만타딘=M2(탈외피), 현재 내성으로 미사용"]),
     dict(q="신규 항바이러스제 중 바이러스 RNA 중합효소 복합체(PB1 또는 PA)를 표적으로 하는 것을 모두 고르시오.", n=2, ans=[2, 3],
          exp=["O|③::발록사비르 = <b>PA</b>(엔도뉴클레아제, 캡 스내칭 억제).", "O|④::파비피라비르 = <b>PB1</b>(RdRp, RNA 중합 억제).",
               "X|⑤::잉가비린 = NP(핵단백질) — 중합효소 아님.", "X|⑥::우미페노비르 = HA2(막 융합) — 중합효소 아님.",
               "KEY|신규 4종: 발록사비르=PA · 파비피라비르=PB1 · 잉가비린=NP · 우미페노비르=HA2"]),
     dict(q="조류+사람 인플루엔자의 항원 대변이로 생긴 팬데믹 아형을 모두 고르시오.", n=2, ans=[7, 8],
          exp=["O|⑧::H2N2(1957 아시아 독감) — 조류+사람 대변이.", "O|⑨::H3N2(1968 홍콩 독감) — 조류+사람 대변이.",
               "X|⑦::H1N1(1918 스페인 독감)은 대변이가 아니라 <b>조류독감이 직접 사람에게</b> 넘어온 이례적 경우.",
               "TIP|2009 신종플루(H1N1)는 조류+사람+<b>돼지</b> 대변이"]),
     dict(q="사람 감염 시 치명률이 50~60%로 높지만 아직 사람 간 전파가 (거의) 일어나지 않는 고병원성 조류독감을 1개 고르시오.", n=1, ans=[9],
          exp=["O|⑩::H5N1 — 사람 치명률 50~60%, 사람 간 전파 X(숙주 적응 안 됨).",
               "참고|H7N9은 치명률 ~20%지만 제한적 사람 간 전파 O"]),
    ], cols=3)

SET("세트 5 · 레트로 · HIV",
    ["gag", "pol", "env", "역전사효소(RT)", "인테그레이스(IN)", "프로테이스(PR)",
     "CD4", "CCR5", "CXCR4", "gp120", "gp41"],
    [
     dict(q="레트로바이러스가 스스로 만들며 약물 표적이 되는 효소를 모두 고르시오.", n=3, ans=[3, 4, 5],
          exp=["O|④::RT = RNA 의존 DNA 중합효소.", "O|⑤::IN = 숙주 DNA 삽입(provirus).", "O|⑥::PR = 폴리단백질 절단.",
               "KEY|셋 다 pol 유전자 산물, 숙주엔 없음 → NRTI/NNRTI·인테그레이스억제제·PI"]),
     dict(q="HIV가 세포에 침투할 때 gp120이 결합하는 수용체와 보조수용체를 모두 고르시오.", n=3, ans=[6, 7, 8],
          exp=["O|⑦::CD4 — 수용체.", "O|⑧::CCR5 — 보조수용체(R5-tropic).", "O|⑨::CXCR4 — 보조수용체(X4-tropic).",
               "KEY|CD4 + (CCR5 또는 CXCR4) 둘 다 결합해야 침투"]),
     dict(q="gp160이 절단되어 생기며 각각 '수용체 결합'과 '막 융합'을 담당하는 것을 순서대로 고르시오(2개).", n=2, ans=[9, 10],
          exp=["O|⑩::gp120 = CD4·보조수용체 <b>결합</b>.", "O|⑪::gp41 = 외피-세포막 <b>융합</b>(fusion peptide).",
               "TIP|약품미생물학은 gp120에 초점"]),
     dict(q="구조 단백질(캡시드 등)을 암호화하는 유전자를 1개 고르시오.", n=1, ans=[0],
          exp=["O|①::gag = 구조(MA·CA·NC).", "참고|pol=효소, env=외피"]),
     dict(q="HIV 침투 시 '보조수용체(coreceptor)'로 작용하는 것을 모두 고르시오.", n=2, ans=[7, 8],
          exp=["O|⑧::CCR5 — R5-tropic.", "O|⑨::CXCR4 — X4-tropic.",
               "X|⑦::CD4는 '주' 수용체(보조수용체 아님).",
               "KEY|CD4(주) + CCR5 또는 CXCR4(보조) 둘 다 결합해야 침투"]),
    ])

SET("세트 6 · HBV · 간염 · 종합",
    ["A형 간염(HAV)", "B형 간염(HBV)", "C형 간염(HCV)", "E형 간염(HEV)", "데인 입자",
     "HBsAg 입자", "라미부딘", "테노포비어", "엔테카비어", "아데포비어", "면역글로불린"],
    [
     dict(q="역전사(reverse transcription)를 하는 간염 바이러스를 1개 고르시오.", n=1, ans=[1],
          exp=["O|②::HBV — DNA지만 <b>역전사함</b>. DNA 폴리머레이스 자체가 역전사 활성.",
               "KEY|그래서 항-HIV RT 억제제가 HBV에도 적용"]),
     dict(q="HBV 입자 중 감염성이 있는 것과 백신 항원으로 쓰이는 것을 순서대로 고르시오(2개).", n=2, ans=[4, 5],
          exp=["O|⑤::데인 입자 = 캡시드+지놈 = <b>감염성 O</b>.", "O|⑥::HBsAg 입자 = 껍데기만 = 감염성 X → <b>백신 항원</b>.",
               "TIP|HBsAg = '쭉정이'"]),
     dict(q="HIV와 만성 B형 간염 양쪽에 임상 적응증을 가진 약을 모두 고르시오.", n=2, ans=[6, 7],
          exp=["O|⑦::라미부딘.", "O|⑧::테노포비어.", "KEY|'라테' — 나머지(엔테카비어·아데포비어 등)는 HBV만"]),
     dict(q="현재 만성 B형 간염 1차 표준 치료제를 모두 고르시오.", n=2, ans=[7, 8],
          exp=["O|⑧::테노포비어.", "O|⑨::엔테카비어.", "X|⑩::아데포비어는 <b>신독성</b>으로 중단, 라미부딘·텔비부딘은 내성으로 중단."]),
     dict(q="B형 간염 노출 1주 이내나 신생아에게 효과가 있는 것을 1개 고르시오.", n=1, ans=[10],
          exp=["O|⑪::면역글로불린(항체). 급성엔 특이 치료제 없음, 이 시기에만 효과.",
               "참고|백신 = 재조합 HBsAg"]),
     dict(q="신독성(nephrotoxicity) 때문에 현재 사용하지 않는 B형 간염 치료제를 1개 고르시오.", n=1, ans=[9],
          exp=["O|⑩::아데포비어 — 뉴클레오타이드(-포비어), <b>신독성</b>으로 중단.",
               "X|⑦::라미부딘은 신독성이 아니라 <b>내성</b> 때문에 중단 (HIV·HBV 겸용 '라테'의 그 약).",
               "TIP|현재 표준 = 엔테카비어·테노포비어"]),
    ])

SET("세트 7 · 녹취 보충 (분류·유행 용어·방역·숙주)",
    ["Deltaretrovirus", "Lentivirus", "Retroviridae", "에피데믹", "엔데믹",
     "팬데믹", "H9N2", "H5N1", "H7N9", "물개·페럿", "돼지·개"],
    [
     dict(q="사람 T세포 백혈병 바이러스(HTLV)가 속한 속을 1개 고르시오.", n=1, ans=[0],
          exp=["O|①::Deltaretrovirus = <b>HTLV</b>.",
               "TIP|사람 질병을 일으키는 레트로 속은 2개뿐: Delta=HTLV, Lenti=HIV"]),
     dict(q="HIV가 속한 속(genus)과 과(family)를 모두 고르시오.", n=2, ans=[1, 2],
          exp=["O|②::Lentivirus(속) — lenti=느린.", "O|③::Retroviridae(과).",
               "KEY|Retroviridae(과) ⊃ Lentivirus(속) ⊃ HIV(종)"]),
     dict(q="계절을 타고 특정 시기에 유행하는 것(influenza의 어원)을 1개 고르시오.", n=1, ans=[3],
          exp=["O|④::에피데믹 = 계절성 유행. influenza ← 라틴어 influentia(유행).",
               "X|⑤::엔데믹 = 계절 무관, 특정 지역에 1년 내내 상존(풍토병)."]),
     dict(q="여러 대륙·국가에서 동시에 대유행하여 WHO가 선언하는 것을 1개 고르시오.", n=1, ans=[5],
          exp=["O|⑥::팬데믹 — <b>WHO(1948 설립)</b>가 선언. 예: 2009 신종플루, 코로나19."]),
     dict(q="한국에서 가금류(닭) 백신 사용이 허용되는 저병원성 조류인플루엔자를 1개 고르시오.", n=1, ans=[6],
          exp=["O|⑦::H9N2 — 저병원성(산란율만 저하) → 닭 백신 허용.",
               "X|⑧⑨::H5N1·H7N9 등 고병원성은 백신 금지 — <b>트로이 목마 효과</b> 때문에 살처분."]),
     dict(q="인플루엔자 B형이 사람 외에 감염하는 동물을 1개 고르시오.", n=1, ans=[9],
          exp=["O|⑩::B형 = 사람·<b>물개·페럿</b>. 아형 없이 야마가타/빅토리아 계열.",
               "X|⑪::돼지·개는 C형(사람·돼지·개)."]),
    ])


# ============================================================ 렌더링
def render_sets():
    # 세트별: 문제 페이지 → 바로 뒤에 해설 페이지
    from core import exp_html
    SEC("실전 세트 (문제+해설)", "실전 세트 — 문제와 해설 (보기 11개 · 개수 지정)")
    for si, s in enumerate(SETS, 1):
        # 문제 페이지
        boxli = "".join(f'<li><span class="mk">{CIR[k]}</span><span>{t}</span></li>' for k, t in enumerate(s["box"]))
        cols = "c3" if s["cols"] == 3 else ""
        items = ""
        for qi, q in enumerate(s["qs"], 1):
            items += (f'<div class="setitem"><div class="setq">'
                      f'<span class="num">{qi}.</span><span class="qt">{q["q"]}</span>' +
                      (f'<span class="pick">{q["n"]}개</span>' if "모두" not in q["q"] else '') + '</div><div class="ansline"></div></div>')
        RAW(f'''<section class="page spage vr"><header class="shead"><div class="kicker">세트 {si}</div>
<h2>{s["title"]}</h2><div class="ssub">보기에서 지정 개수만큼 고르시오</div></header>
<div class="sbody"><div class="setbox {cols}"><div class="bt">[보기] 아래 ①~{CIR[len(s["box"])-1]} 중에서 고르시오</div><ul>{boxli}</ul></div>
<div class="setqs">{items}</div></div></section>''')
        # 해설 페이지 (같은 세트, 바로 뒤)
        ans_items = ""
        for qi, q in enumerate(s["qs"], 1):
            av = " ".join(CIR[a] for a in q["ans"])
            ans_items += (f'<div class="ansitem"><div class="ansrow"><span class="num">{qi}.</span>'
                          f'<span class="av">{av}</span><span class="apick">{q["n"]}개</span></div>'
                          f'<div class="aexp">{exp_html(q["exp"])}</div></div>')
        RAW(f'''<section class="page spage vr"><header class="shead"><div class="kicker">세트 {si} 해설</div>
<h2>{s["title"]}</h2><div class="ssub">앞 문제의 정답·해설</div></header>
<div class="sbody anspage"><div class="ansgrid">{ans_items}</div></div></section>''')


render_sets()

# ============================================================ 종합표 + 표지
SS("암기", "암기 공식 — 시험 직전에 이것만",
   '<div class="row c2">' +
   card("파라믹소 · 랍도 · 번야 · 인플루엔자", table(["항목", "공식"], [["<b>분절 = ABO</b>", "Arena·Bunya·Ortho. 번야 3분절(L·M·S) — B에서 기둥 빼면 3. 파라믹소·랍도는 비분절<span class='mt'>🎯</span>"], ["<b>MMR</b>", "홍역·볼거리(파라믹소) + 풍진(토가). 셋 다 생백신"], ["<b>봉입체</b>", "Negri=광견병(세포질) · Guarnieri=천연두 · 부엉이 눈=CMV / Koplik=홍역(입 안 반점)"], ["<b>광견병</b>", "잠복기 ~4주 → <b>물린 뒤 백신이 치료</b> · flu-like ≠ 인플루엔자<span class='mt'>🎯</span><span class='ms'>★</span>"], ["<b>볼거리</b>", "이환율(morbidity)↑ 치사율(mortality)↓ — 0.001%"], ["<b>리바비린</b>", "공식 적응증 = RSV + HCV. 보기에 <b>한타</b> 있으면 맞음<span class='mt'>🎯</span><span class='ms'>★</span>"], ["<b>HA · NA</b>", "HA = 들어감(부착), NA = 나감(방출) → NA 억제 = <b>타미플루</b><span class='ms'>★</span>"], ["<b>인플루엔자 약 6종</b>", "타미플루=NA · 아만타딘=M2 · 발록사비르=PA · 파비피라비르=PB1 · 잉가비린=NP · 우미페노비르=HA2<span class='ms'>★</span>"], ["<b>drift vs shift</b>", "소변이 = 점돌연변이, 매년 백신 / 대변이 = 분절 재편성, 팬데믹(A형만) · 돼지 = 혼합용기"]]), "soft") +
   card("레트로 · HIV · HBV · 종합", table(["항목", "공식"], [["<b>gag · pol · env</b>", "gag=구조(MA·CA·NC) · pol=효소(PR·RT·IN) · env=외피(SU·TM)"], ["<b>HIV 수용체</b>", "CD4(주) + CCR5 또는 CXCR4(보조) — CC의 5, CXC의 4 · gp120=결합, gp41=융합"], ["<b>레트로 2속</b>", "Delta=HTLV, Lenti=HIV · Retroviridae(과) ⊃ Lentivirus(속) ⊃ HIV(종)"], ["<b>-부딘 / -포비어</b>", "-부딘 = 뉴클레오사이드 / -포비어 = 뉴클레오타이드<span class='mt'>🎯</span>"], ["<b>'라테'</b>", "HIV+HBV 겸용 = <b>라미부딘·테노포비어</b> · HBV 현재 표준 = 엔테카비어·테노포비어<span class='mt'>🎯</span><span class='ms'>★</span>"], ["<b>HBsAg = 쭉정이</b>", "껍데기만, 감염성 X → 백신 항원 / 데인 입자 = 감염성 O"], ["<b>HBV 만성화</b>", "성인 5~10% < 소아 30~50% < <b>영아 80~90%</b> — 어릴수록 만성화"], ["<b>백신 유무</b>", "있음: 홍역·볼거리(MMR)·광견병·한타·인플루엔자·HBV / 없음: RSV·니파·HTLV·HIV"]]), "pink") +
   '</div>')

SS("종합", "종합 비교표 — 전파 · 매개체 · 백신 · 치료제",
   table(["바이러스", "과", "전파/매개", "백신", "치료제", "한 줄"], [
       ["홍역", "파라믹소", "공기(비말핵)", "MMR(생)", "X", "Koplik·R0 최고"],
       ["볼거리", "파라믹소", "호흡기", "MMR(생)", "X", "이하선·고환염"],
       ["RSV", "뉴모", "비말", "X", "리바비린", "세포융합·영유아 폐렴"],
       ["니파/헨드라", "파라믹소", "박쥐→돼지/말", "X", "X", "뇌염·BSL-4"],
       ["광견병", "랍도", "동물 침(물림)", "사백신", "X(Ig)", "Negri·공수병·물린뒤백신"],
       ["한타", "번야", "등줄쥐 배설물", "한타박스(사)", "리바비린", "HFRS·이호왕"],
       ["인플루엔자", "오르토믹소", "비말", "사백신(3가)", "타미플루 등", "8분절·drift/shift"],
       ["HTLV", "레트로", "성접촉·모유", "X", "AZT+IFN(오프라벨)", "ATLL·HAM/TSP"],
       ["HIV", "레트로", "성접촉·혈액", "X", "칵테일(HAART)", "CD4·CCR5/CXCR4"],
       ["HBV", "헤파드나", "혈액·성·수직", "재조합 HBsAg", "엔테카비어·테노포비어", "역전사·데인입자"],
   ]) +
   '<div class="one-line">백신 <b>있는</b> 것: 홍역·볼거리(MMR), 광견병, 한타, 인플루엔자, HBV / <b>없는</b> 것: RSV·니파·HTLV·HIV</div>')

# 공부법 페이지 (표지 바로 뒤에 오도록 index 0에 삽입)
def build_study():
    chk = '<td class="chk">☐</td>'
    trow = lambda name: f'<tr><td>{name}</td>{chk}{chk}{chk}<td class="last"></td></tr>'
    tracker = ('<table class="track"><thead><tr><th>세트</th><th>1회독</th><th>2회독</th>'
               '<th>3회독</th><th>다시 볼 문항 번호</th></tr></thead><tbody>' +
               trow("세트 1 · 파라믹소") + trow("세트 2 · 랍도·번야·소체") +
               trow("세트 3 · 인플루엔자 구조") + trow("세트 4 · 인플루엔자 약물") +
               trow("세트 5 · 레트로·HIV") + trow("세트 6 · HBV·간염") +
               trow("세트 7 · 분류·용어·방역") +
               '</tbody></table>')
    steps = ('<div class="stepbox">'
             '<div class="r"><span class="sn">1</span><span class="tx"><b>손으로 푼다</b> — 해설 페이지는 가리고, 보기에서 지정 개수만큼 직접 골라 답 줄에 쓴다. (눈으로만 X)</span></div>'
             '<div class="r"><span class="sn">2</span><span class="tx"><b>바로 채점</b> — 다음 장 해설로 맞은 것·틀린 것을 표시. 틀린 건 <b>왜 틀렸는지</b> 해설을 한 줄로 읽는다.</span></div>'
             '<div class="r"><span class="sn">3</span><span class="tx"><b>틀린 것만 다시</b> — 맞은 문제는 넘기고, <b>틀린 문항만</b> 다음 회독에서 다시 푼다. 3번 연속 맞으면 졸업.</span></div>'
             '</div>')
    body = ('<div class="row c2">' +
            card("❌ 읽기만 하면 왜 안 되나",
                 ul(["여러 번 읽으면 글자가 <b>익숙</b>해져서 '아는 것 같은 착각'이 든다 — 정작 보기를 가리면 안 떠오름",
                     "시험은 <b>보기 ①~⑪를 주고 떠올려 고르는</b> 형식. 읽기로는 이 능력이 안 길러짐",
                     "중간 7/45는 몰라서가 아니라 <b>인출(떠올리기) 연습이 부족</b>했을 가능성이 큼"]), "warm") +
            card("✅ 그래서 이렇게 — 인출 연습 3단계", steps, "soft") +
            '</div>' +
            tracker +
            '<div class="one-line">읽기 2~3회독보다 <b>세트 7개를 풀고 → 채점 → 틀린 것만 다시</b> 돌리는 게 점수에 직결된다. 표에 회독마다 ☑ 체크!</div>')
    page = (f'<section class="page spage vr"><header class="shead"><div class="kicker">필독</div>'
            f'<h2>이 자료 공부법 — 읽지 말고 \'풀어라\'</h2>'
            f'<div class="ssub">인출 연습(retrieval practice)</div></header>'
            f'<div class="sbody">{body}</div></section>')
    PAGES.insert(0, ("s", page))


# 표지 (맨 앞) — 23장 스타일
def build_cover():
    nq = sum(len(s["qs"]) for s in SETS)
    toc = [("00", "공부법 · 읽지 말고 풀기", "How to study", "2"),
           ("01", "요약 · 파라믹소 · 뉴모(RSV)", "Paramyxo·Pneumo", "4"),
           ("02", "요약 · 랍도(광견병) · 번야(한타)", "Rhabdo·Bunya", "7"),
           ("03", "요약 · 오르토믹소(인플루엔자)", "Orthomyxo", "8"),
           ("04", "요약 · 레트로 · HIV", "Retro·HIV", "12"),
           ("05", "요약 · HBV · 간염", "Hepadna", "15"),
           ("06", "실전 세트 1–7 (문제+해설)", "Practice sets", "16"),
           ("07", "암기 공식 · 시험 직전 한 장", "Cheat sheet", "30"),
           ("✓", "종합 비교표", "Final table", "31")]
    rows = "".join(
        f'<div class="row"><span class="n">{n}</span>'
        f'<span class="nm">{nm}<span>{en}</span></span><span class="pg">{pg}</span></div>'
        for n, nm, en, pg in toc)
    cover = f'''<section class="page cover2v">
<div class="cv-left"><div class="cv-k">PHAR · MEDICAL MICROBIOLOGY · 기말고사 대비 노트</div>
<div class="cv-h"><span class="t1">병원성</span><span class="t2">바이러스</span><span class="t3">기말 통합 마스터 노트</span></div>
<div class="cv-flow">(−)ssRNA → 파라믹소·랍도·번야·오르토믹소 → 레트로 → HBV</div>
<div class="cv-chips"><span class="cv-chip">상세 요약 13</span><span class="cv-chip">실전 세트 7 · {nq}문항</span><span class="cv-chip">페이지별 셀프테스트</span><span class="cv-chip">녹취록 5개 반영</span><span class="cv-chip">암기 공식 · 종합 비교표</span></div>
<div class="cv-txt"><span class="r">기말 범위 = Viruses_2026 120쪽~끝</span> · 시험 <b>12/11(금)</b> · 중간45·기말45·출석10.<br>
형식: <b>보기 ①~⑪ 세트 → 문항별 지정 개수 고르기</b> · 약 45문항 · 1점 · 서술형 없음.<br>
각 요약 뒤 <b>셀프테스트(안 보고 답하기)</b>, 세트는 <b>문제 → 바로 해설</b>.<br>
교수님 녹취에서 강조한 건 🎯, 출제 유력은 ★로 표시했어.</div>
<div class="cv-stats">
<div class="cv-st"><b>13</b><span>요약 페이지<br>슬라이드+녹취록</span></div>
<div class="cv-st"><b>7</b><span>실전 세트<br>{nq}문항</span></div>
<div class="cv-st"><b>5</b><span>녹취록<br>수업 2–6</span></div>
<div class="cv-st"><b>12/11</b><span>시험<br>금요일</span></div></div></div>
<div class="cv-toc"><div class="t">CONTENTS</div>{rows}</div>
<div class="cv-parts">
<div class="cv-p" style="border-top-color:#7a1fb0"><div class="a">파라믹소·랍도·번야</div><div class="b">홍역·볼거리·RSV · 광견병(Negri) · 한타(이호왕)</div></div>
<div class="cv-p" style="border-top-color:#d61f7a"><div class="a">오르토믹소 인플루엔자</div><div class="b">8분절 · 소/대변이 · 항바이러스제 6종</div></div>
<div class="cv-p" style="border-top-color:#a62ac8"><div class="a">레트로 · HIV</div><div class="b">gag/pol/env · CD4·CCR5/CXCR4 · HAART</div></div>
<div class="cv-p" style="border-top-color:#c2185b"><div class="a">그룹7 HBV</div><div class="b">역전사 · 데인입자 vs HBsAg · 엔테카비어·테노포비어</div></div></div>
<div class="cv-src">Viruses_2026 120쪽~끝 · 쉬운 설명본 · 기말 녹취록 수업 2–6(5회) 강조 내용을 바탕으로 정리</div>
</section>'''
    PAGES.insert(0, ("r", cover))


build_study()
build_cover()
