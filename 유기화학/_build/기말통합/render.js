const { chromium } = require('/opt/node22/lib/node_modules/playwright');
const path = require('path');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1372, height: 873 } });
  await p.goto('file://' + path.join(__dirname, 'index.html')); await p.evaluate(() => document.fonts.ready);
  const rep = await p.evaluate(() => {
    const out = [];
    const fit = (mz, box) => { mz.style.zoom = 1; const r = mz.getBoundingClientRect(); const z = Math.min(1.7, (box.clientWidth - 8) / r.width, (box.clientHeight - 6) / r.height); mz.style.zoom = z; return z; };
    document.querySelectorAll('.qpage').forEach((pg, i) => {
      const zq = fit(pg.querySelector('.zone .mz'), pg.querySelector('.zone'));
      const card = pg.querySelector('.card.a'), az = pg.querySelector('.az');
      if (!card) { out.push({ i: i + 1, zq: +zq.toFixed(2), za: 1, fs: 0, over: pg.querySelector('.card.q').scrollHeight > pg.querySelector('.card.q').clientHeight + 1 }); return; }
      let fs = 15.5, za = fit(az.querySelector('.mz'), az);
      while ((card.scrollHeight > card.clientHeight + 1 || za < 0.55) && fs > 12) { fs -= 0.4; pg.querySelectorAll('.st,.sim').forEach(e => e.style.fontSize = fs + 'px'); za = fit(az.querySelector('.mz'), az); }
      const qc = pg.querySelector('.card.q');
      out.push({ i: i + 1, zq: +zq.toFixed(2), za: +za.toFixed(2), fs, over: card.scrollHeight > card.clientHeight + 1 || qc.scrollHeight > qc.clientHeight + 1 });
    });
    return out;
  });
  console.log(JSON.stringify(rep.filter(r => r.over || r.za < 0.6 || r.zq < 0.6)));
  await p.pdf({ path: process.argv[2], width: '363mm', height: '231mm', printBackground: true }); await b.close();
})();
