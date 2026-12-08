# -*- coding: utf-8 -*-
"""기말 진핵 미생물 편 — Eukaryotic microorganisms: 원생생물(원충) · 진균
근거: ../기말_사실목록_진핵미생물.md (사실 목록에 있는 것만 씀)
녹취록 수업16(13:44~)·수업17 + 슬라이드 Eukaryotic microorganisms 2~40쪽."""
from core import card, ul, table, PAGES, SEC
from setkit import Kit

K = Kit("vr", "euk")
SS, SET, fig, figs = K.SS, K.SET, K.fig, K.figs
SETS = K.SETS
MT = "<span class='mt'>🎯</span>"
MS = "<span class='ms'>★</span>"

K.SELFTEST = {
    "기말 범위 한눈에 + 교수님 출제 힌트": [
        "교수님이 '국시에 나올 가능성이 있다'고 한 원충 파트는?",
        "원생생물 중 기억하라고 한 것은?"],
    "원생생물 분류 — 원충 4그룹": [
        "원충 4그룹의 이름과 각각 움직이는 방법은?",
        "부영양화가 일어나는 순서는?"],
    "편모충 ① — 트리파노소마 (수면병 · 샤가스병)": [
        "수면병의 원인 종과 매개, 2기의 특징은?",
        "샤가스병의 원인 종·지역·만성 증상은?"],
    "편모충 ② · 섬모충 — 지아르디아 · 리슈마니아 · 짚신벌레": [
        "지아르디아의 구조 특징과 감염 경로는?",
        "섬모충의 소핵·대핵 역할과 수축포의 일은?"],
    "육질충 · 포자충 — 아메바성 이질 · ★말라리아 · 톡소플라즈마": [
        "말라리아 원충이 사람 안에서 거치는 장소와 형태 순서는?",
        "말라리아 매개 모기와 톡소플라즈마 감염원은?"],
    "진균 일반 + 4분류 한눈에": [
        "균사·균사체·격벽은 각각 무엇?",
        "격벽이 없는 문과, 진짜 문이 아닌 그룹은?"],
    "접합균류 · 자낭균류 — 털곰팡이 · 칸디다": [
        "접합균류와 자낭균류의 무성·유성 포자 이름은?",
        "아구창이 잘 생기는 경우와 질 칸디다증이 잘 생기는 경우는?"],
    "담자균류 · 불완전균류 — 크립토코커스 · 스포로트릭스": [
        "크립토코커스 이름의 뜻과 그 이유(구조)는?",
        "장미 정원사병의 원인과 감염 경로는?"],
}

SEC("진핵 미생물 편 요약", "요약")

SS("범위", "기말 범위 한눈에 + 교수님 출제 힌트",
   '<div class="row c2">' +
   card("진핵 미생물 편 범위 (Eukaryotic microorganisms)",
        table(["구간", "내용", "녹취"], [
            ["원생생물 분류", "동물형(원충) · 식물형 · 균류형 / 원충 4그룹", "수업16"],
            ["원충", "편모충 · 섬모충 · 육질충 · 포자충(말라리아·톡소플라즈마)", "수업16"],
            ["진균", "균사·격벽 / 접합균류 · 자낭균류 · 담자균류 · 불완전균류", "수업17"]]) +
        ul(["시험: <b>12/11(금) 오후 5시, 217호</b>",
            "범위: 바이러스 뒤 부분 + 항생제 + <b>진핵 미생물</b>",
            "\"원래 <b>부정으로 안 내지</b>\" — '옳지 않은 것' 형식 X",
            "진핵 미생물은 국시 범위지만 <b>출제 빈도 낮음</b>(수업13)"]), "soft") +
   card("교수님 출제 힌트 (녹취 원문 요지)",
        ul([f"{MS} <b>말라리아</b>: \"국시에 나올 가능성도 없지 않아 있는 파트\"",
            f"{MT} 기억할 것 = <b>동물형 원생생물(원충)</b>",
            f"{MT} 원충은 <b>움직이는 방법으로 4그룹</b>",
            f"{MT} 말라리아 매개 = <b><i>Anopheles</i>만</b> / 사람 안 무성생식 = <b>다분열</b>(정정)",
            f"{MT} <b>접합균류만 격벽 없음</b> → 다핵성 균사",
            f"{MT} <b>크립토코커스</b> = hidden, 두꺼운 협막",
            "식물형·균류형, 원생생물 일반 특징, 맥각균, 분생자병, 녹병균·깜부기병균, 접합균증 치료 → \"중요 X\" → 뺌"]), "warm") +
   '</div>')

SS("원충", "원생생물 분류 — 원충 4그룹",
   '<div class="row c2">' +
   card("원생생물 3분류",
        table(["분류", "별명", "비고"], [
            [f"<b>동물형</b> {MT}", "<b>원충(protozoa)</b>", "세포벽 X · 대부분 단세포 · <b>이것만 기억</b>"],
            ["식물형", "조류(algae)", "대부분 큰 생물 · 중요 X"],
            ["균류형", "물곰팡이 · 점균류", "중요 X"]]) +
        ul(["<b>곰팡이 = mold</b> / fungi = <b>균류</b> (그중 하나가 mold)",
            "<b>부영양화</b>: 식물형 원생생물 폭증(<b>bloom</b>, 녹조) → 햇빛 차단 → 식물·물고기 죽음 → 미생물이 분해하며 <b>산소 고갈</b> → 더 죽음",
            "원충 분류: 1980년 <b>7개 문</b> 제안 / 수업은 <b>전통적 4그룹</b>"]), "soft") +
   card(f"원충 4그룹 — 움직이는 방법 {MT}",
        table(["그룹", "다른 이름", "뜻", "병원성 대표"], [
            ["<b>편모충</b> Mastigophora", "flagellates", "mastigo = <b>채찍</b>(편모)", "<i>Trypanosoma · Giardia · Leishmania</i>"],
            ["<b>섬모충</b> Ciliophora", "ciliates", "<b>섬모</b>", "<i>Balantidium coli</i> (짚신벌레는 비병원성)"],
            ["<b>육질충</b> Sarcodina", "<b>아메바</b>", "<b>위족</b>(pseudopod)", "<i>Entamoeba histolytica</i>"],
            ["<b>포자충</b> Sporozoa", "<b>Apicomplexa</b>", "<b>포자소체</b> · 정단복합체", f"<i>Plasmodium</i> {MS} · <i>Toxoplasma gondii</i>"]]), "warm") +
   '</div>')

