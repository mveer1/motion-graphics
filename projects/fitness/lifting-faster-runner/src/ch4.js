/* Chapter 4 (s17-s22): which kind of lifting. Claims c6 (heavy vs jumps, load, duration), c7 (speed), c8 (what trials tested). */
window.CH = window.CH || {};
CH.c4 = function (X) {
  var S = X.S, tl = X.tl, G = X.G, P = X.P, L = X.L;

  // ------------------------------------------------------------------ s17 four methods; tiles grow into their terms
  (function () {
    var sc = X.scene('s17', { inDur: 0.5 }), g = sc.g, t0 = sc.t0;
    var c = X.cues('s17', { covers: ['covers a lot', 0.04], heavy: ['heavy loads', 0.2], lighter: ['lighter loads', 0.3], jump: ['jumping drills', 0.42], plyo: ['plyometrics', 0.5], iso: ['isometric holds', 0.66], press: ['without moving', 0.8], same: ['work the same', 0.92] });
    L.banner(g, 4, 'Heavy loads, lighter loads or jumps', t0 + 0.3, 3.0);
    function tile(x, y, label, color, icon, at, defn, defAt) {
      var n = L.node(g, x, y);
      var r = S.svg('rect', { x: 0, y: 0, width: 330, height: 92, rx: 20, fill: '#FFFFFF', stroke: color, 'stroke-width': 4 }, n.i);
      icon(n.i);
      L.txt(n.i, label, { x: 118, y: 56, 'font-family': L.F.head, 'font-weight': 800, 'font-size': 32, fill: P.ink });
      L.pop(n.i, at, 16, 0.45);
      if (defn) {
        // the tile grows into its term card
        tl.fromTo(r, { attr: { height: 92 } }, { attr: { height: 134 }, duration: 0.45, ease: 'power2.out', immediateRender: false }, defAt);
        var d = L.txt(n.i, defn, { x: 20, y: 120, 'font-family': L.F.body, 'font-weight': 700, 'font-size': 18, fill: color, opacity: 0 });
        L.fadeIn(d, defAt + 0.2, 0.35);
      }
    }
    function bar(w, h, plateR) { return function (p) {
      S.svg('rect', { x: 18, y: 44, width: 84, height: 6, rx: 3, fill: P.ink }, p);
      S.svg('rect', { x: 24, y: 44 - h / 2 + 3, width: 10, height: h, rx: 3, fill: P.ink }, p);
      S.svg('rect', { x: 86, y: 44 - h / 2 + 3, width: 10, height: h, rx: 3, fill: P.ink }, p);
      if (plateR) { S.svg('rect', { x: 36, y: 44 - h / 2 + 8, width: 8, height: h - 10, rx: 3, fill: P.ink }, p); S.svg('rect', { x: 76, y: 44 - h / 2 + 8, width: 8, height: h - 10, rx: 3, fill: P.ink }, p); }
    }; }
    tile(520, 190, 'heavy loads', P.cobalt, bar(0, 46, true), c('heavy', -0.1));
    tile(870, 190, 'lighter loads', P.ink3, bar(0, 26, false), c('lighter', -0.1));
    tile(520, 330, 'jumps', P.sparkDeep, function (p) { S.svg('path', { d: 'M60 70 L60 26 M44 42 L60 24 L76 42', stroke: P.ink, 'stroke-width': 7, fill: 'none', 'stroke-linecap': 'round', 'stroke-linejoin': 'round' }, p); }, c('jump', -0.1), 'plyometrics = jumping drills', c('plyo', -0.3));
    tile(870, 330, 'holds', L.green, function (p) { S.svg('rect', { x: 44, y: 24, width: 12, height: 44, rx: 4, fill: P.ink }, p); S.svg('rect', { x: 66, y: 24, width: 12, height: 44, rx: 4, fill: P.ink }, p); }, c('iso', -0.2), 'isometric = press, no movement', c('press', -0.5));
    L.say(g, 'do they all work the same?', { x: 855, y: 520, anchor: 'middle', size: 34, color: P.cobalt }, c('same', -0.2), 0.45);
  })();

  // ------------------------------------------------------------------ s18 heavy against jumps (dot and range over a zero line)
  (function () {
    var sc = X.scene('s18'), g = sc.g;
    var c = X.cues('s18', { side: ['side by side', 0.1], heavy: ['Heavy lifting came', 0.28], small: ['small effect', 0.46], trivial: ['trivial one', 0.6], range: ['likely range', 0.8], noeff: ['includes no effect', 0.88] });
    var Z = 880, k = 560, mx = function (v) { return Z + v * k; };
    L.say(g, '22 studies, side by side', { kind: 'body', x: 520, y: 108, size: 24, color: P.ink }, c('side', 0.0), 0.4);
    // axis: lower energy cost to the left
    S.svg('line', { x1: Z, y1: 150, x2: Z, y2: 440, stroke: P.ink, 'stroke-width': 4 }, g);
    L.say(g, 'no effect', { kind: 'body', x: Z, y: 142, anchor: 'middle', size: 18, color: P.ink2 }, c('side', 0.3), 0.3);
    L.say(g, '← lower running cost (better)', { kind: 'body', x: Z - 12, y: 470, anchor: 'end', size: 18, color: L.green }, c('side', 0.5), 0.3);
    function row(y, label, g0, lo, hi, color, tag, at) {
      L.say(g, label, { x: 520, y: y - 38, size: 30, color: P.ink }, at - 0.4, 0.4);
      var line = S.svg('rect', { x: mx(lo), y: y - 6, width: 1, height: 12, rx: 6, fill: color, opacity: 0.55 }, g);
      tl.fromTo(line, { attr: { width: 0.001 } }, { attr: { width: mx(hi) - mx(lo) }, duration: 0.8, ease: 'power2.out', immediateRender: true }, at);
      var dot = L.node(g, mx(g0), y);
      S.svg('circle', { cx: 0, cy: 0, r: 15, fill: color, stroke: '#FFFFFF', 'stroke-width': 4 }, dot.i);
      L.pop(dot.i, at + 0.5, 0, 0.35);
      L.say(g, tag, { x: mx(g0), y: y + 50, anchor: 'middle', size: 30, color: color }, at + 0.6, 0.4);
    }
    row(250, 'Heavy lifting', -0.32, -0.55, -0.10, P.cobalt, 'small', c('heavy', 0.0));
    row(380, 'Jumps', -0.13, -0.47, 0.21, P.sparkDeep, 'trivial', c('trivial', -0.3));
    L.chip(g, { x: 1010, y: 330, anchor: 'middle', text: 'range includes no effect', size: 19, stroke: P.muscleDeep, color: P.muscleDeep, at: c('noeff', -0.2) });
    L.chip(g, { x: 520, y: 500, text: 'dot: best estimate', size: 17, stroke: P.ink3, color: P.ink2, at: c('range', -0.4) });
    L.chip(g, { x: 700, y: 500, text: 'bar: likely range', size: 17, stroke: P.ink3, color: P.ink2, at: c('range', -0.2) });
    G.evidenceBadge(g, { x: 900, y: 498, grade: 'moderate', size: 16 }).show(tl, c('noeff', 0.7));
    G.citation(g, { x: 520, y: 548, text: 'Eihara et al. 2022 · Sports Med Open · meta-analysis, 22 studies', size: 14 }).show(tl, c('noeff', 0.8));
  })();

  // ------------------------------------------------------------------ s19 how heavy: the load scale, near-maximal did best
  (function () {
    var sc = X.scene('s19'), g = sc.g;
    var c = X.cues('s19', { within: ['Within heavy', 0.0], near: ['near-maximal', 0.12], ninety: ['ninety percent', 0.3], once: ['lift once', 0.5], rep: ['one-rep max', 0.58], longer: ['longer programmes', 0.76] });
    L.say(g, 'load, as a share of one-rep max', { kind: 'body', x: 520, y: 112, size: 24, color: P.ink }, c('within', 0.2), 0.4);
    var X0 = 540, X1 = 1170, Y = 190, ld = function (v) { return X0 + (v - 40) / 60 * (X1 - X0); };
    S.svg('rect', { x: ld(40), y: Y, width: ld(80) - ld(40), height: 44, rx: 8, fill: P.paper2 }, g);
    S.svg('rect', { x: ld(80), y: Y, width: ld(90) - ld(80), height: 44, rx: 0, fill: P.cobaltGlass }, g);
    var hot = S.svg('rect', { x: ld(90), y: Y, width: 1, height: 44, rx: 8, fill: P.cobalt }, g);
    tl.fromTo(hot, { attr: { width: 0.001 } }, { attr: { width: ld(100) - ld(90) }, duration: 0.7, ease: 'power2.out', immediateRender: true }, c('ninety', -0.3));
    [40, 60, 80, 90, 100].forEach(function (v) { L.txt(g, v + '%', { x: ld(v), y: Y + 74, 'text-anchor': 'middle', 'font-family': L.F.mono, 'font-weight': 700, 'font-size': 18, fill: P.ink2 }); });
    L.say(g, 'lighter', { kind: 'body', x: ld(60), y: Y - 12, anchor: 'middle', size: 20, color: P.ink3 }, c('near', -0.1), 0.3);
    L.say(g, 'near-maximal: best', { x: ld(95), y: Y - 12, anchor: 'middle', size: 22, color: P.cobalt }, c('near', 0.2), 0.4);
    // the term, highlighted when named
    var term = L.chip(g, { x: 855, y: 318, anchor: 'middle', text: 'one-rep max = the most you can lift once', size: 28, stroke: P.spark, color: P.ink, at: c('rep', -0.4) });
    L.hbar(g, { x: 560, y: 366, w: 590, h: 7, v: 1, max: 1, fill: P.spark, track: false, at: c('rep', 0.2), dur: 0.5 });
    // longer programmes did better
    L.say(g, 'programme length', { kind: 'body', x: 520, y: 424, size: 22, color: P.ink }, c('longer', -0.3), 0.4);
    L.hbar(g, { x: 520, y: 438, w: 230, h: 28, v: 3, max: 10, fill: P.ink3, at: c('longer', 0.0), dur: 0.7 });
    L.say(g, 'shorter', { kind: 'body', x: 760, y: 460, size: 19, color: P.ink3 }, c('longer', 0.4), 0.3);
    L.hbar(g, { x: 520, y: 478, w: 560, h: 28, v: 8, max: 10, fill: P.cobalt, at: c('longer', 0.3), dur: 0.9 });
    L.say(g, 'longer did better', { kind: 'body', x: 1220, y: 470, anchor: 'end', size: 20, color: P.cobalt }, c('longer', 0.9), 0.3);
    G.citation(g, { x: 520, y: 548, text: 'Eihara et al. 2022 · near-maximal = 90% of one-rep max or more', size: 14 }).show(tl, c('longer', 1.0));
  })();

  // ------------------------------------------------------------------ s20 speed matters (a slider over running speed)
  (function () {
    var sc = X.scene('s20'), g = sc.g;
    var c = X.cues('s20', { added: ['added running speed', 0.0], heavy: ['Heavy lifting helped', 0.2], fitter: ['fitter runners', 0.36], jumps: ['Jumps helped', 0.5], twelve: ['twelve kilometres', 0.6], lighter: ['Lighter loads', 0.8] });
    var X0 = 560, X1 = 1170, Y = 246, sp = function (v) { return X0 + (v - 8) / 10 * (X1 - X0); };
    L.say(g, 'running speed, km/h', { kind: 'body', x: 520, y: 112, size: 22, color: P.ink2 }, c('added', 0.2), 0.4);
    S.svg('rect', { x: X0, y: Y - 6, width: X1 - X0, height: 12, rx: 6, fill: P.paper2 }, g);
    [8, 12, 18].forEach(function (v) { L.txt(g, String(v), { x: sp(v), y: Y + 40, 'text-anchor': 'middle', 'font-family': L.F.mono, 'font-weight': 700, 'font-size': 20, fill: P.ink2 }); });
    // bands: jumps up to 12; heavy across the range, stronger to the right
    var jb = S.svg('rect', { x: sp(8), y: Y - 80, width: sp(12) - sp(8), height: 52, rx: 12, fill: P.spark, opacity: 0 }, g);
    L.fadeIn(jb, c('jumps', -0.3), 0.4); tl.to(jb, { opacity: 0.35, duration: 0.5, immediateRender: false }, c('lighter', -0.6));
    L.txt(g, 'jumps helped: 12 km/h or slower', { x: sp(8), y: Y - 92, 'font-family': L.F.body, 'font-weight': 700, 'font-size': 20, fill: P.ink, opacity: 0 });
    var jl = g.lastChild; L.fadeIn(jl, c('twelve', -0.2), 0.4);
    var hb = S.svg('rect', { x: sp(8.6), y: Y + 70, width: sp(17.9) - sp(8.6), height: 52, rx: 12, fill: P.cobalt, opacity: 0 }, g);
    L.fadeIn(hb, c('heavy', 0.0), 0.5);
    L.txt(g, 'heavy lifting: more at faster paces', { x: sp(8.6) + 12, y: Y + 102, 'font-family': L.F.body, 'font-weight': 700, 'font-size': 18, fill: '#FFFFFF', opacity: 0 });
    L.fadeIn(g.lastChild, c('heavy', 0.4), 0.4);
    L.arrow(g, { x1: sp(10), y1: Y + 154, x2: sp(17.5), y2: Y + 154, color: P.cobalt, w: 5, at: c('heavy', 0.6) });
    // the slider knob travels along the speed axis while the narrator moves through the findings
    var knob = L.g(g, { opacity: 0 });
    S.svg('circle', { cx: 0, cy: 0, r: 17, fill: P.ink, stroke: '#FFFFFF', 'stroke-width': 4 }, knob);
    var st = { v: 0 };
    function draw() { knob.setAttribute('transform', 'translate(' + (sp(8 + st.v * 10)).toFixed(1) + ' ' + Y + ')'); }
    draw(); L.fadeIn(knob, c('added', 0.3), 0.3);
    tl.fromTo(st, { v: 0 }, { v: 1, duration: Math.max(2, c('lighter', 0.3) - c('added', 0.3)), ease: 'none', immediateRender: true, onUpdate: draw }, c('added', 0.3));
    L.chip(g, { x: 520, y: 404, text: 'fitter runners gained more from heavy lifting', size: 21, stroke: P.cobalt, color: P.cobalt, at: c('fitter', 0.0) });
    L.chip(g, { x: 520, y: 452, text: 'lighter loads and holds: no clear benefit', size: 21, stroke: P.ink3, at: c('lighter', 0.0) });
    L.chip(g, { x: 800, y: 500, text: 'across studies, not one runner', size: 17, font: L.F.mono, weight: 600, stroke: P.sparkDeep, color: P.ink2, at: c('lighter', 0.8) });
    G.evidenceBadge(g, { x: 520, y: 500, grade: 'moderate', size: 16 }).show(tl, c('lighter', 1.0));
    G.citation(g, { x: 520, y: 548, text: 'Llanos-Lagos et al. 2024 · Sports Med · meta-analysis', size: 14 }).show(tl, c('lighter', 1.1));
  })();

  // ------------------------------------------------------------------ s21 where the evidence disagrees (split stage)
  (function () {
    var sc = X.scene('s21'), g = sc.g;
    var c = X.cues('s21', { clash: ['results clash', 0.0], one: ['One review', 0.12], gains: ['big gains', 0.3], y24: ['2024 review', 0.5], none: ['saw none', 0.62], heavy: ['Heavy means', 0.8] });
    L.say(g, 'Some results clash', { x: 855, y: 112, anchor: 'middle', size: 40, color: P.muscleDeep }, c('clash', 0.1), 0.4);
    function card(x, title, sub, verdict, more, vcolor, at, vat) {
      var cd = L.card(g, { x: x, y: 150, w: 330, h: 250, r: 24, stroke: vcolor, at: at });
      L.txt(cd.i, title, { x: 24, y: 48, 'font-family': L.F.head, 'font-weight': 800, 'font-size': 26, fill: P.ink });
      L.txt(cd.i, sub, { x: 24, y: 82, 'font-family': L.F.body, 'font-weight': 600, 'font-size': 18, fill: P.ink2 });
      var v = L.txt(cd.i, verdict, { x: 24, y: 176, 'font-family': L.F.head, 'font-weight': 800, 'font-size': 44, fill: vcolor, opacity: 0 });
      L.txt(cd.i, more, { x: 24, y: 214, 'font-family': L.F.body, 'font-weight': 600, 'font-size': 18, fill: P.ink2 });
      L.fadeIn(v, vat, 0.4);
    }
    card(520, 'One review', 'highly trained runners, 5 trials', 'big gains', 'from lighter loads plus jumps', P.violet, c('one', -0.1), c('gains', -0.2));
    card(880, 'The 2024 review', '652 runners', 'no benefit', 'from lighter loads alone', P.ink3, c('y24', -0.1), c('none', -0.2));
    L.chip(g, { x: 855, y: 276, anchor: 'middle', text: '≠', size: 40, w: 70, h: 70, stroke: P.muscleDeep, color: P.muscleDeep, at: c('none', 0.2) });
    L.chip(g, { x: 855, y: 450, anchor: 'middle', text: 'heavy means different things: 80% or more vs 90% or more', size: 22, stroke: P.sparkDeep, color: P.ink, at: c('heavy', -0.1) });
    G.citation(g, { x: 520, y: 520, text: 'Balsalobre-Fernandez et al. 2016; Llanos-Lagos et al. 2024; Eihara et al. 2022', size: 14 }).show(tl, c('heavy', 0.6));
  })();

  // ------------------------------------------------------------------ s22 what the trials tested (week strip and duration bar)
  (function () {
    var sc = X.scene('s22'), g = sc.g;
    var c = X.cues('s22', { what: ['actually do', 0.04], two: ['two or three', 0.2], eight: ['eight to twelve', 0.38], longer: ['sometimes longer', 0.54], tested: ['what was tested', 0.64], presc: ['not a prescription', 0.74], catches: ['two catches', 0.9] });
    L.say(g, 'In the trials', { x: 520, y: 112, size: 34, color: P.cobalt }, c('what', 0.2), 0.4);
    // a week as seven blocks with two or three lifting sessions
    L.say(g, 'one week', { kind: 'body', x: 520, y: 170, size: 20, color: P.ink2 }, c('two', -0.3), 0.4);
    for (var d = 0; d < 7; d++) {
      var bx = 520 + d * 92, on = (d === 1 || d === 4 || d === 6);
      var blk = L.node(g, bx, 186);
      S.svg('rect', { x: 0, y: 0, width: 80, height: 70, rx: 14, fill: '#FFFFFF', stroke: P.paper2, 'stroke-width': 3 }, blk.i);
      L.pop(blk.i, c('two', -0.2 + d * 0.06), 10, 0.3);
      if (on) {
        var tk = L.node(g, bx + 40, 221);
        S.svg('rect', { x: -20, y: -3, width: 40, height: 6, rx: 3, fill: d === 6 ? P.sparkDeep : P.cobalt }, tk.i);
        S.svg('rect', { x: -26, y: -11, width: 8, height: 22, rx: 3, fill: d === 6 ? P.sparkDeep : P.cobalt }, tk.i);
        S.svg('rect', { x: 18, y: -11, width: 8, height: 22, rx: 3, fill: d === 6 ? P.sparkDeep : P.cobalt }, tk.i);
        L.pop(tk.i, c('two', 0.5 + d * 0.15), 8, 0.35);
      }
    }
    L.say(g, '2 or 3 lifting sessions', { x: 520, y: 296, size: 30, color: P.ink }, c('two', 0.9), 0.4);
    // duration in weeks 0 to 24
    var X0 = 540, X1 = 1170, Y = 392, wk = function (v) { return X0 + v / 24 * (X1 - X0); };
    S.svg('rect', { x: X0, y: Y - 6, width: X1 - X0, height: 12, rx: 6, fill: P.paper2 }, g);
    [0, 8, 12, 24].forEach(function (v) { L.txt(g, v + (v === 24 ? ' weeks' : ''), { x: wk(v), y: Y + 46, 'text-anchor': 'middle', 'font-family': L.F.mono, 'font-weight': 700, 'font-size': 18, fill: P.ink2 }); });
    var wide = S.svg('rect', { x: wk(6), y: Y - 16, width: 1, height: 32, rx: 12, fill: P.cobaltGlass }, g);
    tl.fromTo(wide, { attr: { width: 0.001 } }, { attr: { width: wk(24) - wk(6) }, duration: 0.8, ease: 'power2.out', immediateRender: true }, c('longer', -0.3));
    var core = S.svg('rect', { x: wk(8), y: Y - 16, width: 1, height: 32, rx: 12, fill: P.cobalt }, g);
    tl.fromTo(core, { attr: { width: 0.001 } }, { attr: { width: wk(12) - wk(8) }, duration: 0.7, ease: 'power2.out', immediateRender: true }, c('eight', -0.2));
    L.say(g, '8 to 12 weeks, sometimes longer', { kind: 'body', x: 540, y: Y - 34, size: 21, color: P.cobalt }, c('eight', 0.2), 0.4);
    L.chip(g, { x: 520, y: 470, text: 'WHAT WAS TESTED', size: 20, font: L.F.mono, weight: 700, stroke: P.cobalt, color: P.cobalt, at: c('tested', 0.0) });
    L.chip(g, { x: 770, y: 470, text: 'not a prescription', size: 22, stroke: P.muscleDeep, color: P.muscleDeep, at: c('presc', -0.1) });
    L.say(g, 'two catches ahead', { x: 1226, y: 497, anchor: 'end', size: 22, color: P.ink3 }, c('catches', -0.1), 0.4);
    G.citation(g, { x: 520, y: 548, text: 'Balsalobre-Fernandez 2016; Llanos-Lagos 2024; Blagrove 2018', size: 14 }).show(tl, c('tested', 0.4));
  })();
};
