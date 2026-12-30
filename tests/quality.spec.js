import { test, expect } from '@playwright/test';
import AxeBuilder from '@axe-core/playwright';
import { execFileSync } from 'node:child_process';
import { existsSync, readFileSync, statSync } from 'node:fs';
import { fill } from '../scripts/resume.js';

const read = (f) => readFileSync(new URL(`../${f}`, import.meta.url), 'utf8');
const flat = (s) => s.replace(/\s+/g, ' ');

for (const theme of ['day', 'night']) for (const width of [390, 820, 1440]) {
  test(`accessibility: ${theme}, ${width}px`, async ({ page }) => {
    await page.addInitScript((t) => localStorage.setItem('theme', t), theme);
    await page.emulateMedia({ reducedMotion: 'reduce' });
    await page.setViewportSize({ width, height: 900 });
    await page.goto('/');
    const { violations } = await new AxeBuilder({ page }).analyze();
    expect(violations.map((v) => `${v.id}: ${v.nodes.map((n) => n.target).join(', ')}`)).toEqual([]);
  });

  // axe skips text over gradients and pseudo-elements, which is most of this page, so measure it here
  test(`text contrast is at least 4.5:1: ${theme}, ${width}px`, async ({ page }) => {
    await page.addInitScript((t) => localStorage.setItem('theme', t), theme);
    await page.emulateMedia({ reducedMotion: 'reduce' });
    await page.setViewportSize({ width, height: 900 });
    await page.goto('/');
    const low = await page.evaluate(() => {
      const parse = (c) => { const n = c.match(/[\d.]+/g).map(Number); return [n[0], n[1], n[2], n[3] ?? 1]; };
      const over = (f, b) => [0, 1, 2].map((i) => f[i] * f[3] + b[i] * (1 - f[3]));
      const lum = (c) => c.map((v) => (v /= 255) <= .03928 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4).reduce((s, v, i) => s + v * [.2126, .7152, .0722][i], 0);
      const out = [], walk = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
      for (let node; (node = walk.nextNode());) {
        const el = node.parentElement;
        if (!node.textContent.trim() || el.closest('script,style,.sr,.side')) continue; // Side quest text is over a drawing, checked below
        const chain = []; for (let e = el; e; e = e.parentElement) chain.unshift(e);
        const bg = chain.reduce((b, e) => over(parse(getComputedStyle(e).backgroundColor), b), [255, 255, 255]);
        const a = lum(over(parse(getComputedStyle(el).color), bg)), b = lum(bg), ratio = (Math.max(a, b) + .05) / (Math.min(a, b) + .05);
        if (ratio < 4.5) out.push(`${ratio.toFixed(2)} "${node.textContent.trim().slice(0, 30)}"`);
      }
      return out;
    });
    expect(low).toEqual([]);
  });
}

test('Side quest title stays readable on any river', async ({ page }) => {
  await page.emulateMedia({ reducedMotion: 'reduce' });
  await page.goto('/');
  let worst = 21;
  for (let i = 0; i < 60; i++) {
    await page.click('#shuffle');
    worst = Math.min(worst, await page.evaluate(() => {
      const c = document.querySelector('#side canvas'), t = c.getBoundingClientRect(), k = c.width / t.width, g = c.getContext('2d');
      const lum = (v) => (v /= 255) <= .03928 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4;
      const range = document.createRange(); let max = 0;
      for (const el of document.querySelectorAll('#h-side, #side strong')) {
        range.selectNodeContents(el);
        for (const r of range.getClientRects()) {
          const d = g.getImageData((r.left - t.left) * k, (r.top - t.top) * k, r.width * k, r.height * k).data;
          for (let j = 0; j < d.length; j += 52) max = Math.max(max, .2126 * lum(d[j]) + .7152 * lum(d[j + 1]) + .0722 * lum(d[j + 2]));
        }
      }
      return 1.05 / (max + .05);
    }));
  }
  expect(worst).toBeGreaterThan(3); // large text
});

test('the quote highlighter is there day and night, and the words stay readable on it', async ({ page }) => {
  await page.emulateMedia({ reducedMotion: 'reduce' });
  await page.goto('/');
  for (const theme of ['day', 'night']) {
    if (theme === 'night') await page.click('#lamp-switch');
    const [ratio, image] = await page.evaluate(() => {
      const el = document.querySelector('.tag span'), css = getComputedStyle(el), probe = document.createElement('i');
      probe.style.color = 'var(--mark)'; el.append(probe);
      const lum = (c) => c.match(/[\d.]+/g).slice(0, 3).map((v) => (v /= 255) <= .03928 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4).reduce((s, v, i) => s + v * [.2126, .7152, .0722][i], 0);
      const a = lum(css.color), b = lum(getComputedStyle(probe).color); probe.remove();
      return [(Math.max(a, b) + .05) / (Math.min(a, b) + .05), css.backgroundImage];
    });
    expect(ratio, theme).toBeGreaterThan(4);
    expect(image).toContain('62%');
  }
});

test('headings make a real outline and touch targets are big enough', async ({ page }) => {
  await page.setViewportSize({ width: 390, height: 844 });
  await page.goto('/');
  expect(await page.locator('h1').allTextContents()).toEqual(['Raghav Rathi']);
  expect(await page.locator('h2').allTextContents()).toEqual(['At work', 'Experience', 'Achievements', 'Projects', expect.stringContaining('Toolkit'), 'Education', 'Side quest']);
  const small = await page.locator('main a:not(.proj a), .links a, button').evaluateAll((els) => els.filter((e) => { const r = e.getBoundingClientRect(); return r.width < 24 || r.height < 24; }).map((e) => e.outerHTML.slice(0, 80)));
  expect(small).toEqual([]);
});

