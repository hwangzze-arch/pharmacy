const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage();
  await p.goto('file://' + path.join(__dirname, 'index.html'));
  await p.waitForSelector('body[data-ready="1"]', { timeout: 60000 });
  console.log('overflow pages: ' + await p.evaluate(() => document.body.dataset.rep));
  await p.addStyleTag({ content: '#src{display:none}' });
  await p.pdf({ path: process.argv[2], width: '297mm', height: '210mm', printBackground: true, preferCSSPageSize: true });
  await b.close();
})();