SS("편모충", "편모충 ① — 트리파노소마 (수면병 · 샤가스병)",
   ul(["<i>Trypanosoma</i> = trypano(<b>송곳</b>) + soma(<b>몸</b>) · 단세포 · <b>절지동물 매개(arbo)</b>"]) +
   table(["", "<b>수면병</b> (sleeping sickness)", "<b>샤가스병</b> (Chagas disease)"], [
       ["정식 이름", "<b>아프리카 트리파노소마증</b> · 콩고 트리파노소마증 · African lethargy", "아메리카 트리파노소마증 (슬라이드)"],
       ["원인", "<b><i>T. brucei</i></b> — 아종 <b><i>gambiense</i></b>(아프리카 중서부) / <i>rhodesiense</i>(동남부)", "<b><i>T. cruzi</i></b>"],
       ["매개", "<b>체체파리(tsetse fly)</b> — 흡혈 파리", "흡혈 곤충"],
       ["지역", "<b>아프리카</b>", "<b>아메리카</b> 열대·아열대"],
       ["1단계", "<b>혈액림프기</b>: 발열·두통·관절통·가려움·<b>림프절 부종</b> → 빈혈·내분비·심장·신장 이상 (과도한 면역·염증 반응)", "<b>급성</b>: 물린 자리 <b>부종</b>(눈 주위 붓기)"],
       ["2단계", "<b>신경기</b>: <b>BBB 통과</b> → 혼동·<b>수면 주기 장애</b>(낮에 자고 밤에 깸) → 사망", "<b>만성</b>: <b>심장·소화기</b> 장애"]]))

SS("편모충", "편모충 ② · 섬모충 — 지아르디아 · 리슈마니아 · 짚신벌레",
   '<div class="row c2">' +
   card("편모충 — 지아르디아 · 리슈마니아",
        ul(["<b><i>Giardia</i></b>: <b>핵 2개</b> · 편모(교수님 4개 / 슬라이드 핵마다 4개) · <b>미토콘드리아·골지체는 흔적만</b>",
            "→ <b>지아르디아증</b>: <b>오염된 물</b>을 마셔서 → <b>GI</b>(복통·메스꺼움·설사)",
            "<b><i>Leishmania</i></b>: 절지동물(곤충) 매개 · 인수공통",
            "→ 물린 자리 <b>궤양</b> → 악화되면 전신(기침·발열·설사)"]), "soft") +
   card("섬모충 (Ciliophora)",
        ul(["대표 = <b>짚신벌레(<i>Paramecium</i>)</b> — 질병과 무관, \"섬모충 멤버구나\" 정도",
            "<b>소핵(micronucleus) = 생식</b> / <b>대핵(macronucleus) = mRNA 생산</b>",
            "먹이: 입 → <b>식도(gullet)</b> → <b>음식 공포(food vacuole)</b>에서 소화",
            "<b>수축포(contractile vacuole)</b>: 세포벽이 없어 삼투로 물이 들어와 터질 수 있음 → <b>물을 밖으로 퍼냄</b>",
            "병원성 = <b><i>Balantidium coli</i></b> → <b>발란티디움증</b>(장·설사)"]), "warm") +
   '</div>')

SS("포자충", "육질충 · 포자충 — 아메바성 이질 · ★말라리아 · 톡소플라즈마",
   '<div class="row c2">' +
   card("육질충 · 톡소플라즈마",
        ul(["육질충 = <b>아메바</b>, <b>위족</b>으로 이동·먹이",
            "<b><i>Entamoeba histolytica</i></b> → <b>아메바성 이질</b> (그냥 '이질' = 보통 <b>세균성, 시겔라</b>)",
            "<b>오염된 물</b>(분변) → <b>혈변 설사</b> → 장벽을 파고듦 → 혈류 → 다른 장기 → 사망 가능",
            "<b>5천만 명 감염 · 5만 명 이상 사망</b> · 인수공통",
            "포자충 = <b>Apicomplexa</b>: 진짜 포자가 아닌 <b>포자소체(sporozoite)</b>, 끝에 <b>정단복합체</b>",
            f"<b><i>Toxoplasma gondii</i></b> {MT} (콕시디아): <b>독감 유사</b> → 폐렴·<b>망막염</b> · 임신부 <b>유산</b>",
            "감염: <b>고양이 분변</b> · 덜 익힌 <b>가축 고기</b> · 인수공통"]), "soft") +
   card(f"말라리아 — <i>Plasmodium</i> {MS}",
        table(["장소", "형태 · 일"], [
            ["모기 침샘 → 사람", "<b>포자소체</b>"],
            ["사람 <b>간세포</b>", "증식 → <b>분열소체(merozoite)</b> 대량"],
            ["사람 <b>적혈구</b>", "분열소체 또는 <b>생식모세포</b>(♂ micro / ♀ macro) · 파괴 → <b>빈혈 + 발열 반복</b>"],
            ["다른 모기", "생식모세포 → <b>유성생식</b> → <b>접합자낭(oocyst)</b> → 포자소체"]]) +
        ul([f"사람 안 = <b>무성생식, 다분열(multiple fission)</b> {MT} — 이분법 아님(수업17 정정)",
            f"매개 = <b><i>Anopheles</i>(얼룩날개모기)만</b> {MT} — Culex·Culiseta·Aedes X",
            "이름 = <b>mal(나쁜) + aria(공기)</b>"]) +
        figs([("malaria_cycle", "말라리아 생활사")], 34), "warm") +
   '</div>')

