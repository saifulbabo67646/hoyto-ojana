/* DEMO timeline: layered bedroom (0-9 s) + bus rig on the road set (9-12 s). Uses rigs.js helpers. */
// ---- continuous rigs ----
fanSpin('blades', 760, 0, 0);                 // fan running the whole time
curtainSway('curtain', 2.0, 2.8);
spinWheel(['cw1', 'cw2'], 'car', 15);         // car wheel radius = 15 px (w 30)
spinWheel(['bw1', 'bw2'], 'bus', 33);         // bus tyre radius = 33 px (w 66)
bob('bus', 'bus', 3.5, 120, 0.5);             // body bobs with travel, tyres stay on the road

// ---- camera: start wide on the diorama, creep in ----
tl.set(RIG.cam, { x: 545, y: 1110, k: 1.16 }, 0);
camTo(tl, 0, 5.2, { x: 575, y: 1150, k: 1.26 }, 'sine.inOut');

// ---- set dressing builds up ----
dropIn(tl, 'bed', 0.45, 900, 0.2, 0.12);
popIn(tl, 'blocks', 1.05);
popIn(tl, 'ball', 1.3);
popIn(tl, 'car', 1.55);
popIn(tl, 'remote', 1.8);
show(tl, 'lid', 1.8); tl.fromTo('#lid_b', { scale: 0 }, { scale: 1, duration: 0.32, ease: 'back.out(2.4)' }, 1.8);

// ---- toddler slides in, arm reaches, pushes the car ----
tl.set('#arm_b', { rotation: 80 }, 0);
slideIn(tl, 'girl', 2.2, -700, 0.6);
pivotRotate(tl, 'arm', 3.0, 8, 0.45, 'power2.out');       // reach toward the car
pivotRotate(tl, 'arm', 3.55, -4, 0.15, 'power1.in');      // push
travel(tl, 'car', 3.6, 210, 1.5, 'power2.out');           // wheels follow travel via spinWheel
tl.to('#car', { y: -95, duration: 1.5, ease: 'power2.out' }, 3.6);
pivotRotate(tl, 'arm', 3.9, 80, 0.6, 'power2.inOut');     // arm back down

// ---- push-in on the remote: lid pops, battery tumbles ----
camTo(tl, 5.2, 1.0, { x: 360, y: 1560, k: 2.7 }, 'power3.inOut');
tl.set('#battery', { opacity: 1 }, 6.45);
lidPop(tl, 'lid', 6.5, 70, 110, 140, 0.55);
tumble(tl, 'battery', 7.05, 75, 62, 250, 0.7);
camTo(tl, 7.0, 1.9, { x: 370, y: 1585, k: 2.85 }, 'sine.inOut');

// ---- cut to the road: bus rig drives left -> right ----
tl.set(RIG.cam, { x: 470, y: 1100, k: 1.12 }, 9);
camTo(tl, 9, 3, { x: 610, y: 1100, k: 1.16 }, 'none');
tl.fromTo('#bus', { x: -1000 }, { x: 1000, duration: 3, ease: 'none' }, 9);
// tail is 370 px left of the bus centre; puffs spawn there every 0.42 s
puffs(tl, ['p1', 'p2', 'p3', 'p4', 'p5'], 9.9, 0.3, t => [540 - 370 - 1000 + 2000 * (t - 9) / 3, 0]);
