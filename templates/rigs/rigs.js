/* ===== LAYERED SCENES rig library (GSAP 3). Loaded by compose.py pages. =====
   Every layer <id> has three elements:
     #id      .ly  ground mover   (x/y travel on the floor; carries its shadow)
     #id_sh   .sh  floor shadow   (cast silhouette + contact/AO ellipse) - child of #id, never leaves the floor
     #id_b    .bd  body           (drop / bob / squash / pivot rotation / spin; transform-origin = layer pivot)
   Children declared with "attach":"ly" live in #id (do NOT bob with the body: wheels), default "bd" (move with body).
   Constraints (wheel spin from travel, fan spin, curtain sway, bob) are pure functions of time / other
   transforms, evaluated in tl.onUpdate, so they are exact under HyperFrames seek/snapshot/render.            */
const RIG = { cons: [], cam: { x: 540, y: 960, k: 1, r: 0 } };
const $ = id => document.getElementById(id);
const gp = (el, p) => gsap.getProperty(el, p);
const constrain = fn => RIG.cons.push(fn);

/* ---- camera with true depth parallax: each .cam wrapper has data-z (1 = set plane, <1 nearer, >1 farther).
   plane parallax p = 1/z;  plane zoom kl = 1 + (k-1)p;  plane look-at = 540 + (cx-540)p.               */
function applyCam() {
  const c = RIG.cam;
  document.querySelectorAll('.cam').forEach(w => {
    const p = 1 / parseFloat(w.dataset.z || 1);
    const kl = 1 + (c.k - 1) * p, xl = 540 + (c.x - 540) * p, yl = 960 + (c.y - 960) * p;
    w.style.transform = `translate(${540 - xl * kl}px, ${960 - yl * kl}px) scale(${kl})` + (c.r ? ` rotate(${c.r * p}deg)` : '');
  });
}
/* camera move: tl, t, dur, {x,y,k,r}, ease */
const camTo = (tl, t, dur, to, ease = 'sine.inOut') => tl.to(RIG.cam, Object.assign({ duration: dur, ease }, to), t);

/* ---- wheels: rotation = travel / radius (rad). r = wheel radius in on-screen px of the parent's local space.
   travel is read from the PARENT ground mover, so wheels can never slip whatever ease the travel uses. */