test('loads fast: the hero never waits for scripts and nothing jumps', async ({ page }) => {
  await page.addInitScript(() => {
    window.shift = 0;
    new PerformanceObserver((l) => l.getEntries().forEach((e) => { window.shift += e.value; })).observe({ type: 'layout-shift', buffered: true });
  });
  await page.goto('/', { waitUntil: 'networkidle' });
  await expect(page.locator('.intro')).not.toHaveClass(/wait/);
  expect(await page.evaluate(() => window.shift)).toBeLessThan(.05);
  expect(statSync(new URL('../index.html', import.meta.url)).size).toBeLessThan(60_000);
});

test('resume, 404 and every local file the pages use exist', async ({ page, request }) => {
  expect((await request.get('/nope')).status()).toBe(404);
  expect(await (await request.get('/nope')).text()).toContain('wrong turn');
  await page.goto('/');
  await expect(page.getByRole('link', { name: 'Resume' })).toHaveAttribute('href', 'resume/');
  const local = await page.evaluate(() => [...document.querySelectorAll('[href],[src]')].map((e) => new URL(e.getAttribute('href') ?? e.getAttribute('src'), location.href)).filter((u) => u.origin === location.origin).map((u) => u.pathname));
  for (const path of new Set([...local, '/assets/og.jpg', '/robots.txt', '/sitemap.xml', '/llms-full.txt'])) expect((await request.get(path)).status(), path).toBe(200);
});

test('the resume link comes from the GitHub variable and is never in the repo', async ({ page }) => {
  await page.route('https://example.com/**', (route) => route.fulfill({ body: 'the resume' }));
  await page.goto('/resume/');
  await page.waitForURL('https://example.com/cv?a=1&b=2');

  const template = read('resume/index.html');
  expect(template.match(/%RESUME_URL%/g)).toHaveLength(2);
  expect(fill(template, ' https://example.com/x ')).not.toContain('%RESUME_URL%');
  expect(fill(template, 'https://example.com/"><script>')).not.toContain('"><script>');
  for (const bad of [undefined, '', 'resume.pdf', 'http://example.com', 'javascript:alert(1)']) expect(() => fill(template, bad)).toThrow(/NEXT_PUBLIC_RESUME_URL/);

  expect(read('.github/workflows/deploy.yml')).toContain('NEXT_PUBLIC_RESUME_URL: ${{ vars.NEXT_PUBLIC_RESUME_URL }}');
  const files = execFileSync('git', ['ls-files', '-co', '--exclude-standard', '*.html', '*.txt', '*.md', '*.js', '*.yml', '.env.example'], { encoding: 'utf8' }).trim().split('\n').filter((f) => existsSync(f));
  expect(files.filter((f) => /(drive|docs)\.google\.com\/\w/.test(readFileSync(f, 'utf8')))).toEqual([]);
});

test('everything the site serves is staged by the deploy workflow', () => {
  const step = read('.github/workflows/deploy.yml').match(/cp -r (.+) _site\//)[1].split(' ');
  expect(step.sort()).toEqual(['404.html', 'assets', 'favicon.ico', 'index.html', 'llms-full.txt', 'llms.txt', 'resume', 'robots.txt', 'sitemap.xml']);
  for (const f of step) expect(existsSync(new URL(`../${f}`, import.meta.url)), f).toBe(true);
});

test('the page, the text versions and the version number agree', async ({ page }) => {
  const { version } = JSON.parse(read('package.json'));
  expect(read('README.md')).toContain(`(v${version})`);
  expect(read('CHANGELOG.md')).toMatch(new RegExp(`## \\[${version}\\]`));
  await page.goto('/');
  await expect(page.locator('footer')).toContainText(`v${version}`);
  const short = flat(read('llms.txt')), full = flat(read('llms-full.txt'));
  const facts = await page.evaluate(() => [
    ...[...document.querySelectorAll('.proj h3 a')].map((a) => a.href),
    ...[...document.querySelectorAll('.jobs p')].map((p) => p.textContent),
    ...[...document.querySelectorAll('.edu p')].map((p) => p.textContent.split(',')[0]),
    '1,563', '400+', '4% on Code360', 'Global Fintech Festival 2025',
  ]);
  for (const f of facts) { expect(short).toContain(f); expect(full).toContain(f); }
  for (const f of ['6,000+', '300', '95%', '80 seconds to 7 seconds', '3 bank and 2 merchant', 'speech-to-text', 'policy engine', 'Supervisor']) expect(full).toContain(f);
  expect(await page.locator('.chip').count()).toBeGreaterThanOrEqual(19);
  for (const chip of await page.locator('.chip').allTextContents()) if (!/Lots/.test(chip)) expect(full.toLowerCase()).toContain(chip.toLowerCase().replace(/^(monitor|maintain)$/, '$1ing').replace('setup', 'setting up').replace('wsl local', 'wsl for local'));
  const person = JSON.parse(await page.locator('script[type="application/ld+json"]').textContent());
  for (const url of person.sameAs) expect(full).toContain(url.replace(/\/$/, ''));
  // header: X and LinkedIn only. GitHub sits in the footer
  expect(await page.locator('.top .links a').evaluateAll((a) => a.map((e) => e.href))).toEqual(['https://x.com/withrvr', 'https://www.linkedin.com/in/withrvr/']);
  await expect(page.locator('footer a')).toHaveAttribute('href', 'https://github.com/withrvr');
});
