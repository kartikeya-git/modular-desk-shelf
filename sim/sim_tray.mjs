// Slide the tray into the slots of two legs (hand-guided: constant -Y speed, other DOFs free), then load it.
// Monte-Carlo over print/placement errors. Units mm, grams.
import fs from 'node:fs'; import path from 'node:path';
import { here, makeWorld, readStl, meshShape, staticBody, pose, speed, qaxis, qmul, qrot, rad, L_MOVING } from './common.mjs';

const cfg = JSON.parse(fs.readFileSync(path.join(here, 'assets', 'tray_config.json'), 'utf8'));
const N = +(process.argv[2] || 30), TAG = process.argv[3] || 'nominal';
const RUNG = +(process.env.RUNG ?? cfg.rungs.findIndex(z => Math.abs(z - cfg.zb) < 0.01)); const ZB = cfg.rungs[RUNG];
const R = { // scenario ranges
  nominal:   { tExtra: [-0.10, 0.15], legDz: 0.15, bayErr: 1.0, off: 0.6, yaw: 1.5, tilt: 0.5, startDz: 0.35 },
  sloppy:    { tExtra: [-0.10, 0.15], legDz: 0.15, bayErr: 1.0, off: 1.0, yaw: 4.0, tilt: 1.5, startDz: 0.9 },
  tolstack:  { tExtra: [0.25, 0.45],  legDz: 0.20, bayErr: 1.0, off: 0.6, yaw: 1.5, tilt: 0.5, startDz: 0.35 },
  perfect:   { tExtra: [0, 0.001], legDz: 0.001, bayErr: 0.001, off: 0.001, yaw: 0.001, tilt: 0.001, startDz: 0.05 },
  notilt:    { tExtra: [-0.10, 0.15], legDz: 0.15, bayErr: 1.0, off: 0.6, yaw: 1.5, tilt: 0.001, startDz: 0.35 },
  noyaw:     { tExtra: [-0.10, 0.15], legDz: 0.15, bayErr: 1.0, off: 0.6, yaw: 0.001, tilt: 0.5, startDz: 0.35 },
  nobay:     { tExtra: [-0.10, 0.15], legDz: 0.15, bayErr: 0.001, off: 0.6, yaw: 1.5, tilt: 0.5, startDz: 0.35 },
  toothick:  { tExtra: [0.55, 0.75],  legDz: 0.20, bayErr: 1.0, off: 0.6, yaw: 1.5, tilt: 0.5, startDz: 0.35 },
}[TAG];
const REL = +(process.env.REL || 100);   // mm engaged before the hand lets go
const w = await makeWorld([0, 0, -9810]);
const { Jolt, bi } = w;
const shapeL = meshShape(w, readStl(path.join(here, 'assets', 'tray_leg_L.stl'))), shapeR = meshShape(w, readStl(path.join(here, 'assets', 'tray_leg_R.stl')));
const vel = new Jolt.Vec3(0, 0, 0), avel = new Jolt.Vec3(0, 0, 0);
let seed = 987654; const rnd = () => (seed = (seed * 1664525 + 1013904223) >>> 0) / 4294967296;
const U = (a, b) => a + (b - a) * rnd();
const yStop = -cfg.W / 2 + cfg.back_wall;           // slot back wall face
const tw = cfg.bay + 2 * cfg.engage;

function makeTray(tExtra) {
  const comp = new Jolt.StaticCompoundShapeSettings();
  for (const pts of cfg.rails) {                                    // nose-tapered rails as convex hulls
    const hs = new Jolt.ConvexHullShapeSettings();
    for (const [x, y, z] of pts) hs.mPoints.push_back(new Jolt.Vec3(x, y, z + (z > 0 ? tExtra : 0)));
    hs.mDensity = 1.24e-3; hs.mMaxConvexRadius = 0.05;
    comp.AddShape(new Jolt.Vec3(0, 0, 0), new Jolt.Quat(0, 0, 0, 1), hs, 0);
  }
  for (const [cx, cy, cz, hx, hy, hz] of cfg.boxes) {   // everything except the rail boxes
    const h2 = hz, c2 = cz;
    const bs = new Jolt.BoxShapeSettings(new Jolt.Vec3(hx, hy, h2), 0.05);
    bs.mDensity = 1.24e-3;                                          // PLA, g/mm^3
    comp.AddShape(new Jolt.Vec3(cx, cy, c2), new Jolt.Quat(0, 0, 0, 1), bs, 0);
  }
  const r = comp.Create(); if (r.HasError()) throw new Error(r.GetError().c_str());
  return r.Get();
}

