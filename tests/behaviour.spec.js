import { test, expect } from '@playwright/test';

test('works without JavaScript', async ({ browser }) => {
  const page = await (await browser.newContext({ javaScriptEnabled: false })).newPage();
  await page.goto('/');
  for (const sel of ['h1', '.role', '.nums', '.exp', '.ach', '.wa', '.ty', '.cw', '.tools', '.edu', '.side']) {
    await expect(page.locator(sel)).toBeVisible();
    await expect(page.locator(sel)).toHaveCSS('opacity', '1');
  }
  await expect(page.locator('.nums')).toContainText('6,000+');
});

test('printing keeps every section with words in it', async ({ page }) => {
  await page.goto('/');
  await page.emulateMedia({ media: 'print' });
  for (const sel of ['.intro', '.nums', '.exp', '.ach', '.wa', '.ty', '.cw', '.tools', '.edu']) {
    await expect(page.locator(sel)).toBeVisible();
    await expect(page.locator(sel)).toHaveCSS('opacity', '1');
  }
});

test('phone: a swipe that starts on a chip still scrolls the page', async ({ browser }) => {
  const context = await browser.newContext({ viewport: { width: 390, height: 844 }, hasTouch: true, isMobile: true });
  const page = await context.newPage();
  await page.goto('/');
  await page.locator('.tools').scrollIntoViewIfNeeded();
  await page.waitForTimeout(900);
  const chip = await page.locator('.chip').nth(3).boundingBox();
  const before = await page.evaluate(() => scrollY);
  const cdp = await context.newCDPSession(page);
  const x = chip.x + 12, y = chip.y + 10;
  await cdp.send('Input.dispatchTouchEvent', { type: 'touchStart', touchPoints: [{ x, y }] });
  for (let i = 1; i <= 12; i++) {
    await cdp.send('Input.dispatchTouchEvent', { type: 'touchMove', touchPoints: [{ x, y: y + i * 15 }] });
    await page.waitForTimeout(16);
  }
  await cdp.send('Input.dispatchTouchEvent', { type: 'touchEnd', touchPoints: [] });
  await expect.poll(async () => before - await page.evaluate(() => scrollY)).toBeGreaterThan(100);
});

test('a chip can be pulled away and always springs home', async ({ page }) => {
  await page.goto('/');
  const chip = page.locator('.chip').first(), home = await chip.boundingBox();
  const grab = [home.x + 20, home.y + 15];
  await page.mouse.move(...grab);
  await page.mouse.down({ button: 'right' });
  await page.mouse.move(grab[0] + 90, grab[1]);
  await expect(chip).not.toHaveClass(/drag/); // right button does nothing
  await page.mouse.up({ button: 'right' });
  await page.mouse.move(...grab);
  await page.mouse.down();
  await page.mouse.move(grab[0] + 500, grab[1] + 250, { steps: 5 });
  await expect(chip).toHaveClass(/drag/);
  await expect.poll(async () => (await chip.boundingBox()).x).toBeGreaterThan(home.x + 300);
  await page.mouse.up();
  await page.mouse.move(5, 5);
  await expect.poll(async () => { const b = await chip.boundingBox(); return Math.hypot(b.x - home.x, b.y - home.y); }).toBeLessThan(1);
});

for (const [id, what, count] of [['wins', 'achievement', 3], ['work-list', 'work highlight', 8]]) test(`${what} arrows move one at a time and wrap around, and nothing moves alone`, async ({ page }) => {
  await page.goto('/');
  const at = () => page.locator(`#${id}`).evaluate((el) => Math.round(el.scrollLeft / (el.children[1].offsetLeft - el.children[0].offsetLeft)));
  const next = page.getByRole('button', { name: `Next ${what}` }), prev = page.getByRole('button', { name: `Previous ${what}` });
  for (const want of [...Array(count).keys()].slice(1).concat(0)) { await next.click(); await expect.poll(at).toBe(want); await page.waitForTimeout(500); }
  await prev.click(); await expect.poll(at).toBe(count - 1);
  await page.waitForTimeout(5500);
  expect(await at()).toBe(count - 1);
});

test('tablet: work arrows reach every highlight and wrap around', async ({ page }) => {
  await page.setViewportSize({ width: 820, height: 1000 });
  await page.goto('/');
  const list = page.locator('#work-list'), next = page.getByRole('button', { name: 'Next work highlight' }), seen = new Set();
  for (let i = 0; i < 6; i++) {
    for (const t of await list.evaluate((el) => { const a = el.getBoundingClientRect(); return [...el.children].filter((li) => { const r = li.getBoundingClientRect(); return r.left >= a.left - 1 && r.right <= a.right + 1; }).map((li) => li.querySelector('p').textContent); })) seen.add(t);
    await next.click(); await page.waitForTimeout(900);
  }
  expect(seen.size).toBe(8);
  expect(await list.evaluate((el) => el.scrollLeft)).toBe(0);
});

for (const width of [320, 390, 820, 1080, 1440]) test(`${width}px: tapping the WhatsApp phone shows every example without moving the page`, async ({ page }) => {
  await page.emulateMedia({ reducedMotion: 'reduce' });
  await page.setViewportSize({ width, height: 900 });
  await page.goto('/');
  const phone = page.getByRole('button', { name: 'Show another WhatsApp example' });
  const height = () => page.evaluate(() => document.documentElement.scrollHeight);
  const before = await height(), seen = new Set();
  for (let i = 1; i <= 5; i++) {
    await expect(page.locator('#wa-n')).toHaveText(`${i}/5`);
    seen.add(await page.locator('#wa-out').textContent());
    // the sticky note never hides the chat
    expect(await page.evaluate(() => document.querySelector('#wa-note').getBoundingClientRect().top - document.querySelector('#wa-in').getBoundingClientRect().bottom)).toBeGreaterThanOrEqual(0);
    expect(await height()).toBe(before);
    if (i % 2) await phone.click(); else { await phone.focus(); await page.keyboard.press('Enter'); }
    await expect(page.locator('#wa-say')).toContainText('Message to');
  }
  expect(seen.size).toBe(5);
  await expect(page.locator('#wa-to')).toHaveText('Boss');
  expect(page.context().pages()).toHaveLength(1); // the project link behind it stays closed
});

