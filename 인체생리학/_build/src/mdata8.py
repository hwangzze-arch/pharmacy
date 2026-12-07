# 기말 통합모의고사(8·9·10·11·13·14·16장) 48문항 데이터
# 실제 시험 형식: T/F · 2개 고르기(긴 문장) · 그림 각주 · 단어 박스 빈칸 · 서술형 2
# kind: tf(1점) mc2(2.5점) fig(3점) box(3점) es(5.5점) — 총 100점
Q = []
def tf(ch, en, ko, ans, why, keys=()):
    Q.append(dict(kind='tf', ch=ch, pts=1, en=en, ko=ko, ans=ans, why=why, keys=keys))
def mc(ch, en, ko, choices, ans, why, keys=()):
    Q.append(dict(kind='mc2', ch=ch, pts=2.5, en=en, ko=ko, choices=choices, ans=ans, why=why, keys=keys))
def fig(ch, img, en, ko, labels, why, keys=(), h='92mm'):
    Q.append(dict(kind='fig', ch=ch, pts=3, en=en, ko=ko, img=img, labels=labels, ans=' · '.join(f'{a} {b}' for a, b in labels), why=why, keys=keys, h=h))
def box(ch, en, ko, words, text, ans, why, keys=()):
    Q.append(dict(kind='box', ch=ch, pts=3, en=en, ko=ko, words=words, text=text, blanks=ans, ans=' · '.join(f'({i + 1}) {a}' for i, a in enumerate(ans)), why=why, keys=keys))
def es(ch, en, ko, model, keys, why=()):
    Q.append(dict(kind='es', ch=ch, pts=5.5, en=en, ko=ko, ans=model, why=why, keys=keys))

# ---------- PART I. True / False (1–20) ----------
tf('8', 'During contraction of a skeletal muscle fiber, the thick and thin filaments themselves do not shorten; instead, the I bands and H zones become narrower while the width of the A band remains unchanged.',
   '골격근 섬유가 수축할 때 굵은·가는 필라멘트 자체는 짧아지지 않고, I대와 H대가 좁아지며 A대의 폭은 변하지 않는다.', 'T',
   ['✔ 활주 필라멘트 기전: 필라멘트 길이 불변, 겹침만 증가 → <b>A대 그대로, I대·H대 ↓</b> (10/29 강조)'], ['A대 불변', 'I대·H대 ↓'])
tf('8', 'In skeletal muscle, Ca²⁺ released from the sarcoplasmic reticulum binds directly to tropomyosin, which then rolls away from the myosin-binding sites on actin.',
   '골격근에서 근소포체에서 방출된 Ca²⁺는 트로포마이오신에 직접 결합하고, 그러면 트로포마이오신이 액틴의 마이오신 결합 부위에서 비켜난다.', 'F',
   ['✗ Ca²⁺는 <b>트로포닌</b>에 결합 → 트로포닌이 모양을 바꿔 트로포마이오신을 끌어당김 (마무리 퀴즈 "Ca²⁺가 붙는 곳")'], ['Ca²⁺ → 트로포닌'])
tf('8', 'Rigor mortis develops after death because, without fresh ATP, the myosin cross-bridges remain attached to actin and cannot detach.',
   '사후경직은 새 ATP가 없어서 마이오신 교차다리가 액틴에 붙은 채 떨어지지 못하기 때문에 생긴다.', 'T',
   ['✔ 교차다리가 떨어지려면 <b>새 ATP</b>가 결합해야 함 → ATP 고갈 = 사후경직'], ['분리 = ATP'])
tf('9', 'The AV node has the fastest rate of spontaneous depolarization of all autorhythmic cells and therefore normally serves as the pacemaker of the heart.',
   '방실결절은 모든 자동능 세포 중 자발적 탈분극 속도가 가장 빨라 정상적으로 심장의 박동조율기 역할을 한다.', 'F',
   ['✗ 가장 빠른 것은 <b>동방결절(SA node)</b> → 정상 박동조율기 (강의 끝 문제). 방실결절은 느리고 <b>방실 지연</b>을 만든다.'], ['SA결절 = 박동조율기'])
tf('9', 'Because cardiac muscle has a long refractory period, it cannot be tetanized even when it is stimulated at a high frequency.',
   '심장근은 불응기가 길어서 높은 빈도로 자극해도 강축이 일어나지 않는다.', 'T',
   ['✔ 긴 불응기 → 다음 수축 전에 이완 → 강축 없음 → 펌프 기능 보장'], ['긴 불응기', '강축 X'])
tf('9', 'The AV nodal delay ensures that the atria finish contracting and empty their blood into the ventricles before ventricular excitation begins.',
   '방실결절 지연은 심실이 흥분하기 전에 심방이 수축을 마치고 혈액을 심실로 비우도록 보장한다.', 'T',
   ['✔ 방실결절은 전도가 느려 <b>약 0.1초 지연</b> → 심방 수축 완료 후 심실 수축'], ['방실 지연'])
tf('10', 'Because resistance is inversely proportional to the fourth power of the vessel radius, a small change in arteriolar radius produces a large change in resistance and blood flow.',
   '저항은 혈관 반지름의 네제곱에 반비례하므로, 세동맥 반지름이 조금만 변해도 저항과 혈류가 크게 변한다.', 'T',
   ['✔ R ∝ ηL/r⁴ — 반지름이 저항 조절의 주인공(점성은 느리고 길이는 고정, 11/12 강조)'], ['R ∝ 1/r⁴'])
tf('10', 'Arterioles are richly supplied with parasympathetic nerve fibers, and increased parasympathetic activity is the main cause of arteriolar vasodilation.',
   '세동맥에는 부교감신경 섬유가 풍부하며, 부교감 활동 증가가 세동맥 확장의 주된 원인이다.', 'F',
   ['✗ 세동맥에는 <b>부교감 없음</b> — 확장은 <b>교감 ↓</b> 또는 국소 요인(NO 등) (11/12 강조)'], ['세동맥 = 교감만'])
tf('10', 'The velocity of blood flow is slowest in the capillaries because the capillaries have the greatest total cross-sectional area in the circulatory system.',
   '모세혈관은 순환계에서 총 단면적이 가장 크기 때문에 혈류 속도가 가장 느리다.', 'T',
   ['✔ 유량(mL/min)은 어디서나 같고 <b>유속</b>만 총 단면적에 반비례 → 모세혈관에서 가장 느림 → 교환 시간 확보'], ['유량 같음', '유속 ∝ 1/단면적'])
tf('11', 'Mature erythrocytes lack a nucleus and mitochondria, so they produce ATP only by glycolysis and cannot synthesize new proteins.',
   '성숙한 적혈구는 핵과 미토콘드리아가 없어서 해당과정으로만 ATP를 만들고 새 단백질을 합성할 수 없다.', 'T',
   ['✔ "RBC의 대사가 좀 중요" — 핵·DNA·RNA ✗, 단백질 합성 ✗, <b>해당과정</b>만 (11/16 강조)'], ['해당과정만'])
tf('11', 'Erythropoietin is secreted mainly by the liver when O₂ delivery falls, whereas thrombopoietin is secreted mainly by the kidneys.',
   '에리스로포이에틴은 O₂ 공급이 줄면 주로 간에서 분비되고, 트롬보포이에틴은 주로 콩팥에서 분비된다.', 'F',
   ['✗ 반대 — <b>EPO = 콩팥</b>, <b>TPO = 간</b> (11/16 강조)'], ['EPO = 콩팥', 'TPO = 간'])