SS("진균", "진균 일반 + 4분류 한눈에",
   ul(["fungus = <b>버섯</b> · 예전엔 식물 → <b>시퀀싱</b>으로 별도 <b>균계</b>",
       "<b>균사(hyphae)</b> = 관처럼 긴 실 / <b>균사체(mycelium)</b> = 균사가 모인 것 / 세포 사이 벽 = <b>격벽(septum)</b>",
       f"환경이 좋으면 <b>무성생식</b>, 나쁘면 <b>유성생식</b> {MT} · 유성생식: <b>세포질 융합</b> → <b>핵융합</b>",
       "4개 문이지만 정확히는 <b>3개</b> (불완전균류는 진짜 문 X)"]) +
   table(["문", "별명", "격벽", "무성 포자", "유성 포자", "병원성 · 대표"], [
       ["<b>접합균류</b>", "빵곰팡이", f"<b>없음</b> {MT}<br>(다핵성 균사)", "<b>포자낭포자</b><br>(포자낭 안)", "<b>접합포자</b><br>(접합포자낭 안)", "<i>Mucor indicus</i> → 접합균증"],
       ["<b>자낭균류</b>", "<b>가장 큰 그룹</b>", "있음", "<b>분생포자</b><br>(먼지처럼)", "<b>자낭포자</b><br>(자낭 안, 보통 8개)", "<i>Candida albicans</i> → 칸디다증 · 무좀균"],
       ["<b>담자균류</b>", "<b>club fungi</b>", "있음", "", "<b>담자포자</b><br>(담자기 위)", "<i>Cryptococcus</i> · <i>Malassezia</i>"],
       ["<b>불완전균류</b>", "Fungi Imperfecti", "", "무성생식만 관찰", "못 봄", "<i>Epidermophyton</i> · <i>Sporothrix</i>"]]))

SS("진균", "접합균류 · 자낭균류 — 털곰팡이 · 칸디다",
   '<div class="row c2">' +
   card("접합균류 (Zygomycota)",
        ul(["zygo = <b>접합</b> → 접합자(zygote)",
            f"<b>격벽 없음 → 다핵성 균사(coenocytic hyphae)</b> {MT}",
            "무성: <b>포자낭(sporangium)</b> 안 <b>포자낭포자</b> / 유성: (+)(−) 균사가 붙어 벽 두꺼운 <b>접합포자낭</b> 안 <b>접합포자</b>",
            "<i>Rhizopus</i> = <b>검은 빵곰팡이</b> · <i>Mucor</i> = <b>털곰팡이</b>",
            "<b><i>Mucor indicus</i></b> → <b>접합균증</b>: <b>기회감염</b> — 관리 안 된 <b>당뇨병</b> / 눈 주위·구인두 → 폐·중추신경계"]) +
        figs([("zygo_cycle", "접합균류 생활사")], 30), "soft") +
   card("자낭균류 (Ascomycota)",
        ul(["<b>자낭(ascus)</b> · <b>가장 큰 그룹</b> · 무성 <b>분생포자</b>(conidio = 먼지) / 유성 <b>자낭포자</b>",
            "<b>효모</b> = 단세포, 무성은 <b>출아(budding)</b> — <i>Saccharomyces cerevisiae</i>(빵 효모) · <b><i>Candida albicans</i></b>",
            "곰보버섯·트러플 / <b><i>Penicillium</i>·<i>Cephalosporium</i></b>(항생물질) / 무좀균 <b><i>Microsporum</i>·<i>Trichophyton</i></b>",
            "<b>칸디다증</b>: 구강 <b>정상 미생물총</b> → 늘어나면 병(<b>기회감염</b>)",
            "<b>아구창(thrush)</b> = 구강 칸디다증, <b>하얀 반점</b> — 영유아·당뇨·쇠약·<b>항생제 장기 복용</b>",
            "<b>질 칸디다증</b>: 분비물 <b>당</b>↑ — <b>임신</b>·<b>경구 피임약</b>·조절 안 된 당뇨·꽉 끼는 합성 속옷",
            "전신(폐·신장·심장): 결핵·백혈병·에이즈 등 기저질환"]) +
        figs([("asco_cycle", "자낭균류 생활사")], 26), "warm") +
   '</div>')

SS("진균", "담자균류 · 불완전균류 — 크립토코커스 · 스포로트릭스",
   '<div class="row c2">' +
   card("담자균류 (Basidiomycota)",
        ul(["basidio = <b>base</b> · <b>club fungi</b>(곤봉) · <b>대부분의 버섯·독버섯</b>",
            "버섯 주름(gill) → 균사 끝 <b>담자기(basidium)</b> → 그 위 <b>담자포자</b>",
            f"<b><i>Cryptococcus neoformans</i></b> {MT}: crypto = <b>hidden</b>, coccus = 구형",
            "→ 두꺼운 <b>협막(capsule)</b>으로 <b>탐식세포 회피</b>(숨음)",
            "→ <b>크립토코커스증</b>: 피부 · <b>폐렴</b> · BBB 통과 → <b>뇌수막염</b>",
            "<b><i>Malassezia</i></b> → <b>비듬</b>: <b>피지</b>를 에너지원, 습하면 증식"]), "soft") +
   card("불완전균류 (Deuteromycota)",
        ul(["deutero = <b>second</b> · <b>Fungi Imperfecti</b>",
            "<b>유성생식을 못 봐서</b> 묶은 그룹 → 나중에 자낭·담자균류로 옮김 → <b>진짜 문 아님</b>",
            "<b><i>Epidermophyton</i></b>(지금은 자낭균류) → <b>무좀</b>: 몸 백선 · 완선(사타구니) · 발 무좀",
            "<b><i>Sporothrix schenckii</i></b>(지금은 자낭균류) → <b>스포로트리코시스 = 장미 정원사병</b>",
            "→ 장미 가시·물이끼·매자나무 상처 / <b>인수공통</b>, 포유류 중 <b>고양이</b>가 가장 감수성(할퀴어 감염)",
            "→ 피부 <b>결절</b> / 드물게 <b>파종성</b> → 폐 · <b>뼈·관절</b> · 뇌수막염"]), "warm") +
   '</div>')

# ============================================================ 세트 문제
N_SUMMARY = len(PAGES)

