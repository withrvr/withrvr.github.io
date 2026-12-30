import { test, expect } from '@playwright/test';

const box = (page, sel) => page.locator(sel).evaluate((el) => {
  const r = el.getBoundingClientRect();
  return { x: r.left, y: r.top + scrollY, w: r.width, h: r.height, right: r.right, bottom: r.bottom + scrollY };
});
const boxes = async (page, names) => Object.fromEntries(await Promise.all(names.map(async (n) => [n, await box(page, `.${n}`)])));
const near = (a, b) => Math.abs(a - b) < 1.5;

for (const width of [320, 360, 390, 620, 621, 820, 1079, 1080, 1279, 1280, 1920]) {
  test(`${width}px: no errors, no sideways scroll, nothing cut off`, async ({ page }) => {
    const problems = [];
    page.on('console', (m) => m.type() !== 'log' && problems.push(m.text()));
    page.on('pageerror', (e) => problems.push(String(e)));
    page.on('requestfailed', (r) => problems.push(r.url()));
    await page.setViewportSize({ width, height: 900 });
    await page.goto('/', { waitUntil: 'networkidle' });
    expect(problems).toEqual([]);
    expect(await page.evaluate(() => document.documentElement.scrollWidth)).toBeLessThanOrEqual(width);
    const cut = await page.evaluate(() => {
      const out = [];
      for (const tile of document.querySelectorAll('.t')) {
        const t = tile.getBoundingClientRect();
        for (const el of tile.querySelectorAll('h1,h2:not(.sr),h3,p,dt,dd,small,strong,.chip,.btn,.pill,.mix,.line,.stat')) {
          if (el.closest('.slide') || el.closest('.phone')) continue; // these scroll or crop on purpose, checked below
          const r = el.getBoundingClientRect();
          if (r.width && (r.right > t.right + 1 || r.left < t.left - 1 || r.bottom > t.bottom + 1)) out.push(`${tile.className}: ${el.textContent.trim().slice(0, 30)}`);
        }
      }
      return out;
    });
    expect(cut).toEqual([]);
    const tight = await page.locator('.slide > li').evaluateAll((all) => all.flatMap((li) => {
      const r = li.getBoundingClientRect(), top = li.closest('.t').querySelector('.lbl').getBoundingClientRect().bottom;
      return [...li.querySelectorAll('b, p, a')].filter((el) => {
        const range = document.createRange(); range.selectNodeContents(el);
        const b = range.getBoundingClientRect();
        return b.right > r.right + 1 || b.top < top;
      }).map((el) => el.textContent);
    }));
    expect(tight).toEqual([]);
  });
}

for (const width of [1080, 1440]) {
  test(`${width}px: work tile sits above Side quest in the last column`, async ({ page }) => {
    await page.setViewportSize({ width, height: 900 });
    await page.goto('/');
    const b = await boxes(page, ['tools', 'ach', 'nums', 'wa', 'ty', 'cw', 'side', 'exp', 'intro', 'house']);
    expect(near(b.tools.y, b.ach.y) && near(b.ach.y, b.nums.y)).toBe(true);
    expect(near(b.nums.x, b.side.x) && near(b.nums.right, b.side.right)).toBe(true);
    // Side quest lives in the projects row only
    expect(near(b.side.y, b.wa.y) && near(b.side.bottom, b.wa.bottom)).toBe(true);
    expect(b.side.y).toBeGreaterThan(b.nums.bottom);
    expect(b.exp.y).toBeGreaterThan(b.side.bottom);
    // not symmetrical: one tall and two wide projects, and rows that split in different places
    expect(b.wa.h).toBeGreaterThan(b.ty.h * 1.9);
    expect(b.ty.w).toBeGreaterThan(b.wa.w * 1.9);
    expect(new Set([b.intro.right, b.tools.right, b.wa.right].map(Math.round)).size).toBe(3);
  });
}

for (const width of [621, 820, 1079]) {
  test(`${width}px: achievements span the row, then a 2 x 2`, async ({ page }) => {
    await page.setViewportSize({ width, height: 1000 });
    await page.goto('/');
    const b = await boxes(page, ['bento', 'ach', 'wa', 'ty', 'cw', 'side']);
    expect(near(b.ach.w, b.bento.w)).toBe(true);
    expect(near(b.wa.y, b.ty.y) && near(b.cw.y, b.side.y)).toBe(true);
    expect(near(b.wa.x, b.cw.x) && near(b.ty.x, b.side.x) && near(b.wa.w, b.ty.w)).toBe(true);
    await expect(page.locator('.ach .arrows')).toBeHidden(); // all three are visible, so there is nothing to page through
    for (const win of await page.locator('.wins li').all()) await expect(win).toBeInViewport({ ratio: 0 });
  });
}

for (const width of [320, 344, 360, 375, 384, 393, 412, 430, 621, 1440]) {
  test(`${width}px: Resume, Email me and copy share one row`, async ({ page }) => {
    await page.setViewportSize({ width, height: 800 });
    await page.goto('/');
    const row = await page.locator('.cta .btn').evaluateAll((all) => all.map((e) => { const r = e.getBoundingClientRect(); return { y: r.top, right: r.right, h: r.height, tight: e.scrollWidth > e.clientWidth + 1 }; }));
    const inner = await page.locator('.cta').evaluate((e) => e.getBoundingClientRect().right);
    expect(row).toHaveLength(3);
    expect(new Set(row.map((r) => Math.round(r.y))).size).toBe(1);
    for (const r of row) { expect(r.right).toBeLessThanOrEqual(inner + .5); expect(r.h).toBeGreaterThanOrEqual(38); expect(r.tight).toBe(false); }
  });
}

test('phone: short page, work comes before toys, projects swipe sideways', async ({ page }) => {
  await page.setViewportSize({ width: 390, height: 844 });
  await page.goto('/');
  const b = await boxes(page, ['nums', 'exp', 'ach', 'wa', 'ty', 'tools', 'side']);
  const order = ['nums', 'exp', 'ach', 'wa', 'tools', 'side'].map((n) => b[n].y);
  expect(order).toEqual([...order].sort((a, c) => a - c));
  expect(b.ty.x).toBeLessThan(390); // the next card peeks in
  expect(await page.evaluate(() => document.documentElement.scrollHeight)).toBeLessThan(2950);
});

test('the banner always covers its tile, wherever the cursor goes', async ({ page }) => {
  for (const width of [390, 700, 1080, 1920]) {
    await page.setViewportSize({ width, height: 900 });
    await page.goto('/');
    await page.locator('#house').scrollIntoViewIfNeeded();
    // edges, not corners: the rounded corners are outside the tile and get no events
    const h = await page.locator('#house').boundingBox();
    for (const [fx, fy] of [[.5, .01], [.5, .99], [.01, .5], [.99, .5]]) {
      await page.mouse.move(h.x + h.width * fx, h.y + h.height * fy);
      await page.waitForTimeout(400);
      const gap = await page.evaluate(() => {
        const t = document.querySelector('#house').getBoundingClientRect(), s = document.querySelector('.scene').getBoundingClientRect();
        return Math.max(s.left - t.left, s.top - t.top, t.right - s.right, t.bottom - s.bottom);
      });
      expect(gap).toBeLessThanOrEqual(0);
    }
  }
});