tf('11', 'Plasmin converts fibrinogen into fibrin, which forms the meshwork that reinforces the platelet plug during coagulation.',
   '플라스민은 피브리노겐을 피브린으로 바꾸고, 피브린은 응고 과정에서 혈소판 마개를 강화하는 그물을 만든다.', 'F',
   ['✗ 피브리노겐 → 피브린은 <b>트롬빈</b>. 플라스민은 반대로 피브린을 <b>녹이는</b> 효소(섬유소 용해)'], ['트롬빈', '플라스민 = 용해'])
tf('13', 'During quiet expiration, the external intercostal muscles contract and the diaphragm relaxes and moves downward into the abdominal cavity.',
   '조용한 날숨 때 외늑간근이 수축하고 횡격막은 이완하며 복강 쪽으로 내려간다.', 'F',
   ['✗ 조용한 날숨은 <b>수동</b> — 들숨근(횡격막·외늑간근)이 이완하고 횡격막은 <b>위로</b> 돔 모양 복귀. 외늑간근 = 들숨근 (11/19 "구분해야 됩니다")'], ['외늑간근 = 들숨', '조용한 날숨 = 수동'])
tf('13', 'Air flows into the lungs during inspiration because the intra-alveolar pressure falls below atmospheric pressure as the thoracic cavity expands.',
   '들숨 때 흉강이 커지면서 폐포 내압이 대기압보다 낮아지기 때문에 공기가 폐로 들어온다.', 'T',
   ['✔ "기압 차가 중요" — 폐포 내압 < 대기압 → 공기 유입 (보일의 법칙)'], ['폐포 내압 < 대기압'])
tf('13', 'Among the peripheral chemoreceptors, the aortic bodies rather than the carotid bodies play the major role in detecting a fall in arterial P<sub>O₂</sub>.',
   '말초 화학수용기 중 동맥혈 P<sub>O₂</sub> 감소를 감지하는 데 주된 역할을 하는 것은 경동맥체가 아니라 대동맥체이다.', 'F',
   ['✗ 교수님 교과서 정정: <b>경동맥체</b>가 가장 중요(O₂도 주로 경동맥체) (11/23)'], ['경동맥체'])
tf('14', 'About 20% of the plasma that enters the glomerulus is filtered into Bowman\'s capsule, and the remaining 80% leaves through the efferent arteriole into the peritubular capillaries.',
   '사구체로 들어온 혈장의 약 20%가 보먼주머니로 여과되고, 나머지 80%는 원심성 세동맥을 거쳐 세뇨관 주위 모세혈관으로 나간다.', 'T',
   ['✔ 여과 분율 ≈ 20% — 나머지 80%는 원심성 세동맥 → 세뇨관 주위 모세혈관(재흡수·분비의 장소)'], ['여과 20%'])
tf('14', 'Angiotensin II and aldosterone both decrease Na⁺ reabsorption by the kidneys, thereby reducing ECF volume and arterial blood pressure.',
   '안지오텐신 II와 알도스테론은 둘 다 콩팥의 Na⁺ 재흡수를 줄여 세포외액량과 동맥혈압을 낮춘다.', 'F',
   ['✗ 둘 다 Na⁺ 재흡수 <b>↑</b> → 물이 따라감 → 혈량·혈압 <b>↑</b> ("알도스테론과 안지오텐신 II 기능을 잘 알아두시고")'], ['RAAS = 혈압 ↑'])
tf('14', 'In the presence of vasopressin, aquaporins are inserted into the luminal membranes of the distal and collecting tubule cells, allowing water to be reabsorbed and a concentrated urine to be produced.',
   '바소프레신이 있으면 원위세뇨관·집합관 세포의 내강 쪽 막에 아쿠아포린이 삽입되어 물이 재흡수되고 진한 소변이 만들어진다.', 'T',
   ['✔ 바소프레신 → (기저외측 V₂ 수용체) → cAMP → <b>내강 막에 아쿠아포린</b> 삽입 → 물 재흡수'], ['바소프레신 → 아쿠아포린'])
tf('16', 'Pepsinogen and trypsinogen are secreted in inactive forms so that the cells that produce them are not digested by their own enzymes.',
   '펩시노겐과 트립시노겐은 비활성형으로 분비되므로, 그것을 만드는 세포가 자기 효소에 소화되지 않는다.', 'T',
   ['✔ 비활성 전구체로 분비 → 내강에서만 활성화(HCl, 엔테로펩티데이스) → <b>자가소화 방지</b>'], ['비활성형 = 자가소화 방지'])
tf('16', 'Secretin is released from the gastric mucosa in response to protein in the stomach and stimulates the parietal cells to secrete HCl.',
   '세크레틴은 위 속 단백질에 반응해 위 점막에서 분비되며, 벽세포의 HCl 분비를 자극한다.', 'F',
   ['✗ 세크레틴 = <b>십이지장</b>의 <b>산</b>에 반응 → 췌장 <b>관세포 NaHCO₃ ↑</b> (12/7 정리문제 ①). 벽세포 HCl을 자극하는 것은 <b>가스트린</b>'], ['세크레틴 = 산 → NaHCO₃'])

# ---------- PART II. 객관식 2개 고르기 (21–38) ----------
mc('8', 'Which TWO of the following statements about motor units and the gradation of skeletal muscle tension are correct? (Choose two.)',
   '운동단위와 골격근 장력의 단계적 조절에 대해 옳은 것 두 개는?',
   [('Fast-glycolytic fibers contain abundant myoglobin and many mitochondria, which makes them highly resistant to fatigue during prolonged activity.', ''),
    ('The tension of a whole muscle can be increased both by recruiting more motor units and by stimulating each fiber more frequently so that twitches summate.', ''),
    ('A single motor unit consists of one muscle fiber that is innervated by several motor neurons at the same time.', ''),
    ('Muscles that perform fine, delicate movements, such as the external eye muscles, have small motor units with only a few muscle fibers per motor neuron.', ''),
    ('Maximal tension develops when the muscle is stretched far beyond its optimal length, so that the thick and thin filaments no longer overlap.', '')],
   '②, ④', ['① ✗ 빠른-해당 섬유는 마이오글로빈·미토콘드리아가 <b>적고 빨리 피로</b> — 설명은 느린-산화 섬유', '② ✔ 장력 ↑ = <b>운동단위 동원</b> + <b>자극 빈도 ↑(가중·강축)</b>',
    '③ ✗ 운동단위 = <b>운동뉴런 1개 + 그것이 지배하는 모든 근섬유</b>', '④ ✔ 정밀한 움직임 = 작은 운동단위', '⑤ ✗ 최대 장력은 <b>최적 길이</b>(겹침 최대)에서 — 너무 늘리면 겹침이 없어 장력 ↓'], ['동원', '가중', '최적 길이'])
