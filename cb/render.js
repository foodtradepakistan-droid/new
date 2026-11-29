// usage: node render.js info W H | stills W H t1,t2,.. | frames W H f0 f1 out.mp4
const { chromium } = require('playwright');
const { spawn } = require('child_process');
const path = require('path');
(async () => {
  const [mode, w, h, a, b, out] = process.argv.slice(2);
  const br = await chromium.launch({ args: ['--allow-file-access-from-files', '--disable-web-security'] });
  const pg = await br.newPage({ viewport: { width: +w, height: +h } });
  pg.on('console', m => { if (/ERR|Error/.test(m.text())) console.error('PAGE', m.text()) });
  pg.on('pageerror', e => console.error('PAGEERR', e.message));
  await pg.goto('file://' + path.resolve(process.env.PAGE || 'index.html') + `?w=${w}&h=${h}&s=${process.env.SID || ''}`);
  await pg.waitForFunction(() => window.READY && window.READY(), null, { timeout: 60000 });
  await pg.evaluate(() => document.fonts.ready);
  if (mode === 'info') { console.log(JSON.stringify(await pg.evaluate(() => ({ END: window.END, EVENTS: window.EVENTS })))); }
  else if (mode === 'stills') {
    for (const t of a.split(',')) {
      const d = await pg.evaluate(t => { render(t); return document.getElementById('c').toDataURL('image/jpeg', .9) }, +t);
      require('fs').writeFileSync(`stills/${process.env.SID || ''}${w}x${h}_${t}.jpg`, Buffer.from(d.split(',')[1], 'base64'));
    }
  } else if (mode === 'frames') {
    const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', '30', '-c:v', 'mjpeg', '-i', '-',
      '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p', '-r', '30', out], { stdio: ['pipe', 'inherit', 'inherit'] });
    for (let f = +a; f < +b; f++) {
      const d = await pg.evaluate(t => { render(t); return document.getElementById('c').toDataURL('image/jpeg', .94) }, f / 30);
      if (!ff.stdin.write(Buffer.from(d.split(',')[1], 'base64'))) await new Promise(r => ff.stdin.once('drain', r));
      if (f % 300 === 0) console.log(out, f, '/', b);
    }
    ff.stdin.end(); await new Promise(r => ff.on('close', r));
  }
  await br.close();
})();
