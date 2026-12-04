const assert = require('node:assert/strict');
const path = require('node:path');
const { chromium } = require('playwright');

(async () => {
  const browser = await chromium.launch({ headless: true });
  const page = await browser.newPage({ viewport: { width: 1920, height: 1080 } });
  const errors = [];
  page.on('pageerror', error => errors.push(error.message));

  await page.goto('file://' + path.resolve(__dirname, '../index.html'));
  await page.waitForLoadState('load');

  assert.equal(await page.title(), 'Facebook TV');
  assert.equal(await page.locator('.nav-item').count(), 8);
  assert.ok(await page.locator('[data-open]').count() >= 9);
  assert.equal(await page.locator('#searchInput').count(), 1);
  assert.equal(await page.locator('#pageTitle').innerText(), 'Welcome to Facebook');
  assert.equal(await page.locator('.discover-card').count(), 16);
  assert.equal(await page.locator('.discover-card img').count(), 16);

  // TV remote focus navigation: Right moves from Home to Watch.
  await page.waitForFunction(() => document.activeElement &&
    document.activeElement.getAttribute('data-page') === 'home');
  await page.keyboard.press('ArrowRight');
  assert.equal(await page.evaluate(() => document.activeElement.getAttribute('data-page')), 'watch');

  // About dialog opens and closes with the TV Back/Escape key.
  await page.locator('#helpBtn').click();
  assert.equal(await page.locator('#aboutModal').isVisible(), true);
  await page.evaluate(() => document.dispatchEvent(new KeyboardEvent('keydown', {
    key: 'Back', keyCode: 461, bubbles: true, cancelable: true
  })));
  assert.equal(await page.locator('#aboutModal').isVisible(), false);

  // Verify the layout at common TV and smaller browser viewports.
  for (const viewport of [
    { width: 1920, height: 1080 },
    { width: 1280, height: 720 },
    { width: 640, height: 480 }
  ]) {
    await page.setViewportSize(viewport);
    const dimensions = await page.evaluate(() => ({
      viewport: document.documentElement.clientWidth,
      content: document.documentElement.scrollWidth
    }));
    assert.ok(dimensions.content <= dimensions.viewport + 2,
      'Unexpected horizontal overflow at ' + viewport.width + 'x' + viewport.height);
  }

  assert.deepEqual(errors, [], 'Browser console runtime errors were found');
  console.log('PASS: home UI, navigation focus, Back key, modal, and TV viewport layouts');
  await browser.close();
})().catch(error => {
  console.error(error);
  process.exit(1);
});