mc('8', 'Which TWO of the following statements about excitation–contraction coupling and relaxation in skeletal muscle are correct? (Choose two.)',
   '골격근의 흥분-수축 연결과 이완에 대해 옳은 것 두 개는?',
   [('An action potential that spreads down the transverse (T) tubules triggers the release of Ca²⁺ from the lateral sacs of the sarcoplasmic reticulum.', ''),
    ('In skeletal muscle, Ca²⁺ binds to the myosin heads, which directly activates their ATPase activity and initiates the power stroke.', ''),
    ('Relaxation is a completely passive process that requires no ATP, because Ca²⁺ simply diffuses back into the sarcoplasmic reticulum.', ''),
    ('During the power stroke, the thin filaments of each sarcomere are pulled outward, away from the M line, so that the sarcomere lengthens.', ''),
    ('A fresh ATP molecule must bind to the myosin head before the cross-bridge can detach from actin and the cycle can be repeated.', '')],
   '①, ⑤', ['① ✔ T세관의 AP → 근소포체 <b>바깥주머니</b>에서 Ca²⁺ 방출', '② ✗ Ca²⁺는 <b>트로포닌</b>에 결합', '③ ✗ 이완에도 ATP 필요 — <b>SERCA(Ca²⁺-ATPase)</b>가 Ca²⁺를 다시 펌프 (10/29 강조)',
    '④ ✗ 가는 필라멘트는 <b>M선(중심) 쪽</b>으로 당겨짐 → 근절 짧아짐', '⑤ ✔ 분리 = 새 ATP 결합'], ['T세관', 'SERCA', '새 ATP = 분리'])
mc('8', 'Which TWO of the following statements comparing smooth, cardiac and skeletal muscle are correct? (Choose two.)',
   '평활근·심장근·골격근의 비교로 옳은 것 두 개는?',
   [('Smooth muscle cells contain sarcomeres arranged in the same regular pattern as skeletal muscle, which gives smooth muscle its striated appearance.', ''),
    ('In smooth muscle, Ca²⁺ binds to troponin on the thin filaments in exactly the same way as in skeletal muscle.', ''),
    ('In smooth muscle, Ca²⁺ binds to calmodulin, and the Ca²⁺–calmodulin complex activates myosin light-chain kinase, which phosphorylates myosin so that it can bind actin.', ''),
    ('Single-unit smooth muscle cells are electrically linked by gap junctions, so a group of cells becomes excited and contracts as a functional syncytium.', ''),
    ('Like skeletal muscle, cardiac muscle contracts only when it is stimulated by a motor neuron at a neuromuscular junction.', '')],
   '③, ④', ['① ✗ 평활근은 근절이 <b>없어</b> 가로무늬 없음(조밀체)', '② ✗ 평활근엔 트로포닌 없음 → <b>칼모듈린</b>', '③ ✔ Ca²⁺–칼모듈린 → MLCK → 마이오신 인산화',
    '④ ✔ 단일단위 평활근 = 간극연접 → 기능적 합포체', '⑤ ✗ 심장근은 <b>신경 없이</b> 스스로 수축(자동능) — 신경은 속도·강도만 조절'], ['칼모듈린 → MLCK', '간극연접'])
mc('9', 'Which TWO of the following statements about the electrical activity of the heart are correct? (Choose two.)',
   '심장의 전기적 활동에 대해 옳은 것 두 개는?',
   [('The prolonged plateau phase of the contractile cardiac action potential is maintained mainly by the opening of slow L-type Ca²⁺ channels while K⁺ permeability is reduced.', ''),
    ('On the ECG, the P wave represents ventricular repolarization, whereas the T wave represents atrial depolarization.', ''),
    ('Acetylcholine released by parasympathetic fibers increases the heart rate by speeding up the pacemaker potential of the SA node.', ''),
    ('Autorhythmic cells have no stable resting potential; instead their membrane potential slowly drifts toward threshold (the pacemaker potential) because of changing ion movements across the membrane.', ''),
    ('Because cardiac muscle cells are connected only by desmosomes, each cell must be stimulated individually by its own nerve fiber.', '')],
   '①, ④', ['① ✔ 플라토 = <b>L형 Ca²⁺ 유입</b> + K⁺ 투과성 ↓', '② ✗ 반대 — P파 = <b>심방 탈분극</b>, QRS = 심실 탈분극, T파 = <b>심실 재분극</b>',
    '③ ✗ ACh(부교감) → 박동조율 전위 <b>느려짐</b> → 심박수 ↓', '④ ✔ 자동능 세포 = 안정 막전위 없음 → 박동조율 전위', '⑤ ✗ 개재판의 <b>간극연접</b>으로 흥분이 퍼짐 — 데스모솜은 기계적 고정'], ['L형 Ca²⁺ 플라토', 'P·QRS·T'])
mc('9', 'Which TWO of the following statements about stroke volume and cardiac output are correct? (Choose two.)',
   '1회 박출량과 심박출량에 대해 옳은 것 두 개는?',
   [('Cardiac output is calculated by multiplying the heart rate by the end-diastolic volume.', ''),
    ('According to the Frank–Starling law of the heart, an increase in venous return stretches the ventricular fibers more, so the heart pumps out a correspondingly larger stroke volume; this is an intrinsic control.', ''),
    ('Sympathetic stimulation increases stroke volume only by raising end-diastolic volume, without changing the contractility of the ventricular muscle.', ''),
    ('The left ventricle normally ejects a much larger volume of blood per beat than the right ventricle because it pumps against a higher pressure.', ''),
    ('When the ventricles contract more forcefully at the same end-diastolic volume, more blood is ejected, so the end-systolic volume decreases and the stroke volume increases.', '')],
   '②, ⑤', ['① ✗ CO = 심박수 × <b>1회 박출량(SV)</b>', '② ✔ 프랭크-스탈링 = <b>내인성</b> 조절', '③ ✗ 교감 = <b>수축력 ↑(외인성)</b> — 같은 EDV에서 더 많이 짜냄',
    '④ ✗ 좌·우심실은 <b>같은 양</b>을 박출 (강의 끝 문제) — 압력만 다름', '⑤ ✔ 수축력 ↑ → ESV ↓ → SV ↑'], ['CO = HR × SV', '내인성 vs 외인성'])
mc('10', 'Which TWO of the following statements about arterial blood pressure and the arterioles are correct? (Choose two.)',
   '동맥혈압과 세동맥에 대해 옳은 것 두 개는?',
   [('Mean arterial pressure is the main driving force for blood flow to the tissues, and it is determined by cardiac output multiplied by total peripheral resistance.', ''),
    ('Blood viscosity and vessel length are the factors most commonly adjusted from moment to moment to regulate resistance in the arterioles.', ''),
    ('Arteriolar vasodilation can result from a decrease in sympathetic activity and from local chemical factors such as nitric oxide released by the endothelial cells.', ''),
    ('Because the arteries have thick, rigid walls with very little elastic tissue, they cannot act as a pressure reservoir during diastole.', ''),
    ('The flow rate of blood (volume per minute) through the capillaries is lower than that through the aorta, because blood moves most slowly in the capillaries.', '')],
   '①, ③', ['① ✔ MAP = CO × TPR (MAP 결정 요인 그림, 11/12 "그림을 주고 해석하라")', '② ✗ 저항 조절은 <b>반지름</b> — 점성은 느리고 길이는 고정', '③ ✔ 교감 ↓ + NO(국소)',
    '④ ✗ 동맥은 <b>탄성</b> 조직이 많아 <b>압력 저장소</b> 역할', '⑤ ✗ 유량은 <b>어디서나 같음</b>, 느린 것은 <b>유속</b>'], ['MAP = CO × TPR', '반지름'])