const rows = [];
const t0 = Date.now();
for (let n = 0; n < N; n++) {
  const eL = U(-R.legDz, R.legDz), eR = U(-R.legDz, R.legDz), eBay = U(-R.bayErr, R.bayErr);
  const bL = staticBody(w, shapeL, [0, 0, eL]);
  const bR = staticBody(w, shapeR, [eBay, 0, eR]);
  const tExtra = U(...R.tExtra);
  const shape = makeTray(tExtra);
  const xc = cfg.T + (cfg.bay + eBay) / 2 + U(-R.off, R.off);
  const yaw = rad(U(-R.yaw, R.yaw)), roll = rad(U(-R.tilt, R.tilt)), pitch = rad(U(-R.tilt, R.tilt));
  const z0 = ZB + U(0.02, R.startDz);                           // a hand never pushes the rail into the solid below the slot
  const q = qmul(qmul(qaxis([0, 0, 1], yaw), qaxis([1, 0, 0], roll)), qaxis([0, 1, 0], pitch));
  const bcs = new Jolt.BodyCreationSettings(shape, new Jolt.RVec3(xc, cfg.W / 2 + 8, z0), new Jolt.Quat(...q), Jolt.EMotionType_Dynamic, L_MOVING);
  bcs.mFriction = 0.4; bcs.mAllowSleeping = false; bcs.mAngularDamping = 2.0;
  const tray = bi.CreateBody(bcs); bi.AddBody(tray.GetID(), Jolt.EActivation_Activate);
  bi.SetGravityFactor(tray.GetID(), 0);
  const id = tray.GetID(), V = 40;                                  // mm/s hand speed
  let steps = 0, stalled = 0, lastY = 1e9;
  for (; steps < 2400; steps++) {
    const s = pose(w, tray);
    if (s.p[1] < cfg.W / 2 - REL) bi.SetGravityFactor(id, 1);        // hand lets go once it is in the slots
    vel.Set(s.v[0], -V, s.v[2]); bi.SetLinearVelocity(id, vel);
    if (s.p[1] > cfg.W / 2 - 30) { const y2 = 2 * Math.atan2(s.q[2], s.q[3]); avel.Set(0, 0, -3.0 * y2); bi.SetAngularVelocity(id, avel); }   // hand aligns the tray by eye until it is ~30 mm in
    w.jolt.Step(1 / 240, 2);
    if (process.env.TRACE && n === +process.env.TRACE && steps % 40 === 0) console.log(steps, 'y', s.p[1].toFixed(1), 'x', s.p[0].toFixed(2), 'z', s.p[2].toFixed(2), 'yaw', (2*Math.atan2(s.q[2], s.q[3])*180/Math.PI).toFixed(2), 'vy', s.v[1].toFixed(1), 'tiltX', (2*Math.atan2(s.q[0], s.q[3])*180/Math.PI).toFixed(2), 'tiltY', (2*Math.atan2(s.q[1], s.q[3])*180/Math.PI).toFixed(2));
    if (s.p[1] < yStop + 0.3) break;
    stalled = Math.abs(s.p[1] - lastY) < 0.002 ? stalled + 1 : 0; lastY = s.p[1];
    if (stalled > 120) break;
  }
  // let go and settle
  bi.SetGravityFactor(id, 1); vel.Set(0, 0, 0); bi.SetLinearVelocity(id, vel);
  for (let k = 0; k < 480; k++) w.jolt.Step(1 / 240, 2);
  const s = pose(w, tray);
  const yaw2 = 2 * Math.atan2(s.q[2], s.q[3]) * 180 / Math.PI;
  const res = { n, tExtra: +tExtra.toFixed(2), eL: +eL.toFixed(2), eR: +eR.toFixed(2), eBay: +eBay.toFixed(2), startYaw: +(yaw * 180 / Math.PI).toFixed(1),
    toStop: +(s.p[1] - yStop).toFixed(2), dz: +(s.p[2] - ZB - (eL + eR) / 2).toFixed(2), yawEnd: +yaw2.toFixed(2), steps };
  res.state = (res.toStop <= 0.6 && Math.abs(res.dz) < 1.0) ? 'SEATED' : res.toStop <= 0.6 ? 'fell out' : s.p[1] > cfg.W / 2 + 4 ? 'never entered' : 'JAMMED';
  rows.push(res);
  for (const b of [tray, bL, bR]) { bi.RemoveBody(b.GetID()); bi.DestroyBody(b.GetID()); }
}
fs.writeFileSync(path.join(here, 'results', `tray_${TAG}_r${RUNG}.json`), JSON.stringify(rows, null, 1));
const cnt = k => rows.filter(r => r.state === k).length;
console.log(`[${TAG} rung ${RUNG} z=${ZB.toFixed(1)}] ${N} insertions (${((Date.now() - t0) / 1000).toFixed(0)} s): SEATED ${cnt('SEATED')}, JAMMED ${cnt('JAMMED')}, never entered ${cnt('never entered')}`);
const bad = rows.filter(r => r.state !== 'SEATED').slice(0, 4);
for (const b of bad) console.log('   fail:', JSON.stringify(b));
