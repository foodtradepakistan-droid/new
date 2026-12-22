// software-WebGL renderer. usage: node render3d.js info W H | stills W H t1,t2 | frames W H f0 f1 out.mp4   (env PAGE, FPS, GW)
const { chromium } = require('playwright'), { spawn } = require('child_process'), path = require('path'), fs = require('fs');
(async () => {
  const [mode, w, h, a, b, out] = process.argv.slice(2), FPS = +(process.env.FPS || 24);
  const br = await chromium.launch({ args: ['--allow-file-access-from-files', '--disable-web-security', '--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const pg = await br.newPage({ viewport: { width: +w, height: +h } }); pg.on('console', m => { if (/rror|warn/i.test(m.text()) || m.type() === 'error') console.error('PAGE', m.text().slice(0, 600)) }); pg.on('pageerror', e => { console.error('PAGEERR', e.message, (e.stack || '').slice(0, 300)); process.exit(3) });
  await pg.goto('file://' + path.resolve(process.env.PAGE || 'star.html') + `?w=${w}&h=${h}&gw=${process.env.GW || 1600}`); await pg.waitForFunction(() => window.READY && window.READY(), null, { timeout: 45000 });
  if (mode === 'info') console.log(JSON.stringify(await pg.evaluate(() => ({ END: window.END, EVENTS: window.EVENTS, SHOTS: window.SHOTS }))));
  const grab = (t, q) => pg.evaluate(([t, q]) => { render(t); return document.getElementById('c').toDataURL('image/jpeg', q) }, [t, q]);
  if (mode === 'stills') for (const t of a.split(',')) { const t0 = Date.now(), d = await grab(+t, .9); fs.writeFileSync(`stills/star_${t}.jpg`, Buffer.from(d.split(',')[1], 'base64')); if (process.env.V) console.log(t, Date.now() - t0, 'ms') }
  if (mode === 'frames') {
    const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', '' + FPS, '-c:v', 'mjpeg', '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '16', '-pix_fmt', 'yuv420p', out], { stdio: ['pipe', 'inherit', 'inherit'] });
    for (let f = +a; f < +b; f++) { const d = await grab(f / FPS, .95); if (!ff.stdin.write(Buffer.from(d.split(',')[1], 'base64'))) await new Promise(r => ff.stdin.once('drain', r)); if (f % 100 === 0) console.log(f, '/', b) }
    ff.stdin.end(); await new Promise(r => ff.on('close', r)); console.log('SEGDONE');
  }
  await br.close();
})();