mc('10', 'Which TWO of the following statements about capillary exchange and venous return are correct? (Choose two.)',
   '모세혈관 교환과 정맥 환류에 대해 옳은 것 두 개는?',
   [('Plasma proteins such as albumin cross the capillary walls freely, so the colloid osmotic pressure is about the same in plasma and interstitial fluid.', ''),
    ('At the arteriolar end of a capillary, the capillary blood pressure exceeds the plasma-colloid osmotic pressure, which favors ultrafiltration of fluid out of the capillary.', ''),
    ('Veins have thicker smooth muscle and lower compliance than arteries, which is why they normally hold only a small fraction of the total blood volume.', ''),
    ('Venous return is enhanced by sympathetic venous vasoconstriction, the skeletal muscle pump, the one-way venous valves and the respiratory pump.', ''),
    ('Edema develops when lymphatic drainage increases and the plasma protein concentration rises.', '')],
   '②, ④', ['① ✗ 알부민 등 혈장 단백질은 거의 <b>못 나감</b> → 혈장 교질 삼투압 유지', '② ✔ 세동맥 쪽: 모세혈관 혈압 > 교질 삼투압 → 초여과',
    '③ ✗ 정맥은 벽이 얇고 순응도 ↑ → <b>혈액 저장소(약 60%)</b>', '④ ✔ 정맥 환류 4요소', '⑤ ✗ 부종 = 림프 배액 <b>↓</b>, 혈장 단백질 <b>↓</b>, 모세혈관 혈압 ↑ 등'], ['초여과', '혈액 저장소', '정맥 환류'])
mc('11', 'Which TWO of the following statements about erythrocytes and their regulation are correct? (Choose two.)',
   '적혈구와 그 조절에 대해 옳은 것 두 개는?',
   [('Hemoglobin can carry only O₂, so all of the CO₂ produced in the tissues must be transported dissolved in the plasma.', ''),
    ('Erythrocytes contain numerous mitochondria, which allow them to use the O₂ they carry to produce large amounts of ATP.', ''),
    ('Carbonic anhydrase inside erythrocytes catalyzes the conversion of CO₂ and H₂O to H⁺ and HCO₃⁻, and the HCO₃⁻ then moves into the plasma in exchange for Cl⁻ (the chloride shift).', ''),
    ('Because erythrocytes keep their nucleus, they can repair themselves and synthesize new enzymes throughout their 120-day life span.', ''),
    ('When O₂ delivery to the kidneys decreases, the kidneys secrete erythropoietin, which stimulates erythropoiesis in the red bone marrow.', '')],
   '③, ⑤', ['① ✗ Hb는 CO₂·H⁺도 운반, CO₂는 대부분 <b>HCO₃⁻</b>로', '② ✗ 미토콘드리아 <b>없음</b> → 운반하는 O₂를 쓰지 않음', '③ ✔ 탄산탈수효소 + 염소 이동 (추가 슬라이드)',
    '④ ✗ 핵이 <b>없어</b> 수리·합성 불가 → 약 120일 후 비장에서 제거', '⑤ ✔ O₂ ↓ → 콩팥 EPO → 골수'], ['탄산탈수효소', '염소 이동', 'EPO = 콩팥'])
mc('11', 'Which TWO of the following statements about plasma proteins, leukocytes and hemostasis are correct? (Choose two.)',
   '혈장 단백질, 백혈구, 지혈에 대해 옳은 것 두 개는?',
   [('Hemostasis involves three major steps: vascular spasm, formation of a platelet plug, and blood coagulation, which reinforces the plug with a fibrin meshwork.', ''),
    ('Platelets are complete cells with nuclei that develop from erythrocyte precursors in the bone marrow.', ''),
    ('Albumin is the plasma protein mainly responsible for producing antibodies against foreign invaders.', ''),
    ('Neutrophils are the most abundant leukocytes in the blood and act as phagocytic specialists that arrive first at sites of bacterial invasion.', ''),
    ('Thrombin inhibits the conversion of fibrinogen to fibrin and therefore prevents excessive clotting.', '')],
   '①, ④', ['① ✔ 지혈 3단계 (11/16: "3단계 + 트롬빈")', '② ✗ 혈소판 = <b>거핵세포의 조각</b>, 핵 없음', '③ ✗ 항체 = <b>감마 글로불린</b>, 알부민 = 교질 삼투압·운반',
    '④ ✔ 호중구 60–70%, 세균 감염에 먼저 도착하는 식세포', '⑤ ✗ 트롬빈이 피브리노겐 → <b>피브린</b>'], ['지혈 3단계', '호중구', '거핵세포'])
mc('13', 'Which TWO of the following statements about respiratory mechanics are correct? (Choose two.)',
   '호흡 역학에 대해 옳은 것 두 개는?',
   [('During quiet breathing, expiration is an active process that requires contraction of the abdominal muscles and the internal intercostal muscles.', ''),
    ('Inspiration begins when contraction of the diaphragm and external intercostal muscles enlarges the thoracic cavity, lowering the intra-alveolar pressure below atmospheric pressure.', ''),
    ('Pulmonary surfactant reduces the surface tension of the fluid lining the alveoli, which increases lung compliance and helps prevent the smaller alveoli from collapsing.', ''),
    ('The intrapleural pressure is normally higher than atmospheric pressure, which is what keeps the lungs pressed against the chest wall.', ''),
    ('Parasympathetic stimulation dilates the bronchioles and therefore decreases airway resistance.', '')],
   '②, ③', ['① ✗ 조용한 날숨 = <b>수동</b>(탄성 반동). 복근·내늑간근은 <b>강제 날숨</b>에만', '② ✔ 주 들숨근 = 횡격막 + 외늑간근', '③ ✔ 계면활성제 → 표면장력 ↓ → 순응도 ↑',
    '④ ✗ 흉막내압은 대기압보다 <b>낮음(음압)</b> → 경벽압이 폐를 펼침', '⑤ ✗ 부교감 = 세기관지 <b>수축</b> → 기도 저항 ↑'], ['들숨 = 능동', '계면활성제', '흉막내압 < 대기압'])
mc('13', 'Which TWO of the following statements about gas exchange and gas transport are correct? (Choose two.)',
   '가스 교환과 운반에 대해 옳은 것 두 개는?',
   [('O₂ and CO₂ move between the alveoli and the blood by passive diffusion down partial pressure gradients; O₂ moves from the alveoli (P<sub>O₂</sub> ≈ 100 mmHg) into pulmonary capillary blood (P<sub>O₂</sub> ≈ 40 mmHg).', ''),
    ('Most of the O₂ in arterial blood is carried dissolved in the plasma, and only a small fraction is bound to hemoglobin.', ''),
    ('In the plateau region of the O₂–Hb dissociation curve, a small fall in alveolar P<sub>O₂</sub> causes a large drop in hemoglobin saturation.', ''),
    ('Increased CO₂, acidity and temperature in active tissues shift the O₂–Hb dissociation curve to the left, so hemoglobin holds O₂ more tightly.', ''),
    ('Most CO₂ is transported in the blood as bicarbonate formed inside the erythrocytes, while smaller fractions are dissolved or bound to hemoglobin.', '')],
   '①, ⑤', ['① ✔ 분압 차에 의한 수동 확산', '② ✗ O₂의 약 <b>98.5%가 Hb</b>에 결합', '③ ✗ 고원부에서는 P<sub>O₂</sub>가 조금 떨어져도 포화도가 <b>거의 유지</b>(안전역)',
    '④ ✗ <b>오른쪽</b> 이동(보어 효과) → O₂를 더 잘 내놓음', '⑤ ✔ CO₂ ≈ 60% HCO₃⁻ · 30% Hb 결합 · 10% 용해'], ['분압 차', '98.5% Hb', '오른쪽 이동'])
