// usage: node pdf.js <html> <pdf> [checkOverflow] [pngDir]
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const [html, pdf, check, pngDir] = process.argv.slice(2);
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 900, height: 1200 } });
  await page.goto('file://' + path.resolve(html), { waitUntil: 'load' });
  await page.evaluate(() => document.fonts.ready);
  await page.waitForTimeout(500);
  if (check === '1') {
    const issues = await page.evaluate(() => {
      const out = [];
      document.querySelectorAll('.sheet').forEach((s, i) => {
        const pg = s.querySelector('.page');
        const pr = pg.getBoundingClientRect();
        const limit = pr.bottom - 14 * 3.78; // stay above folio zone
        let maxB = 0;
        pg.querySelectorAll(':scope > *').forEach(el => {
          if (el.classList.contains('rh') || el.classList.contains('folio')) return;
          if (getComputedStyle(el).position === 'absolute') return;
          maxB = Math.max(maxB, el.getBoundingClientRect().bottom);
        });
        out.push({page:i+1, free_mm: ((limit-maxB)/3.78).toFixed(0)});
        if (maxB > limit + 1) out.push({ page: i + 1, over_mm: ((maxB - limit) / 3.78).toFixed(1) });
        pg.querySelectorAll('.fig,.chat,.prompt,.call').forEach(el => {
          if (el.scrollHeight > el.clientHeight + 2 && getComputedStyle(el).overflow === 'hidden')
            out.push({ page: i + 1, clipped: el.className, by: ((el.scrollHeight - el.clientHeight) / 3.78).toFixed(1) });
        });
      });
      return out;
    });
    console.log(issues.filter(x=>x.free_mm===undefined).map(JSON.stringify).join('\n'));console.log('FREE '+issues.filter(x=>x.free_mm!==undefined&&+x.free_mm>12).map(x=>x.page+':'+x.free_mm).join(' '));
  }
  await page.pdf({ path: pdf, preferCSSPageSize: true, printBackground: true });
  await browser.close();
})();
