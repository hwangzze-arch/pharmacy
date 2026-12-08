from lib import *

def build():
    chapter(16, 'The Digestive System')
    c = CH['color']
    page('CHAPTER 16', 'The Digestive System — 한 장 지도',
        chev([('16.1 일반', '4대 과정·4층·조절', '#5c940d'), ('16.2–3 입·삼킴', '침·실무율 반사', c), ('16.4 위', 'HCl·펩시노겐·점액', '#099268'), ('16.5 췌장·간', '세크레틴·CCK·담즙', '#0b7285'), ('16.6–7 소장·대장', '막효소·흡수 경로', '#2b8a3e')]) +
        grid('1.05fr 1fr',
            card('한 줄 요약', '소화계는 <b>운동·분비·소화·흡수</b>로 영양소를 몸 안으로 옮기지만 <b>농도를 조절하지는 않아</b> 들어온 대로 다 흡수한다. 내강은 <b>몸의 외부</b>(외분비), 효소는 <b>비활성형</b>으로 분비해 자가소화를 막는다. 조절은 <span class="hy">카할 세포 · 장신경계(ACh 수축, NO·VIP 이완) · 자율신경(부교감 ↑) · GI 호르몬</span>. 위는 <b>저장·HCl·유미즙</b>, 췌장은 <b>세크레틴 → NaHCO₃ · CCK → 효소</b>(지방 분해는 <b>췌장 라이페이스뿐</b>), 간의 <b>담즙염은 효소가 아닌 계면활성제</b>. 소장은 <b>분절운동 + 막효소</b>로 마무리하고, <span class="hp">탄단 = 2차 능동 → 혈액(간문맥) · 지방 = 암죽미립 → 림프</span>. 대장은 물·염 흡수와 미생물총.', 'sum big'),
            col(card('🎯 교수님 강조 (12/3 · 12/7 녹취)', '<ol><li>"지방과 탄수화물·단백질의 <b>분해·수송 경로가 다르다</b>는 거를 알고 계시면"</li><li>"지방을 분해하는 효소는 <b>췌장에서만</b>"</li><li>간은 "<b>가장 많이 하는 건 대사</b>" · 흡수 후 <b>간문맥 → 간</b> 먼저</li><li>삼킴 = <b>실무율 반사</b>(인두기 = 기도 보호, 식도기 = 연동)</li><li>담즙은 <b>효소 아님</b> · 담낭은 제거해도 큰 문제 X · UDCA = 우루사</li><li>대장 = <b>물·전해질</b> + 미생물총(1 kg) vs 마이크로바이옴(유전체)</li><li>12/7 강의 끝 <b>정리문제 3개</b>: ① 세크레틴 ② 담즙 ③ 소장 vs 대장(답 ④) · 슬라이드 44는 생략</li></ol>', 'warn'),
                card('💡 숫자 · 짝', '소화관 <b>4.5 m</b> · 위 pH <b>1–2</b> · 침 물 <b>99.5%</b> · 미생물 약 <b>1 kg</b><br>가스트린 = 위(G세포) · 세크레틴·CCK = <b>십이지장</b><br>벽세포 = HCl·내인자 · 주세포 = 펩시노겐<br>선방세포 = 효소 · 관세포 = NaHCO₃', 'tip'))), 'Slides 1–46')

    page('PART 01', '소화의 일반적 특징 — 4대 과정 · 4층 · 조절',
        grid('1fr 1.1fr 1fr',
            col(card('정의 — 4대 과정', tbl(['과정', '핵심'], [
                    ['운동', '평활근: <b>추진 + 혼합</b>, 늘 있는 약한 수축 = <b>톤</b> · 골격근 = 저작·삼킴·배변'],
                    ['분비', '외분비(소화액 → 내강 = <b>몸의 외부</b>) / 내분비(GI 호르몬)'],
                    ['소화', '<b>가수분해</b> → 단당류 · 아미노산 · <b>모노글리세라이드 + 지방산 2</b>'],
                    ['흡수', '혈액 · <b>지방은 림프</b>']]) +
                    '<p style="margin-top:1.2mm">⭐ 소화계는 <b>농도를 조절하지 않음</b> — 들어온 대로 다 흡수(철·Ca²⁺ 예외)</p>', 'def'),
                card('⚠ 가혹한 내강', '위 pH <b>1–2</b> · 효소는 <b>비활성형</b>(펩시노겐·트립시노겐)으로 분비 → 내강에서 활성화 → <b>자가소화 방지</b> · 음식 = 이물질 → 격리 · GALT 면역', 'warn')),
            col(card('🧱 소화관 4층(안 → 밖)', tbl(['층', '구성'], [
                    ['<b>점막층</b>', '점막(외분비·내분비·흡수 상피) · 고유층(<b>GALT</b>) · 점막근층'],
                    ['<b>점막하층</b>', '결합조직·혈관 · <b>점막하신경총</b>'],
                    ['<b>근육층</b>', '안쪽 <b>환층</b>(지름 ↓) · <b>근층신경총</b> · 바깥 <b>종층</b>(길이 ↓)'],
                    ['<b>장막</b>', '장액 → 마찰 ↓']]), 'mint'),
                img('c16-12', '소화관 벽: 장막 · 근육층(종·환) · 점막하층 · 점막', '56mm')),
            col(card('🎯 조절 4요소', tbl(['요소', '핵심'], [
                    ['① 평활근 자율성', '<b>카할 사이질세포</b> → 기본 전기 리듬 → 간극연접'],
                    ['② 장신경계(ENS)', '두 신경총 = 벽 안 자체 조절 · <b>ACh → 수축</b>, <b>NO·VIP → 이완</b>'],
                    ['③ 외재 신경', '<b>부교감 → 운동·분비 ↑</b>, 교감 → ↓'],
                    ['④ GI 호르몬', '가스트린 · 세크레틴 · CCK']]) +
                    '<p style="margin-top:1.2mm">수용기: 화학·기계·삼투 → <b>짧은 반사</b>(ENS) · <b>긴 반사</b>(자율신경) · 호르몬</p>', 'sum'),
                img('c16-15', '짧은 반사 · 긴 반사 · 호르몬 경로', '50mm'))), 'Slides 3–15')

    page('PART 02', '입 · 삼킴 · 위',
        grid('1fr 1fr 1.05fr',
            col(card('정의 — 입과 침', '입 = 소화 <b>거의 없음</b>(아밀레이스만), <b>흡수 없음</b> · 저작은 힘보다 <b>교합</b><br>침샘 3쌍, 물 <b>99.5%</b> · <b>아밀레이스</b>(녹말 → 말토스) · <b>점액</b>(윤활) · <b>라이소자임</b>(세균 벽)', 'def'),
                card('침 분비', tbl(['반사', '중추'], [['단순(입 안 음식)', '<b>연수</b>'], ['조건(보기·냄새, 학습)', '<b>대뇌피질</b>']]) +
                    '<p style="margin-top:1.2mm"><b>부교감</b> = 많고 효소 많음(기본 분비도 부교감) · <b>교감</b> = 적고 점액 많음</p>', 'tip'),
                card('🎯 삼킴 = 실무율 반사', '인두 압력수용기 → <b>연수 삼킴 중추</b> · 시작은 수의적, 시작하면 못 멈춤' + tbl(['단계', '목적', '무엇이'], [['인두기', '<b>기도 보호</b>', '호흡 중추 억제 · 성대·후두덮개 · 인두식도 괄약근 열림'], ['식도기', '<b>연동</b>', '연동파 → 위식도 괄약근(평소 닫혀 역류 방지)']]), 'warn')),
            col(card('🫙 위 — 기능과 운동', '<b>위바닥 · 몸통 · 날문안뜰</b> · 날문괄약근<br>기능: <b>저장</b>(속도 조절) · <b>HCl·효소</b>(단백질 소화 시작) · <b>유미즙</b>' + tbl(['운동', '핵심'], [['채우기', '<b>수용성 이완</b>'], ['저장', '몸통, 서파'], ['혼합', '날문안뜰 연동 → <b>역추진</b>'], ['비우기', '주로 <b>십이지장</b>이 조절(지방·산·고장성·팽창 → ↓)']]), 'mint'),
                img('c16-26', '위 비우기와 혼합(역추진)', '46mm')),
            col(card('🧪 위샘 세포 (표 16-2)', tbl(['세포', '분비', '기능'], [
                    ['<b>벽세포</b>', '<b>HCl</b> · 내인자', '펩시노겐 활성화 · 변성 · 살균 / B₁₂ 흡수'],
                    ['<b>주세포</b>', '<b>펩시노겐</b>', 'HCl로 → 펩신(단백질 소화 시작)'],
                    ['점액세포', '알칼리 <b>점액</b>', '윤활 · <b>자가소화 방지</b> · 산 중화'],
                    ['G세포', '<b>가스트린</b>', '벽세포 HCl ↑'],
                    ['ECL · D세포', '히스타민 · 소마토스타틴', '자극 · 억제']]), 'sum'),
                card('💡 왜 비활성형?', '펩시노겐을 활성 상태로 만들면 <b>그 세포가 손상</b> → 산성 내강에서만 활성화', 'why'),
                card('💊 약대 연결', 'H₂ 차단제·양성자펌프 억제제 = 벽세포 HCl ↓ · 점막 장벽 손상(헬리코박터·NSAIDs) → 궤양', 'tip'))), 'Slides 16–28')

    page('PART 03', '췌장 · 간 · 담즙',
        grid('1fr 1.05fr 1fr',
            col(card('정의 — 췌장 외분비', '<b>샘꽈리</b> → 십이지장(외분비) / <b>랑게르한스섬</b> → 혈액(인슐린·글루카곤)' + tbl(['세포', '분비'], [['<b>선방세포</b>', '단백질 분해효소(비활성) · 아밀레이스 · <b>라이페이스</b>'], ['<b>관세포</b>', '<b>NaHCO₃</b> → 유미즙 산 중화']]) +
                    '<p style="margin-top:1.2mm">⭐ "지방을 분해하는 효소는 <b>췌장에서만</b>" · 췌장 효소만으로 탄단지 전부 분해 가능</p>', 'def'),
                card('🎯 세크레틴 vs CCK', tbl(['', '세크레틴', 'CCK'], [['분비', '십이지장', '십이지장'], ['자극', '<b>산</b>', '<b>지방</b>(·단백질)'], ['표적', '췌장 <b>관세포</b>', '췌장 <b>선방세포</b>(+담낭)'], ['결과', '<b>NaHCO₃ ↑</b>', '<b>효소 ↑</b>']]) + '<small>둘 다 혈액을 타고(내분비) · 음성 되먹임</small>', 'warn')),
            col(img('c16-31', '(a) 산 → 세크레틴 → NaHCO₃ · (b) 지방 → CCK → 효소', '62mm'),
                card('🫀 간 — "가장 많이 하는 건 대사"', tbl(['기능', '내용'], [['담즙염 분비', '지방 소화·흡수 보조'], ['대사', '흡수된 탄단지'], ['해독', '노폐물·약물·외래 물질'], ['합성·저장', '혈장 단백질 · 글리코겐·지방·비타민'], ['호르몬', '<b>TPO</b> → 혈소판'], ['제거', '세균 · 낡은 적혈구']]), 'mint')),
            col(card('🩸 간문맥', '혈액 2경로: <b>간동맥</b>(O₂) + <b>간문맥</b>(소화관에서 흡수한 것) → 간정맥 → 대정맥<br>⭐ 소화 모세혈관으로 흡수된 것은 <b>먼저 간</b>에서 처리(독성·알코올) — 약대: <b>초회통과 효과</b>', 'sum'),
                card('🧼 담즙 — 효소가 아니다', '담즙염 = <b>계면활성제(양친매성)</b><ul><li><b>유화</b>: 큰 지방 → 작은 방울 → 라이페이스 표면적 ↑</li><li><b>미셀</b>: 담즙염 + 레시틴 + 콜레스테롤이 분해 산물을 감쌈</li><li>간이 <b>계속</b> 분비 → 식사 사이 <b>담낭</b> 저장(제거해도 큰 문제 X)</li><li><b>장간 순환</b>: 회장 재흡수 → 간문맥 → 재사용</li><li>💊 <b>UDCA = 우루사</b></li></ul>', 'tip'),
                img('c16-35', '담즙염: 소수성 면은 지방 방울에, 친수성 면은 물 쪽 → 작은 지방 방울(유화)', '38mm'))), 'Slides 30–35')

    page('PART 04', '소장 · 흡수 경로 · 대장',
        grid('1fr 1.1fr 1fr',
            col(card('정의 — 소장', '<b>십이지장 · 공장 · 회장</b> · 소화·흡수 대부분(주로 십이지장·공장)<br>운동 = <b>분절운동</b>(섞기·썰기·추진), 공복 땐 <b>이동성 운동 복합체</b><br>⭐ 소장 분비액엔 <b>효소 없음</b>(보호·윤활) → 효소는 <b>미세융모 막</b>에', 'def'),
                card('🧷 막효소 3종', tbl(['효소', '일'], [['엔테로펩티데이스', '트립시노겐 → <b>트립신</b>'], ['이당류분해효소', '이당류 → 단당류'], ['아미노펩티데이스', '펩타이드 → 아미노산']]) + '<p style="margin-top:1.2mm">표면적: 돌림주름 → 융모 → 미세융모 · 융모 안 = 모세혈관 + <b>암죽관</b></p>', 'mint'),
                img('c16-39', '표 16-6: 3대 영양소의 소화', '52mm')),
            col(card('🎯 "경로가 다르다"', tbl(['', '탄수화물·단백질', '지방'], [
                    ['소화 완료', '막효소(솔가장자리)', '췌장 라이페이스(내강) + 담즙'],
                    ['들어가는 법', '<b>2차 능동</b>: 포도당·갈락토스 = SGLT(Na⁺), 과당 = GLUT5, 아미노산 = Na⁺ 공동수송', '미셀 → <b>수동 확산</b> → 중성지방 재합성'],
                    ['형태', '단당류 · 아미노산', '<b>암죽미립</b>'],
                    ['가는 곳', '<b>모세혈관 → 간문맥 → 간</b>', '<b>암죽관(림프)</b> → 대정맥']]) +
                    '<p style="margin-top:1.2mm">지용성 비타민 A·D·E·K도 지방 경로</p><p style="margin-top:.8mm;color:#868e96">※ 슬라이드 44(물·비타민·철·Ca²⁺ 흡수)는 수업에서 <b>생략</b>("내용이 많은 것 같아서 넘어가고", 12/7)</p>', 'warn'),
                img('c16-43', '지방 흡수: 유화 → 라이페이스 → 미셀 → 암죽미립 → 암죽관', '62mm')),
            col(card('🌀 대장', '<b>결장 · 맹장 · 충수 · 직장</b> · <b>건조·저장</b>(소화 X)<br>물·염의 <b>마지막 흡수</b> → 대변 · <b>팽대 수축</b>(느린 섞기) · <b>집단 운동</b>(멀리) · 직장 팽창 → <b>배변 반사</b>', 'sum'),
                card('🦠 미생물총 vs 마이크로바이옴', tbl(['', '뜻'], [['미생물총(microbiota)', '몸속 미생물 <b>공동체</b>(약 1 kg)'], ['마이크로바이옴', '그 미생물들의 <b>유전체</b> + 대사산물 + 환경']]) + '<p style="margin-top:1.2mm">→ <b>장–뇌 축</b>(기분·뇌 기능)</p>', 'tip'),
                card('⚠ 함정', '<ul><li>"담즙염은 지방 분해 효소" ✗</li><li>"지방은 모세혈관으로" ✗ — 림프</li><li>"소장 분비액에 효소가 풍부" ✗</li><li>"대장이 주요 영양소를 흡수" ✗</li></ul>', 'warn'))), 'Slides 37–46')

    qpage('PART 01', '일반적 특징 · 조절 ①',
        FQ('c16-12-q', 'The figure shows the layers of the digestive tract wall. Identify the structures labeled <b>A</b> to <b>F</b>.', '그림은 소화관 벽의 층이다. A~F의 이름을 쓰시오.',
           [('A', '장막 Serosa'), ('B', '점막하층 Submucosa'), ('C', '바깥 종주근 Outer longitudinal muscle'), ('D', '안쪽 환상근 Inner circular muscle'), ('E', '근층신경총 Myenteric plexus'), ('F', '점막하신경총 Submucosal plexus')],
           W('C·D = 근육층: D(환층) 수축 → 지름 ↓, C(종층) 수축 → 길이 ↓', 'E는 근육층 안, F는 점막하층 안 — 둘이 합쳐 <b>장신경계</b>') + K('안 → 밖: 점막 · 점막하층 · 근육층 · 장막'), stars=2, h='54mm'),
        TF([('The digestive system adjusts the amount of nutrients it absorbs according to the body\'s needs, absorbing less when the internal environment already has enough.', '소화계는 몸의 필요에 따라 흡수하는 영양소의 양을 조절해, 내부 환경에 이미 충분하면 덜 흡수한다.'),
            ('Because the lumen of the digestive tract is continuous with the external environment, secretions released into it are considered exocrine.', '소화관 내강은 외부 환경과 이어져 있으므로, 그 안으로 내보내는 분비물은 외분비로 본다.'),
            ('Interstitial cells of Cajal generate the basic electrical rhythm, which spreads through gap junctions in the smooth muscle.', '카할 사이질세포는 기본 전기 리듬을 만들고, 이것은 평활근의 간극연접을 통해 퍼진다.'),
            ('In the enteric nervous system, acetylcholine relaxes the digestive smooth muscle, whereas NO and VIP cause contraction.', '장신경계에서 아세틸콜린은 소화관 평활근을 이완시키고, NO와 VIP는 수축을 일으킨다.'),
            ('Parasympathetic stimulation generally increases digestive motility and secretion.', '부교감 자극은 일반적으로 소화관 운동과 분비를 늘린다.')],
           'F T T F T', W('(1) ✗ 소화계는 <b>조절하지 않고</b> 들어온 대로 다 흡수(12/3 강의)', '(4) ✗ 반대 — <b>ACh = 수축</b>, NO·VIP = 이완'), stars=2), cols=2)

    qpage('PART 02', '입 · 삼킴 · 위 ②',
        MC('Which TWO statements about the mouth, swallowing and the stomach are correct? <b>(Choose two.)</b>', '입, 삼킴, 위에 대한 설명으로 옳은 것 두 개는?',
           [('Swallowing is an all-or-none reflex coordinated by the swallowing center in the medulla; once initiated it cannot be stopped, and the respiratory center is briefly inhibited.', '삼킴은 연수의 삼킴 중추가 조정하는 실무율 반사로, 일단 시작되면 멈출 수 없고 호흡 중추가 잠시 억제된다.'),
            ('Pepsinogen is secreted by chief cells in an inactive form and is activated to pepsin by HCl in the stomach lumen, which protects the cells that produce it.', '펩시노겐은 주세포가 비활성형으로 분비하고 위 내강에서 HCl에 의해 펩신으로 활성화되며, 이것이 펩시노겐을 만드는 세포를 보호한다.'),
            ('Significant absorption of nutrients occurs in the mouth because saliva contains amylase, lipase and peptidases.', '침에는 아밀레이스, 라이페이스, 펩티데이스가 들어 있어 입에서 상당한 영양소 흡수가 일어난다.'),
            ('Sympathetic stimulation produces a large volume of watery saliva rich in enzymes.', '교감 자극은 효소가 풍부한 묽은 침을 많이 만든다.'),
            ('Gastric emptying is controlled mainly by factors in the stomach, and fat in the duodenum speeds up emptying.', '위 비우기는 주로 위 자체의 요인으로 조절되며, 십이지장의 지방은 비우기를 빠르게 한다.')], '①, ②',
           W('① ✔ 인두기 = 기도 보호', '② ✔ 비활성 분비 = 자가소화 방지', '③ ✗ 입은 소화 <b>미미</b>(아밀레이스만), <b>흡수 없음</b>', '④ ✗ 교감 = <b>적고 점액 많음</b>, 효소 많은 다량은 부교감', '⑤ ✗ 주로 <b>십이지장</b>이 조절, 지방은 비우기를 <b>늦춤</b>'), pick=2, stars=2, prof=True),
        BOX('Fill in blanks (1)–(10) with the most appropriate words from the box. Not all words are used.', '상자에서 알맞은 단어를 골라 빈칸 (1)~(10)을 채우시오. 쓰지 않는 단어도 있다.',
            ['parietal', 'chief', 'mucous', 'G', 'HCl', 'pepsinogen', 'gastrin', 'intrinsic factor', 'retropulsion', 'receptive relaxation', 'segmentation', 'duodenum'],
            'As food enters, the stomach accommodates the meal by <u>(1)</u>. <u>(2)</u> cells secrete <u>(3)</u>, which activates <u>(4)</u> secreted by <u>(5)</u> cells, and they also secrete <u>(6)</u>, needed for vitamin B₁₂ absorption. <u>(7)</u> cells in the antrum release <u>(8)</u>, which stimulates acid secretion. Alkaline mucus from <u>(9)</u> cells protects the stomach wall. Antral peristaltic contractions against the closed pyloric sphincter mix the chyme by <u>(10)</u>.',
            ['receptive relaxation', 'parietal', 'HCl', 'pepsinogen', 'chief', 'intrinsic factor', 'G', 'gastrin', 'mucous', 'retropulsion'],
            W('함정: <b>segmentation</b>(소장), <b>duodenum</b>은 안 씀') + K('벽세포 = HCl·내인자', '주세포 = 펩시노겐', 'G세포 = 가스트린', '혼합 = 역추진'), stars=3), cols=2)

    qpage('PART 03', '췌장 · 간 · 담즙 ③',
        MC('Which TWO statements about pancreatic and biliary secretions are correct? <b>(Choose two.)</b>', '췌장과 담즙 분비에 대한 설명으로 옳은 것 두 개는?',
           [('Acid in the duodenum stimulates secretin release, and secretin acts on pancreatic duct cells to increase NaHCO₃ secretion, which neutralizes the acid.', '십이지장의 산은 세크레틴 분비를 자극하고, 세크레틴은 췌장 관세포에 작용해 NaHCO₃ 분비를 늘려 산을 중화한다.'),
            ('Pancreatic lipase is essentially the only digestive enzyme that can digest fat, and bile salts aid it by emulsifying large fat droplets.', '췌장 라이페이스는 사실상 지방을 소화할 수 있는 유일한 소화효소이며, 담즙염은 큰 지방 방울을 유화해 이를 돕는다.'),
            ('Bile salts are enzymes that hydrolyze triglycerides into monoglycerides and fatty acids.', '담즙염은 중성지방을 모노글리세라이드와 지방산으로 가수분해하는 효소다.'),
            ('Cholecystokinin is released mainly in response to acid and stimulates pancreatic duct cells to secrete bicarbonate.', '콜레시스토키닌은 주로 산에 반응해 분비되며 췌장 관세포의 중탄산 분비를 자극한다.'),
            ('Bile is produced by the gallbladder only during meals, and bile salts are excreted in the feces without being reused.', '담즙은 식사 중에만 담낭에서 만들어지며, 담즙염은 재사용되지 않고 대변으로 배설된다.')], '①, ②',
           W('① ✔ 세크레틴 = 산 → NaHCO₃ — <b>12/7 정리문제 ①</b>', '② ✔ "지방 분해 효소는 췌장에서만" — <b>12/7 정리문제 ①·②</b>', '③ ✗ 담즙염은 <b>효소가 아니다</b>(유화·미셀) — 정리문제 ②', '④ ✗ CCK = <b>지방</b> → <b>선방세포 효소</b> — 정리문제 ①의 "4번은 CCK에 대한 설명"', '⑤ ✗ 담즙은 <b>간</b>이 <b>계속</b> 만들고 담낭은 저장, <b>장간 순환</b>으로 대부분 재사용'), pick=2, stars=2, prof=True),
        TF([('Nutrients absorbed into the digestive capillaries pass through the hepatic portal vein to the liver before entering the general circulation.', '소화관 모세혈관으로 흡수된 영양소는 체순환에 들어가기 전에 간문맥을 거쳐 간으로 간다.'),
            ('The liver receives blood from both the hepatic artery and the hepatic portal vein.', '간은 간동맥과 간문맥 두 곳에서 혈액을 받는다.'),
            ('Removal of the gallbladder abolishes bile production, so fat digestion becomes impossible.', '담낭을 제거하면 담즙 생성이 없어져 지방 소화가 불가능해진다.'),
            ('Bile salts, together with lecithin and cholesterol, form micelles that carry monoglycerides and fatty acids to the absorptive surface.', '담즙염은 레시틴, 콜레스테롤과 함께 미셀을 만들어 모노글리세라이드와 지방산을 흡수 표면까지 운반한다.'),
            ('The liver secretes thrombopoietin and synthesizes plasma proteins.', '간은 트롬보포이에틴을 분비하고 혈장 단백질을 합성한다.')],
           'T T F T T', W('(3) ✗ 담즙은 <b>간</b>이 만듦 — 담낭은 저장만, "제거해도 큰 기능 문제 없음"(12/7)'), stars=2), cols=2)

    qpage('PART 03', '간의 혈류 · 기능 ③',
        FQ('c16-34-q', 'The figure shows the blood supply of the liver. Identify the vessels labeled <b>A</b> to <b>E</b>.', '그림은 간의 혈액 공급이다. A~E의 이름을 쓰시오.',
           [('A', '간정맥 Hepatic vein'), ('B', '간 굴모세혈관 Liver sinusoids'), ('C', '간동맥 Hepatic artery'), ('D', '간문맥 Hepatic portal vein'), ('E', '소화관 모세혈관 Digestive capillaries')],
           W('흐름: E(소화관 모세혈관) → <b>D(간문맥)</b> + C(간동맥, O₂) → B(굴모세혈관) → A(간정맥) → 하대정맥', '흡수된 영양소·약물은 체순환 전에 <b>간 먼저</b> → 약대: 초회통과 효과') + K('간문맥 = 소화관 정맥혈', '간동맥 = O₂', '간정맥 = 나가는 길'), stars=3, h='64mm'),
        MC('Which TWO statements about the liver are correct? <b>(Choose two.)</b>', '간에 대한 설명으로 옳은 것 두 개는?',
           [('Metabolic processing of absorbed nutrients is the liver\'s most extensive function, and venous blood from the digestive tract reaches the liver through the hepatic portal vein.', '흡수된 영양소의 대사 처리가 간의 가장 큰 기능이며, 소화관의 정맥혈은 간문맥을 통해 간에 도달한다.'),
            ('The liver detoxifies foreign compounds such as drugs, synthesizes plasma proteins and secretes thrombopoietin, which stimulates platelet production.', '간은 약물 같은 외래 물질을 해독하고, 혈장 단백질을 합성하며, 혈소판 생성을 자극하는 트롬보포이에틴을 분비한다.'),
            ('The hepatic artery carries nutrient-rich venous blood from the intestine, while the hepatic portal vein supplies most of the liver\'s oxygen.', '간동맥은 장에서 오는 영양소가 풍부한 정맥혈을 운반하고, 간문맥은 간 산소의 대부분을 공급한다.'),
            ('Blood leaves the liver through the hepatic portal vein and returns directly to the small intestine.', '혈액은 간문맥을 통해 간을 떠나 곧바로 소장으로 돌아간다.'),
            ('The liver secretes pancreatic lipase into the duodenum, which is why fat cannot be digested after liver disease.', '간은 췌장 라이페이스를 십이지장으로 분비하므로, 간 질환 후에는 지방을 소화할 수 없다.')], '①, ②',
           W('① ✔ "가장 많이 하는 건 대사"(12/7)', '② ✔ 해독 · 혈장 단백질 · TPO', '③ ✗ 반대 — 간동맥 = <b>O₂</b>, 간문맥 = <b>소화관에서 흡수한 것</b>', '④ ✗ 나가는 길은 <b>간정맥</b> → 하대정맥', '⑤ ✗ 라이페이스는 <b>췌장</b>, 간은 <b>담즙염</b>'), pick=2, stars=2, prof=True), cols=2)

    qpage('PART 04', '소장 · 흡수 · 대장 ④',
        MC('Which TWO statements about digestion and absorption in the small and large intestines are correct? <b>(Choose two.)</b>', '소장과 대장의 소화·흡수에 대한 설명으로 옳은 것 두 개는?',
           [('Glucose, galactose and amino acids are absorbed by secondary active transport driven by the Na⁺ gradient established by the basolateral Na⁺–K⁺ pump, and they enter the blood.', '포도당, 갈락토스, 아미노산은 기저외측 Na⁺–K⁺ 펌프가 만든 Na⁺ 기울기를 이용하는 2차 능동수송으로 흡수되어 혈액으로 들어간다.'),
            ('Absorbed fat is repackaged into chylomicrons, which are too large to enter blood capillaries and therefore enter the lacteals of the lymphatic system.', '흡수된 지방은 암죽미립으로 다시 포장되며, 너무 커서 혈관 모세혈관에 들어가지 못해 림프계의 암죽관으로 들어간다.'),
            ('The small intestine secretes a juice rich in digestive enzymes, which completes carbohydrate and protein digestion in the lumen.', '소장은 소화효소가 풍부한 액을 분비해 내강에서 탄수화물과 단백질 소화를 완료한다.'),
            ('Fructose is absorbed together with Na⁺ through SGLT, in the same way as glucose.', '과당은 포도당과 같은 방식으로 SGLT를 통해 Na⁺와 함께 흡수된다.'),
            ('The large intestine is the main site of nutrient digestion and absorption, while the small intestine mainly dries and stores feces.', '대장은 영양소 소화와 흡수의 주된 장소이고, 소장은 주로 대변을 말리고 저장한다.')], '①, ②',
           W('① ✔ 탄단 = 2차 능동 → 혈액', '② ✔ 지방 = 암죽미립 → 림프 — "경로가 다르다"(12/7 강조)', '③ ✗ 소장 분비액엔 <b>효소 없음</b> — 효소는 <b>미세융모 막</b>', '④ ✗ 과당 = <b>GLUT5</b> 촉진 확산', '⑤ ✗ 반대 — 대장 = <b>물·전해질</b> 흡수, 건조·저장 — <b>12/7 정리문제 ③(정답 ④)</b>'), pick=2, stars=3, prof=True),
        TF([('Segmentation, the primary motility of the small intestine, consists of alternating ringlike contractions of circular smooth muscle that mix the chyme and expose it to the absorptive surface.', '소장의 주된 운동인 분절운동은 환상 평활근이 고리 모양으로 번갈아 수축하는 것으로, 유미즙을 섞어 흡수 표면에 노출시킨다.'),
            ('Enteropeptidase on the microvilli activates pancreatic trypsinogen to trypsin.', '미세융모의 엔테로펩티데이스는 췌장의 트립시노겐을 트립신으로 활성화한다.'),
            ('Fat-soluble vitamins (A, D, E, K) are absorbed together with fat digestion products through micelles.', '지용성 비타민(A, D, E, K)은 지방 소화 산물과 함께 미셀을 통해 흡수된다.'),
            ('Chylomicrons enter the blood capillaries of the villi and reach the liver first through the hepatic portal vein.', '암죽미립은 융모의 혈관 모세혈관으로 들어가 간문맥을 거쳐 간에 먼저 도달한다.'),
            ('The microbiota is the community of microbes living with humans, whereas the microbiome refers to their collective genomes and environment.', '미생물총은 사람과 함께 사는 미생물 공동체이고, 마이크로바이옴은 그들의 유전체 전체와 환경을 가리킨다.')],
           'T T T F T', W('(4) ✗ 암죽미립은 너무 커서 <b>암죽관(림프)</b>으로 → 대정맥 — 간문맥을 거치지 않음("경로가 다르다", 12/7)'), stars=2), cols=2)

    qpage('PART 01–04', '서술형',
        ES('Explain how the secretion of the pancreas is regulated by secretin and cholecystokinin (CCK), and describe how bile salts and pancreatic lipase work together in fat digestion.', '세크레틴과 콜레시스토키닌(CCK)이 췌장 분비를 어떻게 조절하는지 설명하고, 지방 소화에서 담즙염과 췌장 라이페이스가 어떻게 함께 작용하는지 서술하시오.',
           '위에서 산성 유미즙이 십이지장으로 들어오면 십이지장 점막이 <b>세크레틴</b>을 분비하고, 세크레틴은 혈액을 타고 췌장 <b>관세포</b>에 작용해 <b>NaHCO₃</b>가 풍부한 알칼리 용액 분비를 늘려 산을 중화한다. 십이지장에 <b>지방</b>(과 단백질 산물)이 오면 <b>CCK</b>가 분비되어 췌장 <b>선방세포</b>의 소화효소 분비를 늘린다(담낭 수축도 일으킴). 두 경우 모두 자극을 없애는 음성 되먹임이다. 지방을 분해하는 효소는 사실상 <b>췌장 라이페이스</b>뿐이다. 간에서 만들어져 담낭에 저장되었다가 분비된 <b>담즙염</b>은 효소가 아니라 양친매성 <b>계면활성제</b>로, 큰 지방 방울을 작은 방울로 <b>유화</b>해 라이페이스가 작용할 표면적을 넓힌다. 라이페이스가 중성지방을 <b>모노글리세라이드와 지방산</b>으로 분해하면, 담즙염은 레시틴·콜레스테롤과 함께 <b>미셀</b>을 만들어 이 산물을 흡수 표면까지 운반한다. 쓰인 담즙염은 회장에서 재흡수되어 <b>장간 순환</b>으로 다시 쓰인다.',
           K('산 → 세크레틴 → 관세포 NaHCO₃', '지방 → CCK → 선방세포 효소', '라이페이스 = 유일한 지방 분해 효소', '담즙염 = 유화 · 미셀 · 장간 순환'), stars=3),
        ES('Compare the absorption of carbohydrates and proteins with that of fats in the small intestine, including the transport mechanisms and the routes by which they reach the general circulation.', '소장에서 탄수화물·단백질의 흡수와 지방의 흡수를 수송 기전과 체순환에 이르는 경로를 포함해 비교하시오.',
           '탄수화물은 침·췌장 아밀레이스와 미세융모의 <b>이당류분해효소</b>로 단당류까지, 단백질은 펩신·췌장 효소와 <b>아미노펩티데이스</b>로 아미노산(과 작은 펩타이드)까지 소화된다. 포도당·갈락토스와 아미노산은 기저외측 <b>Na⁺–K⁺ 펌프</b>가 세포 안 Na⁺ 농도를 낮춰 만든 기울기를 이용해 Na⁺와 함께 들어오는 <b>2차 능동수송</b>으로 흡수되고(과당은 GLUT5 촉진 확산), 기저외측 수송체로 <b>모세혈관</b>에 들어가 <b>간문맥</b>을 거쳐 <b>간</b>에서 처리된 뒤 체순환으로 간다. 지방은 담즙염의 유화와 췌장 라이페이스로 모노글리세라이드·지방산이 되고, <b>미셀</b>에 실려 흡수 표면에 온 뒤 지용성이라 막을 <b>수동 확산</b>으로 통과한다. 세포 안 소포체에서 다시 중성지방이 되어 지단백질로 싸인 <b>암죽미립</b>이 되는데, 너무 커서 혈관 모세혈관 대신 틈이 느슨한 <b>암죽관(림프관)</b>으로 들어가 림프를 거쳐 <b>대정맥</b>에서 혈액에 합류한다. 지용성 비타민 A·D·E·K도 이 지방 경로를 따른다.',
           K('탄단: 막효소 → 2차 능동(Na⁺) → 모세혈관 → 간문맥', '지방: 유화 → 라이페이스 → 미셀 → 수동 확산 → 암죽미립 → 암죽관', '지용성 비타민 = 지방 경로'), stars=3), cols=2)

    memo([('🔁 일반·조절', '운동·분비·소화·흡수 · 농도 조절 X<br>내강 = 몸의 외부 → 외분비<br>4층: 점막 · 점막하 · 근육(환·종) · 장막<br>카할 세포 · ENS(ACh 수축, NO·VIP 이완)<br>부교감 ↑ · 교감 ↓'),
          ('👄 입·삼킴·위', '입: 아밀레이스만, 흡수 X<br>침 반사: 단순 = 연수, 조건 = 대뇌피질<br>삼킴 = 실무율(인두기 기도 보호 · 식도기 연동)<br>벽세포 HCl · 주세포 펩시노겐 · G세포 가스트린<br>혼합 = 역추진 · 비우기 = 십이지장이 조절'),
          ('🧪 췌장·간', '선방 = 효소(CCK) · 관 = NaHCO₃(세크레틴)<br>지방 분해 = <b>췌장 라이페이스뿐</b><br>간 = 대사, 간문맥 → 간 먼저<br>담즙염 = 효소 아님 · 유화 · 미셀<br>장간 순환 · 담낭 = 저장 · UDCA'),
          ('🌿 소장·대장', '분절운동 · 소장 분비 = 효소 X<br>막효소: 엔테로펩티데이스 · 이당류분해 · 아미노펩티데이스<br>탄단 = 2차 능동 → 혈액(간문맥)<br>지방 = 암죽미립 → <b>림프</b><br>대장 = 물·염 · 미생물총 vs 마이크로바이옴')],
         '<ol><li>담즙염은 <b>효소가 아니다</b> — 지방 분해는 췌장 라이페이스</li><li>세크레틴 = <b>산 → NaHCO₃(관세포)</b> / CCK = <b>지방 → 효소(선방세포)</b></li><li>지방은 <b>림프</b>, 탄수화물·단백질은 <b>혈액(간문맥)</b></li></ol>',
         ['소화계는 영양소 농도를 조절하지 않고 들어온 것을 거의 다 흡수하며, 흡수된 영양소는 간문맥을 통해 먼저 간에서 처리된다.',
          '십이지장의 산은 세크레틴을 통해 췌장의 NaHCO₃ 분비를, 지방은 CCK를 통해 췌장 효소 분비를 늘린다.',
          '탄수화물과 단백질은 2차 능동수송으로 흡수되어 혈액으로, 지방은 암죽미립으로 포장되어 림프로 들어간다.'])
