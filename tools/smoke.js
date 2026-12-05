// Headless smoke test: boot BitShift, then run every game in every era for a few seconds of game time.
// Fails on any page error, any console error, or any on-screen text overflow (OVF) reported in ?dev mode.
// usage: node tools/smoke.js
const path = require('path');
const { chromium } = require('playwright');

const URL = 'file://' + path.resolve(__dirname, '..', 'index.html') + '?fresh&dev';
const ERAS = ['lcd', 'renkli', 'b16', 'b32', 'd25', 'vox', 'lp', 'hd'];
const FRAMES = 60; // 2 s of game time at 30 ticks per second

(async () => {
  const browser = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] });
  const ctx = await browser.newContext({ viewport: { width: 400, height: 700 } });
  const page = await ctx.newPage();
  const problems = [];
  page.on('pageerror', e => problems.push('pageerror: ' + e.message));
  page.on('console', m => {
    if (m.type() === 'error' || m.text().startsWith('OVF')) problems.push(`console ${m.type()}: ${m.text()}`);
  });
  // drive the game loop by hand so the test is fast and deterministic
  await page.addInitScript(() => {
    let now = 1000;
    performance.now = () => now;
    window.requestAnimationFrame = cb => { window.__raf = cb; return 1; };
    window.__step = n => { for (let i = 0; i < n; i++) { now += 1000 / 30 + 0.01; const cb = window.__raf; window.__raf = null; if (cb) cb(now); } };
  });
  await page.goto(URL);
  await page.evaluate(() => __step(3));
  const games = await page.evaluate(() => Object.keys(__t.GAMES));
  let runs = 0;
  for (const era of ERAS) {
    for (const id of games) {
      const before = problems.length;
      await page.evaluate(([id, era]) => {
        __t.S.era = era; __t.applySkin();
        __t.setR({ q: [id], i: 0, res: [], pick: 0 });
        __t.go(__t.GameScene(id));
      }, [id, era]);
      await page.evaluate(n => __step(n), FRAMES);
      if (problems.length > before) problems.splice(before, 0, `-- in ${id} / ${era}:`);
      runs++;
    }
  }
  // menus too
  for (const s of ['MainMenu', 'GamePick', 'Eras', 'Shop', 'JourneyHub', 'Settings']) {
    await page.evaluate(s => __t.go(__t.scn[s]()), s);
    await page.evaluate(() => __step(20));
  }
  await browser.close();
  console.log(`smoke: ${runs} game runs (${games.length} games × ${ERAS.length} eras) + menus`);
  if (problems.length) { problems.forEach(p => console.log('✗', p)); process.exit(1); }
  console.log('smoke: ok');
})().catch(e => { console.error(e); process.exit(1); });