mc('13', 'Which TWO of the following statements about the control of respiration are correct? (Choose two.)',
   '호흡 조절에 대해 옳은 것 두 개는?',
   [('The pneumotaxic center in the pons generates the basic rhythm of breathing on its own, and the medulla only fine-tunes it.', ''),
    ('The central chemoreceptors in the medulla respond mainly to changes in arterial P<sub>O₂</sub>.', ''),
    ('Inspiratory neurons of the dorsal respiratory group send impulses to the diaphragm and external intercostal muscles, and the respiratory rhythm is thought to be generated by the pre-Bötzinger complex in the medulla.', ''),
    ('Under normal conditions, an increase in arterial P<sub>CO₂</sub> is the most important stimulus for ventilation, acting mainly through the H⁺ it generates in the brain ECF.', ''),
    ('The peripheral chemoreceptors are stimulated only when arterial P<sub>O₂</sub> rises above its normal value.', '')],
   '③, ④', ['① ✗ 리듬은 <b>연수(pre-Bötzinger)</b>, 다리뇌는 미세 조정', '② ✗ 중추 화학수용기 = 뇌 ECF의 <b>H⁺(CO₂에서 생김)</b>', '③ ✔ DRG = 들숨 뉴런 · pre-Bötzinger = 리듬',
    '④ ✔ 평소 환기의 주 자극 = <b>CO₂ → H⁺</b>', '⑤ ✗ P<sub>O₂</sub>가 <b>60 mmHg 아래로 떨어질 때</b> 자극(주로 경동맥체)'], ['pre-Bötzinger', 'CO₂ → H⁺', '경동맥체'])
mc('14', 'Which TWO of the following statements about glomerular filtration are correct? (Choose two.)',
   '사구체 여과에 대해 옳은 것 두 개는?',
   [('Glomerular capillary blood pressure opposes filtration, whereas the plasma-colloid osmotic pressure favors filtration.', ''),
    ('Glomerular filtration is driven by a net filtration pressure equal to the glomerular capillary blood pressure minus the plasma-colloid osmotic pressure and the Bowman\'s capsule hydrostatic pressure.', ''),
    ('When arterial blood pressure falls, sympathetic stimulation dilates the afferent arterioles, which raises the GFR.', ''),
    ('Plasma proteins and red blood cells are normally filtered freely and are then completely reabsorbed in the proximal tubule.', ''),
    ('Through autoregulation, the afferent arterioles adjust their radius so that the GFR stays relatively constant despite moderate changes in mean arterial pressure.', '')],
   '②, ⑤', ['① ✗ 반대 — 사구체 혈압 = 여과 <b>촉진</b>, 교질 삼투압·보먼주머니 압 = <b>억제</b>', '② ✔ 순 여과압 = 55 − (30 + 15) = 10 mmHg',
    '③ ✗ 교감 = 들세동맥 <b>수축</b> → GFR <b>↓</b>(혈장을 아껴 혈압 유지)', '④ ✗ 혈장 단백질·혈구는 사구체막을 <b>통과하지 못함</b>', '⑤ ✔ 자동조절(근육성·세뇨관사구체 되먹임)'], ['순 여과압', '자동조절'])
mc('14', 'Which TWO of the following statements about the renin–angiotensin–aldosterone system (RAAS) are correct? (Choose two.)',
   '레닌-안지오텐신-알도스테론계(RAAS)에 대해 옳은 것 두 개는?',
   [('Renin is secreted by the liver and converts angiotensin I into angiotensin II as blood passes through the lungs.', ''),
    ('Aldosterone is secreted by the adrenal medulla and promotes K⁺ reabsorption and Na⁺ secretion in the distal parts of the tubule.', ''),
    ('When NaCl, ECF volume or arterial blood pressure falls, the granular cells of the juxtaglomerular apparatus secrete renin, which converts angiotensinogen into angiotensin I.', ''),
    ('Angiotensin II stimulates aldosterone secretion from the adrenal cortex and also causes arteriolar vasoconstriction and thirst, which together raise blood pressure.', ''),
    ('Activation of the RAAS lowers blood pressure by increasing the excretion of Na⁺ and water in the urine.', '')],
   '③, ④', ['① ✗ 레닌 = <b>콩팥(JGA 과립세포)</b>, 안지오텐시노겐 → Ang I. Ang I → II는 폐의 <b>ACE</b>', '② ✗ 알도스테론 = <b>부신 겉질</b>, Na⁺ 재흡수 · K⁺ <b>분비</b>',
    '③ ✔ 레닌 분비 자극과 첫 단계', '④ ✔ "알도스테론과 안지오텐신 II 기능" — 알도스테론 ↑ · 혈관 수축 · 갈증 · 바소프레신', '⑤ ✗ RAAS = Na⁺·물 <b>보존</b> → 혈압 <b>↑</b>'], ['레닌 = JGA', 'ACE = 폐', 'Ang II · 알도스테론'])
mc('14', 'Which TWO of the following statements about the formation of urine of varying concentration are correct? (Choose two.)',
   '농도가 다른 소변의 생성에 대해 옳은 것 두 개는?',
   [('The descending limb of the loop of Henle actively transports NaCl out of the tubule but is impermeable to water.', ''),
    ('The ascending limb actively transports NaCl into the interstitial fluid but is impermeable to water, so the fluid leaving it is hypotonic at about 100 mOsm/L.', ''),
    ('Vasopressin is secreted by the anterior pituitary when the osmolarity of the plasma falls.', ''),
    ('The vasa recta wash away the medullary osmotic gradient, which is why the renal medulla is isotonic to plasma.', ''),
    ('Because of the vertical osmotic gradient in the medullary interstitium, the collecting ducts can produce urine as concentrated as about 1,200 mOsm/L when vasopressin is present.', '')],
   '②, ⑤', ['① ✗ 내림 가지 = <b>물만 통과</b>, NaCl 능동수송은 오름 가지', '② ✔ 오름 가지 = NaCl 펌프 + 물 불투과 → 100 mOsm/L로 희석',
    '③ ✗ 바소프레신 = <b>시상하부</b>에서 만들어 <b>뒤엽</b>에서 분비, 삼투농도 <b>↑</b>일 때', '④ ✗ 곧은혈관은 <b>역류 교환</b>으로 기울기를 <b>보존</b>', '⑤ ✔ 수직 삼투 기울기(300 → 1,200) + 바소프레신'], ['역류 증폭', '100 mOsm/L', '1,200'])
