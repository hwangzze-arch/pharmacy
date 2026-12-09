const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const b = await chromium.launch();
  for (const n of ['index', 'stamp']) {
    const p = await b.newPage();
    await p.goto('file://' + path.join(__dirname, n + '.html'));
    await p.evaluate(() => document.fonts.ready);
    await p.pdf({ path: path.join(__dirname, n + '.pdf'), width: '297mm', height: '210mm', printBackground: true, preferCSSPageSize: true });
  }
  await b.close();
})();
