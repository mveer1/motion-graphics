/* Chapter 2 (s6-s10): every stride is a one-leg hop. Claims c2 (force), c3 (tendon energy return).
 * Also defines X.legPlate (the calf and Achilles tendon plate) which chapter 3 reuses. */
window.CH = window.CH || {};
CH.c2 = function (X) {
  var S = X.S, tl = X.tl, G = X.G, P = X.P, L = X.L;
  var ROSE = '#C98A82', ROSE_D = '#A8645F', BONE = '#F4EAD5', BONE_L = '#A8916A', SPRING = '#B39C72';

  // a lower-leg plate: calf muscle (rosewood, under the skin), Achilles tendon as a spring (ivory), heel and foot.
  // illustrative only: lengths are drawn, not measured.
  X.legPlate = function (parent, cx, cy, sc) {
    var n = L.node(parent, cx, cy), body = L.g(n.i, { transform: 'scale(' + sc + ')' });
    S.svg('path', { d: 'M-8 -190 L10 150', stroke: '#E3D5B6', 'stroke-width': 24, 'stroke-linecap': 'round', fill: 'none' }, body);
    S.svg('path', { d: 'M-58 -170 C-96 -100 -86 -20 -34 22 L8 22 C40 -22 40 -100 14 -170 Z', fill: ROSE, stroke: ROSE_D, 'stroke-width': 4 }, body);
    var spring = L.g(body);
    var pts = 'M-14 22';
    for (var k = 0; k < 9; k++) pts += ' L' + (k % 2 ? -26 : -2) + ' ' + (22 + (k + 1) * 14.4);
    pts += ' L-14 152';
    S.svg('path', { d: pts, fill: 'none', stroke: SPRING, 'stroke-width': 7, 'stroke-linejoin': 'round', 'stroke-linecap': 'round' }, spring);
    var foot = L.g(body);
    S.svg('path', { d: 'M-62 152 Q-72 182 -40 186 L128 186 Q156 184 156 166 Q100 154 40 152 L-14 134 Z', fill: BONE, stroke: BONE_L, 'stroke-width': 4 }, foot);
    function pin(x, y, tx, ty, text, color, anchor) {
      var g = L.g(n.i, { opacity: 0 });
      S.svg('line', { x1: x * sc, y1: y * sc, x2: tx, y2: ty, stroke: color, 'stroke-width': 3 }, g);
      L.txt(g, text, { x: tx + (anchor === 'end' ? -10 : 10), y: ty + 6, 'text-anchor': anchor || 'start', 'font-family': L.F.head, 'font-weight': 800, 'font-size': 24, fill: color });
      return g;
    }
    var out = {
      o: n.o, i: n.i, body: body, spring: spring, foot: foot,
      pins: {
        muscle: pin(-60, -60, -170, -110, 'calf muscle', ROSE_D, 'end'),
        tendon: pin(-26, 80, -150, 70, 'Achilles tendon', '#7A6840', 'end'),
        heel: pin(-50, 170, -150, 200, 'heel', BONE_L, 'end')
      }
    };
    // k: spring stretch factor; the foot follows the spring's end (130 units of rest length)
    out.phase = function (at, k, dur) {
      tl.to(spring, { scaleY: k, transformOrigin: '50% 0%', duration: dur, ease: 'power2.inOut', immediateRender: false }, at);
      tl.to(foot, { y: 130 * (k - 1), duration: dur, ease: 'power2.inOut', immediateRender: false }, at);
    };
    return out;
  };

  // ------------------------------------------------------------------ s6 a hop onto one leg: measured force vs speed
  (function () {
    var sc = X.scene('s6', { inDur: 0.5 }), g = sc.g, t0 = sc.t0;
    var c = X.cues('s6', { hop: ['hop onto', 0.05], plate: ['force plate', 0.3], rising: ['rising speeds', 0.5], fastest: ['At the fastest', 0.64], times: ['two and a half', 0.82] });
    L.banner(g, 2, 'Every stride is a one-leg hop', t0 + 0.3, 3.0);
    // the force plate under the runner's feet, with a pulsing "push into the ground" arrow in time with the stride
    var plateG = L.g(g, { opacity: 0 });
    S.svg('rect', { x: 120, y: 556, width: 260, height: 12, rx: 4, fill: P.ink }, plateG);
    L.fadeIn(plateG, c('plate', -0.2), 0.4);
    L.chip(g, { x: 540, y: 232, text: 'force plate: measures the push into the ground', size: 21, stroke: P.ink, color: P.ink, at: c('plate', -0.1) });
    var per = X.jogA.period;
    var arr = L.arrow(g, { x1: 250, y1: 470, x2: 250, y2: 548, color: P.muscleDeep, w: 9 });
    for (var tt = c('plate', 0); tt < c('times', 3.0); tt += per) {
      tl.fromTo(arr, { opacity: 0.15 }, { opacity: 1, duration: per * 0.3, ease: 'power2.out', immediateRender: false }, tt);
      tl.to(arr, { opacity: 0.15, duration: per * 0.5, ease: 'power1.in', immediateRender: false }, tt + per * 0.3);
    }
    // speed slider drives the force readout (measured: Keller 1996)
    var X0 = 540, X1 = 1170, Y = 330;
    L.say(g, 'running speed', { kind: 'body', x: X0, y: Y - 28, size: 22, color: P.ink2 }, c('hop', 1.2), 0.4);
    S.svg('rect', { x: X0, y: Y - 5, width: X1 - X0, height: 10, rx: 5, fill: P.paper2 }, g);
    var fillBar = S.svg('rect', { x: X0, y: Y - 5, width: 1, height: 10, rx: 5, fill: P.cobalt }, g);
    var knob = L.g(g, { opacity: 0 });
    S.svg('circle', { cx: 0, cy: 0, r: 18, fill: P.cobalt, stroke: '#FFFFFF', 'stroke-width': 4 }, knob);
    var ticks = [['walk', 1.5], ['6 m/s', 6]];
    ticks.forEach(function (tk) {
      var x = X0 + (tk[1] - 1.5) / 4.5 * (X1 - X0);
      S.svg('line', { x1: x, y1: Y + 16, x2: x, y2: Y + 30, stroke: P.ink3, 'stroke-width': 3 }, g);
      L.txt(g, tk[0], { x: x, y: Y + 54, 'text-anchor': 'middle', 'font-family': L.F.mono, 'font-weight': 700, 'font-size': 18, fill: P.ink2 });
    });
    var read = L.txt(g, '1.2', { x: 700, y: 462, 'text-anchor': 'end', 'font-family': L.F.head, 'font-weight': 800, 'font-size': 92, fill: P.muscleDeep, opacity: 0 });
    L.txt(g, '× body weight', { x: 716, y: 462, 'font-family': L.F.body, 'font-weight': 700, 'font-size': 30, fill: P.ink });
    var state = { v: 0 };
    var a = c('rising', -0.4), b = c('times', 0.9);
    L.fadeIn(read, a, 0.4); L.fadeIn(knob, a, 0.4);
    function draw() {
      var v = state.v, x = X0 + v * (X1 - X0);
      knob.setAttribute('transform', 'translate(' + x.toFixed(1) + ' ' + Y + ')');
      fillBar.setAttribute('width', Math.max(1, x - X0).toFixed(1));
      read.textContent = (1.2 + v * 1.3).toFixed(1);
    }
    draw();
    tl.fromTo(state, { v: 0 }, { v: 1, duration: Math.max(1.2, b - a), ease: 'power1.inOut', immediateRender: true, onUpdate: draw }, a);
    L.chip(g, { x: 540, y: 484, text: 'measured · 23 recreational athletes', size: 20, stroke: L.green, color: L.green, at: c('fastest', 0.2) });
    var badge = G.evidenceBadge(g, { x: 990, y: 488, grade: 'established', size: 16 });
    badge.show(tl, c('times', 0.9));
    var cite = G.citation(g, { x: 540, y: 548, text: 'Keller et al. 1996 · Clin Biomech · force platform, speeds to 6 m/s', size: 14 });
    cite.show(tl, c('times', 1.1));
  })();

  // ------------------------------------------------------------------ s7 the calf is a spring (illustrative)
  (function () {
    var sc = X.scene('s7'), g = sc.g;
    var c = X.cues('s7', { bounce: ['It bounces', 0.12], lands: ['foot lands', 0.3], stretch: ['stretches', 0.42], off: ['On the way off', 0.6], back: ['springs back', 0.72], coil: ['coiled spring', 0.9] });
    var leg = X.legPlate(g, 760, 300, 1.0);
    L.pop(leg.i, X.SC.s7[0] + 0.2, 16, 0.5);
    L.fadeIn(leg.pins.muscle, c('bounce', 0.3), 0.3);
    L.fadeIn(leg.pins.tendon, c('lands', 0.1), 0.3);
    L.fadeIn(leg.pins.heel, c('lands', 0.6), 0.3);
    leg.phase(c('stretch', -0.1), 1.22, 0.7);
    L.chip(g, { x: 1040, y: 220, anchor: 'middle', text: 'LAND: stretches', size: 24, stroke: P.sparkDeep, color: P.ink, at: c('lands', 0.0) });
    leg.phase(c('off', 0.0), 0.88, 0.5);
    leg.phase(c('back', 0.45), 1.0, 0.6);
    L.chip(g, { x: 1040, y: 300, anchor: 'middle', text: 'PUSH OFF: springs back', size: 24, stroke: L.green, color: P.ink, at: c('off', 0.1) });
    leg.phase(c('coil', 0.0), 1.22, 0.6);
    leg.phase(c('coil', 1.3), 0.9, 0.5);
    L.chip(g, { x: 600, y: 514, text: 'illustrative: lengths are drawn, not measured', size: 17, font: L.F.mono, weight: 600, stroke: P.ink3, color: P.ink2, at: c('stretch', 0.0) });
  })();

  // ------------------------------------------------------------------ s8 how much comes back (split stage: jog | sprint)
  (function () {
    var sc = X.scene('s8'), g = sc.g;
    var c = X.cues('s8', { model: ['Modelling suggests', 0.0], half: ['half and three quarters', 0.18], recoil: ['stretch and recoil', 0.42], faster: ['faster you run', 0.7] });
    L.say(g, 'share of the calf’s push-off work that tendon recoil returns', { kind: 'body', x: 855, y: 110, anchor: 'middle', size: 21, color: P.ink }, c('model', 0.1), 0.4);
    S.svg('line', { x1: 855, y1: 140, x2: 855, y2: 470, stroke: P.ink3, 'stroke-width': 3, 'stroke-dasharray': '8 10', opacity: 0.7 }, g);
    function col(cx, title, so, ga, at) {
      L.say(g, title, { x: cx, y: 168, anchor: 'middle', size: 38, color: P.ink }, at - 0.1, 0.4);
      L.say(g, 'soleus', { kind: 'body', x: cx - 130, y: 232, size: 21, color: P.ink2 }, at, 0.3);
      L.hbar(g, { x: cx - 130, y: 244, w: 260, h: 34, v: so, max: 100, fill: P.cobalt, at: at + 0.1, dur: 0.9 });
      L.say(g, so + '%', { x: cx + 130, y: 236, anchor: 'end', size: 32, color: P.cobalt }, at + 0.7, 0.3);
      L.say(g, 'gastrocnemius', { kind: 'body', x: cx - 130, y: 332, size: 21, color: P.ink2 }, at + 0.15, 0.3);
      L.hbar(g, { x: cx - 130, y: 344, w: 260, h: 34, v: ga, max: 100, fill: P.violet, at: at + 0.25, dur: 0.9 });
      L.say(g, ga + '%', { x: cx + 130, y: 336, anchor: 'end', size: 32, color: P.violet }, at + 0.85, 0.3);
    }
    col(680, 'jog', 53, 62, c('half', 0.0));
    col(1040, 'sprint', 74, 75, c('faster', 0.0));
    L.chip(g, { x: 520, y: 424, text: 'model estimate: not measured in a tendon', size: 20, stroke: P.sparkDeep, color: P.ink, at: c('recoil', 0.1) });
    var badge = G.evidenceBadge(g, { x: 520, y: 482, grade: 'moderate', size: 16 });
    badge.show(tl, c('faster', 0.9));
    var cite = G.citation(g, { x: 520, y: 540, text: 'Lai et al. 2014 · J Exp Biol · gait data + musculoskeletal model', size: 14 });
    cite.show(tl, c('faster', 1.0));
  })();

  // ------------------------------------------------------------------ s9 two jobs per stride (build-up)
  (function () {
    var sc = X.scene('s9'), g = sc.g;
    var c = X.cues('s9', { jobs: ['two jobs', 0.12], force: ['make force', 0.34], energy: ['give energy back', 0.55], better: ['spring work better', 0.74] });
    var leg = X.legPlate(g, 640, 300, 0.78);
    L.pop(leg.i, X.SC.s9[0] + 0.2, 14, 0.5);
    leg.phase(c('jobs', 0.0), 1.2, 0.6); leg.phase(c('jobs', 0.9), 0.9, 0.5); leg.phase(c('force', 0.5), 1.15, 0.5);
    leg.phase(c('energy', 0.0), 0.88, 0.5); leg.phase(c('better', 0.0), 1.2, 0.6); leg.phase(c('better', 1.2), 1.0, 0.6);
    L.chip(g, { x: 770, y: 160, text: '1  muscles make force', size: 26, stroke: ROSE_D, color: ROSE_D, at: c('force', -0.2) });
    L.chip(g, { x: 770, y: 244, text: '2  tendons give energy back', size: 26, stroke: SPRING, color: '#7A6840', at: c('energy', -0.2) });
    L.chip(g, { x: 790, y: 360, text: 'a better spring?', size: 34, stroke: P.cobalt, color: P.cobalt, at: c('better', 0.5) });
    L.say(g, 'could make each stride cost less', { kind: 'body', x: 790, y: 440, size: 22, color: P.ink2 }, c('better', 1.3), 0.4);
  })();

  // ------------------------------------------------------------------ s10 from a picture to a result: how economy is measured
  (function () {
    var sc = X.scene('s10'), g = sc.g;
    var c = X.cues('s10', { tidy: ['tidy picture', 0.0], not: ["isn't a result", 0.18], added: ['added lifting', 0.4], mask: ['a mask', 0.58], fixed: ['fixed speed', 0.84] });
    L.say(g, 'a picture', { x: 640, y: 150, size: 48, color: P.ink }, c('tidy', 0.0), 0.4);
    L.say(g, 'is not a result', { x: 640, y: 210, size: 48, color: P.muscleDeep }, c('not', -0.2), 0.4);
    // runners who added lifting -> a mask that measures oxygen
    L.chip(g, { x: 520, y: 262, text: 'runners who added lifting', size: 26, stroke: P.cobalt, color: P.cobalt, at: c('added', 0.0) });
    // the mask and the oxygen-use trace
    var mk = L.node(g, 560, 410);
    L.pop(mk.i, c('mask', -0.1), 14, 0.45);
    S.svg('path', { d: 'M-46 -30 Q0 -62 46 -30 Q54 22 0 44 Q-54 22 -46 -30 Z', fill: '#FFFFFF', stroke: P.ink, 'stroke-width': 5 }, mk.i);
    S.svg('circle', { cx: 0, cy: 6, r: 14, fill: P.paper2, stroke: P.ink, 'stroke-width': 4 }, mk.i);
    S.svg('path', { d: 'M46 -6 Q96 -6 96 40 Q96 74 140 74', fill: 'none', stroke: P.ink, 'stroke-width': 5, 'stroke-linecap': 'round' }, mk.i);
    var chart = G.sci.chart(g, { x: 740, y: 336, w: 400, h: 130, xDomain: [0, 6], yDomain: [0, 10], tickSize: 13, labelSize: 14, seriesLabelSize: 16,
      xTicks: [[0, 'start'], [6, 'min']], xLabel: 'time at a fixed speed', yLabel: 'oxygen used',
      series: [{ id: 'o2', points: [[0, 1], [0.8, 4], [1.6, 6.2], [3, 6.8], [6, 7.0]], color: P.muscle, label: 'oxygen use', labelAt: 4, labelDx: 6, labelDy: -14 }] });
    chart.axes(tl, c('mask', 0.4));
    chart.draw(tl, 'o2', c('mask', 0.9), 2.8);
    L.chip(g, { x: 740, y: 522, text: 'fixed speed: same pace every time', size: 20, stroke: P.ink3, color: P.ink2, at: c('fixed', 0.0) });
    L.chip(g, { x: 1040, y: 262, text: 'illustrative', size: 15, font: L.F.mono, weight: 600, stroke: P.ink3, color: P.ink2, at: c('mask', 0.6) });
  })();
};
