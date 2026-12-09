// node build.js → 기말 통합 모의고사 PDF (넘침 검사 포함)
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1123, height: 794 } });
  await p.goto('file://' + path.join(__dirname, 'mock.html'));
  await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(800);
  const issues = await p.evaluate(() => { const out = [];
    document.querySelectorAll('.page').forEach((pg, i) => {
      const lim = pg.querySelector('.ft').getBoundingClientRect().top - 2;
      pg.querySelectorAll('.bd *').forEach(el => { const r = el.getBoundingClientRect(); if (r.height > 0 && r.bottom > lim) out.push(`p${i + 1}: ${el.tagName}.${el.className}`); });
      pg.querySelectorAll('.q').forEach(q => { if (q.scrollHeight > q.clientHeight + 1) out.push(`p${i + 1}: card overflow`); });
    }); return [...new Set(out)].slice(0, 20); });
  console.log(issues.join('\n') || 'no overflow');
  await p.pdf({ path: path.join(__dirname, '..', '..', '신약개발개론_기말_통합모의고사.pdf'), preferCSSPageSize: true, printBackground: true });
  await b.close();
})();