SET("세트 1 · 원생생물 분류",
    ["편모충", "섬모충", "육질충", "포자충", "Apicomplexa", "위족", "정단복합체", "동물형 원생생물", "식물형 원생생물",
     "균류형 원생생물", "부영양화"],
    [
     dict(q="'채찍'이라는 뜻의 이름을 가진 원충 그룹을 1개 고르시오.", n=1, ans=[0],
          exp=["O|①::편모충(Mastigophora) — mastigo = 채찍 = 편모."]),
     dict(q="포자충의 정확한 분류학적 이름을 1개 고르시오.", n=1, ans=[4],
          exp=["O|⑤::Apicomplexa."]),
     dict(q="아메바가 속한 원충 그룹을 1개 고르시오.", n=1, ans=[2],
          exp=["O|③::육질충(Sarcodina)."]),
     dict(q="짚신벌레가 속한 원충 그룹을 1개 고르시오.", n=1, ans=[1],
          exp=["O|②::섬모충(Ciliophora)."]),
     dict(q="말라리아 원충이 속한 그룹을 1개 고르시오.", n=1, ans=[3],
          exp=["O|④::포자충."]),
     dict(q="육질충이 이동하고 먹이를 잡는 데 쓰는 구조를 1개 고르시오.", n=1, ans=[5],
          exp=["O|⑥::위족(pseudopod)."]),
     dict(q="포자소체 끝에 있어 포자충 분류명의 바탕이 된 구조를 1개 고르시오.", n=1, ans=[6],
          exp=["O|⑦::정단복합체(apical complex)."]),
     dict(q="교수님이 원생생물 중 기억하라고 한 것을 1개 고르시오.", n=1, ans=[7],
          exp=["O|⑧::동물형 원생생물 = 원충.", "X|⑨⑩::중요하지 않다고 함."]),
     dict(q="원생생물이 폭증(bloom)해 결국 물속 산소가 고갈되는 현상을 1개 고르시오.", n=1, ans=[10],
          exp=["O|⑪::부영양화(eutrophication) — 녹조가 대표."]),
    ])

SET("세트 2 · 원충 — 병원체와 그룹",
    ["Trypanosoma brucei", "Trypanosoma cruzi", "Giardia", "Leishmania", "Balantidium coli", "Entamoeba histolytica",
     "Plasmodium", "Toxoplasma gondii", "Paramecium", "Rhizopus", "Cryptococcus neoformans"],
    [
     dict(q="편모충을 모두 고르시오.", n=4, ans=[0, 1, 2, 3],
          exp=["O|①②::트리파노소마(수면병·샤가스병).", "O|③::<i>Giardia</i>.", "O|④::<i>Leishmania</i>.",
               "X|⑤⑨::섬모충.", "X|⑥::육질충(아메바).", "X|⑦⑧::포자충.", "X|⑩⑪::진균."]),
     dict(q="포자충을 모두 고르시오.", n=2, ans=[6, 7],
          exp=["O|⑦::<i>Plasmodium</i>(말라리아).", "O|⑧::<i>Toxoplasma gondii</i>.",
               "X|①②③④::편모충.", "X|⑤⑨::섬모충.", "X|⑥::육질충.", "X|⑩⑪::진균."]),
     dict(q="섬모충을 모두 고르시오.", n=2, ans=[4, 8],
          exp=["O|⑤::<i>Balantidium coli</i> — 병원성.", "O|⑨::<i>Paramecium</i>(짚신벌레) — 비병원성.",
               "X|①②③④::편모충.", "X|⑥::육질충.", "X|⑦⑧::포자충.", "X|⑩⑪::진균."]),
     dict(q="체체파리가 매개하는 수면병의 원인을 1개 고르시오.", n=1, ans=[0],
          exp=["O|①::<i>T. brucei</i> (아종 <i>gambiense</i>).", "X|②::<i>T. cruzi</i>는 샤가스병."]),
     dict(q="아메리카에서 유행하고 만성이 되면 심장·소화기를 망가뜨리는 병의 원인을 1개 고르시오.", n=1, ans=[1],
          exp=["O|②::<i>T. cruzi</i> → 샤가스병."]),
     dict(q="핵 2개를 갖고 미토콘드리아·골지체가 흔적만 남은 원충을 1개 고르시오.", n=1, ans=[2],
          exp=["O|③::<i>Giardia</i>."]),
     dict(q="혈변 설사를 일으키는 아메바성 이질의 원인을 1개 고르시오.", n=1, ans=[5],
          exp=["O|⑥::<i>Entamoeba histolytica</i>."]),
     dict(q="고양이 분변으로 감염되고 임신부에게 유산을 일으킬 수 있는 원충을 1개 고르시오.", n=1, ans=[7],
          exp=["O|⑧::<i>Toxoplasma gondii</i>."]),
     dict(q="물린 자리에 궤양을 만드는 곤충 매개 원충을 1개 고르시오.", n=1, ans=[3],
          exp=["O|④::<i>Leishmania</i>."]),
    ])

SET("세트 3 · ★ 말라리아 생활사",
    ["포자소체", "분열소체", "생식모세포", "접합자낭", "간세포", "적혈구", "다분열", "이분법", "Anopheles", "Culex",
     "Aedes"],
    [
     dict(q="모기가 사람을 물 때 침샘에서 들어오는 말라리아 원충 형태를 1개 고르시오.", n=1, ans=[0],
          exp=["O|①::포자소체(sporozoite)."]),
     dict(q="포자소체가 사람 몸에 들어와 처음 침투해 증식하는 곳을 1개 고르시오.", n=1, ans=[4],
          exp=["O|⑤::간세포."]),
     dict(q="간세포에서 대량으로 만들어져 적혈구를 감염시키는 형태를 1개 고르시오.", n=1, ans=[1],
          exp=["O|②::분열소체(merozoite)."]),
     dict(q="사람의 피를 빨 때 모기 안으로 들어가 유성생식을 하는 형태를 1개 고르시오.", n=1, ans=[2],
          exp=["O|③::생식모세포(gametocyte) — ♂ micro / ♀ macro."]),
     dict(q="모기 안 유성생식 뒤 만들어져 포자소체를 내는 구조를 1개 고르시오.", n=1, ans=[3],
          exp=["O|④::접합자낭(oocyst)."]),
     dict(q="교수님이 정정한, 사람 체내 무성생식의 분열 방식을 1개 고르시오.", n=1, ans=[6],
          exp=["O|⑦::다분열(multiple fission) — 한꺼번에 여러 개로.", "X|⑧::이분법은 수업16의 말을 수업17에서 정정."]),
     dict(q="파괴되어 빈혈과 반복되는 발열을 일으키는 감염 세포를 1개 고르시오.", n=1, ans=[5],
          exp=["O|⑥::적혈구."]),
     dict(q="말라리아를 매개하는 모기(얼룩날개모기)를 1개 고르시오.", n=1, ans=[8],
          exp=["O|⑨::<i>Anopheles</i>.", "X|⑩⑪::매개하지 않음."]),
     dict(q="교수님이 슬라이드에서 지우라고 한, 말라리아를 매개하지 않는 모기를 모두 고르시오.", n=2, ans=[9, 10],
          exp=["O|⑩::<i>Culex</i>.", "O|⑪::<i>Aedes</i>.", "X|⑨::<i>Anopheles</i>만 매개.",
               "X|①②③④::원충의 형태.", "X|⑤⑥::사람 세포.", "X|⑦⑧::분열 방식.",
               "KEY|★ \"말라리아는 국시에 나올 가능성도 없지 않아 있는 파트\""]),
    ])