mc('16', 'Which TWO of the following statements about the stomach are correct? (Choose two.)',
   '위에 대해 옳은 것 두 개는?',
   [('Gastrin, secreted by G cells in the antrum, stimulates the parietal cells to secrete HCl.', ''),
    ('The chief cells secrete HCl and intrinsic factor, whereas the parietal cells secrete pepsinogen.', ''),
    ('Antral peristaltic contractions push the chyme against the closed pyloric sphincter so that it is tossed back into the antrum; this retropulsion mixes the contents thoroughly.', ''),
    ('Receptive relaxation of the stomach greatly increases the intragastric pressure as food enters during a meal.', ''),
    ('The rate of gastric emptying increases when fat, acid or hypertonic chyme enters the duodenum.', '')],
   '①, ③', ['① ✔ G세포 → 가스트린 → 벽세포 HCl ↑', '② ✗ 반대 — 벽세포 = HCl·내인자, 주세포 = 펩시노겐', '③ ✔ 혼합 = 역추진',
    '④ ✗ 수용성 이완 → 부피가 늘어도 압력은 <b>거의 그대로</b>', '⑤ ✗ 십이지장의 지방·산·고장성·팽창은 비우기를 <b>늦춤</b>'], ['가스트린', '역추진', '십이지장이 조절'])
mc('16', 'Which TWO of the following statements about the exocrine pancreas and bile are correct? (Choose two.)',
   '췌장 외분비와 담즙에 대해 옳은 것 두 개는?',
   [('Cholecystokinin is released mainly in response to acid in the duodenum and stimulates the pancreatic duct cells to secrete NaHCO₃.', ''),
    ('Bile is synthesized by the gallbladder, so removal of the gallbladder makes fat digestion and absorption impossible.', ''),
    ('Pancreatic amylase is the only digestive enzyme that is capable of digesting fat.', ''),
    ('The pancreatic acinar cells secrete proteolytic enzymes in inactive forms, and trypsinogen is activated in the duodenum by enteropeptidase on the brush border.', ''),
    ('Most bile salts are reabsorbed in the terminal ileum and returned to the liver through the hepatic portal system, a recycling process called the enterohepatic circulation.', '')],
   '④, ⑤', ['① ✗ CCK = <b>지방</b> → <b>선방세포 효소</b>, 산 → 세크레틴 → 관세포 NaHCO₃ (12/7 정리문제 ①)', '② ✗ 담즙은 <b>간</b>이 만들고 담낭은 저장 — 제거해도 큰 문제 없음 (12/7)',
    '③ ✗ 지방 분해 효소는 <b>췌장 라이페이스</b>뿐 (12/3 강조)', '④ ✔ 엔테로펩티데이스 → 트립신', '⑤ ✔ 장간 순환 (12/7 정리문제 ②)'], ['CCK = 지방', '라이페이스', '장간 순환'])
mc('16', 'Which TWO of the following statements about the small and large intestines are correct? (Choose two.)',
   '소장과 대장에 대해 옳은 것 두 개는?',
   [('The products of fat digestion are absorbed by Na⁺-dependent secondary active transport and then enter the blood capillaries of the villi.', ''),
    ('Segmentation consists of ringlike contractions of the circular smooth muscle along the small intestine, which mix the chyme and bring it into contact with the absorptive surface.', ''),
    ('The absorptive surface area of the small intestine is greatly increased by the circular folds, the villi and the microvilli.', ''),
    ('The large intestine secretes most of the digestive enzymes needed to complete carbohydrate digestion.', ''),
    ('Fructose is absorbed by the same Na⁺-coupled SGLT transporter that absorbs glucose.', '')],
   '②, ③', ['① ✗ 지방 = 미셀 → <b>수동 확산</b> → 암죽미립 → <b>암죽관(림프)</b> ("경로가 다르다")', '② ✔ 분절운동', '③ ✔ 돌림주름 → 융모 → 미세융모',
    '④ ✗ 대장은 소화 X, <b>물·전해질</b> 흡수 (12/7 정리문제 ③)', '⑤ ✗ 과당 = <b>GLUT5</b> 촉진 확산'], ['분절운동', '표면적 3단', '지방 → 림프'])

# ---------- PART III. 그림 각주 (39–42) ----------
fig('9', 'm9-08-q', 'The figure shows blood flow through the heart. Identify the structures labeled <b>A</b> to <b>H</b>.',
    '그림은 심장을 지나는 혈류이다. A~H의 이름을 쓰시오.',
    [('A', '폐동맥 반달판막 Pulmonary semilunar valve'), ('B', '우심방 Right atrium'), ('C', '우방실판막(삼첨판) Right AV valve'), ('D', '대동맥 Aorta'),
     ('E', '좌심방 Left atrium'), ('F', '대동맥 반달판막 Aortic semilunar valve'), ('G', '좌방실판막(이첨판·승모판) Left AV valve'), ('H', '사이막 Septum')],
    ['방실판막(C·G) = 심방 → 심실, 반달판막(A·F) = 심실 → 동맥 — 모두 <b>압력 차</b>로 수동으로 열리고 닫힘', '사이막(H) = 산소 많은 피와 적은 피가 섞이지 않게'],
    ['방실판막 · 반달판막', '좌 = 이첨판(승모판)'], h='96mm')
fig('13', 'm13-09-q', 'The figure shows the respiratory airways and alveoli. Identify the structures labeled <b>A</b> to <b>F</b>.',
    '그림은 호흡 기도와 폐포이다. A~F의 이름을 쓰시오.',
    [('A', '인두 Pharynx'), ('B', '후두 Larynx'), ('C', '기관 Trachea'), ('D', '세기관지 Bronchiole'), ('E', '폐포 Alveolus'), ('F', '폐모세혈관 Pulmonary capillaries')],
    ['공기 길: 비강·입 → A 인두 → B 후두 → C 기관(연골 고리) → 기관지 → D 세기관지 → 종말 세기관지 → E 폐포', 'F 폐모세혈관이 폐포를 감싸 확산 거리 최소(0.5 μm) · 세기관지는 연골 없이 평활근 → 지름 조절'],
    ['기도 순서', '폐포 + 폐모세혈관'], h='74mm')
fig('14', 'm14-10-q', 'The figure shows a nephron with its vascular and tubular components. Identify the structures labeled <b>A</b> to <b>H</b>.',
    '그림은 혈관 성분과 세뇨관 성분을 가진 네프론이다. A~H의 이름을 쓰시오.',
    [('A', '근위세뇨관 Proximal tubule'), ('B', '사구체옆장치 Juxtaglomerular apparatus'), ('C', '들세동맥 Afferent arteriole'), ('D', '보먼주머니 Bowman\'s capsule'),
     ('E', '사구체 Glomerulus'), ('F', '원위세뇨관 Distal tubule'), ('G', '집합관 Collecting duct'), ('H', '헨레고리 Loop of Henle')],
    ['혈관 성분: C 들세동맥 → E 사구체 → 날세동맥 → 세뇨관 주위 모세혈관', '세뇨관 성분: D 보먼주머니 → A 근위 → H 헨레고리 → F 원위 → G 집합관', 'B 사구체옆장치 = 혈관 + 세뇨관 복합 성분 → <b>레닌</b> 분비'],
    ['혈관 · 세뇨관 · 복합 성분', 'JGA → 레닌'], h='96mm')
