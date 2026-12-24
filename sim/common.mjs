// Shared Jolt setup. Units: millimetres (so Jolt's 0.02 slop = 0.02 mm), gravity 9810 mm/s^2.
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import initJolt from 'jolt-physics';

export const here = path.dirname(fileURLToPath(import.meta.url));
export const cfg = JSON.parse(fs.readFileSync(path.join(here, 'assets', 'config.json'), 'utf8'));
export const L_STATIC = 0, L_MOVING = 1;

export async function makeWorld(gravity = [0, 0, -9810]) {
  const Jolt = await initJolt();
  const settings = new Jolt.JoltSettings();
  const of = new Jolt.ObjectLayerPairFilterTable(2);
  of.EnableCollision(L_STATIC, L_MOVING);
  of.EnableCollision(L_MOVING, L_MOVING);
  const bp0 = new Jolt.BroadPhaseLayer(0), bp1 = new Jolt.BroadPhaseLayer(1);
  const bpi = new Jolt.BroadPhaseLayerInterfaceTable(2, 2);
  bpi.MapObjectToBroadPhaseLayer(L_STATIC, bp0);
  bpi.MapObjectToBroadPhaseLayer(L_MOVING, bp1);
  settings.mObjectLayerPairFilter = of;
  settings.mBroadPhaseLayerInterface = bpi;
  settings.mObjectVsBroadPhaseLayerFilter = new Jolt.ObjectVsBroadPhaseLayerFilterTable(bpi, 2, of, 2);
  const jolt = new Jolt.JoltInterface(settings);
  Jolt.destroy(settings);
  const ps = jolt.GetPhysicsSystem();
  ps.SetGravity(new Jolt.Vec3(...gravity));
  const bi = ps.GetBodyInterface();
  return { Jolt, jolt, ps, bi };
}

export function readStl(file) {
  const b = fs.readFileSync(file);
  const n = b.readUInt32LE(80);
  const tris = new Float32Array(n * 9);
  for (let i = 0; i < n; i++) {
    const o = 84 + i * 50 + 12;
    for (let k = 0; k < 9; k++) tris[i * 9 + k] = b.readFloatLE(o + k * 4);
  }
  return tris;
}

export function addStaticMesh(w, tris, friction = 0.4, pos = [0, 0, 0]) {
  const { Jolt, bi } = w;
  const n = tris.length / 9;
  const list = new Jolt.TriangleList(); list.resize(n);
  for (let i = 0; i < n; i++) {
    const t = list.at(i);
    for (let k = 0; k < 3; k++) { const v = t.get_mV(k); v.x = tris[i*9+k*3]; v.y = tris[i*9+k*3+1]; v.z = tris[i*9+k*3+2]; }
  }
  const ss = new Jolt.MeshShapeSettings(list);
  const r = ss.Create(); if (r.HasError()) throw new Error(r.GetError().c_str());
  const bcs = new Jolt.BodyCreationSettings(r.Get(), new Jolt.RVec3(...pos), new Jolt.Quat(0, 0, 0, 1), Jolt.EMotionType_Static, L_STATIC);
  bcs.mFriction = friction;
  const body = bi.CreateBody(bcs); bi.AddBody(body.GetID(), Jolt.EActivation_DontActivate);
  Jolt.destroy(list);
  return body;
}

// ---- tiny quaternion helpers ([x,y,z,w]) ----
export const qmul = (a, b) => [
  a[3]*b[0]+a[0]*b[3]+a[1]*b[2]-a[2]*b[1], a[3]*b[1]-a[0]*b[2]+a[1]*b[3]+a[2]*b[0],
  a[3]*b[2]+a[0]*b[1]-a[1]*b[0]+a[2]*b[3], a[3]*b[3]-a[0]*b[0]-a[1]*b[1]-a[2]*b[2]];
export const qaxis = (ax, ang) => { const s = Math.sin(ang/2); return [ax[0]*s, ax[1]*s, ax[2]*s, Math.cos(ang/2)]; };
export const qrot = (q, v) => { // rotate vector v by q
  const [x,y,z,w] = q, [vx,vy,vz] = v;
  const tx = 2*(y*vz - z*vy), ty = 2*(z*vx - x*vz), tz = 2*(x*vy - y*vx);
  return [vx + w*tx + (y*tz - z*ty), vy + w*ty + (z*tx - x*tz), vz + w*tz + (x*ty - y*tx)];
};
export const rad = d => d * Math.PI / 180;

export function addCylinder(w, { radius, length, pos, quat, type, friction = 0.4, layer }) {
  const { Jolt, bi } = w;
  const shape = new Jolt.CylinderShape(length / 2, radius, 0.05);
  const bcs = new Jolt.BodyCreationSettings(shape, new Jolt.RVec3(...pos), new Jolt.Quat(...quat), type, layer);
  bcs.mFriction = friction; bcs.mAllowSleeping = false;
  const body = bi.CreateBody(bcs);
  bi.AddBody(body.GetID(), type === Jolt.EMotionType_Static ? Jolt.EActivation_DontActivate : Jolt.EActivation_Activate);
  return body;
}

export function pose(w, body) {
  const { bi } = w, id = body.GetID();
  const p = bi.GetPosition(id), q = bi.GetRotation(id), v = bi.GetLinearVelocity(id);
  return { p: [p.GetX(), p.GetY(), p.GetZ()], q: [q.GetX(), q.GetY(), q.GetZ(), q.GetW()], v: [v.GetX(), v.GetY(), v.GetZ()] };
}
export const speed = v => Math.hypot(...v);

// ---- reusable mesh shape (build once, make many bodies) ----
export function meshShape(w, tris) {
  const { Jolt } = w;
  const n = tris.length / 9;
  const list = new Jolt.TriangleList(); list.resize(n);
  for (let i = 0; i < n; i++) {
    const t = list.at(i);
    for (let k = 0; k < 3; k++) { const v = t.get_mV(k); v.x = tris[i*9+k*3]; v.y = tris[i*9+k*3+1]; v.z = tris[i*9+k*3+2]; }
  }
  const r = new Jolt.MeshShapeSettings(list).Create(); if (r.HasError()) throw new Error(r.GetError().c_str());
  Jolt.destroy(list);
  return r.Get();
}
export function staticBody(w, shape, pos = [0, 0, 0], friction = 0.4) {
  const { Jolt, bi } = w;
  const bcs = new Jolt.BodyCreationSettings(shape, new Jolt.RVec3(...pos), new Jolt.Quat(0, 0, 0, 1), Jolt.EMotionType_Static, L_STATIC);
  bcs.mFriction = friction;
  const body = bi.CreateBody(bcs); bi.AddBody(body.GetID(), Jolt.EActivation_DontActivate);
  Jolt.destroy(bcs);
  return body;
}