SET("세트 4 · 원충 질병 — 증상과 감염원",
    ["수면병", "샤가스병", "지아르디아증", "리슈마니아증", "발란티디움증", "아메바성 이질", "톡소플라즈마증",
     "체체파리", "오염된 물", "고양이 분변", "BBB"],
    [
     dict(q="낮에 자고 밤에 깨는 수면 주기 장애가 생기는 병을 1개 고르시오.", n=1, ans=[0],
          exp=["O|①::수면병 — 2기 신경기."]),
     dict(q="수면병 2기에 원충이 통과해 뇌로 들어가는 장벽을 1개 고르시오.", n=1, ans=[10],
          exp=["O|⑪::BBB(혈액-뇌 장벽)."]),
     dict(q="수면병을 매개하는 흡혈 곤충을 1개 고르시오.", n=1, ans=[7],
          exp=["O|⑧::체체파리."]),
     dict(q="급성기에 물린 자리가 붓고 만성이 되면 심장·소화기에 문제가 생기는 병을 1개 고르시오.", n=1, ans=[1],
          exp=["O|②::샤가스병."]),
     dict(q="물린 자리에 궤양이 생기고 악화되면 전신 증상이 오는 병을 1개 고르시오.", n=1, ans=[3],
          exp=["O|④::리슈마니아증."]),
     dict(q="그냥 '이질'이라 하면 보통 세균성(시겔라)인데, 이와 구분되는 원충성 이질을 1개 고르시오.", n=1, ans=[5],
          exp=["O|⑥::아메바성 이질(<i>Entamoeba histolytica</i>)."]),
     dict(q="처음엔 독감 같다가 폐렴·망막염을 일으키고 임신부 유산을 일으킬 수 있는 병을 1개 고르시오.", n=1, ans=[6],
          exp=["O|⑦::톡소플라즈마증."]),
     dict(q="톡소플라즈마의 대표 감염원을 1개 고르시오.", n=1, ans=[9],
          exp=["O|⑩::고양이 분변 (+ 덜 익힌 가축 고기)."]),
     dict(q="지아르디아증의 감염 경로를 1개 고르시오.", n=1, ans=[8],
          exp=["O|⑨::오염된 물."]),
    ])

SET("세트 5 · 진균 일반 · 분류",
    ["균사", "균사체", "격벽", "세포질 융합", "핵융합", "접합균류", "자낭균류", "담자균류", "불완전균류", "다핵성 균사",
     "시퀀싱"],
    [
     dict(q="균사에 격벽이 없는 진균 문을 1개 고르시오.", n=1, ans=[5],
          exp=["O|⑥::접합균류 — 나머지 진균은 격벽 있음."]),
     dict(q="격벽 없이 긴 관 하나에 핵이 여러 개 들어 있는 균사를 1개 고르시오.", n=1, ans=[9],
          exp=["O|⑩::다핵성 균사(coenocytic hyphae)."]),
     dict(q="균사가 모여 이룬 실타래 같은 전체 구조를 1개 고르시오.", n=1, ans=[1],
          exp=["O|②::균사체(mycelium).", "X|①::균사는 한 가닥."]),
     dict(q="균사 속 세포와 세포 사이를 나누는 벽을 1개 고르시오.", n=1, ans=[2],
          exp=["O|③::격벽(septum)."]),
     dict(q="진균의 유성생식에서 먼저 일어나는 것을 1개 고르시오.", n=1, ans=[3],
          exp=["O|④::세포질 융합(plasmogamy) → 그다음 핵융합."]),
     dict(q="진균 중 가장 큰 그룹을 1개 고르시오.", n=1, ans=[6],
          exp=["O|⑦::자낭균류."]),
     dict(q="대부분의 버섯이 속한 문을 1개 고르시오.", n=1, ans=[7],
          exp=["O|⑧::담자균류(club fungi)."]),
     dict(q="유성생식을 관찰하지 못해 묶었던, 진짜 문이 아닌 그룹을 1개 고르시오.", n=1, ans=[8],
          exp=["O|⑨::불완전균류(Fungi Imperfecti)."]),
     dict(q="진균을 식물에서 떼어 별도의 계로 분류하게 한 기술을 1개 고르시오.", n=1, ans=[10],
          exp=["O|⑪::시퀀싱(유전자 분석)."]),
    ])

