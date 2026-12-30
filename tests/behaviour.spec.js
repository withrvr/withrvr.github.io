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

test('phone: a chip can be pulled sideways, springs home, and the page stays still', async ({ browser }) => {
  const context = await browser.newContext({ viewport: { width: 360, height: 780 }, hasTouch: true, isMobile: true });
  const page = await context.newPage();
  await page.goto('/');
  await page.locator('.tools').scrollIntoViewIfNeeded();
  await page.waitForTimeout(900);
  const chip = page.locator('.chip').nth(3), home = await chip.boundingBox(), before = await page.evaluate(() => scrollY);
  const cdp = await context.newCDPSession(page), x = home.x + 15, y = home.y + 12;
  const touch = (type, px, py) => cdp.send('Input.dispatchTouchEvent', { type, touchPoints: type === 'touchEnd' ? [] : [{ x: px, y: py }] });
  await touch('touchStart', x, y);
  for (let i = 1; i <= 10; i++) { await touch('touchMove', x + i * 12, y); await page.waitForTimeout(16); }
  for (let i = 1; i <= 10; i++) { await touch('touchMove', x + 120, y - i * 10); await page.waitForTimeout(16); } // then up, still held
  await expect(chip).toHaveClass(/drag/);
  await expect.poll(async () => { const b = await chip.boundingBox(); return b.x - home.x > 90 && home.y - b.y > 70; }).toBe(true);
  await touch('touchEnd');
  await expect.poll(async () => { const b = await chip.boundingBox(); return Math.hypot(b.x - home.x, b.y - home.y); }).toBeLessThan(1);
  expect(await page.evaluate(() => scrollY)).toBe(before);
  await context.close();
});

test('phone: tapping a chip makes it and its neighbours hop, then all rest', async ({ browser }) => {
  const context = await browser.newContext({ viewport: { width: 360, height: 780 }, hasTouch: true, isMobile: true });
  const page = await context.newPage();
  await page.goto('/');
  await page.locator('.tools').scrollIntoViewIfNeeded();
  await page.waitForTimeout(900);
  await page.locator('.chip').nth(8).tap();
  await expect(page.locator('.chip').nth(8)).toHaveClass(/hop/);
  const hopping = await page.locator('.chip.hop').count();
  expect(hopping).toBeGreaterThan(3);
  expect(hopping).toBeLessThan(31);
  await expect(page.locator('.chip.hop')).toHaveCount(0);
  await context.close();
});

test('every button and arrow moves its icon on hover, and settles again @firefox', async ({ page }) => {
  await page.goto('/');
  const move = (el) => el.evaluate((e) => { const s = getComputedStyle(e.matches('.lamp') ? e : e.querySelector('.ico')); return [s.rotate, s.translate, s.scale].join(' '); });
  for (const sel of ['.btn.main', '.btn:nth-child(2)', '#copy', '.wins a >> nth=0', '.ach .arrows button >> nth=0', '.ach .arrows button >> nth=1', '.nums .arrows button >> nth=1', '#shuffle', '#lamp-switch', '.links a >> nth=0', '.links a >> nth=1', 'footer a']) {
    const el = page.locator(sel);
    await el.scrollIntoViewIfNeeded();
    const still = await move(el);
    await el.hover();
    await expect.poll(() => move(el), sel).not.toBe(still);
    await page.mouse.move(700, 5);
    await expect.poll(() => move(el), sel).toBe(still);
  }
  // achievements use the same round arrow and the same turn as the projects
  await page.locator('.wins a').first().hover();
  await expect(page.locator('.wins a .ico').first()).toHaveCSS('rotate', '45deg');
  await expect(page.locator('.wins a .ico').first()).toHaveCSS('background-color', 'rgb(195, 245, 60)');
});

