/* Chapter 1 (s1-s5): same pace, different fuel bill. Claims c1 (running economy). */
window.CH = window.CH || {};
CH.c1 = function (X) {
  var S = X.S, tl = X.tl, G = X.G, P = X.P, L = X.L;

  // ------------------------------------------------------------------ s1 cold open: two runners, same pace
  (function () {
    var sc = X.scene('s1', { first: true }), g = sc.g;
    var c = X.cues('s1', { burns: ['burns less', 0.4], reason: ['heavy strength', 0.62] });
    var h1 = L.head(g, 'SAME PACE.', { x: 640, y: 120, anchor: 'middle', size: 72, color: P.ink });
    tl.fromTo(h1, { opacity: 0, y: 18 }, { opacity: 1, y: 0, duration: 0.3, ease: 'power2.out', immediateRender: true }, 0.03);
    var h2 = L.head(g, 'LESS ENERGY.', { x: 640, y: 198, anchor: 'middle', size: 72, color: P.muscleDeep });
    L.pop(h2, c('burns', -0.3), 18, 0.35);
    L.say(g, 'same speed', { kind: 'body', x: 640, y: 252, anchor: 'middle', size: 26, color: P.ink2 }, 0.9, 0.4);
    var mA = L.meter(g, { x: 190, y: 290, w: 46, h: 200, level: 0.9, fill: P.muscle, at: 1.2, dur: 1.4 });
    var mB = L.meter(g, { x: 1090, y: 290, w: 46, h: 200, level: 0.56, fill: P.muscle, at: 1.3, dur: 1.4 });
    L.say(g, 'Runner A', { kind: 'body', x: 213, y: 520, anchor: 'middle', size: 21 }, 1.4, 0.3);
    L.say(g, 'Runner B', { kind: 'body', x: 1113, y: 520, anchor: 'middle', size: 21 }, 1.5, 0.3);
    L.say(g, 'energy per minute', { kind: 'body', x: 213, y: 272, anchor: 'middle', size: 19, color: P.ink3 }, 1.6, 0.3);
    L.say(g, 'energy per minute', { kind: 'body', x: 1113, y: 272, anchor: 'middle', size: 19, color: P.ink3 }, 1.7, 0.3);
    // the lifting spark on the lower-energy runner's meter, on "heavy strength training"
    var liftN = L.node(g, 1113, 232), lift = liftN.i;
    S.svg('rect', { x: -34, y: -4, width: 68, height: 8, rx: 4, fill: P.ink }, lift);
    S.svg('rect', { x: -44, y: -16, width: 12, height: 32, rx: 4, fill: P.ink }, lift);
    S.svg('rect', { x: 32, y: -16, width: 12, height: 32, rx: 4, fill: P.ink }, lift);
    G.spark(lift, 0, -32, 22);
    L.pop(lift, c('reason', -0.1), 12, 0.4);
    L.pulse(mB.o, c('reason', 0.9));
    L.pulse(h2, 5.6, 1.04);
  })();

  // ------------------------------------------------------------------ s2 running economy named (split stage)
  (function () {
    var sc = X.scene('s2'), g = sc.g;
    var c = X.cues('s2', { name: ['running economy', 0.1], hold: ['hold a pace', 0.4], engine: ['same engine', 0.62], fuel: ['fuel bills', 0.8] });
    S.svg('line', { x1: 680, y1: 90, x2: 680, y2: 540, stroke: P.ink3, 'stroke-width': 3, 'stroke-dasharray': '8 10', opacity: 0.6 }, g);
    var term = L.head(g, 'running economy', { x: 680, y: 128, anchor: 'middle', size: 58, color: P.cobalt });
    L.pop(term, c('name', -0.1), 14, 0.4);
    L.hbar(g, { x: 330, y: 146, w: 700, h: 7, v: 1, max: 1, fill: P.spark, track: false, at: c('name', 0.35), dur: 0.5 });
    var def = L.body(g, '= the energy it costs to hold a pace', { x: 680, y: 196, anchor: 'middle', size: 28, color: P.ink });
    L.pop(def, c('hold', -0.7), 10, 0.4);
    L.chip(g, { x: 430, y: 238, anchor: 'middle', text: 'same engine', size: 22, stroke: P.cobalt, color: P.cobalt, at: c('engine') });
    L.chip(g, { x: 930, y: 238, anchor: 'middle', text: 'same engine', size: 22, stroke: P.cobalt, color: P.cobalt, at: c('engine', 0.15) });
    L.meter(g, { x: 190, y: 290, w: 46, h: 200, level: 0.9, fill: P.muscle, at: c('fuel', -0.2), dur: 1.2 });
    L.meter(g, { x: 1090, y: 290, w: 46, h: 200, level: 0.56, fill: P.muscle, at: c('fuel', -0.1), dur: 1.2 });
    L.say(g, 'bigger fuel bill', { kind: 'body', x: 213, y: 520, anchor: 'middle', size: 21, color: P.muscleDeep }, c('fuel', 0.9), 0.3);
    L.say(g, 'smaller fuel bill', { kind: 'body', x: 1113, y: 520, anchor: 'middle', size: 21, color: L.green }, c('fuel', 1.0), 0.3);
    L.pulse(term, c('hold', 1.8), 1.04);
  })();

  // ------------------------------------------------------------------ s3 why it matters, and that it can change (panel)
  (function () {
    var sc = X.scene('s3', { inDur: 0.4 }), g = sc.g;
    var c = X.cues('s3', { care: ['Distance runners', 0.02], key: ['key factor', 0.2], fixed: ["isn't fixed", 0.34], chem: ['Chemistry', 0.5], lungs: ['lungs', 0.58], mech: ['mechanics', 0.66], nerves: ['nerves', 0.74], train: ['change with training', 0.86] });
    L.say(g, 'Running economy', { x: 855, y: 124, anchor: 'middle', size: 46, color: P.cobalt }, c('care', 0.2), 0.4);
    L.say(g, 'the energy cost of holding a pace', { kind: 'body', x: 855, y: 160, anchor: 'middle', size: 22 }, c('care', 0.5), 0.4);
    L.chip(g, { x: 855, y: 196, anchor: 'middle', text: 'a key factor in distance performance', size: 24, stroke: P.cobalt, color: P.cobalt, at: c('key') });
    L.chip(g, { x: 520, y: 270, text: 'chemistry', size: 26, at: c('chem') });
    L.chip(g, { x: 860, y: 270, text: 'lungs and heart', size: 26, at: c('lungs') });
    L.chip(g, { x: 520, y: 344, text: 'mechanics', size: 26, at: c('mech') });
    L.chip(g, { x: 860, y: 344, text: 'nerves and muscle', size: 26, at: c('nerves') });
    L.chip(g, { x: 520, y: 428, text: '→ many can change with training', size: 26, stroke: L.green, color: L.green, at: c('train') });
    var badge = G.evidenceBadge(g, { x: 520, y: 492, grade: 'established', size: 19 });
    badge.show(tl, c('train', 0.9));
    var cite = G.citation(g, { x: 810, y: 515, text: 'Barnes and Kilding 2015 · Sports Med Open · review', size: 19 });
    cite.show(tl, c('train', 1.0));
    L.pulse(g, c('fixed', 0.2), 1.0);
  })();

  // ------------------------------------------------------------------ s4 the question (gym, squatting Tibi)
  (function () {
    var sc = X.scene('s4'), g = sc.g;
    var c = X.cues('s4', { q1: ['Can time', 0.2], q2: ['make every', 0.3], q3: ['cost less', 0.4], rev: ['Reviews of dozens', 0.55], see: ["Let's see", 0.8] });
    X.squat.reps(tl, X.SC.s4[0] + 0.5, 3, { tempo: 1, pause: 0.3 });
    L.say(g, 'Can lifting', { x: 855, y: 150, anchor: 'middle', size: 60, color: P.ink }, c('q1', 0.0), 0.4);
    L.say(g, 'make strides', { x: 855, y: 220, anchor: 'middle', size: 60, color: P.ink }, c('q2', 0.0), 0.4);
    L.say(g, 'cheaper?', { x: 855, y: 290, anchor: 'middle', size: 60, color: P.cobalt }, c('q3', 0.0), 0.4);
    // a stack of study cards fans out on "Reviews of dozens of trials"
    for (var i = 0; i < 7; i++) {
      var n = L.node(g, 560 + i * 70, 368 + (i % 2) * 14);
      var rot = -9 + i * 3;
      n.o.setAttribute('transform', 'translate(' + (560 + i * 70) + ' ' + (368 + (i % 2) * 14) + ') rotate(' + rot + ')');
      S.svg('rect', { x: -48, y: 0, width: 96, height: 122, rx: 10, fill: '#FFFFFF', stroke: P.ink3, 'stroke-width': 2.5 }, n.i);
      for (var k = 0; k < 4; k++) S.svg('rect', { x: -34, y: 18 + k * 24, width: k === 0 ? 50 : 68, height: 8, rx: 4, fill: k === 0 ? P.cobalt : P.paper2 }, n.i);
      L.pop(n.i, c('rev', 0.1 + i * 0.12), 24, 0.4);
    }
    L.chip(g, { x: 855, y: 518, anchor: 'middle', text: 'dozens of trials', size: 26, stroke: P.cobalt, color: P.cobalt, at: c('rev', 1.0) });
    L.pulse(g, c('see', 0.0), 1.0);
  })();

  // ------------------------------------------------------------------ s5 the plan: four stops, promised for the end
  (function () {
    var sc = X.scene('s5'), g = sc.g;
    var c = X.cues('s5', { stride: ['what a stride', 0.25], found: ['what the trials', 0.46], kind: ['which kind', 0.64], far: ['how far', 0.82] });
    L.say(g, "Here's the plan", { x: 855, y: 108, anchor: 'middle', size: 38, color: P.cobalt }, X.SC.s5[0] + 0.2, 0.4);
    var plan = X.planCard(g, 520, 130);
    plan.light(0, c('stride', 0.0)); plan.light(1, c('found', 0.0)); plan.light(2, c('kind', 0.0)); plan.light(3, c('far', 0.0));
    L.say(g, 'we check them off at the end', { kind: 'body', x: 855, y: 500, anchor: 'middle', size: 22, color: P.ink3 }, c('far', 0.9), 0.4);
  })();
};
