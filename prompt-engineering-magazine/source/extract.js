// Extract text runs (for IDML), screenshot figures (for DOCX), render text-less art PDF.
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const OUT = path.join(__dirname, 'out');
(async () => {
  const browser = await chromium.launch();
  // ---------- 1. text runs + figure shots from A4 html
  const page = await browser.newPage({ viewport: { width: 900, height: 1200 }, deviceScaleFactor: 2.5 });
  await page.goto('file://' + path.join(OUT, 'book.html'));
  await page.evaluate(() => document.fonts.ready);
  await page.waitForTimeout(400);
  const data = await page.evaluate(() => {
    const isInline = el => { const d = getComputedStyle(el).display; return d === 'inline'; };
    const pages = [];
    document.querySelectorAll('.sheet').forEach((sheet, pi) => {
      const pr = sheet.querySelector('.page').getBoundingClientRect();
      const frames = [];
      const all = sheet.querySelectorAll('*');
      all.forEach(el => {
        if (el.closest('svg')) return;
        if (isInline(el)) return;
        // own text: direct text nodes or text within inline descendants (not crossing block boundaries)
        const runs = []; const tnodes = [];
        const walk = (node) => {
          node.childNodes.forEach(ch => {
            if (ch.nodeType === 3) {
              const s = ch.textContent.replace(/\s+/g, ' ');
              if (!s.trim() && !runs.length) return;
              if (s.trim()) tnodes.push(ch);
              const cs = getComputedStyle(ch.parentElement);
              runs.push({ t: s, fam: cs.fontFamily, w: cs.fontWeight, sz: parseFloat(cs.fontSize), col: cs.webkitTextFillColor && cs.webkitTextFillColor !== cs.color ? cs.color : cs.color, lh: cs.lineHeight });
            } else if (ch.nodeType === 1) {
              if (ch.tagName === 'BR') { runs.push({ br: 1 }); return; }
              if (ch.tagName.toLowerCase() === 'svg') return;
              if (isInline(ch)) walk(ch);
            }
          });
        };
        walk(el);
        const txt = runs.map(r => r.t || '').join('').trim();
        if (!txt) return;
        const cs = getComputedStyle(el);
        let L = 1e9, T = 1e9, R = -1e9, B = -1e9;
        tnodes.forEach(tn => { const rg = document.createRange(); rg.selectNodeContents(tn);
          [...rg.getClientRects()].forEach(q => { if (q.width < .5) return; L = Math.min(L, q.left); T = Math.min(T, q.top); R = Math.max(R, q.right); B = Math.max(B, q.bottom); }); });
        if (R < L) return;
        // keep the full content width for multi-line blocks so wrapping matches
        const er = el.getBoundingClientRect();
        const multi = (B - T) > parseFloat(cs.fontSize) * 2.2;
        if (multi) { const pl = parseFloat(cs.paddingLeft), prr = parseFloat(cs.paddingRight); L = Math.min(L, er.left + pl); R = Math.max(R, er.right - prr); }
        const badge = el.querySelector(':scope > .num');
        if (badge) { R = Math.min(R, badge.getBoundingClientRect().left - 2); }
        frames.push({ x: L - pr.left, y: T - pr.top, w: R - L, h: B - T,
          align: cs.textAlign, dir: cs.direction, lh: cs.lineHeight, runs: runs });
      });
      const figs = [...sheet.querySelectorAll('.fig[id]')].map(f => f.id);
      pages.push({ frames, figs });
    });
    return pages;
  });
  fs.writeFileSync(path.join(OUT, 'textruns.json'), JSON.stringify(data));
  // figure screenshots
  fs.mkdirSync(path.join(OUT, 'figs'), { recursive: true });
  const ids = await page.evaluate(() => [...document.querySelectorAll('.fig[id]')].map(f => f.id));
  for (const id of ids) {
    const el = await page.$('#' + id);
    try { await el.screenshot({ path: path.join(OUT, 'figs', id + '.png'), omitBackground: false }); } catch (e) { console.log('fig fail', id, e.message); }
  }
  console.log('figs', ids.length, 'pages', data.length);
  // ---------- 2. text-less art PDF (bleed)
  const p2 = await browser.newPage();
  await p2.goto('file://' + path.join(OUT, 'book_bleed.html'));
  await p2.addStyleTag({ content: '.page *{-webkit-text-fill-color:transparent!important;text-shadow:none!important} .page *::before,.page *::after{-webkit-text-fill-color:currentColor!important} .page svg, .page svg *{-webkit-text-fill-color:initial!important} mark{background:transparent!important}' });
  await p2.evaluate(() => document.fonts.ready);
  await p2.waitForTimeout(400);
  await p2.pdf({ path: path.join(OUT, 'book_art.pdf'), preferCSSPageSize: true, printBackground: true });
  await browser.close();
})();