SET("세트 6 · 진균의 포자 · 생식",
    ["포자낭포자", "접합포자", "분생포자", "자낭포자", "담자포자", "출아", "자낭", "담자기", "포자낭",
     "Saccharomyces cerevisiae", "Candida albicans"],
    [
     dict(q="접합균류가 무성생식 때 주머니 안에 만드는 포자를 1개 고르시오.", n=1, ans=[0],
          exp=["O|①::포자낭포자(sporangiospore) — 포자낭 안."]),
     dict(q="접합균류가 유성생식 때 벽 두꺼운 주머니 안에 만드는 포자를 1개 고르시오.", n=1, ans=[1],
          exp=["O|②::접합포자(zygospore)."]),
     dict(q="자낭균류가 무성생식 때 먼지처럼 날리게 만드는 포자를 1개 고르시오.", n=1, ans=[2],
          exp=["O|③::분생포자(conidiospore) — conidio = 먼지."]),
     dict(q="보통 한 주머니에 8개씩 들어가는 자낭균류의 유성 포자를 1개 고르시오.", n=1, ans=[3],
          exp=["O|④::자낭포자(ascospore) — 자낭 안."]),
     dict(q="버섯 주름의 균사 끝 구조 위에 붙는 포자를 1개 고르시오.", n=1, ans=[4],
          exp=["O|⑤::담자포자(basidiospore)."]),
     dict(q="담자포자가 붙는 균사 끝 구조를 1개 고르시오.", n=1, ans=[7],
          exp=["O|⑧::담자기(basidium)."]),
     dict(q="효모의 무성생식 방식을 1개 고르시오.", n=1, ans=[5],
          exp=["O|⑥::출아(budding)."]),
     dict(q="빵을 만들 때 쓰는 효모를 1개 고르시오.", n=1, ans=[9],
          exp=["O|⑩::<i>Saccharomyces cerevisiae</i>."]),
     dict(q="병원성 효모를 1개 고르시오.", n=1, ans=[10],
          exp=["O|⑪::<i>Candida albicans</i>."]),
    ])

SET("세트 7 · 진균 병원체와 질병",
    ["Mucor indicus", "Candida albicans", "Cryptococcus neoformans", "Malassezia", "Epidermophyton",
     "Sporothrix schenckii", "Microsporum", "Trichophyton", "Penicillium", "Rhizopus", "Saccharomyces cerevisiae"],
    [
     dict(q="무좀을 일으키는 진균을 모두 고르시오.", n=3, ans=[4, 6, 7],
          exp=["O|⑤::<i>Epidermophyton</i> — 몸 백선·완선·발 무좀.", "O|⑦⑧::<i>Microsporum</i>·<i>Trichophyton</i> — 자낭균류의 무좀균.",
               "X|①::접합균증.", "X|②::칸디다증.", "X|③::크립토코커스증.", "X|④::비듬.",
               "X|⑥::장미 정원사병(피부 결절).", "X|⑨::항생물질 생산.", "X|⑩::검은 빵곰팡이.", "X|⑪::빵 효모."]),
     dict(q="아구창과 질염을 일으키는 진균을 1개 고르시오.", n=1, ans=[1],
          exp=["O|②::<i>Candida albicans</i> → 칸디다증."]),
     dict(q="두꺼운 협막으로 탐식세포를 피하고 뇌수막염을 일으킬 수 있는 진균을 1개 고르시오.", n=1, ans=[2],
          exp=["O|③::<i>Cryptococcus neoformans</i> — crypto = hidden."]),
     dict(q="피지를 에너지원으로 써서 비듬의 원인이 되는 진균을 1개 고르시오.", n=1, ans=[3],
          exp=["O|④::<i>Malassezia</i>."]),
     dict(q="장미 정원사병을 일으키고 고양이에게 할퀴어 감염될 수 있는 진균을 1개 고르시오.", n=1, ans=[5],
          exp=["O|⑥::<i>Sporothrix schenckii</i> → 스포로트리코시스."]),
     dict(q="관리 안 된 당뇨병 환자에게 기회감염으로 접합균증을 일으키는 진균을 1개 고르시오.", n=1, ans=[0],
          exp=["O|①::<i>Mucor indicus</i>."]),
     dict(q="항생물질을 만드는 자낭균류를 1개 고르시오.", n=1, ans=[8],
          exp=["O|⑨::<i>Penicillium</i> (+ <i>Cephalosporium</i>)."]),
     dict(q="검은 빵곰팡이를 1개 고르시오.", n=1, ans=[9],
          exp=["O|⑩::<i>Rhizopus</i> — 접합균류."]),
     dict(q="담자균류에 속하는 병원성 진균을 모두 고르시오.", n=2, ans=[2, 3],
          exp=["O|③::<i>Cryptococcus neoformans</i>.", "O|④::<i>Malassezia</i>.",
               "X|①⑩::접합균류.", "X|②⑦⑧⑨⑪::자낭균류.", "X|⑤⑥::불완전균류에 있다가 지금은 자낭균류."]),
    ])

