/* Chapter 3 (s11-s16): what the trials found. Claims c4 (broad review), c5 (one trial), c9 (muscle weight worry), c12 (stiffer spring). */
window.CH = window.CH || {};
CH.c3 = function (X) {
  var S = X.S, tl = X.tl, G = X.G, P = X.P, L = X.L;

  // ------------------------------------------------------------------ s11 the broad review: 2 to 8 percent, not every time
  (function () {
    var sc = X.scene('s11', { inDur: 0.5 }), g = sc.g, t0 = sc.t0;
    var c = X.cues('s11', { broad: ['broad review', 0.04], twenty: ['twenty studies', 0.2], gen: ['generally improved', 0.4], two: ['two to eight', 0.58], didnt: ["didn't lift", 0.76], every: ['not every time', 0.9] });
    L.banner(g, 3, 'What the trials found', t0 + 0.3, 3.0);
    L.chip(g, { x: 855, y: 168, anchor: 'middle', text: '20 studies measured running economy', size: 26, stroke: P.cobalt, color: P.cobalt, at: c('twenty', -0.1) });
    // a 0 to 10 percent axis with the 2 to 8 percent range drawn on it
    var X0 = 540, X1 = 1180, Y = 352, pct = function (v) { return X0 + v / 10 * (X1 - X0); };
    S.svg('rect', { x: X0, y: Y - 7, width: X1 - X0, height: 14, rx: 7, fill: P.paper2 }, g);
    [0, 2, 4, 6, 8, 10].forEach(function (v) {
      S.svg('line', { x1: pct(v), y1: Y + 14, x2: pct(v), y2: Y + 26, stroke: P.ink3, 'stroke-width': 3 }, g);
      L.txt(g, v + '%', { x: pct(v), y: Y + 52, 'text-anchor': 'middle', 'font-family': L.F.mono, 'font-weight': 700, 'font-size': 19, fill: P.ink2 });
    });
    var rng = S.svg('rect', { x: pct(2), y: Y - 22, width: 1, height: 44, rx: 10, fill: P.cobalt, opacity: 0.92 }, g);
    tl.fromTo(rng, { attr: { width: 0.001 } }, { attr: { width: pct(8) - pct(2) }, duration: 1.1, ease: 'power2.out', immediateRender: true }, c('two', -0.3));
    L.say(g, '2% to 8%', { x: 855, y: 290, anchor: 'middle', size: 78, color: P.cobalt }, c('two', -0.2), 0.45);
    L.say(g, 'better running economy', { kind: 'body', x: 540, y: 446, size: 28, color: P.ink }, c('gen', 0.2), 0.4);
    L.say(g, "against runners who didn't lift", { kind: 'body', x: 540, y: 478, size: 22, color: P.ink2 }, c('didnt', -0.4), 0.4);
    L.chip(g, { x: 1180, y: 416, anchor: 'end', text: 'not every time', size: 22, stroke: P.sparkDeep, color: P.ink, at: c('every', -0.1) });
    var badge = G.evidenceBadge(g, { x: 520, y: 500, grade: 'strong', size: 19 });
    badge.show(tl, c('every', 0.5));
    var cite = G.citation(g, { x: 520, y: 540, text: 'Blagrove et al. 2018 · Sports Med · systematic review, 24 studies', size: 19 });
    cite.show(tl, c('every', 0.6));
  })();

  // ------------------------------------------------------------------ s12 pooling the trials: small gain, large gain in a small pool
  (function () {
    var sc = X.scene('s12'), g = sc.g;
    var c = X.cues('s12', { meta: ['meta-analysis', 0.0], pools: ['pools many', 0.06], tt: ['twenty-two studies', 0.28], small: ['small gain', 0.42], five: ['Five trials', 0.52], large: ['large one', 0.7], hint: ['treat that as', 0.86] });
    L.chip(g, { x: 855, y: 100, anchor: 'middle', text: 'meta-analysis = many trials pooled into one estimate', size: 24, stroke: P.cobalt, color: P.cobalt, at: c('meta', 0.1) });
    S.svg('line', { x1: 855, y1: 170, x2: 855, y2: 480, stroke: P.ink3, 'stroke-width': 3, 'stroke-dasharray': '8 10', opacity: 0.7 }, g);
    function colm(cx, title, sub, size, label, fill, at, n) {
      L.say(g, title, { x: cx, y: 214, anchor: 'middle', size: 34, color: P.ink }, at - 0.3, 0.4);
      L.say(g, sub, { kind: 'body', x: cx, y: 246, anchor: 'middle', size: 22, color: P.ink2 }, at - 0.2, 0.4);
      L.hbar(g, { x: cx - 150, y: 284, w: 300, h: 36, v: size, max: 100, fill: fill, at: at, dur: 0.9 });
      L.say(g, label, { x: cx, y: 366, anchor: 'middle', size: 40, color: fill }, at + 0.5, 0.4);
      L.say(g, 'size of the average effect', { kind: 'body', x: cx, y: 398, anchor: 'middle', size: 19, color: P.ink3 }, at + 0.6, 0.4);
    }
    colm(690, 'Heavy lifting', 'across 22 studies', 24, 'small', P.cobalt, c('small', -0.4));
    colm(1020, 'Highly trained runners', '5 trials · 93 runners', 84, 'large', P.violet, c('large', -0.5));
    L.chip(g, { x: 1020, y: 432, anchor: 'middle', text: 'small pool: a hint', size: 22, stroke: P.sparkDeep, color: P.ink, at: c('hint', 0.0) });
    var badge = G.evidenceBadge(g, { x: 520, y: 458, grade: 'moderate', size: 19 });
    badge.show(tl, c('hint', 0.5));
    G.citation(g, { x: 520, y: 520, text: 'Eihara et al. 2022 · Sports Med Open', size: 19 }).show(tl, c('tt', 0.2));
    G.citation(g, { x: 520, y: 546, text: 'Balsalobre-Fernandez et al. 2016 · J Strength Cond Res', size: 19 }).show(tl, c('large', 0.2));
  })();

  // ------------------------------------------------------------------ s13 one trial up close (gym, squatting Tibi)
  (function () {
    var sc = X.scene('s13'), g = sc.g;
    var c = X.cues('s13', { take: ['one trial', 0.02], seventeen: ['seventeen', 0.08], eight: ['Eight added', 0.28], sets: ['four sets', 0.42], heavy: ['as heavy as', 0.56], three: ['Three times', 0.74], weeks: ['eight weeks', 0.86] });
    X.squat.reps(tl, X.SC.s13[0] + 0.4, 3, { tempo: 1, pause: 0.3 });
    L.chip(g, { x: 560, y: 92, text: '17 well-trained runners', size: 28, stroke: P.cobalt, color: P.cobalt, at: c('seventeen', -0.1) });
    L.chip(g, { x: 560, y: 154, text: '8 added half-squats', size: 28, stroke: P.cobalt, color: P.cobalt, at: c('eight', 0.0) });
    L.chip(g, { x: 560, y: 216, text: '4 sets of 4 reps', size: 28, at: c('sets', -0.1) });
    L.chip(g, { x: 560, y: 278, text: 'as heavy as they could lift 4 times', size: 24, stroke: P.sparkDeep, at: c('heavy', 0.0) });
    L.chip(g, { x: 560, y: 340, text: '3 times a week', size: 28, at: c('three', 0.0) });
    L.chip(g, { x: 560, y: 402, text: 'for 8 weeks', size: 28, at: c('weeks', 0.0) });
    L.chip(g, { x: 560, y: 468, text: 'illustrative: a back squat', size: 19, font: L.F.mono, weight: 600, stroke: P.ink3, color: P.ink2, at: c('eight', 0.4) });
    G.citation(g, { x: 560, y: 520, text: 'Storen et al. 2008 · Med Sci Sports Exerc · randomised controlled trial', size: 19 }).show(tl, c('take', 1.2));
  })();

  // ------------------------------------------------------------------ s14 what changed (and what did not)
  (function () {
    var sc = X.scene('s14'), g = sc.g;
    var c = X.cues('s14', { five: ['five percent', 0.12], tte: ['Time to exhaustion', 0.3], fifth: ['about a fifth', 0.5], engine: ['Engine size', 0.66], weight: ['body weight', 0.8] });
    L.say(g, '5%', { x: 700, y: 190, anchor: 'end', size: 110, color: L.green }, c('five', -0.3), 0.45);
    L.say(g, 'better running economy', { kind: 'body', x: 720, y: 150, size: 26, color: P.ink }, c('five', 0.1), 0.4);
    L.say(g, '(a lower energy cost at the same pace)', { kind: 'body', x: 720, y: 184, size: 19, color: P.ink2 }, c('five', 0.3), 0.4);
    L.say(g, '21%', { x: 700, y: 330, anchor: 'end', size: 110, color: P.cobalt }, c('fifth', -0.9), 0.45);
    L.say(g, 'longer to exhaustion', { kind: 'body', x: 720, y: 290, size: 26, color: P.ink }, c('tte', 0.3), 0.4);
    L.say(g, 'at top aerobic speed:', { kind: 'body', x: 720, y: 320, size: 20, color: P.ink2 }, c('tte', 0.5), 0.4);
    L.say(g, 'the pace that uses full oxygen capacity', { kind: 'body', x: 720, y: 346, size: 20, color: P.ink2 }, c('tte', 0.6), 0.4);
    L.chip(g, { x: 520, y: 372, text: 'no change: engine size (maximal oxygen uptake)', size: 22, stroke: P.ink3, at: c('engine', 0.0) });
    L.chip(g, { x: 520, y: 424, text: 'no change: body weight', size: 22, stroke: P.ink3, at: c('weight', 0.0) });
    L.chip(g, { x: 840, y: 424, text: 'control group: no change', size: 22, stroke: P.ink3, at: c('weight', 0.9) });
    var badge = G.evidenceBadge(g, { x: 520, y: 490, grade: 'preliminary', label: 'One trial · n = 17 · 8 lifted · 8 weeks', size: 19 });
    badge.show(tl, c('weight', 1.2));
    G.citation(g, { x: 520, y: 548, text: 'Storen et al. 2008 · Med Sci Sports Exerc', size: 19 }).show(tl, c('weight', 1.3));
  })();

  // ------------------------------------------------------------------ s15 the weight worry (strike and correct)
  (function () {
    var sc = X.scene('s15'), g = sc.g;
    var c = X.cues('s15', { worry: ['fair worry', 0.0], carry: ['energy to carry', 0.22], but: ['But the broad', 0.36], comp: ['body composition', 0.46], trial: ['squat trial', 0.64], short: ['were short', 0.84] });
    L.chip(g, { x: 520, y: 100, text: 'THE FAIR WORRY', size: 20, font: L.F.mono, weight: 700, stroke: P.muscleDeep, color: P.muscleDeep, at: c('worry', 0.0) });
    var claim = L.say(g, 'extra muscle = extra weight', { x: 520, y: 210, size: 52, color: P.ink }, c('worry', 0.5), 0.5);
    L.say(g, 'and weight costs energy to carry', { kind: 'body', x: 520, y: 252, size: 24, color: P.ink2 }, c('carry', -0.3), 0.4);
    var strike = S.svg('line', { x1: 510, y1: 196, x2: 510, y2: 196, stroke: P.muscleDeep, 'stroke-width': 8, 'stroke-linecap': 'round' }, g);
    tl.fromTo(strike, { attr: { x2: 510 }, opacity: 1 }, { attr: { x2: 1170 }, duration: 0.55, ease: 'power2.out', immediateRender: true }, c('but', -0.15));
    tl.to(claim, { opacity: 0.35, duration: 0.4, immediateRender: false }, c('but', 0.45));
    L.say(g, 'body composition = fat and muscle:', { kind: 'body', x: 520, y: 340, size: 24, color: P.ink2 }, c('comp', -0.2), 0.4);
    L.say(g, 'typically unaffected', { x: 520, y: 392, size: 46, color: L.green }, c('comp', 0.2), 0.45);
    L.chip(g, { x: 520, y: 428, text: 'in the squat trial, body weight did not move', size: 22, stroke: L.green, color: L.green, at: c('trial', 0.0) });
    L.chip(g, { x: 520, y: 488, text: 'caveat: short trials', size: 22, stroke: P.sparkDeep, color: P.ink, at: c('short', -0.1) });
    G.citation(g, { x: 800, y: 512, text: 'Blagrove et al. 2018; Storen et al. 2008', size: 19 }).show(tl, c('trial', 0.8));
  })();

  // ------------------------------------------------------------------ s16 one idea: a stiffer spring (trained vs control)
  (function () {
    var sc = X.scene('s16'), g = sc.g;
    var c = X.cues('s16', { why: ['Why would lifting', 0.0], idea: ['One idea', 0.14], trial: ['fourteen-week', 0.32], sixteen: ['sixteen percent', 0.46], cost: ['running cost fell', 0.6], four: ['four percent', 0.7], settled: ['not a settled', 0.86] });
    var leg = X.legPlate(g, 650, 330, 0.62);
    L.pop(leg.i, X.SC.s16[0] + 0.2, 14, 0.5);
    leg.phase(c('why', 0.5), 1.22, 0.6);
    leg.phase(c('sixteen', 0.0), 1.1, 0.8);
    leg.phase(c('four', 0.5), 1.0, 0.5); leg.phase(c('settled', 0.0), 1.1, 0.5);
    L.fadeIn(leg.pins.tendon, c('idea', 0.1), 0.3);
    L.chip(g, { x: 560, y: 470, text: 'stiffness = resists stretch', size: 20, stroke: SPR(), color: P.ink, at: c('idea', 0.2) });
    function SPR() { return '#B39C72'; }
    // trained vs control columns
    L.say(g, 'trained', { x: 930, y: 112, anchor: 'middle', size: 32, color: P.ink }, c('trial', -0.2), 0.4);
    L.say(g, 'control', { x: 1100, y: 112, anchor: 'middle', size: 32, color: P.ink3 }, c('trial', -0.1), 0.4);
    L.say(g, 'calf tendon stiffness', { kind: 'body', x: 880, y: 176, size: 20, color: P.ink2 }, c('sixteen', -0.3), 0.4);
    L.hbar(g, { x: 880, y: 188, w: 280, h: 30, v: 16, max: 20, fill: P.cobalt, at: c('sixteen', -0.2), dur: 0.9 });
    L.say(g, '+16%', { x: 880, y: 256, size: 40, color: P.cobalt }, c('sixteen', 0.2), 0.4);
    L.say(g, 'running cost', { kind: 'body', x: 880, y: 316, size: 20, color: P.ink2 }, c('cost', -0.3), 0.4);
    L.hbar(g, { x: 880, y: 328, w: 280, h: 30, v: 4, max: 20, fill: L.green, at: c('cost', -0.2), dur: 0.9 });
    L.say(g, '−4%', { x: 880, y: 396, size: 40, color: L.green }, c('four', -0.1), 0.4);
    L.say(g, 'no change', { kind: 'body', x: 1100, y: 150, anchor: 'middle', size: 20, color: P.ink3 }, c('four', 0.3), 0.4);
    L.chip(g, { x: 880, y: 448, text: 'one idea: not settled', size: 22, stroke: P.sparkDeep, color: P.ink, at: c('settled', -0.2) });
    var badge = G.evidenceBadge(g, { x: 520, y: 516, grade: 'preliminary', label: 'One trial · n = 26 · 14 weeks', size: 19 });
    badge.show(tl, c('settled', 0.5));
    G.citation(g, { x: 840, y: 540, text: 'Albracht and Arampatzis 2013 · Eur J Appl Physiol', size: 19 }).show(tl, c('settled', 0.6));
  })();
};
