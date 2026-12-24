// Push a dowel (gravity + 2 g extra axial push, like a hand) into a real socket of the end plate.
// Phase 1: dowel diameter window. Phase 2: alignment tolerance (lateral miss + tilt). Units mm.
import fs from 'node:fs'; import path from 'node:path';
import { here, cfg, makeWorld, readStl, addStaticMesh, pose, speed, qaxis, qrot, rad, L_MOVING, L_STATIC } from './common.mjs';

const w = await makeWorld([-9810, 0, 0]);
const { Jolt, bi } = w;
addStaticMesh(w, readStl(path.join(here, 'assets', 'plate_L.stl')));   // sockets open toward +X at x = T
const LEN = 60, DROP = 2.0, PUSH_G = 2.0;
const sy = cfg.ys[2], sz = cfg.socket_z;

function trial(D, miss, tiltDeg) {
  const phi = rad(tiltDeg);
  const u = [Math.cos(phi), Math.sin(phi), 0];
  const tip = [cfg.T + DROP, sy + miss, sz];
  const center = tip.map((t, i) => t + u[i] * LEN / 2);
  const shape = new Jolt.CylinderShape(LEN / 2, D / 2, 0.05);
  const bcs = new Jolt.BodyCreationSettings(shape, new Jolt.RVec3(...center), new Jolt.Quat(...qaxis([0, 0, 1], phi - Math.PI / 2)), Jolt.EMotionType_Dynamic, L_MOVING);
  bcs.mFriction = 0.4; bcs.mAllowSleeping = false; bcs.mAngularDamping = 4;
  const body = bi.CreateBody(bcs); bi.AddBody(body.GetID(), Jolt.EActivation_Activate);
  const mass = 1 / body.GetMotionProperties().GetInverseMass();
  let calm = 0, steps = 0;
  for (; steps < 900; steps++) {
    body.AddForce(new Jolt.Vec3(-PUSH_G * 9810 * mass, 0, 0));
    w.jolt.Step(1 / 240, 2);
    calm = speed(pose(w, body).v) < 2 ? calm + 1 : 0;
    if (calm > 40) break;
  }
  const s = pose(w, body), ax = qrot(s.q, [0, 1, 0]);
  const dir = ax[0] >= 0 ? 1 : -1;
  const tipX = s.p[0] - dir * ax[0] * LEN / 2;
  const depth = cfg.T - tipX;
  const tilt = Math.acos(Math.min(1, Math.abs(ax[0]))) * 180 / Math.PI;
  bi.RemoveBody(body.GetID()); bi.DestroyBody(body.GetID());
  const seated = depth >= cfg.depth - 0.12 && tilt < 1.0;
  return { D, miss, tiltDeg, depth: +depth.toFixed(2), endTilt: +tilt.toFixed(2),
           result: seated ? 'SEATED' : depth < 0.5 ? 'stuck on face' : 'JAMMED', steps };
}

const out = { cfg, phase1: [], phase2: [] };
console.log(`bore ${cfg.bore} mm | depth ${cfg.depth} mm | lead-in ${cfg.chamfer} mm | dowel pushed with 3 g, no hand misalignment`);
console.log('PHASE 1 - dowel diameter window (aligned, no tilt)');
for (const D of [21.6, 21.8, 22.0, 22.1, 22.2, 22.3, 22.4, 22.5]) {
  const r = trial(D, 0, 0); out.phase1.push(r);
  console.log(`  D=${D.toFixed(1)}  depth=${r.depth.toFixed(2)} mm  ${r.result}`);
}
console.log('PHASE 2 - alignment tolerance, D=22.0 and D=22.2  (S=seated J=jammed F=stuck on face)');
for (const D of [22.0, 22.2]) {
  for (const miss of [0, 0.5, 0.75, 1.0, 1.5, 2.0]) {
    const cells = [0, 1, 2, 4].map(t => { const r = trial(D, miss, t); out.phase2.push(r); return r.result === 'SEATED' ? 'S' : r.result === 'JAMMED' ? 'J' : 'F'; });
    console.log(`  D=${D}  miss ${miss.toFixed(2)} mm  tilt 0/1/2/4 deg: ${cells.join(' ')}`);
  }
}
fs.writeFileSync(path.join(here, 'results', 'dowel_socket.json'), JSON.stringify(out, null, 1));