SET("세트 8 · ★ 실전형 20지선다 — 원충 · 진균 구분",
    ["Trypanosoma brucei", "Trypanosoma cruzi", "Giardia", "Leishmania", "Paramecium", "Balantidium coli",
     "Entamoeba histolytica", "Plasmodium", "Toxoplasma gondii", "Rhizopus", "Mucor indicus",
     "Saccharomyces cerevisiae", "Candida albicans", "Penicillium", "Cryptococcus neoformans", "Malassezia",
     "Epidermophyton", "Sporothrix schenckii", "Shigella", "Streptomyces"],
    [
     dict(q="원충(동물형 원생생물)을 모두 고르시오.", n=9, ans=[0, 1, 2, 3, 4, 5, 6, 7, 8],
          exp=["O|①②③④::편모충.", "O|⑤⑥::섬모충.", "O|⑦::육질충(<i>Entamoeba histolytica</i>).", "O|⑧⑨::포자충.",
               "X|⑩⑪::접합균류(진균).", "X|⑫⑬⑭::자낭균류(진균).", "X|⑮⑯::담자균류(진균).",
               "X|⑰⑱::진균(불완전균류 → 지금 자낭균류).", "X|⑲⑳::세균."]),
     dict(q="진균을 모두 고르시오.", n=9, ans=[9, 10, 11, 12, 13, 14, 15, 16, 17],
          exp=["O|⑩⑪::접합균류.", "O|⑫⑬⑭::자낭균류.", "O|⑮⑯::담자균류.", "O|⑰⑱::불완전균류(지금 자낭균류).",
               "X|①②③④⑤⑥⑦⑧⑨::원충.", "X|⑲::세균(시겔라 — 세균성 이질).", "X|⑳::세균(방선균, 항생물질 생산)."]),
     dict(q="접합균류를 모두 고르시오.", n=2, ans=[9, 10],
          exp=["O|⑩::<i>Rhizopus</i>.", "O|⑪::<i>Mucor indicus</i>.",
               "X|①②③④⑤⑥⑦⑧⑨::원충.", "X|⑫⑬⑭⑰⑱::자낭균류.", "X|⑮⑯::담자균류.", "X|⑲⑳::세균."]),
     dict(q="담자균류를 모두 고르시오.", n=2, ans=[14, 15],
          exp=["O|⑮::<i>Cryptococcus neoformans</i>.", "O|⑯::<i>Malassezia</i>.",
               "X|①②③④⑤⑥⑦⑧⑨::원충.", "X|⑩⑪::접합균류.", "X|⑫⑬⑭⑰⑱::자낭균류.", "X|⑲⑳::세균."]),
     dict(q="지금 분류로 자낭균류에 속하는 것을 모두 고르시오.", n=5, ans=[11, 12, 13, 16, 17],
          exp=["O|⑫⑬::효모(빵 효모·칸디다).", "O|⑭::<i>Penicillium</i>.", "O|⑰⑱::불완전균류였다가 지금은 자낭균류.",
               "X|①②③④⑤⑥⑦⑧⑨::원충.", "X|⑩⑪::접합균류.", "X|⑮⑯::담자균류.", "X|⑲⑳::세균."]),
     dict(q="포자충(Apicomplexa)을 모두 고르시오.", n=2, ans=[7, 8],
          exp=["O|⑧::<i>Plasmodium</i>.", "O|⑨::<i>Toxoplasma gondii</i>.",
               "X|①②③④::편모충.", "X|⑤⑥::섬모충.", "X|⑦::육질충.", "X|⑩⑪⑫⑬⑭⑮⑯⑰⑱::진균.", "X|⑲⑳::세균."]),
    ], cols=3)

K.render_sets()

CHEAT1 = [
    ["<b>원충 4그룹</b>", "편모충(<b>채찍</b>) · 섬모충(섬모) · 육질충(<b>위족</b>, 아메바) · 포자충(<b>Apicomplexa</b>)"],
    ["<b>수면병</b>", "<i>T. brucei</i> (<i>gambiense</i>) · <b>체체파리</b> · 아프리카 · 혈액림프기 → 신경기(BBB·<b>수면 주기</b>)"],
    ["<b>샤가스병</b>", "<i>T. cruzi</i> · <b>아메리카</b> · 급성 물린 곳 부종 → 만성 <b>심장·소화기</b>"],
    ["<b>지아르디아</b>", "핵 2개 · 미토콘드리아·골지 흔적 · <b>오염된 물</b> → 설사"],
    ["<b>섬모충</b>", "소핵 = 생식 / 대핵 = mRNA · 수축포 · <i>Balantidium coli</i>"],
    ["<b>아메바성 이질</b>", "<i>Entamoeba histolytica</i> · <b>혈변</b> · 오염된 물 · (그냥 이질 = 세균성)"],
    [f"<b>말라리아</b> {MS}", "포자소체 → <b>간</b>(분열소체) → <b>적혈구</b> → 생식모세포 → 모기 · <b>다분열</b> · <b><i>Anopheles</i>만</b>"],
    ["<b>톡소플라즈마</b>", "<b>고양이 분변</b>·고기 · 독감 유사 → 폐렴·망막염 · <b>유산</b>"]]
CHEAT2 = [
    ["<b>진균 기본</b>", "균사 → 균사체 · 격벽 · 세포질 융합 → 핵융합 · 좋으면 무성 / 나쁘면 유성"],
    ["<b>접합균류</b>", "<b>격벽 X(다핵성)</b> · 포자낭포자 / 접합포자 · <i>Rhizopus</i>·<i>Mucor indicus</i>(당뇨 기회감염)"],
    ["<b>자낭균류</b>", "<b>가장 큼</b> · 분생포자 / 자낭포자(8개) · 효모(출아) · <i>Penicillium</i> · 무좀균"],
    ["<b>칸디다증</b>", "정상 미생물총 → 기회감염 · <b>아구창</b>(항생제 장기 복용) · <b>질염</b>(임신·피임약·당뇨)"],
    ["<b>담자균류</b>", "<b>버섯</b>(club) · 담자기 → 담자포자 · <i>Malassezia</i>(비듬)"],
    ["<b>크립토코커스</b>", "crypto = <b>hidden</b> · 두꺼운 <b>협막</b> → 탐식 회피 · 피부·폐렴·<b>뇌수막염</b>"],
    ["<b>불완전균류</b>", "유성생식 못 봄 · <b>진짜 문 X</b> · <i>Epidermophyton</i>(무좀) · <i>Sporothrix</i>(<b>장미 정원사병</b>·고양이)"]]
FINAL_HEAD = ["병원체", "분류", "질병", "감염 · 매개", "포인트"]
FINAL_ROWS = [
    ["<i>T. brucei</i>", "편모충", "수면병", "체체파리 · 아프리카", "BBB → 수면 주기 장애"],
    ["<i>T. cruzi</i>", "편모충", "샤가스병", "곤충 · 아메리카", "만성 심장·소화기"],
    ["<i>Giardia</i>", "편모충", "지아르디아증", "오염된 물", "핵 2개"],
    ["<i>Leishmania</i>", "편모충", "리슈마니아증", "곤충", "물린 곳 궤양"],
    ["<i>Balantidium coli</i>", "섬모충", "발란티디움증", "", "장·설사"],
    ["<i>Entamoeba histolytica</i>", "육질충", "아메바성 이질", "오염된 물", "혈변"],
    [f"<i>Plasmodium</i> {MS}", "포자충", "말라리아", "<i>Anopheles</i>", "간 → 적혈구 · 빈혈·발열"],
    ["<i>Toxoplasma gondii</i>", "포자충", "톡소플라즈마증", "고양이 분변 · 고기", "망막염 · 유산"],
    ["<i>Mucor indicus</i>", "접합균류", "접합균증", "기회감염(당뇨)", "격벽 X"],
    ["<i>Candida albicans</i>", "자낭균류", "칸디다증", "정상 미생물총", "아구창 · 질염"],
    ["<i>Cryptococcus neoformans</i>", "담자균류", "크립토코커스증", "", "협막 · 뇌수막염"],
    ["<i>Malassezia</i>", "담자균류", "비듬", "피지 · 습기", ""],
    ["<i>Epidermophyton</i>", "불완전균류(→자낭)", "무좀(백선·완선)", "", ""],
    ["<i>Sporothrix schenckii</i>", "불완전균류(→자낭)", "스포로트리코시스", "가시 · 고양이", "장미 정원사병"]]