test('the typing test can be played, scored and replayed', async ({ page }) => {
  await page.goto('/');
  await page.locator('#term').click();
  await expect(page.locator('#keys')).toBeFocused();
  const text = await page.locator('#line').textContent();
  await page.keyboard.type('x'); // one slip, then fix it
  await expect(page.locator('#line .no')).toHaveCount(1);
  await page.keyboard.press('Backspace');
  await page.keyboard.type(text, { delay: 15 });
  await expect(page.locator('#stat')).toHaveText(/^\d+ wpm, 97% accurate/);
  await expect(page.locator('#line .ok')).toHaveCount(text.length);
  await page.keyboard.press('Enter');
  await expect(page.locator('#line')).not.toHaveText(text);
  await expect(page.locator('#stat')).toHaveText('Go');
  await page.keyboard.press('Escape');
  await expect(page.locator('#stat')).toHaveText('Click and type');
  expect(page.context().pages()).toHaveLength(1); // never opened the project link behind it
});

test('the light switch turns the page to night and remembers it', async ({ page }) => {
  await page.goto('/');
  const lamp = page.getByRole('button', { name: 'Night mode' });
  await expect(lamp).toHaveAttribute('aria-pressed', 'false');
  await lamp.click();
  await expect(lamp).toHaveAttribute('aria-pressed', 'true');
  await expect(page.locator('.night')).toHaveCSS('opacity', '1');
  await page.reload();
  await expect(page.locator('html')).toHaveAttribute('data-theme', 'night');
  await expect(page.locator('meta[name=theme-color]')).toHaveAttribute('content', '#0d0f1d');
  await lamp.click();
  await expect(page.locator('html')).not.toHaveAttribute('data-theme', 'night');
});

test('dates: tenure, Mumbai time and the poster number', async ({ browser }) => {
  const page = await (await browser.newContext({ timezoneId: 'America/New_York' })).newPage();
  await page.clock.install({ time: new Date('2027-07-15T04:30:00Z') });
  await page.goto('/');
  await expect(page.locator('#clock')).toHaveText('10:00');
  await expect(page.locator('#no')).toHaveText('No. 1507');
  await expect(page.locator('[data-since]')).toHaveText(' · 2 yrs 2 mos');
  await expect(page.locator('#year')).toHaveText('2027');
});

test('the same poster number always draws the same river', async ({ browser }) => {
  const draw = async (iso, shuffleTo) => {
    const context = await browser.newContext({ reducedMotion: 'reduce', timezoneId: 'Asia/Kolkata' });
    const page = await context.newPage();
    await page.clock.setFixedTime(new Date(iso));
    await page.goto('/');
    if (shuffleTo) { await page.evaluate((n) => { Math.random = () => n / 1e4; }, shuffleTo + .5); await page.click('#shuffle'); }
    const out = [await page.locator('#no').textContent(), await page.locator('#side canvas').evaluate((c) => c.toDataURL())];
    await context.close();
    return out;
  };
  const today = await draw('2026-12-30T08:00:00Z');
  const again = await draw('2026-05-01T08:00:00Z', 3012);
  const other = await draw('2026-05-01T08:00:00Z');
  expect(today[0]).toBe('No. 3012');
  expect(again).toEqual(today);
  expect(other[1]).not.toBe(today[1]);
});

test('everything comes to rest by itself', async ({ page }) => {
  await page.goto('/');
  await page.locator('#side').scrollIntoViewIfNeeded();
  await page.waitForTimeout(6500);
  const shot = () => page.locator('#side canvas').evaluate((c) => c.toDataURL());
  const first = await shot();
  await page.waitForTimeout(400);
  expect(await shot()).toBe(first);
  expect(await page.evaluate(() => document.getAnimations().filter((a) => a.playState === 'running').length)).toBe(0);
});

test('reduced motion: nothing slides, lifts or zooms, even when switched on later', async ({ page }) => {
  await page.goto('/');
  await page.emulateMedia({ reducedMotion: 'reduce' });
  await page.waitForTimeout(100);
  await page.locator('.ty h3').hover();
  await expect(page.locator('.ty')).toHaveCSS('transform', 'none');
  await page.locator('#house').hover({ position: { x: 20, y: 20 } });
  await expect(page.locator('.scene')).toHaveCSS('translate', 'none');
  await page.locator('#side').hover({ position: { x: 20, y: 200 } });
  const shot = () => page.locator('#side canvas').evaluate((c) => c.toDataURL());
  const first = await shot();
  await page.waitForTimeout(400);
  expect(await shot()).toBe(first);
});

test('copying the email works, and failing says so', async ({ browser }) => {
  const context = await browser.newContext({ permissions: ['clipboard-read', 'clipboard-write'] });
  const page = await context.newPage();
  await page.goto('/');
  await page.click('#copy');
  await expect(page.locator('#copied')).toHaveText('Email address copied');
  const mail = await page.evaluate(() => navigator.clipboard.readText());
  await expect(page.locator(`a[href^="mailto:${mail}"]`)).toHaveCount(1);
  await page.evaluate(() => { navigator.clipboard.writeText = () => Promise.reject(new Error('no')); });
  await page.click('#copy');
  await expect(page.locator('#copied')).toContainText(mail);
});