fig('16', 'm16-25-q', 'The figure shows the anatomy of the stomach. Identify the structures labeled <b>A</b> to <b>H</b>.',
    '그림은 위의 구조이다. A~H의 이름을 쓰시오.',
    [('A', '위식도 괄약근 Gastroesophageal sphincter'), ('B', '위바닥 Fundus'), ('C', '위몸통 Body'), ('D', '날문 괄약근 Pyloric sphincter'),
     ('E', '날문안뜰 Antrum'), ('F', '십이지장 Duodenum'), ('G', '산분비 점막 Oxyntic mucosa'), ('H', '날문샘 부위 Pyloric gland area')],
    ['B 위바닥 · C 몸통 · E 날문안뜰, 앞 A 위식도 괄약근(역류 방지) · 뒤 D 날문 괄약근', 'G 산분비 점막(위바닥·몸통) = 벽세포·주세포 → HCl·펩시노겐 / H 날문샘 부위(날문안뜰) = G세포 → 가스트린', '혼합(역추진)은 E 날문안뜰에서'],
    ['위바닥 · 몸통 · 날문안뜰', '산분비 점막 vs 날문샘'], h='92mm')

# ---------- PART IV. 단어 박스 빈칸 (43–46) ----------
box('10', 'Fill in blanks (1)–(9) with the most appropriate words from the box to describe fluid exchange across the capillary wall. Not all words are used.',
    '모세혈관 벽을 사이에 둔 체액 교환을 설명하도록 상자에서 알맞은 단어를 골라 빈칸 (1)~(9)를 채우시오. 쓰지 않는 단어도 있다.',
    ['arteriolar', 'venular', 'capillary blood pressure', 'plasma-colloid osmotic pressure', 'ultrafiltration', 'reabsorption', 'lymphatic', 'albumin', 'edema', 'diffusion', 'hemoglobin', 'venous valves'],
    'At the <u>(1)</u> end of a capillary, the <u>(2)</u> exceeds the <u>(3)</u>, so protein-free fluid is pushed out of the capillary by <u>(4)</u>. As blood moves toward the <u>(5)</u> end, the capillary blood pressure falls below the inward pressure, and <u>(6)</u> of fluid occurs. The small excess of filtered fluid is returned to the blood by the <u>(7)</u> system. If the concentration of plasma proteins such as <u>(8)</u> decreases, too much fluid remains in the interstitial space, producing <u>(9)</u>.',
    ['arteriolar', 'capillary blood pressure', 'plasma-colloid osmotic pressure', 'ultrafiltration', 'venular', 'reabsorption', 'lymphatic', 'albumin', 'edema'],
    ['함정: diffusion(O₂·CO₂ 같은 용질 교환), hemoglobin, venous valves는 안 씀', '나가게 하는 힘 = 모세혈관 혈압 · 들어오게 하는 힘 = 혈장 교질 삼투압(알부민)', '여과가 재흡수보다 약간 많음 → 나머지는 림프'],
    ['초여과 vs 재흡수', '알부민 ↓ → 부종'])
box('13', 'Fill in blanks (1)–(8) with the most appropriate words from the box to describe the mechanics of breathing. Not all words are used.',
    '호흡 역학을 설명하도록 상자에서 알맞은 단어를 골라 빈칸 (1)~(8)을 채우시오. 쓰지 않는 단어도 있다.',
    ['diaphragm', 'external intercostal', 'internal intercostal', 'abdominal', 'thoracic cavity', 'intra-alveolar', 'atmospheric', 'elastic recoil', 'intrapleural', 'surfactant', 'pneumothorax', 'trachea'],
    'Inspiration begins when the dome-shaped <u>(1)</u> contracts and flattens and the <u>(2)</u> muscles lift the ribs outward, enlarging the <u>(3)</u>. As the lungs expand, the <u>(4)</u> pressure falls below <u>(5)</u> pressure, and air flows into the lungs. Quiet expiration is passive: the inspiratory muscles relax, and the <u>(6)</u> of the stretched lungs returns them to their preinspiratory size. During forceful expiration, contraction of the <u>(7)</u> muscles pushes the diaphragm upward, and the <u>(8)</u> muscles pull the ribs downward and inward.',
    ['diaphragm', 'external intercostal', 'thoracic cavity', 'intra-alveolar', 'atmospheric', 'elastic recoil', 'abdominal', 'internal intercostal'],
    ['외늑간근 = 들숨, 내늑간근 = 날숨 — "구분해야 됩니다" (11/19)', '함정: intrapleural(늘 대기압보다 낮은 압력), surfactant, pneumothorax, trachea는 안 씀'],
    ['주 들숨근 = 횡격막 + 외늑간근', '주 날숨근 = 복근 + 내늑간근'])
box('14', 'Fill in blanks (1)–(9) with the most appropriate words or numbers from the box to describe how the kidneys produce concentrated urine. Not all words are used.',
    '콩팥이 진한 소변을 만드는 과정을 설명하도록 상자에서 알맞은 단어나 숫자를 골라 빈칸 (1)~(9)를 채우시오. 쓰지 않는 단어도 있다.',
    ['descending limb', 'ascending limb', 'NaCl', 'urea', '100', '300', '1,200', 'vasopressin', 'aldosterone', 'posterior pituitary', 'aquaporins', 'vasa recta'],
    'The <u>(1)</u> of the loop of Henle is highly permeable to water, whereas the <u>(2)</u> actively transports <u>(3)</u> out of the tubule but is impermeable to water. As a result, the fluid entering the distal tubule is hypotonic, at about <u>(4)</u> mOsm/L. When <u>(5)</u> is released from the <u>(6)</u>, <u>(7)</u> are inserted into the luminal membranes of the distal and collecting tubule cells, and water is reabsorbed until the urine becomes as concentrated as <u>(8)</u> mOsm/L. The <u>(9)</u> preserve the medullary osmotic gradient by countercurrent exchange.',
    ['descending limb', 'ascending limb', 'NaCl', '100', 'vasopressin', 'posterior pituitary', 'aquaporins', '1,200', 'vasa recta'],
    ['역류 증폭: 내림 가지(물) ↔ 오름 가지(NaCl) → 수질 300 → 1,200 수직 기울기', '함정: urea, 300(혈장·피질 농도), aldosterone(Na⁺ 재흡수)은 안 씀'],
    ['오름 가지 = 희석(100)', '바소프레신 → 아쿠아포린', '곧은혈관 = 역류 교환'])
box('16', 'Fill in blanks (1)–(8) with the most appropriate words from the box to describe the digestion and absorption of fat. Not all words are used.',
    '지방의 소화와 흡수를 설명하도록 상자에서 알맞은 단어를 골라 빈칸 (1)~(8)을 채우시오. 쓰지 않는 단어도 있다.',
    ['bile salts', 'emulsification', 'pancreatic lipase', 'monoglycerides', 'micelles', 'passive diffusion', 'chylomicrons', 'lacteals', 'hepatic portal vein', 'SGLT', 'amylase', 'secondary active transport'],
    'Large fat droplets are broken up into a lipid emulsion by <u>(1)</u> through the process of <u>(2)</u>. <u>(3)</u>, essentially the only enzyme that digests fat, then hydrolyzes triglycerides into <u>(4)</u> and free fatty acids. These products are carried to the luminal surface of the epithelial cells inside water-soluble <u>(5)</u> and cross the membrane by <u>(6)</u> because they are lipid soluble. Inside the cells they are resynthesized into triglycerides and packaged into <u>(7)</u>, which are too large to enter blood capillaries and therefore enter the <u>(8)</u> of the lymphatic system.',
    ['bile salts', 'emulsification', 'pancreatic lipase', 'monoglycerides', 'micelles', 'passive diffusion', 'chylomicrons', 'lacteals'],
    ['담즙염은 <b>효소가 아님</b>(유화·미셀) — 지방 분해 효소는 췌장 라이페이스뿐 (12/7 정리문제 ②)', '함정: hepatic portal vein·SGLT·secondary active transport·amylase = 탄수화물·단백질 경로 ("경로가 다르다")'],
    ['유화 → 라이페이스 → 미셀 → 수동 확산 → 암죽미립 → 암죽관'])

