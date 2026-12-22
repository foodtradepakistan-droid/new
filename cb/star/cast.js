// ---------- 3D countryball characters ----------
import * as THREE from 'three';
import { Build, geo, cl, lerp, rnd, V3, haloTex } from './kit.js';
const FLAG = { phl: 'phl', usa: 'usa', ita: 'ita', jun: 'phl', lol: 'phl', tit: 'phl', ceb: 'phl', ali: 'phl', mam: 'phl' };
export const RAD = { phl: 1, usa: 1.05, ita: 1, jun: .56, lol: .92, tit: 1, ceb: 1.08, ali: 1, mam: .95, car: .5, k2: .46, k3: .52, x1: .85, x2: .7, x3: .95, x4: .75, x5: .6, x6: .9 };
const tex = {};
function flagTex(code, img) {
  if (tex[code]) return tex[code]; const c = document.createElement('canvas'); c.width = c.height = 768; const x = c.getContext('2d'), R = 384;
  if (code === 'ita') x.drawImage(img, 0, 0, 768, 768); else if (code === 'usa') x.drawImage(img, -R * .25, 0, R * 3, R * 2); else x.drawImage(img, -R * .02, 0, R * 3, R * 2);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; return tex[code] = t;
}
const std = (color, o = {}) => new THREE.MeshStandardMaterial({ color, roughness: .5, ...o });
const mesh = (g, m, p, s, r) => { const q = new THREE.Mesh(g, m); if (p) q.position.set(...p); if (s) typeof s === 'number' ? q.scale.setScalar(s) : q.scale.set(...s); if (r) q.rotation.set(...r); q.castShadow = true; return q };
const surf = (x, y, k = 1) => [x * k, y * k, Math.sqrt(Math.max(0, 1 - x * x - y * y)) * k];
function curveTube(fn, r, m) { const pts = []; for (let i = 0; i <= 14; i++) { const [x, y] = fn(i / 14 * 2 - 1); pts.push(V3(...surf(x, y, 1.004))) } return mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 20, r, 7), m) }
export function makeBall(code, img) {
  const g = new THREE.Group(), b = new THREE.Group(); g.add(b); g.b = b; g.R = RAD[code]; g.code = code; b.scale.setScalar(g.R);
  const sg = new THREE.SphereGeometry(1, 56, 40), p = sg.attributes.position, uv = sg.attributes.uv; for (let i = 0; i < p.count; i++) uv.setXY(i, .5 + p.getX(i) * .5, .5 + p.getY(i) * .5);
  const body = mesh(sg, new THREE.MeshPhysicalMaterial({ map: flagTex(FLAG[code] || 'phl', img), roughness: .42, clearcoat: .55, clearcoatRoughness: .3, envMapIntensity: .75 })); body.receiveShadow = true; b.add(body);
  const white = new THREE.MeshPhysicalMaterial({ color: 0xffffff, roughness: .18, clearcoat: 1, envMapIntensity: .5, emissive: 0x9aa4c0, emissiveIntensity: .28 }), dark = std(0x0b0d18, { roughness: .15 }), iris = std(code === 'usa' ? 0x2a62c8 : 0x5a3218, { roughness: .25 }), ink = std(0x120f16, { roughness: .6 }), hl = new THREE.MeshBasicMaterial({ color: 0xffffff });
  const S = geo.sph(28); g.eyes = [];
  for (const d of [-1, 1]) {
    const e = new THREE.Group(); e.position.set(...surf(d * .33, .13, .93)); e.rotation.y = d * .3; e.rotation.x = -.1; const big = code === 'jun' ? 1.18 : 1; e.userData.k = big;
    e.add(mesh(S, ink, [0, 0, -.02], [.255, .33, .11])); e.add(mesh(S, white, [0, 0, .012], [.235, .31, .115]));
    const q = new THREE.Group(); q.position.z = .085; q.add(mesh(S, iris, [0, 0, 0], [.165, .215, .052])); q.add(mesh(S, dark, [0, .005, .018], [.115, .155, .045])); q.add(mesh(S, hl, [-.055, .09, .052], [.047, .06, .02])); q.add(mesh(S, hl, [.055, -.075, .05], [.022, .028, .014])); e.add(q); e.q = q;
    const br = mesh(new THREE.CapsuleGeometry(.036, .25, 4, 10), ink, [0, .43, .02], 1, [0, 0, Math.PI / 2]); const bp = new THREE.Group(); bp.add(br); e.add(bp); e.br = bp; b.add(e); g.eyes.push(e);
    const ch = new THREE.Mesh(geo.sph(16), new THREE.MeshBasicMaterial({ color: 0xff6b8a, transparent: true, opacity: .42, depthWrite: false })); ch.position.set(...surf(d * .6, -.2, .975)); ch.scale.set(.13, .075, .05); ch.rotation.y = d * .65; b.add(ch);
    const tr = mesh(geo.sph(12), new THREE.MeshPhysicalMaterial({ color: 0x9fd8ff, roughness: .05, transparent: true, opacity: .85, emissive: 0x4a90c0, emissiveIntensity: .4 }), [0, 0, 0], [.05, .075, .04]); tr.visible = false; b.add(tr); e.tear = tr;
  }
  g.smile = curveTube(u => [u * .2, -.36 - .085 * (1 - u * u)], .026, ink); g.frown = curveTube(u => [u * .17, -.45 + .075 * (1 - u * u)], .026, ink); g.flat = curveTube(u => [u * .15 + .02, -.4 + u * .025], .026, ink); b.add(g.smile, g.frown, g.flat);
  const mo = new THREE.Group(); mo.position.set(...surf(0, -.4, .955)); mo.rotation.x = .4; mo.add(mesh(S, ink, [0, 0, -.004], [.2, .2, .06])); mo.add(mesh(S, std(0x7a1420), [0, 0, .01], [.172, .172, .062])); mo.add(mesh(S, std(0xff7d8c), [0, -.075, .034], [.11, .075, .046])); b.add(mo); g.mouth = mo;
  // ---- costumes ----
  const B = new Build(), red = 0xd4202c, wh = 0xfdf6ec; const S0 = B.sph.bind(B), C0 = B.cyl.bind(B); B.sph = (c, p, s, r, gl, d = 26) => S0(c, p, s, r, gl, d); B.cyl = (c, p, s, r, gl, n = 26, t = 1) => C0(c, p, s, r, gl, n, t);
  const santa = (s = 1) => { B.tor(wh, [0, .72, 0], [.7 * s, .7 * s, .8 * s], [Math.PI / 2, 0, 0], false, .17); for (let i = 0; i < 9; i++) { const k = i / 8, a = k * k * 1.25; B.sph(red, [Math.sin(a) * .62 * k, .78 + Math.cos(a) * .82 * k, -.05], [lerp(.68, .13, k) * s, .2, lerp(.68, .13, k) * s]) } B.sph(wh, [.72, 1.02, -.05], .2) };
  if (code === 'phl') santa(); if (code === 'jun') { for (let i = 0; i < 26; i++) { const a = rnd(i) * 6.28, r = rnd(i * 3) * .62; B.cone(0x1c1410, [Math.cos(a) * r, .82 + .22 * (1 - r), Math.sin(a) * r - .08], [.13, .42, .13], [Math.sin(a) * r * 1.2, 0, -Math.cos(a) * r * 1.2]) } B.sph(0x1c1410, [0, .52, -.24], [.8, .56, .78]); B.tor(red, [0, -.72, 0], [.72, .72, 1], [Math.PI / 2, 0, 0], false, .2); }
  if (code === 'usa') { B.sph(0x1f3fa0, [0, .56, -.05], [.86, .58, .86]); B.cyl(0x1f3fa0, [0, .62, .78], [.46, .06, .46], [.12, 0, 0]); B.sph(0xffffff, [0, 1.13, -.05], .07); for (const d of [-1, 1]) B.cyl(0x111418, [d * .3, .92, .62], [.23, .05, .17], [1.15, 0, 0]); B.box(0x111418, [0, .93, .66], [.2, .04, .04]); for (let i = 0; i < 22; i++) { const a = i / 22 * 6.283; B.sph([0xff5a8a, 0xffd23f, 0xffffff, 0xff8a3c][i % 4], [Math.cos(a) * .82, -.66 + .06 * Math.sin(i), Math.sin(a) * .82], .125, null, false, 8) } }
  if (code === 'lol') { B.sph(0xd9d6d8, [0, .42, -.26], [.9, .66, .8]); B.sph(0xe4e1e4, [0, 1.1, -.25], .32); B.tor(0xc9a23c, [0, .92, -.22], [.24, .24, .5], [Math.PI / 2, 0, 0], false, .18); for (const d of [-1, 1]) B.tor(0xc9a23c, [d * .34, .1, 1.04], [.3, .33, .3], [-.05, d * .2, 0], false, .07); B.box(0xc9a23c, [0, .13, 1.1], [.12, .035, .035]); B.cone(0x7a3f96, [0, -.62, 0], [1.12, .75, 1.12], [0, 0, 0], false, 24); B.tor(0xf2c14e, [0, -.93, 0], [1.05, 1.05, .5], [Math.PI / 2, 0, 0], false, .06) }
  if (code === 'tit') { B.cone(0xd9b36a, [0, .92, -.05], [1.2, .55, 1.2], [0, 0, 0], false, 28); for (let i = 0; i < 4; i++) B.tor(0xa87c3a, [0, .7 + i * .13, -.05], [1.12 - i * .27, 1.12 - i * .27, .5], [Math.PI / 2, 0, 0], false, .03); for (const d of [-1, 1]) B.sph(0x3a3230, [d * .15, -.24, .98], [.19, .065, .07], [0, 0, d * -.25]) }
  if (code === 'ceb') { B.sph(0xe0372f, [0, .5, -.06], [.9, .56, .88]); B.tor(0xb81f1f, [0, .53, -.04], [.84, .84, 1], [Math.PI / 2 - .1, 0, 0], false, .1); B.cone(0xc22a22, [-.75, .45, -.62], [.15, .5, .08], [0, 0, 2]); for (let i = 0; i < 8; i++) B.sph(0xffffff, [Math.sin(i * .8) * .74, .82 + .1 * Math.cos(i * 2), Math.cos(i * .8) * .5], .05, null, false, 8); B.tor(0xf2c14e, [0, -.7, 0], [.74, .74, 1.1], [Math.PI / 2, 0, 0], false, .18) }
  if (code === 'ali') { B.cyl(0xf4efe2, [0, .84, -.02], [.66, .36, .66], [0, 0, 0], false, 32, .9); for (let i = 0; i < 16; i++) { const a = i / 16 * 6.283; B.star(0x1f8a5a, [Math.cos(a) * .63, .83, Math.sin(a) * .63 - .02], .08, [0, Math.PI / 2 - a, 0], false) } for (let i = 0; i < 24; i++) { const a = -1.15 + i / 23 * 2.3; B.sph(0x241a16, [Math.sin(a) * .66, -.72 + .3 * Math.abs(Math.sin(a)) ** 1.5, Math.cos(a) * .73], .13, null, false, 8) } }
  if (code === 'mam') { B.sph(0x2a1a14, [0, .37, -.2], [1.0, .78, .93]); B.sph(0x2a1a14, [0, -.2, -.6], [.84, .86, .54]); for (const d of [-1, 1]) B.sph(0x2a1a14, [d * .86, .02, -.12], [.24, .66, .42], [0, 0, d * -.12]); B.sph(0x2a1a14, [-.3, .8, .4], [.52, .2, .32], [.5, 0, .3]); for (let i = 0; i < 5; i++) B.sph(0xffffff, [.8 + Math.cos(i * 1.257) * .11, .5 + Math.sin(i * 1.257) * .11, .44], .085); B.sph(0xffd23f, [.82, .5, .5], .07); B.tor(0x2f8f86, [0, -.68, 0], [.76, .76, 1.1], [Math.PI / 2, 0, 0], false, .22) }
  if (code === 'ita') { santa(.98) }
  const kid = { car: 0xffc83d, k2: 0x3fb8a0, k3: 0xff6b5a }[code]; if (kid) { B.cone(kid, [.1, 1.2, 0], [.46, .95, .46], [0, 0, -.12], false, 20); B.sph(0xffffff, [.17, 1.7, 0], .13); for (let i = 0; i < 5; i++) B.star(0xffffff, [.1 + Math.sin(i * 1.3) * .3, .92 + .12 * (i % 3), Math.cos(i * 1.3) * .33], .07, [0, i * 1.3, 0], false) }
  const xi = +(/^x(\d)$/.exec(code) || [])[1]; if (xi) { if (xi % 3 === 0) { B.sph(0x2a1c16, [0, .42, -.26], [.92, .72, .84]); B.sph(0x2a1c16, [0, .15, -.6], [.7, .8, .5]) } else if (xi % 3 === 1) { B.cone(0xd9b36a, [0, .9, -.05], [1.05, .5, 1.05], [0, 0, 0], false, 24) } else { B.sph(0x221814, [0, .5, -.2], [.86, .56, .8]) } B.tor([0x2f8f86, 0xd4602c, 0x7a3f96, 0xc9a23c, 0x3f6fc0, 0xb8324a][xi - 1], [0, -.7, 0], [.75, .75, 1.1], [Math.PI / 2, 0, 0], false, .2) }
  if (B.lit.length) b.add(B.make({ rough: .8 }));
  g.visible = false; return g;
}
export function pose(g, t, o) { // o:{mood,talk,yaw,look,hop,roll,sleep}
  const m = o.mood || 'normal', tk = o.talk || 0, id = g.code.charCodeAt(0) + g.code.charCodeAt(1), b = g.b, R = g.R;
  const br = Math.sin(t * 2 + id) * .012, sq = tk * .055 + br; b.scale.set(R * (1 + sq * .5), R * (1 - sq), R * (1 + sq * .5)); b.position.y = R * (1 - sq) + (o.hop || 0);
  b.rotation.set((o.pitch || 0) - tk * .04, o.yaw || 0, (o.roll || 0) + Math.sin(t * 1.3 + id) * .018);
  const bl = ((t * .31 + rnd(id)) % 1) < .035 ? .13 : 1, L = { angry: .8, smug: .62, sad: .86, cry: .8, shock: 1.16, happy: .98, normal: .95 }[m] ?? 1;
  g.eyes.forEach((e, i) => {
    const d = i ? 1 : -1, k = e.userData.k; e.scale.set(k * (m === 'shock' ? 1.1 : 1), k * L * bl, k); e.q.position.x = cl(o.lx || 0, -1, 1) * .055; e.q.position.y = (o.ly || 0) * .06; e.q.scale.setScalar(m === 'shock' ? .74 : m === 'cry' || m === 'sad' ? 1.08 : 1);
    const bz = { angry: d * .42, sad: d * -.36, cry: d * -.42, smug: i ? .28 : -.05, shock: d * -.12 }[m] ?? d * -.06; e.br.rotation.z = bz; e.br.position.y = ({ angry: -.1, shock: .13, happy: .05, smug: i ? .08 : -.08, cry: .02 }[m] ?? 0) / Math.max(.3, L * bl); e.br.scale.y = 1 / Math.max(.3, L * bl);
    e.tear.visible = m === 'cry'; if (m === 'cry') { const ph = (t * .55 + i * .45) % 1, y = lerp(-.12, -.72, ph), x = d * lerp(.36, .44, ph); e.tear.position.set(...surf(x, y, 1.015)); e.tear.scale.set(.052, .085 * (1 - ph * .4), .04) }
  });
  const open = tk > .07; g.mouth.visible = open || m === 'shock'; const mo = open ? .28 + tk * .85 : .62; g.mouth.scale.set(m === 'shock' ? .75 : .8 + tk * .35, mo, 1);
  g.smile.visible = !g.mouth.visible && (m === 'happy' || m === 'smug'); g.frown.visible = !g.mouth.visible && (m === 'sad' || m === 'angry' || m === 'cry'); g.flat.visible = !g.mouth.visible && m === 'normal';
}