function spinWheel(wheelIds, parentId, r, dir = 1) {
  const P = $(parentId), x0 = { v: null };
  constrain(() => {
    if (x0.v === null) x0.v = 0;              // travel measured from the mover's rest x (=0 in GSAP space)
    const deg = dir * (gp(P, 'x') - x0.v) / r * 180 / Math.PI;
    wheelIds.forEach(w => gsap.set($(w + '_b'), { rotation: deg }));
  });
}
/* suspension bob tied to travel distance (bumps per px) + small time jitter */
function bob(bodyId, moverId, amp = 3, wave = 140, rockDeg = 0.6) {
  const B = $(bodyId + '_b'), M = $(moverId);
  constrain(t => {
    const d = gp(M, 'x');
    const moving = Math.min(1, Math.abs(d) / 60);
    gsap.set(B, { y: -Math.abs(Math.sin(d / wave * Math.PI)) * amp * moving, rotation: Math.sin(d / wave * 1.7) * rockDeg * moving });
  });
}
/* continuous rotation: fan blades (deg/s), optional spin-up */
function fanSpin(id, degPerSec = 900, t0 = 0, spinUp = 0) {
  const B = $(id + '_b');
  constrain(t => {
    const u = Math.max(0, t - t0);
    const ang = spinUp > 0 && u < spinUp ? degPerSec * u * u / (2 * spinUp) : degPerSec * (u - spinUp / 2);
    gsap.set(B, { rotation: ang % 360 });
  });
}
/* curtain: skewX + scaleX breathing about a top pivot (set pivot [.5,0] in the spec) */
function curtainSway(id, amp = 2.2, period = 2.6) {
  const B = $(id + '_b');
  constrain(t => gsap.set(B, { skewX: amp * Math.sin(t * 2 * Math.PI / period) + 0.6 * amp * Math.sin(t * 2 * Math.PI / (period * 0.47) + 1), scaleX: 1 + 0.012 * Math.sin(t * 2 * Math.PI / period + 0.8) }));
}
/* ---- one-shot actions (tweens on the timeline) ---- */
const show = (tl, id, t) => tl.set($(id), { opacity: 1 }, t);
/* drop onto the floor: body falls from -h, lands with squash; shadow grows from small/faint */
function dropIn(tl, id, t, h = 700, dur = 0.2, squash = 0.16) {
  const B = $(id + '_b'), S = $(id + '_sh'), L = $(id);
  tl.set(L, { opacity: 1 }, t);
  tl.fromTo(B, { y: -h, scaleY: 1.06, scaleX: 0.96 }, { y: 0, duration: dur, ease: 'power2.in' }, t);
  tl.to(B, { scaleY: 1 - squash, scaleX: 1 + squash * 0.7, duration: 0.06, ease: 'power1.out' }, t + dur);
  tl.to(B, { scaleY: 1, scaleX: 1, duration: 0.35, ease: 'elastic.out(1, 0.45)' }, t + dur + 0.06);
  if (S) tl.fromTo(S, { scale: 0.35, opacity: 0 }, { scale: 1, opacity: 1, duration: dur, ease: 'power2.in' }, t);
}
/* pop up from the floor (toys): scale 0 -> overshoot -> 1 with a small hop */
function popIn(tl, id, t, dur = 0.32) {
  const B = $(id + '_b'), S = $(id + '_sh'), L = $(id);
  tl.set(L, { opacity: 1 }, t);
  tl.fromTo(B, { scale: 0, y: 0 }, { scale: 1, duration: dur, ease: 'back.out(2.4)' }, t);
  tl.fromTo(B, { y: 0 }, { y: -40, duration: dur * 0.45, ease: 'power2.out', yoyo: true, repeat: 1 }, t);
  if (S) tl.fromTo(S, { scale: 0, opacity: 0 }, { scale: 1, opacity: 1, duration: dur, ease: 'power2.out' }, t);
}
/* slide the ground mover in from dx (shadow travels with it) */
function slideIn(tl, id, t, dx = -600, dur = 0.55, ease = 'power3.out') {
  tl.set($(id), { opacity: 1 }, t);
  tl.fromTo($(id), { x: dx }, { x: 0, duration: dur, ease }, t);
}
/* rotate a body about its pivot (shoulder, hinge) */
const pivotRotate = (tl, id, t, deg, dur = 0.4, ease = 'power2.inOut') => tl.to($(id + '_b'), { rotation: deg, duration: dur, ease }, t);
/* roll a mover along the floor (wheels follow through spinWheel) */
const travel = (tl, id, t, dx, dur, ease = 'power2.out') => tl.to($(id), { x: '+=' + dx, duration: dur, ease }, t);
/* lid pops: up, flips, lands beside its base */
function lidPop(tl, id, t, dx = 90, up = 120, spin = 60, dur = 0.5) {
  const B = $(id + '_b');
  tl.to(B, { x: dx * 0.5, y: -up, rotation: spin * 0.6, duration: dur * 0.45, ease: 'power2.out' }, t);
  tl.to(B, { x: dx, y: 0, rotation: spin, duration: dur * 0.55, ease: 'bounce.out' }, t + dur * 0.45);
}
/* tumble out: arc with rotation and bounce */
function tumble(tl, id, t, dx = 140, dy = 40, spin = 200, dur = 0.6) {
  const B = $(id + '_b');
  tl.to(B, { x: dx * 0.4, y: -60, rotation: spin * 0.4, duration: dur * 0.35, ease: 'power2.out' }, t);
  tl.to(B, { x: dx, y: dy, rotation: spin, duration: dur * 0.65, ease: 'bounce.out' }, t + dur * 0.35);
}
/* dust puffs that spawn at a moving point; ids = pre-declared hidden puff layers */
function puffs(tl, ids, t0, every, getXY) {
  ids.forEach((id, i) => {
    const t = t0 + i * every, [x, y] = getXY(t);
    tl.set($(id), { x, y, opacity: 1 }, t);
    tl.fromTo($(id + '_b'), { scale: 0.25, opacity: 0.9 }, { scale: 1.2, opacity: 0, y: -40, duration: 0.7, ease: 'power2.out' }, t);
  });
}
function runCons(t) { RIG.cons.forEach(f => f(t)); applyCam(); }