# ---------- PART V. 서술형 (47–48) ----------
es('10·14', 'A person loses a large volume of blood and the mean arterial pressure falls. Using the relationship MAP = cardiac output × total peripheral resistance, explain how the autonomic nervous system adjusts the heart, the arterioles and the veins to restore blood pressure, and describe how the kidneys contribute through the renin–angiotensin–aldosterone system and vasopressin.',
   '많은 양의 피를 잃어 평균 동맥압이 떨어졌다. MAP = 심박출량 × 총말초저항 관계를 이용해, 자율신경계가 심장·세동맥·정맥을 어떻게 조절해 혈압을 회복시키는지 설명하고, 콩팥이 레닌-안지오텐신-알도스테론계와 바소프레신으로 어떻게 기여하는지 서술하시오.',
   'MAP가 떨어지면 <b>교감신경</b> 활동은 늘고 부교감은 줄어든다. 심장에서는 동방결절의 박동조율 전위가 빨라져 <b>심박수 ↑</b>, 심실근의 <b>수축력 ↑</b>으로 같은 EDV에서 더 많이 짜내 <b>1회 박출량 ↑</b> → <b>심박출량 ↑</b>. 세동맥은 교감(α₁)에 의해 <b>수축</b>해 반지름이 줄고(R ∝ 1/r⁴) <b>총말초저항 ↑</b>. 정맥도 수축해 저장된 혈액을 심장으로 보내 <b>정맥 환류 ↑</b> → 프랭크-스탈링에 의해 1회 박출량 ↑. 결과적으로 CO와 TPR이 모두 올라 MAP가 회복된다. 콩팥에서는 혈압·NaCl·ECF량 감소와 교감 자극으로 사구체옆장치의 과립세포가 <b>레닌</b>을 분비하고, 레닌은 간에서 온 안지오텐시노겐을 <b>안지오텐신 I</b>로, 폐의 <b>ACE</b>가 이를 <b>안지오텐신 II</b>로 바꾼다. 안지오텐신 II는 세동맥을 수축시키고 갈증과 바소프레신 분비를 자극하며, 부신 겉질에서 <b>알도스테론</b>을 분비시켜 원위·집합관의 <b>Na⁺ 재흡수</b>를 늘린다. 물이 Na⁺를 따라가 <b>ECF·혈장량이 늘고</b>, 시상하부에서 만들어져 뒤엽에서 분비된 <b>바소프레신</b>은 아쿠아포린을 삽입해 물 재흡수를 늘리고 혈관도 수축시킨다. 또 교감에 의한 들세동맥 수축으로 GFR이 줄어 소변으로 잃는 체액이 줄어든다. 이렇게 단기(신경)와 장기(호르몬·콩팥) 조절이 함께 혈압을 회복시킨다.',
   ['교감 ↑ → HR ↑ · 수축력 ↑ → CO ↑', '세동맥 수축 → TPR ↑', '정맥 수축 → 정맥 환류 ↑', '레닌 → Ang I → (ACE) → Ang II', 'Ang II → 알도스테론 → Na⁺ 재흡수 ↑', '바소프레신 → 물 재흡수'],
   ['채점: 🔑 핵심어 6개 × 약 0.9점', '"알도스테론과 안지오텐신 II 기능을 잘 알아두시고"(11/26) — 둘의 역할을 반드시 따로 쓸 것'])
es('8·9·11·13', 'Trace the path of an O₂ molecule from the atmosphere to the mitochondria of a contracting skeletal muscle fiber, and then trace the CO₂ produced there back to the alveoli. Include the pressure gradients that move air, the role of hemoglobin and erythrocytes, how the heart and blood vessels deliver the blood, and how the muscle fiber uses O₂ to produce ATP.',
   'O₂ 분자가 대기에서 수축하는 골격근 섬유의 미토콘드리아까지 가는 길을 따라가고, 거기서 만들어진 CO₂가 폐포로 돌아오는 길을 서술하시오. 공기를 움직이는 압력 차, 헤모글로빈과 적혈구의 역할, 심장과 혈관이 혈액을 전달하는 방법, 근섬유가 O₂로 ATP를 만드는 방법을 포함하시오.',
   '들숨 때 <b>횡격막과 외늑간근</b>이 수축해 흉강이 커지면 <b>폐포 내압이 대기압보다 낮아져</b> 공기가 기도(인두 → 후두 → 기관 → 기관지 → 세기관지)를 따라 <b>폐포</b>로 들어온다. 폐포(P<sub>O₂</sub> 100 mmHg)와 폐모세혈관 혈액(40 mmHg)의 <b>분압 차</b>로 O₂가 얇은 막을 <b>확산</b>해 혈액으로 들어가고, 대부분(약 98.5%)은 <b>적혈구의 헤모글로빈</b>에 결합한다. 산소화된 혈액은 폐정맥 → 좌심방 → 좌심실로 가고, <b>좌심실</b>이 대동맥으로 박출하면(심박출량 = 심박수 × 1회 박출량) 평균 동맥압에 의해 동맥 → 세동맥 → <b>모세혈관</b>으로 흐른다. 운동 중인 근육에서는 국소 대사 산물로 세동맥이 확장해 혈류가 늘어나고, 모세혈관에서는 느린 유속 동안 교환이 일어난다. 활동 근육은 P<sub>O₂</sub>가 낮고 CO₂·산·온도가 높아 해리곡선이 <b>오른쪽</b>으로 이동해 Hb가 O₂를 더 많이 내놓고, O₂는 확산해 근섬유의 <b>마이오글로빈</b>을 거쳐 <b>미토콘드리아</b>에서 <b>산화적 인산화</b>로 ATP를 만든다. 이 ATP는 교차다리 주기와 SERCA 펌프에 쓰인다. 만들어진 <b>CO₂</b>는 혈액으로 확산해 적혈구 안에서 <b>탄산탈수효소</b>에 의해 H⁺ + <b>HCO₃⁻</b>가 되고(대부분의 운반 형태), HCO₃⁻는 Cl⁻와 교환되어 혈장으로 나간다(염소 이동). 일부는 Hb에 결합하거나 녹아서 운반된다. 혈액은 정맥 → 우심방 → 우심실 → 폐동맥을 거쳐 폐모세혈관에 오고, 반응이 거꾸로 일어나 CO₂가 다시 생겨 폐포로 확산하며, 날숨 때 <b>폐의 탄성 반동</b>으로 폐포 내압이 대기압보다 높아져 밖으로 나간다.',
   ['폐포 내압 < 대기압', '분압 차 확산', 'Hb 98.5%', '좌심실 → 동맥 → 모세혈관', '오른쪽 이동', '마이오글로빈 · 산화적 인산화', '탄산탈수효소 → HCO₃⁻', '탄성 반동 날숨'],
   ['채점: 🔑 핵심어 8개 × 약 0.7점', '장을 넘나드는 통합 문제 — 8장(ATP)·9장(펌프)·10장(혈관)·11장(적혈구)·13장(호흡)'])
