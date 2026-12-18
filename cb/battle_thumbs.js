// node battle_thumbs.js  -> Thumb_AA_*.jpg (1280x720) + Cover_AA_*_9x16.jpg (1080x1920)
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
const NAMES = { A: 'Versus', B: 'DragonLion', C: 'PyramidWall' };
(async () => {
  const br = await chromium.launch({ args: ['--allow-file-access-from-files'] });
  for (const [w, h] of [[1280, 720], [1080, 1920]]) {
    const pg = await br.newPage({ viewport: { width: w, height: h } });
    pg.on('pageerror', e => console.error('PAGEERR', e.message));
    await pg.goto('file://' + path.resolve('battle.html') + `?w=${w}&h=${h}`);
    await pg.waitForFunction(() => window.READY && window.READY(), null, { timeout: 60000 }); await pg.evaluate(() => document.fonts.ready);
    for (const id of Object.keys(NAMES)) {
      const d = await pg.evaluate(id => { THUMB(id); return document.getElementById('c').toDataURL('image/jpeg', .93) }, id);
      const f = w > h ? `Thumb_AA_${id}_${NAMES[id]}.jpg` : `Cover_AA_${id}_${NAMES[id]}_9x16.jpg`;
      fs.writeFileSync(f, Buffer.from(d.split(',')[1], 'base64')); console.log(f);
    }
  }
  await br.close();
})();