FINAL_NOTE = "원충은 <b>움직이는 방법</b>(채찍·섬모·위족·포자소체)으로, 진균은 <b>포자</b>(포자낭·분생·자낭·담자)와 <b>격벽</b>으로 구분"

SS("암기", "암기 공식 — 시험 직전에 이것만",
   '<div class="row c2">' +
   card("원충", table(["항목", "공식"], CHEAT1), "soft") +
   card("진균", table(["항목", "공식"], CHEAT2), "pink") +
   '</div>')

SS("종합", "진핵 미생물 종합 비교표",
   table(FINAL_HEAD, FINAL_ROWS) + f'<div class="one-line">{FINAL_NOTE}</div>')

N_TOTAL_BODY = len(PAGES)

K.study_page(["세트 1 · 원생생물 분류", "세트 2 · 원충 병원체·그룹", "세트 3 · ★말라리아 생활사",
              "세트 4 · 원충 질병", "세트 5 · 진균 일반·분류", "세트 6 · 진균 포자·생식",
              "세트 7 · 진균 병원체", "세트 8 · 실전형 20지선다"],
             "진핵 미생물은 <b>병원체 → 그룹 → 질병</b> 짝짓기가 핵심. 세트 3 말라리아는 국시 가능성 있다고 한 파트!")

_nq = sum(len(s["qs"]) for s in SETS)
_p_sets = N_SUMMARY + 3
_p_cheat = N_TOTAL_BODY + 3 - 2
_toc = [("00", "공부법 · 읽지 말고 풀기", "How to study", "2"),
        ("01", "요약 · 범위·출제 힌트", "Overview", "3"),
        ("02", "요약 · 원생생물 분류 · 원충 4그룹", "Protists", "4"),
        ("03", "요약 · 편모충 · 섬모충", "Flagellates · Ciliates", "5"),
        ("04", "요약 · 아메바 · ★말라리아 · 톡소", "Amoebas · Sporozoa", "7"),
        ("05", "요약 · 진균 4분류", "Fungi", "8"),
        ("06", "실전 세트 1–8 (20지선다 1)", "Practice sets", str(_p_sets)),
        ("07", "암기 공식 · 시험 직전 한 장", "Cheat sheet", str(_p_cheat)),
        ("✓", "종합 비교표", "Final table", str(_p_cheat + 1))]
_rows = "".join(f'<div class="row"><span class="n">{n}</span><span class="nm">{nm}<span>{en}</span></span>'
                f'<span class="pg">{pg}</span></div>' for n, nm, en, pg in _toc)
K.cover_page(f'''<section class="page cover2v">
<div class="cv-left"><div class="cv-k">PHAR · MEDICAL MICROBIOLOGY · 기말고사 대비 노트</div>
<div class="cv-h"><span class="t1">진핵 미생물</span><span class="t2" style="font-size:90px">원충 · 진균</span><span class="t3">편모충 · 섬모충 · 아메바 · 말라리아 · 진균 4분류</span></div>
<div class="cv-flow">원생생물 분류 → 원충 4그룹 → 말라리아 → 진균 4분류</div>
<div class="cv-chips"><span class="cv-chip">상세 요약 {N_SUMMARY}</span><span class="cv-chip">실전 세트 {len(SETS)} · {_nq}문항</span><span class="cv-chip">20지선다 1세트</span><span class="cv-chip">페이지별 셀프테스트</span><span class="cv-chip">녹취록 2개 반영</span></div>
<div class="cv-txt"><span class="r">범위 = Eukaryotic microorganisms 2~40쪽</span> · 녹취록 수업16~17 · 시험 <b>12/11(금) 17시, 217호</b>.<br>
형식: <b>보기 ①~⑪ 세트 → 문항별 지정 개수 고르기</b> · 부정형(옳지 않은 것) 없음.<br>
교수님: <b>말라리아</b>는 국시 가능, 원생생물은 <b>원충만</b> 기억.<br>
교수님 녹취에서 강조한 건 🎯, 출제 유력은 ★로 표시했어.</div></div>
<div class="cv-toc"><div class="t">CONTENTS</div>{_rows}</div>
<div class="cv-stats">
<div class="cv-st"><b>{N_SUMMARY}</b><span>요약 페이지<br>슬라이드+녹취록</span></div>
<div class="cv-st"><b>{len(SETS)}</b><span>실전 세트<br>{_nq}문항</span></div>
<div class="cv-st"><b>20</b><span>지선다<br>실전형 세트</span></div>
<div class="cv-st"><b>12/11</b><span>시험<br>금 17시</span></div></div>
<div class="cv-parts">
<div class="cv-p" style="border-top-color:#7a1fb0"><div class="a">편모충 · 섬모충</div><div class="b">트리파노소마 · 지아르디아 · 리슈마니아 · 짚신벌레</div></div>
<div class="cv-p" style="border-top-color:#d61f7a"><div class="a">★ 포자충</div><div class="b">말라리아 생활사 · <i>Anopheles</i> · 톡소플라즈마</div></div>
<div class="cv-p" style="border-top-color:#a62ac8"><div class="a">진균 4분류</div><div class="b">격벽 · 포자 · 접합/자낭/담자/불완전</div></div>
<div class="cv-p" style="border-top-color:#c2185b"><div class="a">진균 병원체</div><div class="b">칸디다 · 크립토코커스 · 무좀균 · 스포로트릭스</div></div></div>
<div class="cv-src">Eukaryotic microorganisms_2026 2~40쪽 · 기말 녹취록 수업 16–17 · 근거: 기말_사실목록_진핵미생물.md</div>
</section>''')
