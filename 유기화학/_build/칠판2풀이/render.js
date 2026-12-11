// node render.js [out.pdf] [shotdir] — 그림을 칸에 맞춰 키우고(zoom), 넘침 검사 후 PDF·쪽 그림
const { chromium } = require('/opt/node22/lib/node_modules/playwright');
const path = require('path');
(async () => {
  const out = process.argv[2], shots = process.argv[3];
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1372, height: 872 } });
  await p.goto('file://' + path.join(__dirname, 'index.html')); await p.evaluate(() => document.fonts.ready);
  const rep = await p.evaluate(() => {
    const res = [];
    // 구조식 SVG를 그림 둘레에 맞춰 자름 (빈 여백 없애기)
    document.querySelectorAll('.pnl svg, .mol svg').forEach(s => {
      const b = s.getBBox(); if (!b.width) return; const m = 5;
      s.setAttribute('viewBox', `${b.x - m} ${b.y - m} ${b.width + 2 * m} ${b.height + 2 * m}`);
      s.setAttribute('width', b.width + 2 * m); s.setAttribute('height', b.height + 2 * m);
      s.style.margin = '0';
    });
    document.querySelectorAll('.fit').forEach(f => {
      const i = f.querySelector(':scope > .in'); i.style.zoom = 1;
      const r = i.getBoundingClientRect(); const cap = parseFloat(f.dataset.cap || '1.6');
      const z = Math.min(cap, (f.clientWidth - 4) / r.width, (f.clientHeight - 4) / r.height);
      i.style.zoom = z;
      const pg = [...document.querySelectorAll('.pg')].indexOf(f.closest('.pg')) + 1;
      if (z < 0.72) res.push(`p${pg} 작게 ${z.toFixed(2)}`);
    });
    document.querySelectorAll('.pg').forEach((g, k) => {
      g.querySelectorAll('.card,.main,.sx,.b1,.ttl,.bk,.lc,.sc2').forEach(e => {
        if (e.scrollHeight > e.clientHeight + 2 || e.scrollWidth > e.clientWidth + 2) res.push(`p${k + 1} 넘침 ${e.className}`);
      });
    });
    return res;
  });
  console.log(JSON.stringify(rep));
  if (shots) {
    const n = await p.evaluate(() => document.querySelectorAll('.pg').length);
    const only = process.argv[4] ? process.argv[4].split(',').map(Number) : null;
    for (let k = 0; k < n; k++) {
      if (only && !only.includes(k + 1)) continue;
      await p.evaluate(k => window.scrollTo(0, k * 872), k);
      await p.screenshot({ path: path.join(shots, `s${String(k + 1).padStart(2, '0')}.png`), clip: { x: 0, y: k * 872, width: 1372, height: 872 }, fullPage: true });
    }
  }
  if (out) await p.pdf({ path: out, width: '1372px', height: '872px', printBackground: true, preferCSSPageSize: true });
  await b.close();
})();