test('phone: a tap plays the same move', async ({ browser }) => {
  const context = await browser.newContext({ viewport: { width: 360, height: 780 }, hasTouch: true, isMobile: true });
  const page = await context.newPage();
  await page.goto('/');
  const next = page.getByRole('button', { name: 'Next achievement' });
  await next.scrollIntoViewIfNeeded();
  await next.locator('.ico').evaluate((e) => { // note the furthest the arrow gets
    window.far = 0;
    (function look() { window.far = Math.max(window.far, parseFloat(getComputedStyle(e).translate) || 0); requestAnimationFrame(look); })();
  });
  await next.tap();
  await expect.poll(() => page.evaluate(() => window.far)).toBeGreaterThan(4);
  await expect(next).not.toHaveClass(/play/);
  await context.close();
});

test('a chip can be pulled away and always springs home @firefox', async ({ page }) => {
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

for (const [id, what, count, width] of [['wins', 'achievement', 3, 1440], ['work-list', 'work highlight', 8, 1440], ['work-list', 'work highlight', 8, 820], ['wins', 'achievement', 3, 390]]) {
  test(`${width}px: ${what} arrows go round forever in one direction @firefox`, async ({ page }) => {
    await page.setViewportSize({ width, height: 900 });
    await page.goto('/');
    const list = page.locator(`#${id}`);
    await list.scrollIntoViewIfNeeded();
    await page.waitForTimeout(900);
    const first = () => list.evaluate((el) => { const x = el.getBoundingClientRect().left; return [...el.children].find((li) => li.getBoundingClientRect().right > x + 20).querySelector('p').textContent; });
    const order = await list.locator(':scope > li').evaluateAll((all) => all.map((li) => li.querySelector('p').textContent));
    for (const [name, step] of [['Next', 1], ['Previous', -1]]) {
      let here = order.indexOf(await first());
      for (let i = 0; i <= count; i++) {
        // follow every card on screen, frame by frame: none may ever move the wrong way
        const wrong = await list.evaluate((el, { label, step }) => new Promise((done) => {
          const last = new Map(), bad = [], view = el.getBoundingClientRect(), t0 = performance.now();
          const look = () => {
            for (const li of el.children) {
              const r = li.getBoundingClientRect(), seen = r.right > view.left + 10 && r.left < view.right - 10;
              if (seen && last.has(li) && (r.left - last.get(li)) * step > 1) bad.push(`${li.textContent.slice(0, 12)} ${Math.round(r.left - last.get(li))}px`);
              if (seen) last.set(li, r.left); else last.delete(li);
            }
            if (performance.now() - t0 < 950) requestAnimationFrame(look); else done(bad);
          };
          look();
          document.querySelector(`[aria-label="${label}"]`).click();
        }), { label: `${name} ${what}`, step });
        expect(wrong).toEqual([]);
        here = (here + step + count) % count;
        expect(await first()).toBe(order[here]);
      }
    }
  });
}

test('arrows keep up with very quick clicks, and nothing moves alone', async ({ page }) => {
  await page.goto('/');
  const list = page.locator('#wins'), next = page.getByRole('button', { name: 'Next achievement' });
  const shown = () => list.evaluate((el) => { const x = el.getBoundingClientRect().left; return [...el.children].filter((li) => Math.abs(li.getBoundingClientRect().left - x - 8) < 2).map((li) => li.querySelector('b').textContent); });
  for (let i = 0; i < 7; i++) await next.click({ delay: 5 });
  await expect.poll(shown).toEqual(['400+']); // 7 steps on from the first of 3
  await page.waitForTimeout(5500);
  expect(await shown()).toEqual(['400+']);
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

test('night: the house is still there, only darker @firefox', async ({ page }) => {
  await page.goto('/');
  const house = page.locator('#house');
  // brightness of the sky, and how much it changes along one row (clouds, not a flat colour)
  const sky = async () => page.evaluate(async (src) => {
    const img = new Image(); img.src = src; await img.decode();
    const c = document.createElement('canvas'); c.width = img.width; c.height = img.height;
    const g = c.getContext('2d'); g.drawImage(img, 0, 0);
    const d = g.getImageData(0, img.height * .4, img.width, 1).data, v = [];
    for (let i = 0; i < d.length; i += 4) v.push((d[i] + d[i + 1] + d[i + 2]) / 3);
    const mean = v.reduce((a, b) => a + b) / v.length;
    return { mean, spread: Math.sqrt(v.reduce((a, b) => a + (b - mean) ** 2, 0) / v.length) };
  }, `data:image/png;base64,${(await house.screenshot()).toString('base64')}`);
  const day = await sky();
  await page.getByRole('button', { name: 'Night mode' }).click();
  await page.mouse.move(5, 5);
  await page.waitForTimeout(1800);
  const night = await sky();
  expect(day.spread).toBeGreaterThan(20);
  expect(night.spread).toBeGreaterThan(8);
  expect(night.mean).toBeLessThan(day.mean * .55);
});

test('day and night: the house changes in the same frame as the page, with no fade of its own @firefox', async ({ page }) => {
  await page.goto('/');
  await page.waitForTimeout(900); // tiles have risen in
  for (const theme of ['night', 'day']) {
    const { atOnce, later, fading } = await page.evaluate(() => new Promise((done) => {
      const look = () => [...document.querySelectorAll('.scene img, .night, .t, .btn, .links a, .arrows button, .chip, h3 .ico')].map((el) => { const s = getComputedStyle(el); return [s.filter, s.opacity, s.color, s.backgroundColor].join(); });
      new MutationObserver((_, watch) => {
        watch.disconnect();
        requestAnimationFrame(() => {
          const atOnce = look(), fading = document.getAnimations().filter((a) => a instanceof CSSTransition && a.effect.target?.id !== 'lamp-switch').map((a) => `${a.effect.target.className} ${a.transitionProperty}`);
          setTimeout(() => done({ atOnce, later: look(), fading }), 1200);
        });
      }).observe(document.documentElement, { attributeFilter: ['data-theme'] });
      document.querySelector('#lamp-switch').click();
    }));
    expect(atOnce, theme).toEqual(later);
    expect(fading, theme).toEqual([]);
  }
});

test('dates: tenure and year', async ({ browser }) => {
  const page = await (await browser.newContext({ timezoneId: 'America/New_York' })).newPage();
  await page.clock.install({ time: new Date('2027-07-15T04:30:00Z') });
  await page.goto('/');
  await expect(page.locator('[data-since]')).toHaveText(' · 2 yrs 2 mos');
  await expect(page.locator('#year')).toHaveText('2027');
});

test('Side quest: one river a day, and Shuffle draws another', async ({ browser }) => {
  const draw = async (iso, shuffle) => {
    const context = await browser.newContext({ reducedMotion: 'reduce', timezoneId: 'Asia/Kolkata' });
    const page = await context.newPage();
    await page.clock.setFixedTime(new Date(iso));
    await page.goto('/');
    if (shuffle) await page.click('#shuffle');
    const out = await page.locator('#side canvas').evaluate((c) => c.toDataURL());
    await context.close();
    return out;
  };
  const today = await draw('2026-12-30T08:00:00Z');
  expect(await draw('2026-12-30T15:00:00Z')).toBe(today);
  expect(await draw('2026-12-31T08:00:00Z')).not.toBe(today);
  expect(await draw('2026-12-30T08:00:00Z', true)).not.toBe(today);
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
  for (const sel of ['.btn.main', '#copy', '.wins a >> nth=0', '#shuffle', '.links a >> nth=0']) {
    await page.locator(sel).hover();
    await expect(page.locator(sel).locator('.ico')).toHaveCSS('rotate', 'none');
  }
  await page.locator('.chip').first().click();
  await expect(page.locator('.chip.hop')).toHaveCount(0);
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
