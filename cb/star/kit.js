// ---------- shared maths + geometry kit ----------
import * as THREE from 'three';
import { mergeGeometries } from 'three/examples/jsm/utils/BufferGeometryUtils.js';
export const cl = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x)), lerp = (a, b, t) => a + (b - a) * t, P = (t, a, d) => cl((t - a) / d);
export const eIO = x => x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2, eO = x => 1 - Math.pow(1 - x, 3), sm = x => x * x * (3 - 2 * x);
export const eB = x => 1 + 2.70158 * Math.pow(x - 1, 3) + 1.70158 * Math.pow(x - 1, 2);
export const rnd = s => { const x = Math.sin(s * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x) };
export const V3 = (x, y, z) => new THREE.Vector3(x, y, z);
const G = {};
export const geo = {
  sph: (d = 16) => G['s' + d] ||= new THREE.SphereGeometry(1, d, Math.max(6, d * .7 | 0)),
  box: () => G.b ||= new THREE.BoxGeometry(1, 1, 1),
  cyl: (n = 12, t = 1) => G['c' + n + t] ||= new THREE.CylinderGeometry(t, 1, 1, n),
  cone: (n = 12) => G['k' + n] ||= new THREE.ConeGeometry(1, 1, n),
  tor: (r = .2, a = 6.2832) => G['t' + r + a] ||= new THREE.TorusGeometry(1, r, 8, 28, a),
};
// 5-pointed puffy star
export function starGeo(R = 1, r = .42, d = .32) {
  const pos = [], o = []; for (let i = 0; i < 10; i++) { const a = Math.PI / 2 + i * Math.PI / 5, q = i % 2 ? r : R; o.push([Math.cos(a) * q, Math.sin(a) * q]) }
  for (let i = 0; i < 10; i++) { const A = o[i], B = o[(i + 1) % 10]; pos.push(0, 0, d, A[0], A[1], 0, B[0], B[1], 0, 0, 0, -d, B[0], B[1], 0, A[0], A[1], 0) }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.computeVertexNormals(); return g;
}
// builder: collects coloured primitives and merges them to two meshes (lit + glowing)
export class Build {
  constructor() { this.lit = []; this.glow = []; this.m = new THREE.Matrix4() }
  at(x, y, z, ry = 0, s = 1, fn) { const old = this.m.clone(); this.m.multiply(new THREE.Matrix4().compose(V3(x, y, z), new THREE.Quaternion().setFromEuler(new THREE.Euler(0, ry, 0)), V3(s, s, s))); fn(this); this.m = old; return this }
  add(g, color, p = [0, 0, 0], s = [1, 1, 1], r = [0, 0, 0], glow = false, jitter = 0) {
    r ||= [0, 0, 0];
    let q = g.index ? g.toNonIndexed() : g.clone(); q.deleteAttribute('uv');
    if (typeof s === 'number') s = [s, s, s];
    q.applyMatrix4(new THREE.Matrix4().compose(V3(...p), new THREE.Quaternion().setFromEuler(new THREE.Euler(...r)), V3(...s))); q.applyMatrix4(this.m);
    const c = new THREE.Color(color), n = q.attributes.position.count, a = new Float32Array(n * 3); for (let i = 0; i < n; i++) { const j = jitter ? 1 + jitter * (rnd(Math.floor(i / 3) + this.lit.length * 7) - .5) : 1; a[i * 3] = c.r * j; a[i * 3 + 1] = c.g * j; a[i * 3 + 2] = c.b * j }
    q.setAttribute('color', new THREE.BufferAttribute(a, 3)); (glow ? this.glow : this.lit).push(q); return this;
  }
  box(c, p, s, r, gl, j) { return this.add(geo.box(), c, p, s, r, gl, j) }
  sph(c, p, s, r, gl, d = 14) { return this.add(geo.sph(d), c, p, s, r, gl) }
  cyl(c, p, s, r, gl, n = 12, t = 1) { return this.add(geo.cyl(n, t), c, p, s, r, gl) }
  cone(c, p, s, r, gl, n = 12) { return this.add(geo.cone(n), c, p, s, r, gl) }
  tor(c, p, s, r, gl, th = .2, a = 6.2832) { return this.add(geo.tor(th, a), c, p, s, r, gl) }
  star(c, p, s, r, gl = true) { return this.add(STAR, c, p, s, r, gl) }
  make(o = {}) {
    const g = new THREE.Group();
    if (this.lit.length) { const m = new THREE.Mesh(mergeGeometries(this.lit), new THREE.MeshStandardMaterial({ vertexColors: true, roughness: o.rough ?? .85, metalness: o.metal ?? 0 })); m.castShadow = o.cast !== false; m.receiveShadow = true; g.add(m); g.lit = m }
    if (this.glow.length) { const m = new THREE.Mesh(mergeGeometries(this.glow), new THREE.MeshBasicMaterial({ vertexColors: true })); g.add(m); g.glow = m }
    return g;
  }
}
export const STAR = starGeo();
let HT; export const haloTex = () => { if (HT) return HT; const c = document.createElement('canvas'); c.width = c.height = 128; const x = c.getContext('2d'), g = x.createRadialGradient(64, 64, 0, 64, 64, 64); g.addColorStop(0, 'rgba(255,255,255,1)'); g.addColorStop(.18, 'rgba(255,255,255,.55)'); g.addColorStop(.45, 'rgba(255,255,255,.16)'); g.addColorStop(1, 'rgba(255,255,255,0)'); x.fillStyle = g; x.fillRect(0, 0, 128, 128); HT = new THREE.CanvasTexture(c); HT.generateMipmaps = false; HT.minFilter = THREE.LinearFilter; return HT };
export function halo(color, size, op = .8) { const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: haloTex(), color, transparent: true, opacity: op, blending: THREE.AdditiveBlending, depthWrite: false, fog: false })); s.scale.setScalar(size); return s }
export function points(list, size, op = .9) { // list: [x,y,z,color]
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(list.flatMap(l => l.slice(0, 3)), 3)); const c = new THREE.Color(); g.setAttribute('color', new THREE.Float32BufferAttribute(list.flatMap(l => { c.set(l[3]); return [c.r, c.g, c.b] }), 3));
  const p = new THREE.Points(g, new THREE.PointsMaterial({ map: haloTex(), size, vertexColors: true, transparent: true, opacity: op, blending: THREE.AdditiveBlending, depthWrite: false, fog: false })); p.frustumCulled = false; return p;
}
