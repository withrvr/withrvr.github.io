// Regenerates assets/og.jpg (link preview) and docs/screenshot.jpg (README).
// Run `npm run images` after a visible change.
import { chromium } from '@playwright/test';
import { serve } from './serve.js';

const server = await serve();
const base = `http://localhost:${server.address().port}`;
const browser = await chromium.launch();

const og = await browser.newPage({ viewport: { width: 1200, height: 630 } });
await og.goto(`${base}/404.html`); // any page on the origin, so assets resolve
await og.setContent(`<!DOCTYPE html><style>
  @font-face{font-family:Inter;src:url(${base}/assets/inter.woff2);font-weight:100 900}
  *{box-sizing:border-box;margin:0}
  body{width:1200px;height:630px;display:grid;grid-template-columns:600px 1fr;gap:20px;padding:28px;background:#f5f5f7;color:#1d1d1f;font-family:Inter}
  div{border-radius:36px}
  .a{padding:52px;background:#fff;display:flex;flex-direction:column}
  .b{background:url(${base}/assets/kame-house.webp) 31% 60%/auto 108%}
  h1{font-size:100px;line-height:.92;letter-spacing:-.06em}
  h2{margin-top:14px;font-size:46px;letter-spacing:-.05em;color:#636368}
  p{margin-top:auto;font-size:27px;line-height:1.35;font-weight:600;letter-spacing:-.025em}
  b{align-self:flex-start;margin-top:22px;padding:10px 20px;border-radius:99px;background:#c3f53c;font-size:23px;letter-spacing:-.02em}
</style><div class="a"><h1>Raghav Rathi</h1><h2>Software Engineer</h2><p>Python, FastAPI and LLM integration, from backend to deploy.</p><b>withrvr.github.io</b></div><div class="b"></div>`, { waitUntil: 'networkidle' });
await og.evaluate(() => document.fonts.ready);
await og.screenshot({ path: 'assets/og.jpg', type: 'jpeg', quality: 86 });

const page = await browser.newPage({ viewport: { width: 1360, height: 900 }, deviceScaleFactor: 1.5, reducedMotion: 'reduce' });
await page.goto(base, { waitUntil: 'networkidle' });
await page.evaluate(() => document.fonts.ready);
await page.screenshot({ path: 'docs/screenshot.jpg', type: 'jpeg', quality: 82, fullPage: true });

await browser.close();
server.close();
