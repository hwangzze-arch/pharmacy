// 문제 블록(반쪽 너비)의 높이를 재서 fit.json에 저장 → build.py가 두 문제씩 짝지음
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1123, height: 794 } });
  await p.goto('file://' + path.join(__dirname, 'measure.html'));
  await p.evaluate(() => document.fonts.ready);
  await p.emulateMedia({ media: 'print' });
  const r = await p.evaluate(() => Object.fromEntries([...document.querySelectorAll('.qh')].map(q => [q.dataset.k, Math.ceil(q.scrollHeight)])));
  fs.writeFileSync(path.join(__dirname, 'fit.json'), JSON.stringify(r));
  const v = Object.values(r); console.log('blocks', v.length, 'fit', v.filter(h => h <= 706).length);
  await b.close();
})();
