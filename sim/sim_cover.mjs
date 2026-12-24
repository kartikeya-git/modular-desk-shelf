// Drop the top cover (106 convex pieces built from the real CAD solid) onto 6 dowels that rest in the real
// sockets of two legs. Monte-Carlo over dowel diameter, dowel play in the bores, and how sloppily you place it.
// Units mm. Gravity is reduced so the drop speed stays below one band-thickness per step.
import fs from 'node:fs'; import path from 'node:path';
import { here, cfg, makeWorld, readStl, addStaticMesh, pose, speed, qaxis, qmul, qrot, rad, L_MOVING, L_STATIC } from './common.mjs';

const N = +(process.argv[2] || 24), TAG = process.argv[3] || 'baseline';
const DMIN = +(process.env.DMIN || 21.8), DMAX = +(process.env.DMAX || 22.1), MIS = +(process.env.MIS || 2), PJ = +(process.env.PJ || 0.1);
const hulls = JSON.parse(fs.readFileSync(path.join(here, 'assets', 'cover_hulls.json'), 'utf8'));
const w = await makeWorld([0, 0, -3000]);
const { Jolt, bi } = w;
addStaticMesh(w, readStl(path.join(here, 'assets', 'plate_L.stl')));
addStaticMesh(w, readStl(path.join(here, 'assets', 'plate_R.stl')));

// compound cover shape (origin = (cover_x, 0, socket_z) in world)
const comp = new Jolt.StaticCompoundShapeSettings();
for (const pts of hulls) {
  const hs = new Jolt.ConvexHullShapeSettings();
  const arr = hs.get_mPoints();
  for (const p of pts) arr.push_back(new Jolt.Vec3(p[0], p[1], p[2]));
  hs.mMaxConvexRadius = 0.05;
  comp.AddShape(new Jolt.Vec3(0, 0, 0), new Jolt.Quat(0, 0, 0, 1), hs, 0);
}
const cr = comp.Create(); if (cr.HasError()) throw new Error(cr.GetError().c_str());
const coverShape = cr.Get();

let seed = 12345; const rnd = () => (seed = (seed * 1664525 + 1013904223) >>> 0) / 4294967296;
const U = (a, b) => a + (b - a) * rnd();
const dowelLen = cfg.G + 2 * cfg.depth, dowelX = cfg.T + cfg.G / 2;
const crownR = cfg.cover_cut / 2;
const rows = [];
const t0 = Date.now();
for (let n = 0; n < N; n++) {
  const dowels = [], Ds = [];
  for (let i = 0; i < 6; i++) {
    const D = U(DMIN, DMAX), sag = Math.max(0, (cfg.bore - D) / 2);
    Ds.push(D);
    // socket pitch error (printing) + dowel play inside the bore; the dowel lies on the bottom of its bores
    const y = cfg.ys[i] + U(-PJ, PJ) + U(-sag, sag), z = cfg.socket_z - sag;
    const shapeD = new Jolt.CylinderShape(dowelLen / 2, D / 2, 0.05);
    const bcD = new Jolt.BodyCreationSettings(shapeD, new Jolt.RVec3(dowelX, y, z), new Jolt.Quat(...qaxis([0, 0, 1], -Math.PI / 2)), Jolt.EMotionType_Static, L_STATIC);
    bcD.mFriction = 0.4;
    const b = bi.CreateBody(bcD);
    bi.AddBody(b.GetID(), Jolt.EActivation_DontActivate); dowels.push(b);
  }
  // sloppy placement: lateral miss up to +-2 mm, yaw +-1.5 deg, x within the end gap
  const dx = U(-0.2, 0.2), dy = U(-MIS, MIS), yaw = rad(U(-1.5, 1.5));
  const z0 = cfg.socket_z + 12.5;
  const bc = new Jolt.BodyCreationSettings(coverShape, new Jolt.RVec3(cfg.cover_x + dx, dy, z0), new Jolt.Quat(...qaxis([0, 0, 1], yaw)), Jolt.EMotionType_Dynamic, L_MOVING);
  bc.mFriction = 0.4; bc.mAllowSleeping = false; bc.mMotionQuality = Jolt.EMotionQuality_LinearCast;
  bc.mLinearDamping = 0.2; bc.mAngularDamping = 1.0;
  const cover = bi.CreateBody(bc); bi.AddBody(cover.GetID(), Jolt.EActivation_Activate);
  let calm = 0, steps = 0;
  for (; steps < 3000; steps++) {
    w.jolt.Step(1 / 480, 2);
    calm = speed(pose(w, cover).v) < 0.5 ? calm + 1 : 0;
    if (calm > 120) break;
  }
  const s = pose(w, cover);
  const yawEnd = 2 * Math.atan2(s.q[2], s.q[3]) * 180 / Math.PI;
  const rollPitch = Math.hypot(...qrot(s.q, [0, 0, 1]).slice(0, 2)) ; // tilt of cover z-axis
  const maxD = Math.max(...Ds);
  const sagMin = Math.max(0, (cfg.bore - maxD) / 2);
  const expected = -(crownR - (maxD / 2 - sagMin));             // dz when the crown rests on the highest dowel
  const res = { n, maxD: +maxD.toFixed(2), startDy: +dy.toFixed(2), startYaw: +(yaw * 180 / Math.PI).toFixed(2),
    dz: +(s.p[2] - cfg.socket_z).toFixed(2), expected: +expected.toFixed(2), dy: +s.p[1].toFixed(2), dx: +(s.p[0] - cfg.cover_x).toFixed(2),
    yaw: +yawEnd.toFixed(2), tilt: +(rollPitch * 180 / Math.PI).toFixed(2), steps };
  res.state = (res.dz < res.expected + 0.15 && res.dz > res.expected - 0.25 && Math.abs(res.dy) < 0.4 && res.tilt < 0.3) ? 'NESTED'
            : res.dz > 1.0 ? 'PERCHED on dowels' : 'partly seated';
  rows.push(res);
  bi.RemoveBody(cover.GetID()); bi.DestroyBody(cover.GetID());
  for (const d of dowels) { bi.RemoveBody(d.GetID()); bi.DestroyBody(d.GetID()); }
}
fs.writeFileSync(path.join(here, 'results', `cover_${TAG}.json`), JSON.stringify(rows, null, 1));
const cnt = k => rows.filter(r => r.state === k).length;
console.log(`[${TAG}] ${N} drops in ${((Date.now() - t0) / 1000).toFixed(0)} s: NESTED ${cnt('NESTED')}, partly seated ${cnt('partly seated')}, PERCHED ${cnt('PERCHED on dowels')}`);
console.log('  start dy | dz (expected) | end dy | yaw | tilt | state');
for (const r of rows) console.log(`  ${String(r.startDy).padStart(5)} | ${String(r.dz).padStart(5)} (${String(r.expected).padStart(5)}) | ${String(r.dy).padStart(5)} | ${String(r.yaw).padStart(5)} | ${String(r.tilt).padStart(4)} | ${r.state}`);
