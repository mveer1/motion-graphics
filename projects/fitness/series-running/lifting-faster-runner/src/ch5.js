/* Chapter 5 (s23-s28): the catches, what we do not know, the return to the two runners, and the end card.
 * Claims c10 (running blunts lifting gains), c11 (small, short trials), c4 (the calibrated answer). */
window.CH = window.CH || {};
CH.c5 = function (X) {
  var S = X.S, tl = X.tl, G = X.G, P = X.P, L = X.L, SC = X.SC;

  // ------------------------------------------------------------------ s23 catch one: running blunts lifting gains
  (function () {
    var sc = X.scene('s23', { inDur: 0.5 }), g = sc.g, t0 = sc.t0;
    var c = X.cues('s23', { catch1: ['First catch', 0.0], blunt: ['blunt what', 0.1], meta: ['meta-analysis', 0.3], running: ['adding running', 0.46], cycling: ['not cycling', 0.58], more: ['More endurance', 0.8] });
    L.banner(g, 5, 'The catches and the unknowns', t0 + 0.3, 3.0);
    L.say(g, 'muscle growth, effect size (bigger = more growth)', { kind: 'body', x: 520, y: 190, size: 20, color: P.ink2 }, c('meta', 0.0), 0.4);
    var W = 480;
    L.say(g, 'lifting alone', { kind: 'body', x: 520, y: 236, size: 22, color: P.ink }, c('meta', 0.4), 0.3);
    L.hbar(g, { x: 520, y: 248, w: W, h: 36, v: 1.23, max: 1.4, fill: P.cobalt, at: c('meta', 0.5), dur: 0.9 });
    L.say(g, '1.23', { x: 520 + W + 14, y: 278, size: 34, color: P.cobalt }, c('meta', 1.2), 0.3);
    L.say(g, 'lifting plus endurance', { kind: 'body', x: 520, y: 336, size: 22, color: P.ink }, c('running', -0.3), 0.3);
    L.hbar(g, { x: 520, y: 348, w: W, h: 36, v: 0.85, max: 1.4, fill: P.violet, at: c('running', -0.2), dur: 0.9 });
    L.say(g, '0.85', { x: 520 + W * 0.85 / 1.4 + 14, y: 378, size: 34, color: P.violet }, c('running', 0.5), 0.3);
    L.chip(g, { x: 520, y: 400, text: 'with running: clear loss', size: 22, stroke: P.muscleDeep, color: P.muscleDeep, at: c('running', 0.2) });
    L.chip(g, { x: 520, y: 446, text: 'with cycling: no clear loss', size: 22, stroke: L.green, color: L.green, at: c('cycling', 0.0) });
    L.say(g, 'more endurance, bigger cut', { x: 520, y: 526, size: 28, color: P.ink }, c('more', -0.1), 0.4);
    G.evidenceBadge(g, { x: 900, y: 450, grade: 'moderate', size: 19 }).show(tl, c('more', 0.8));
    G.citation(g, { x: 520, y: 548, text: 'Wilson et al. 2012 · J Strength Cond Res · meta-analysis, 21 studies', size: 19 }).show(tl, c('more', 0.9));
  })();

  // ------------------------------------------------------------------ s24 a trade-off, not a verdict
  (function () {
    var sc = X.scene('s24'), g = sc.g;
    var c = X.cues('s24', { measures: ['measures strength', 0.04], race: ['race times', 0.3], trade: ['trade-off', 0.56], verdict: ['not a verdict', 0.8] });
    var row1 = L.chip(g, { x: 520, y: 150, text: '✓  strength and size: measured', size: 34, stroke: L.green, color: L.green, at: c('measures', 0.0) });
    var row2 = L.chip(g, { x: 520, y: 240, text: '?  race times: not measured', size: 34, stroke: P.ink3, color: P.ink2, at: c('race', -0.2) });
    // a balance that tips and rights itself
    var bal = L.node(g, 900, 480);
    L.pop(bal.i, c('trade', -0.4), 14, 0.4);
    var beam = L.g(bal.i, { transform: 'rotate(0)' });
    S.svg('path', { d: 'M-30 70 L0 0 L30 70 Z', fill: P.ink }, bal.i);
    S.svg('rect', { x: -170, y: -6, width: 340, height: 12, rx: 6, fill: P.ink2 }, beam);
    S.svg('rect', { x: -168, y: -52, width: 90, height: 46, rx: 10, fill: P.cobalt }, beam);
    S.svg('rect', { x: 78, y: -52, width: 90, height: 46, rx: 10, fill: P.sparkDeep }, beam);
    L.txt(beam, 'lift', { x: -123, y: -22, 'text-anchor': 'middle', 'font-family': L.F.body, 'font-weight': 700, 'font-size': 20, fill: '#FFFFFF' });
    L.txt(beam, 'run', { x: 123, y: -22, 'text-anchor': 'middle', 'font-family': L.F.body, 'font-weight': 700, 'font-size': 20, fill: P.ink });
    tl.fromTo(beam, { rotation: 0, transformOrigin: '50% 50%' }, { rotation: -9, duration: 0.5, ease: 'power2.out', immediateRender: false }, c('trade', 0.0));
    tl.to(beam, { rotation: 0, duration: 0.6, ease: 'power2.inOut', immediateRender: false }, c('verdict', 0.0));
    L.say(g, 'a trade-off to know about', { x: 520, y: 372, size: 36, color: P.ink }, c('trade', -0.1), 0.4);
    L.say(g, 'not a verdict on your running', { kind: 'body', x: 520, y: 412, size: 24, color: P.ink2 }, c('verdict', -0.2), 0.4);
  })();

  // ------------------------------------------------------------------ s25 catch two: the evidence is thin
  (function () {
    var sc = X.scene('s25'), g = sc.g;
    var c = X.cues('s25', { second: ['Second catch', 0.0], small: ['small and short', 0.14], weeks: ['six to twenty-four', 0.3], trained: ['trained runners', 0.5], quality: ['Quality scores', 0.62], not: ['not every study', 0.82] });
    L.say(g, 'Catch two: the evidence is thin', { x: 520, y: 118, size: 40, color: P.cobalt }, c('second', 0.1), 0.4);
    L.chip(g, { x: 520, y: 170, text: 'small and short trials: 6 to 24 weeks', size: 28, at: c('weeks', -0.3) });
    L.chip(g, { x: 520, y: 244, text: 'mostly trained runners', size: 28, at: c('trained', -0.2) });
    L.chip(g, { x: 520, y: 318, text: 'quality scores: modest', size: 28, at: c('quality', -0.1) });
    L.say(g, 'quality score = how well a study guards against bias', { kind: 'body', x: 540, y: 392, size: 19, color: P.ink2 }, c('quality', 0.5), 0.4);
    L.chip(g, { x: 520, y: 424, text: 'not every study found a benefit', size: 28, stroke: P.sparkDeep, at: c('not', -0.1) });
    G.citation(g, { x: 520, y: 520, text: 'Blagrove et al. 2018; Llanos-Lagos et al. 2024; Balsalobre-Fernandez et al. 2016', size: 19 }).show(tl, c('not', 0.6));
  })();

  // ------------------------------------------------------------------ s26 what we do not know (three open questions in one slot)
  (function () {
    var sc = X.scene('s26'), g = sc.g;
    var c = X.cues('s26', { beg: ['about beginners', 0.04], years: ['over years', 0.32], you: ["what's right for", 0.6], week: ['your week', 0.9] });
    L.say(g, 'What we do not know', { x: 855, y: 120, anchor: 'middle', size: 34, color: P.ink3 }, X.SC.s26[0] + 0.2, 0.4);
    var slots = [['beginners?', c('beg', -0.1), c('years', -0.2)], ['years, not weeks?', c('years', -0.1), c('you', -0.2)], ['you?', c('you', -0.1), null]];
    slots.forEach(function (s, i) {
      var e = L.txt(g, s[0], { x: 855, y: 330, 'text-anchor': 'middle', 'font-family': L.F.head, 'font-weight': 800, 'font-size': i === 2 ? 130 : 76, fill: i === 2 ? P.cobalt : P.ink, opacity: 0 });
      L.pop(e, s[1], 18, 0.45);
      if (s[2] !== null) L.fadeOut(e, s[2], 0.3);
    });
    L.say(g, 'your legs, your history, your week', { kind: 'body', x: 855, y: 420, anchor: 'middle', size: 26, color: P.ink2 }, c('week', -0.4), 0.4);
  })();

  // ------------------------------------------------------------------ s27 back to two runners: the calibrated answer
  (function () {
    var sc = X.scene('s27', { inDur: 0.5 }), g = sc.g, t0 = sc.t0;
    var c = X.cues('s27', { back: ['back to our two runners', 0.0], avg: ['On average', 0.2], less: ['a little less energy', 0.36], small: ['small to moderate', 0.6], larger: ['sometimes larger', 0.76], never: ['never guaranteed', 0.88] });
    // the panel leaves, runner A slides back, runner B returns for a second run
    L.fadeOut(X.plateL, t0 - 0.05, 0.5);
    tl.fromTo(X.wrapA, { attr: { transform: 'translate(250 0) scale(1)' } }, { attr: { transform: 'translate(380 168) scale(0.7)' }, duration: 0.8, ease: 'power3.inOut', immediateRender: false }, t0 - 0.05);
    tl.fromTo(X.wrapB, { attr: { transform: 'translate(930 168) scale(0.7)' } }, { attr: { transform: 'translate(980 168) scale(0.7)' }, duration: 0.01, immediateRender: false }, t0 - 0.1);
    tl.fromTo(X.wrapB, { opacity: 0 }, { opacity: 0.62, duration: 0.6, immediateRender: false }, t0 + 0.1);
    X.jogB.run(tl, t0 + 0.1, X.D - t0 - 0.1 - X.jogA.period);
    // the plan card from chapter 1, small, with every stop checked
    var pw = L.g(g, { transform: 'translate(444 12) scale(0.6)' });
    var plan = X.planCard(pw, 0, 0);
    plan.all(c('back', 0.4));
    [0, 1, 2, 3].forEach(function (i) { plan.check(i, c('small', 0.2 + i * 0.35)); });
    // the same two meters as the opening, now labelled
    L.meter(g, { x: 150, y: 300, w: 46, h: 190, level: 0.9, fill: P.muscle, at: c('back', 0.6), dur: 1.0 });
    L.meter(g, { x: 1130, y: 300, w: 46, h: 190, level: 0.58, fill: P.muscle, at: c('back', 0.7), dur: 1.0 });
    L.say(g, 'no added lifting', { kind: 'body', x: 40, y: 524, size: 20, color: P.ink2 }, c('avg', 0.0), 0.3);
    L.say(g, 'added heavy lifting', { kind: 'body', x: 1240, y: 524, anchor: 'end', size: 20, color: P.ink2 }, c('avg', 0.1), 0.3);
    L.say(g, 'a little less energy per stride', { kind: 'body', x: 1240, y: 552, anchor: 'end', size: 19, color: L.green }, c('less', 0.0), 0.3);
    L.say(g, 'small to moderate', { x: 680, y: 296, anchor: 'middle', size: 34, color: P.cobalt }, c('small', -0.1), 0.4);
    L.say(g, 'sometimes larger', { kind: 'body', x: 680, y: 336, anchor: 'middle', size: 24, color: P.ink }, c('larger', -0.1), 0.4);
    L.say(g, 'never guaranteed', { kind: 'body', x: 680, y: 372, anchor: 'middle', size: 24, color: P.muscleDeep }, c('never', -0.1), 0.4);
    G.evidenceBadge(g, { x: 872, y: 100, grade: 'strong', label: 'Strong evidence for the direction', size: 19 }).show(tl, c('never', 0.7));
  })();

  // ------------------------------------------------------------------ s28 the limits and the sources
  (function () {
    var sc = X.scene('s28', { last: true, inDur: 0.5 }), g = sc.g, t0 = sc.t0, D = X.D;
    var c = X.cues('s28', { limits: ['with its limits', 0.0], general: ['general education', 0.26], injured: ['injured or unsure', 0.5], pro: ['qualified professional', 0.6] });
    // the whole card pushes in very slowly for the whole scene, so the picture never sits still under narration
    tl.fromTo(g, { scale: 1, transformOrigin: '50% 50%' }, { scale: 1.03, duration: D - t0, ease: 'none', immediateRender: false }, t0);
    var veil = S.svg('rect', { x: -40, y: -40, width: 1360, height: 800, fill: P.paper, opacity: 0 }, g);
    tl.fromTo(veil, { opacity: 0 }, { opacity: 0.88, duration: 0.6, immediateRender: false }, t0);
    var end = G.endCard(g, { x: 56, y: 110, width: 560, lines: ['Heavy lifting tends to lower running cost', 'Small to moderate, not guaranteed', 'The trials are small and short'], note: ' ' });
    end.show(tl, c('limits', 0.4), 0.4);
    // the general-education line, large enough to read (the card's own note line is too small)
    var ge = L.g(g, { opacity: 0 });
    L.txt(ge, 'General education, not medical advice.', { x: 60, y: 392, 'font-family': L.F.head, 'font-weight': 800, 'font-size': 28, fill: P.ink });
    L.txt(ge, 'If you are injured or unsure, ask a qualified professional', { x: 60, y: 428, 'font-family': L.F.body, 'font-weight': 600, 'font-size': 22, fill: P.ink2 });
    L.txt(ge, 'before changing your training.', { x: 60, y: 458, 'font-family': L.F.body, 'font-weight': 600, 'font-size': 22, fill: P.ink2 });
    L.fadeIn(ge, c('general', 0.0), 0.5);
    // sources slate: a header, then one source per beat across the scene (shifted left to fit 1280px cleanly)
    L.say(g, 'SOURCES', { x: 700, y: 146, size: 18, color: P.cobalt, font: L.F.mono, weight: 700 }, c('limits', 0.6), 0.4);
    var list = ['Barnes and Kilding 2015 · Sports Med Open', 'Keller et al. 1996 · Clin Biomech', 'Lai et al. 2014 · J Exp Biol', 'Albracht and Arampatzis 2013 · Eur J Appl Physiol',
      'Blagrove et al. 2018 · Sports Med', 'Eihara et al. 2022 · Sports Med Open', 'Balsalobre-Fernandez 2016 · J Strength Cond Res', 'Storen et al. 2008 · Med Sci Sports Exerc',
      'Llanos-Lagos et al. 2024 · Sports Med', 'Wilson et al. 2012 · J Strength Cond Res'];
    var span = Math.max(4, (D - 1.8) - (t0 + 1.6));
    list.forEach(function (t, i) {
      var e = L.txt(g, t, { x: 700, y: 182 + i * 32, 'font-family': L.F.mono, 'font-weight': 500, 'font-size': 15, fill: P.ink2, opacity: 0 });
      L.pop(e, t0 + 1.6 + i * (span / list.length), 8, 0.45);
    });
    // the Sinew lockup arrives with a spark that pulses twice, then rests for the last seconds
    var lockN = L.node(g, 0, 0);
    G.logo(lockN.i, { variant: 'lockup', size: 34, x: 960, y: 560 });
    L.pop(lockN.i, c('pro', 0.7), 10, 0.6);
    L.pulse(lockN.o, c('pro', 1.6), 1.06); L.pulse(lockN.o, c('pro', 3.0), 1.06);
  })();
};
