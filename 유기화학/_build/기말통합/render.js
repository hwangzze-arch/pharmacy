const { chromium } = require('/opt/node22/lib/node_modules/playwright');
const path = require('path');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1372, height: 873 } });
  await p.goto('file://' + path.join(__dirname, 'index.html')); await p.evaluate(() => document.fonts.ready);
  const rep = await p.evaluate(() => {
    // 정답 칸: 화살표 사이에 낀 구조식 = 중간체 상자
    document.querySelectorAll('.card.a .rx > .mol').forEach(m => { const a = m.previousElementSibling, b = m.nextElementSibling; if (a && b && a.classList.contains('arw') && b.classList.contains('arw')) m.classList.add('mid'); });
    const out = [];
    const fit1 = (pz) => { const mz = pz.querySelector('.mz'); mz.style.zoom = 1; const r = mz.getBoundingClientRect();
      const z = Math.min(2.1, (pz.clientWidth - 6) / r.width, (pz.clientHeight - 4) / r.height); mz.style.zoom = z; return z; };
    // 긴 반응식은 2~3줄로 접어 보고 가장 크게 그려지는 쪽을 고른다
    const fit = (pz) => {
      const mz = pz.querySelector('.mz'); const rxs = [...mz.querySelectorAll(':scope > .rx')];
      mz.style.width = ''; rxs.forEach(r => { r.style.flexWrap = 'nowrap'; r.style.width = ''; });
      let best = fit1(pz), bw = 0;
      if (rxs.length === 1 && rxs[0].querySelectorAll(':scope > .mol, :scope > .arw').length >= 4) {
        mz.style.zoom = 1; const W = mz.getBoundingClientRect().width;
        for (const f of [0.62, 0.45]) {
          rxs[0].style.flexWrap = 'wrap'; rxs[0].style.rowGap = '14px'; rxs[0].style.width = (W * f) + 'px';
          const z = fit1(pz); if (z > best * 1.08) { best = z; bw = f; }
        }
        if (!bw) { rxs[0].style.flexWrap = 'nowrap'; rxs[0].style.width = ''; } else { rxs[0].style.width = (W * bw) + 'px'; }
        best = fit1(pz);
      }
      return best; };
    // 정답 칸을 먼저 맞추고, 문제 칸은 정답 배율의 1.3배를 넘지 않게 (한 페이지 안 구조식 크기 통일)
    const fitAll = (pg) => {
      const za = [...pg.querySelectorAll('.card.a .pz')].map(fit); const cap = za.length ? Math.min(...za) * 1.3 : 9;
      const zq = [...pg.querySelectorAll('.card.q .pz')].map(e => { const z = fit(e); if (z > cap) { e.querySelector('.mz').style.zoom = cap; return cap; } return z; });
      return Math.min(...za, ...zq, 9); };
    document.querySelectorAll('.qpage').forEach((pg, i) => {
      let z = fitAll(pg); let fs = 13.5;
      const ex = pg.querySelector('.ex'); const card = pg.querySelector('.card.a');
      // 풀이 글이 길어 구조식 칸이 너무 작아지면 글씨를 줄임
      while (ex && fs > 11 && (card.scrollHeight > card.clientHeight + 1 || [...card.querySelectorAll('.pz')].some(e => e.clientHeight < 70))) {
        fs -= 0.3; ex.querySelectorAll('.st,.sim').forEach(e => e.style.fontSize = (e.classList.contains('sim') ? fs - 1.5 : fs) + 'px'); z = fitAll(pg); }
      const bad = [...pg.querySelectorAll('.card')].some(c => c.scrollHeight > c.clientHeight + 1);
      out.push({ i: i + 1, z: +z.toFixed(2), fs: +fs.toFixed(1), bad });
    });
    return out;
  });
  console.log(JSON.stringify(rep.filter(r => r.bad || r.z < 0.75)));
  await p.pdf({ path: process.argv[2], width: '363mm', height: '231mm', printBackground: true }); await b.close();
})();
