/*
 * Film helper library for lifting-faster-runner. Plain deterministic helpers (no timers, no randomness, no
 * infinite repeats): every entrance is a fromTo with immediateRender so a seek lands on the right frame.
 * Positions use an outer group (translate) and an inner group that the tweens animate.
 */
window.makeLib = function (S, tl, K, G, P) {
  var L = {};
  L.F = { head: "'Outfit', 'Inter', sans-serif", body: "'Inter', sans-serif", mono: "'JetBrains Mono', monospace" };
  L.green = '#0B7A52';

  L.g = function (parent, attrs) { return S.svg('g', attrs || {}, parent); };
  L.txt = function (parent, str, a) { var t = S.svg('text', a || {}, parent); t.textContent = str; return t; };

  L.fadeIn = function (el, at, d) {
    tl.fromTo(el, { opacity: 0 }, { opacity: 1, duration: d || 0.4, ease: 'power1.out', immediateRender: true }, at);
    return at + (d || 0.4);
  };
  L.fadeOut = function (el, at, d) {
    tl.fromTo(el, { opacity: 1 }, { opacity: 0, duration: d || 0.35, ease: 'power1.in', immediateRender: false }, at);
    return at + (d || 0.35);
  };
  // rise in: opacity and a small vertical travel
  L.pop = function (el, at, dy, d) {
    tl.fromTo(el, { opacity: 0, y: dy === undefined ? 16 : dy }, { opacity: 1, y: 0, duration: d || 0.45, ease: 'back.out(1.6)', immediateRender: true }, at);
    return at + (d || 0.45);
  };
  // an emphasis pulse (used for the planned emphasis beats): scale up and settle, never repeating
  L.pulse = function (el, at, amt) {
    var a = amt || 1.05;
    tl.fromTo(el, { scale: 1, transformOrigin: '50% 50%' }, { scale: a, duration: 0.18, ease: 'power2.out', immediateRender: false }, at);
    tl.to(el, { scale: 1, duration: 0.32, ease: 'power2.inOut', immediateRender: false }, at + 0.18);
  };

  // a positioned node: outer group carries the translate, inner group is animated
  L.node = function (parent, x, y) {
    var o = L.g(parent, { transform: 'translate(' + x + ' ' + y + ')' });
    return { o: o, i: L.g(o) };
  };

  // rounded label chip; width from an estimate of the glyph widths (no layout measurement)
  L.chip = function (parent, a) {
    var size = a.size || 22, pad = a.pad || size * 0.7, font = a.font || L.F.body;
    var w = a.w || Math.round(a.text.length * size * (font === L.F.mono ? 0.6 : 0.55) + pad * 2);
    var h = a.h || Math.round(size * 1.9);
    var x = a.anchor === 'middle' ? a.x - w / 2 : (a.anchor === 'end' ? a.x - w : a.x);
    var n = L.node(parent, x, a.y);
    S.svg('rect', { x: 0, y: 0, width: w, height: h, rx: Math.min(h / 2, a.r || h / 2), fill: a.fill || '#FFFFFF', stroke: a.stroke || P.ink3, 'stroke-width': a.sw || 2 }, n.i);
    L.txt(n.i, a.text, { x: w / 2, y: h / 2 + size * 0.34, 'text-anchor': 'middle', 'font-family': font, 'font-weight': a.weight || 700, 'font-size': size, fill: a.color || P.ink });
    n.w = w; n.h = h;
    if (a.at !== undefined) L.pop(n.i, a.at, 12, 0.4);
    return n;
  };

  L.card = function (parent, a) {
    var n = L.node(parent, a.x, a.y);
    S.svg('rect', { x: 0, y: 0, width: a.w, height: a.h, rx: a.r || 20, fill: a.fill || '#FFFFFF', stroke: a.stroke || P.paper2, 'stroke-width': a.sw || 3 }, n.i);
    n.w = a.w; n.h = a.h;
    if (a.at !== undefined) L.pop(n.i, a.at, 14, 0.45);
    return n;
  };

  // big text: Outfit by default
  L.head = function (parent, str, a) {
    return L.txt(parent, str, { x: a.x, y: a.y, 'text-anchor': a.anchor || 'start', 'font-family': a.font || L.F.head, 'font-weight': a.weight || 800, 'font-size': a.size || 34, fill: a.color || P.ink, opacity: 0 });
  };
  L.body = function (parent, str, a) {
    return L.txt(parent, str, { x: a.x, y: a.y, 'text-anchor': a.anchor || 'start', 'font-family': a.font || L.F.body, 'font-weight': a.weight || 600, 'font-size': a.size || 20, fill: a.color || P.ink2, opacity: 0 });
  };
  // text that appears at a time (fade + rise), returns the element
  L.say = function (parent, str, a, at, d) {
    var e = (a.kind === 'body' ? L.body : L.head)(parent, str, a);
    L.pop(e, at, 10, d || 0.4);
    return e;
  };

  // horizontal bar growing from the left
  L.hbar = function (parent, a) {
    var track = a.track === false ? null : S.svg('rect', { x: a.x, y: a.y, width: a.w, height: a.h, rx: a.h / 2, fill: P.paper2 }, parent);
    var w = Math.max(0.001, a.w * (a.v / a.max));
    var r = S.svg('rect', { x: a.x, y: a.y, width: w, height: a.h, rx: a.h / 2, fill: a.fill || P.cobalt }, parent);
    tl.fromTo(r, { attr: { width: 0 } }, { attr: { width: w }, duration: a.dur || 0.8, ease: 'power2.out', immediateRender: true }, a.at);
    return { track: track, bar: r, w: w };
  };

  // vertical gauge: a track and a fill that rises from the bottom to level (0..1)
  L.meter = function (parent, a) {
    var n = L.node(parent, a.x, a.y);
    S.svg('rect', { x: 0, y: 0, width: a.w, height: a.h, rx: 12, fill: '#FFFFFF', stroke: P.ink3, 'stroke-width': 3 }, n.i);
    var hh = a.h * a.level;
    var fill = S.svg('rect', { x: 5, y: a.h - 5 - (hh - 10), width: a.w - 10, height: Math.max(1, hh - 10), rx: 8, fill: a.fill || P.muscle }, n.i);
    tl.fromTo(fill, { attr: { y: a.h - 5, height: 0.001 } }, { attr: { y: a.h - 5 - (hh - 10), height: Math.max(1, hh - 10) }, duration: a.dur || 1.0, ease: 'power2.out', immediateRender: true }, a.at);
    if (a.label) L.txt(n.i, a.label, { x: a.w / 2, y: a.h + 26, 'text-anchor': 'middle', 'font-family': L.F.body, 'font-weight': 700, 'font-size': a.lsize || 18, fill: P.ink2 });
    n.fill = fill;
    return n;
  };

  // a scene group: shown from t0 to t1 with varied entrance choreography (fade, rise, glide)
  var _scIdx = 0;
  L.scene = function (parent, t0, t1, opts) {
    var o = opts || {};
    var g = L.g(parent, { opacity: o.first ? 1 : 0 });
    var mode = _scIdx++ % 3;
    // the first scene is already on screen at frame 0 (layered first second)
    if (!o.first) {
      if (mode === 1) tl.fromTo(g, { opacity: 0, y: 12 }, { opacity: 1, y: 0, duration: o.inDur || 0.42, ease: 'power2.out', immediateRender: false }, t0);
      else if (mode === 2) tl.fromTo(g, { opacity: 0, x: 14 }, { opacity: 1, x: 0, duration: o.inDur || 0.38, ease: 'power3.out', immediateRender: false }, t0);
      else tl.fromTo(g, { opacity: 0 }, { opacity: 1, duration: o.inDur || 0.32, ease: 'power1.out', immediateRender: false }, t0);
    }
    if (!o.last) tl.fromTo(g, { opacity: 1 }, { opacity: 0, duration: o.outDur || 0.38, ease: 'power1.in', immediateRender: false }, t1 - (o.outDur || 0.38));
    return { g: g, t0: t0, t1: t1, d: t1 - t0 };
  };

  // chapter banner at the top of the panel with an accent bar sweep (empty-stage dip rhythm)
  L.banner = function (parent, n, title, at, hold) {
    var g = L.g(parent, { opacity: 0 });
    var bar = S.svg('rect', { x: 615, y: 74, width: 480, height: 4, rx: 2, fill: P.cobalt }, g);
    L.txt(g, 'CHAPTER ' + n, { x: 855, y: 100, 'text-anchor': 'middle', 'font-family': L.F.mono, 'font-weight': 700, 'font-size': 19, fill: P.cobalt, 'letter-spacing': '0.18em' });
    L.txt(g, title, { x: 855, y: 138, 'text-anchor': 'middle', 'font-family': L.F.head, 'font-weight': 800, 'font-size': 38, fill: P.ink });
    tl.fromTo(g, { opacity: 0, y: -8 }, { opacity: 1, y: 0, duration: 0.45, ease: 'power2.out', immediateRender: false }, at);
    tl.fromTo(bar, { attr: { width: 0, x: 855 } }, { attr: { width: 480, x: 615 }, duration: 0.55, ease: 'power3.out', immediateRender: false }, at);
    tl.fromTo(g, { opacity: 1 }, { opacity: 0, duration: 0.4, immediateRender: false }, at + (hold || 3.2));
    return g;
  };
  // a straight arrow from (x1,y1) to (x2,y2) that grows to full length
  L.arrow = function (parent, a) {
    var g = L.g(parent, { opacity: 0 });
    var dx = a.x2 - a.x1, dy = a.y2 - a.y1, len = Math.hypot(dx, dy), ux = dx / len, uy = dy / len;
    S.svg('line', { x1: a.x1, y1: a.y1, x2: a.x2 - ux * 14, y2: a.y2 - uy * 14, stroke: a.color || P.ink, 'stroke-width': a.w || 6, 'stroke-linecap': 'round' }, g);
    S.svg('path', { d: 'M' + a.x2 + ' ' + a.y2 + ' L' + (a.x2 - ux * 22 - uy * 11) + ' ' + (a.y2 - uy * 22 + ux * 11) + ' L' + (a.x2 - ux * 22 + uy * 11) + ' ' + (a.y2 - uy * 22 - ux * 11) + ' Z', fill: a.color || P.ink }, g);
    if (a.at !== undefined) L.fadeIn(g, a.at, a.d || 0.35);
    return g;
  };

  return L;
};
