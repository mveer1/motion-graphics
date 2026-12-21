/*
 * Motion Lab studio runtime - motion (src/studio/studio-motion.js)
 * Scene transitions (wipe, iris, push, shape cover, liquid, match cut, mask reveal), 2.5D depth
 * and camera moves, object assembly, rhythm helpers and paper/grain texture.
 * Requires studio-core.js and studio-draw.js.
 */
(function (global) {
  'use strict';

  var Studio = global.Studio;
  if (!Studio || !Studio.draw) throw new Error('studio-motion.js requires studio-core.js and studio-draw.js');
  var FX = Studio.fx = {};
  var SP = Studio.space = {};
  var RH = Studio.rhythm = {};
  var TX = Studio.texture = {};

  function first(target) {
    return Studio.all(target)[0];
  }

  function overlayLayer() {
    var root = document.getElementById('root');
    var layer = root.querySelector(':scope > .st-overlay');
    if (!layer) {
      layer = Studio.el('div', 'st-overlay');
      layer.setAttribute('aria-hidden', 'true');
      layer.setAttribute('data-layout-ignore', '');
      root.appendChild(layer);
    }
    return layer;
  }

  /** Overlay element that starts hidden inline, so rewinding any tween leaves it hidden. */
  function overlayElement(tag, className) {
    var el = tag === 'svg' ? Studio.svg('svg', { 'class': className }) : Studio.el(tag, className);
    el.style.opacity = '0';
    el.style.visibility = 'hidden';
    overlayLayer().appendChild(el);
    return el;
  }

  var INSET_FROM = {
    left: 'inset(0% 100% 0% 0%)',
    right: 'inset(0% 0% 0% 100%)',
    top: 'inset(0% 0% 100% 0%)',
    bottom: 'inset(100% 0% 0% 0%)',
    center: 'inset(50% 50% 50% 50%)'
  };
  var INSET_OPEN = 'inset(0% 0% 0% 0%)';

  /** Element-level mask reveal from an edge (or the centre). Entrance: hidden until `at`. */
  FX.reveal = function (tl, target, at, options) {
    var o = options || {};
    var dur = o.duration || 0.8;
    var stagger = o.stagger || 0;
    tl.fromTo(target, { autoAlpha: 0 }, { autoAlpha: 1, duration: 0.001, ease: 'none', stagger: stagger }, at);
    tl.fromTo(target,
      { clipPath: INSET_FROM[o.from || 'left'] },
      { clipPath: INSET_OPEN, duration: dur, ease: o.ease || 'power3.inOut', stagger: stagger },
      at);
    return at + dur + stagger * Math.max(0, Studio.all(target).length - 1);
  };

  /**
   * Directional wipe between scenes. The incoming scene is revealed from `from` edge; an optional
   * coloured edge bar rides the wipe front. Returns the end time.
   */
  FX.wipe = function (tl, outTarget, inTarget, at, options) {
    var o = options || {};
    var from = o.from || 'left';
    var dur = o.duration || 0.9;
    var ease = o.ease || 'power3.inOut';
    Studio.show(tl, inTarget, at);
    tl.fromTo(inTarget,
      { clipPath: INSET_FROM[from] },
      { clipPath: INSET_OPEN, duration: dur, ease: ease, immediateRender: false },
      at);
    if (o.edge) {
      var f = Studio.format;
      var bar = overlayElement('div', 'st-wipe-edge');
      bar.style.background = o.edge;
      var thick = Studio.u(o.edgeWidth || 1.2);
      var horizontal = from === 'left' || from === 'right';
      bar.style.width = horizontal ? thick + 'px' : f.width + 'px';
      bar.style.height = horizontal ? f.height + 'px' : thick + 'px';
      var startPos = { left: -thick, right: f.width, top: -thick, bottom: f.height }[from];
      var endPos = { left: f.width, right: -thick, top: f.height, bottom: -thick }[from];
      var axis = horizontal ? 'x' : 'y';
      var a = {}, b = { duration: dur, ease: ease, immediateRender: false };
      a[axis] = startPos;
      b[axis] = endPos;
      Studio.show(tl, bar, at);
      tl.fromTo(bar, a, b, at);
      Studio.hide(tl, bar, at + dur);
    }
    Studio.hide(tl, outTarget, at + dur);
    return at + dur;
  };

  /** Iris (circle) opening on the incoming scene, centred at (cx%, cy%). */
  FX.iris = function (tl, outTarget, inTarget, at, options) {
    var o = options || {};
    var dur = o.duration || 0.9;
    var c = (o.cx === undefined ? 50 : o.cx) + '% ' + (o.cy === undefined ? 50 : o.cy) + '%';
    Studio.show(tl, inTarget, at);
    tl.fromTo(inTarget,
      { clipPath: 'circle(0% at ' + c + ')' },
      { clipPath: 'circle(150% at ' + c + ')', duration: dur, ease: o.ease || 'power2.inOut', immediateRender: false },
      at);
    Studio.hide(tl, outTarget, at + dur);
    return at + dur;
  };

  /** Push: the incoming scene shoves the outgoing one off frame. */
  FX.push = function (tl, outTarget, inTarget, at, options) {
    var o = options || {};
    var f = Studio.format;
    var dur = o.duration || 0.8;
    var ease = o.ease || 'power3.inOut';
    var dir = o.from || 'right';
    var axis = (dir === 'left' || dir === 'right') ? 'x' : 'y';
    var span = axis === 'x' ? f.width : f.height;
    var sign = (dir === 'right' || dir === 'bottom') ? 1 : -1;
    var inFrom = {}, inTo = { duration: dur, ease: ease, immediateRender: false };
    inFrom[axis] = sign * span;
    inTo[axis] = 0;
    var outFrom = {}, outTo = { duration: dur, ease: ease, immediateRender: false };
    outFrom[axis] = 0;
    outTo[axis] = -sign * span;
    Studio.show(tl, inTarget, at);
    tl.fromTo(inTarget, inFrom, inTo, at);
    tl.fromTo(outTarget, outFrom, outTo, at);
    Studio.hide(tl, outTarget, at + dur);
    return at + dur;
  };

  /**
   * Shape transition: a shape grows from (x, y) to cover the frame in `color`, the scenes swap
   * underneath, then the shape shrinks into (exitX, exitY). Positions in px.
   */
  FX.shapeCover = function (tl, outTarget, inTarget, at, options) {
    var o = options || {};
    var f = Studio.format;
    var dur = o.duration || 1.1;
    var half = dur / 2;
    var x = o.x === undefined ? f.width / 2 : o.x;
    var y = o.y === undefined ? f.height / 2 : o.y;
    var ex = o.exitX === undefined ? x : o.exitX;
    var ey = o.exitY === undefined ? y : o.exitY;
    var diag = Math.sqrt(f.width * f.width + f.height * f.height);
    var size = diag * 2.2;
    var shape = overlayElement('div', 'st-cover-shape');
    shape.style.width = size + 'px';
    shape.style.height = size + 'px';
    shape.style.left = (x - size / 2) + 'px';
    shape.style.top = (y - size / 2) + 'px';
    shape.style.background = o.color || Studio.token('--c-accent', '#c8462b');
    shape.style.borderRadius = o.square ? '0' : '50%';
    Studio.show(tl, shape, at);
    tl.fromTo(shape, { scale: 0, x: 0, y: 0 }, { scale: 1, duration: half, ease: o.easeIn || 'power3.in', immediateRender: false }, at);
    Studio.cut(tl, outTarget, inTarget, at + half);
    tl.fromTo(shape, { scale: 1, x: 0, y: 0 }, { scale: 0, x: ex - x, y: ey - y, duration: half, ease: o.easeOut || 'power3.out', immediateRender: false }, at + half);
    Studio.hide(tl, shape, at + dur);
    return at + dur;
  };

  /**
   * Liquid transition: a wavy surface rises to fill the frame in `color`; scenes swap when it is
   * full. mode 'drain' lets the liquid fall away to reveal the new scene; mode 'become' keeps the
   * colour (give the incoming scene the same background) and hides the overlay after the swap.
   */
  FX.liquid = function (tl, outTarget, inTarget, at, options) {
    var o = options || {};
    var f = Studio.format;
    var dur = o.duration || 1.4;
    var steps = o.steps || 6;
    var seed = o.seed || 5;
    var svg = overlayElement('svg', 'st-liquid');
    svg.setAttribute('width', f.width);
    svg.setAttribute('height', f.height);
    svg.setAttribute('viewBox', '0 0 ' + f.width + ' ' + f.height);
    svg.setAttribute('preserveAspectRatio', 'none');
    var amp = (o.amplitude || 0.035) * f.height;
    var shape = function (level, i) {
      return Studio.draw.wave(seed, { width: f.width, height: f.height, level: level, phase: i * 0.37, amplitude: amp, points: 10 });
    };
    var path = Studio.svg('path', { d: shape(1.1, 0), fill: o.color || Studio.token('--c-accent', '#c8462b') }, svg);
    var rise = o.mode === 'become' ? dur * 0.8 : dur / 2;
    var stepDur = rise / steps;
    var prev = shape(1.1, 0);
    Studio.show(tl, svg, at);
    for (var i = 1; i <= steps; i++) {
      var level = 1.1 - (1.25 * i) / steps;
      var next = shape(level, i);
      tl.fromTo(path, { attr: { d: prev } }, { attr: { d: next }, duration: stepDur, ease: i === 1 ? 'power1.in' : 'none', immediateRender: false }, at + (i - 1) * stepDur);
      prev = next;
    }
    Studio.cut(tl, outTarget, inTarget, at + rise);
    if (o.mode === 'become') {
      Studio.hide(tl, svg, at + rise + 0.001);
      return at + rise;
    }
    var drain = dur - rise;
    for (var j = 1; j <= steps; j++) {
      var lv = -0.15 + (1.3 * j) / steps;
      var nx = shape(lv, steps + j);
      tl.fromTo(path, { attr: { d: prev } }, { attr: { d: nx }, duration: drain / steps, ease: j === steps ? 'power1.out' : 'none', immediateRender: false }, at + rise + (j - 1) * (drain / steps));
      prev = nx;
    }
    Studio.hide(tl, svg, at + dur);
    return at + dur;
  };

  function layoutBox(el) {
    var root = document.getElementById('root');
    var x = 0, y = 0, n = el;
    while (n && n !== root) {
      x += n.offsetLeft || 0;
      y += n.offsetTop || 0;
      n = n.offsetParent;
    }
    return { x: x, y: y, w: el.offsetWidth, h: el.offsetHeight };
  }

  /**
   * Match cut: hard cut between scenes while `toEl` starts exactly where `fromEl` was (position and
   * scale) and settles into its own place. Measures layout boxes, so call it before adding other
   * transform tweens to `toEl`. Both elements should be HTML elements (wrap SVG art in a div).
   */
  FX.matchCut = function (tl, fromEl, toEl, outTarget, inTarget, at, options) {
    var o = options || {};
    var a = layoutBox(first(fromEl)), b = layoutBox(first(toEl));
    var s = b.w ? a.w / b.w : 1;
    var dx = (a.x + a.w / 2) - (b.x + b.w / 2);
    var dy = (a.y + a.h / 2) - (b.y + b.h / 2);
    var dur = o.duration || 0.9;
    Studio.cut(tl, outTarget, inTarget, at);
    tl.fromTo(first(toEl), { x: dx, y: dy, scale: s, transformOrigin: '50% 50%' }, { x: 0, y: 0, scale: 1, duration: dur, ease: o.ease || 'power3.inOut', immediateRender: false }, at);
    return at + dur;
  };

  // ------------------------------------------------------------------ 2.5D space
  // Depth tokens follow the epic-design skill: data-depth 0 (far) .. 5 (near).
  var DEPTH_FACTOR = [0.1, 0.25, 0.45, 0.7, 1.0, 1.2];

  SP.factor = function (el) {
    var d = parseInt(el.getAttribute('data-depth'), 10);
    if (isNaN(d)) d = 4;
    return DEPTH_FACTOR[Math.max(0, Math.min(5, d))];
  };

  /**
   * Camera move over a stage of [data-depth] layers: pan (x, y in px) and push (scale) are
   * applied per layer in proportion to depth, giving parallax. Consecutive calls chain from the
   * previous camera state.
   */
  SP.camera = function (tl, stage, at, options) {
    var o = options || {};
    var st = first(stage);
    var prev = st.__studioCam || { x: 0, y: 0, scale: 1, rotation: 0 };
    var next = {
      x: o.x === undefined ? prev.x : o.x,
      y: o.y === undefined ? prev.y : o.y,
      scale: o.scale === undefined ? prev.scale : o.scale,
      rotation: o.rotation === undefined ? prev.rotation : o.rotation
    };
    var firstMove = !st.__studioCam;
    var dur = o.duration || 2;
    Studio.all('[data-depth]', st).forEach(function (layer) {
      var k = SP.factor(layer);
      tl.fromTo(layer,
        { x: -prev.x * k, y: -prev.y * k, scale: 1 + (prev.scale - 1) * k, rotation: prev.rotation * k },
        { x: -next.x * k, y: -next.y * k, scale: 1 + (next.scale - 1) * k, rotation: next.rotation * k, duration: dur, ease: o.ease || 'power2.inOut', immediateRender: firstMove },
        at);
    });
    st.__studioCam = next;
    return at + dur;
  };

  /** Gentle seeded float for ambient life between `from` and `to` (finite repeats, seek-safe, starts at rest). */
  SP.float = function (tl, targets, from, to, options) {
    var o = options || {};
    Studio.all(targets).forEach(function (el, i) {
      var r = Studio.rng((o.seed || 3) + i * 101);
      var period = (o.period || 3) * (0.8 + r() * 0.4);
      var amp = Studio.u(o.amplitude || 0.8) * (0.6 + r() * 0.4);
      var reps = Math.max(1, Math.floor((to - from) / (period / 2)));
      tl.fromTo(el, { y: 0 }, { y: -amp, duration: period / 2, ease: 'sine.inOut', repeat: reps - 1, yoyo: true, immediateRender: false }, from);
    });
    return to;
  };

  /** Pieces fly in from seeded scattered offsets and settle (object assembly). Entrance. */
  SP.assemble = function (tl, parts, at, options) {
    var o = options || {};
    var els = Studio.all(parts);
    var r = Studio.rng(o.seed || 21);
    var spread = Studio.u(o.spread || 30);
    var offs = els.map(function () {
      return { x: (r() * 2 - 1) * spread, y: (r() * 2 - 1) * spread, rot: (r() * 2 - 1) * (o.rotate === undefined ? 40 : o.rotate) };
    });
    var dur = o.duration || 0.9;
    var stagger = o.stagger === undefined ? 0.06 : o.stagger;
    tl.fromTo(els,
      { x: function (i) { return offs[i].x; }, y: function (i) { return offs[i].y; }, rotation: function (i) { return offs[i].rot; }, scale: 0.6, autoAlpha: 0 },
      { x: 0, y: 0, rotation: 0, scale: 1, autoAlpha: 1, duration: dur, ease: o.ease || 'back.out(1.4)', stagger: stagger },
      at);
    return at + dur + stagger * Math.max(0, els.length - 1);
  };

  /** Reverse of assemble (exit). */
  SP.disassemble = function (tl, parts, at, options) {
    var o = options || {};
    var els = Studio.all(parts);
    var r = Studio.rng((o.seed || 21) + 7);
    var spread = Studio.u(o.spread || 30);
    var dur = o.duration || 0.6;
    var stagger = o.stagger === undefined ? 0.04 : o.stagger;
    tl.fromTo(els,
      { x: 0, y: 0, rotation: 0, autoAlpha: 1 },
      {
        x: function () { return (r() * 2 - 1) * spread; },
        y: function () { return (r() * 2 - 1) * spread; },
        rotation: function () { return (r() * 2 - 1) * 40; },
        autoAlpha: 0, duration: dur, ease: o.ease || 'power2.in', stagger: stagger, immediateRender: false
      },
      at);
    return at + dur + stagger * Math.max(0, els.length - 1);
  };

  /** Paper-like pop entrance: slight overshoot and a settling tilt. */
  SP.pop = function (tl, targets, at, options) {
    var o = options || {};
    var els = Studio.all(targets);
    var r = Studio.rng(o.seed || 13);
    var tilt = els.map(function () { return (r() * 2 - 1) * (o.tilt === undefined ? 6 : o.tilt); });
    var dur = o.duration || 0.6;
    var stagger = o.stagger === undefined ? 0.08 : o.stagger;
    tl.fromTo(els,
      { scale: o.fromScale || 0.4, rotation: function (i) { return tilt[i] * 2; }, autoAlpha: 0 },
      { scale: 1, rotation: function (i) { return tilt[i] * 0.25; }, autoAlpha: 1, duration: dur, ease: 'back.out(' + (o.overshoot || 1.8) + ')', stagger: stagger },
      at);
    return at + dur + stagger * Math.max(0, els.length - 1);
  };

  // ------------------------------------------------------------------ rhythm
  /** Beat times for a steady tempo: grid(bpm, {offset, count, subdivision}). */
  RH.grid = function (bpm, options) {
    var o = options || {};
    var beat = 60 / bpm / (o.subdivision || 1);
    var out = [];
    for (var i = 0; i < (o.count || 16); i++) out.push(Math.round(((o.offset || 0) + i * beat) * 1000) / 1000);
    return out;
  };

  /** First beat at or after t (or t itself when no beat follows). */
  RH.snap = function (t, beats) {
    for (var i = 0; i < beats.length; i++) if (beats[i] >= t - 1e-6) return beats[i];
    return t;
  };

  /** Short scale pulse on each beat (emphasis; does not render early). */
  RH.pulse = function (tl, targets, beats, options) {
    var o = options || {};
    beats.forEach(function (b) {
      tl.fromTo(targets, { scale: o.scale || 1.06 }, { scale: 1, duration: o.duration || 0.2, ease: o.ease || 'power2.out', immediateRender: false }, b);
    });
    return beats.length ? beats[beats.length - 1] + (o.duration || 0.2) : 0;
  };

  // ------------------------------------------------------------------ texture
  /** Inject shared SVG filters once: #st-deckle (torn paper edge) and #st-rough (cut edge). */
  TX.defs = function () {
    var existing = document.getElementById('st-texture-defs');
    if (existing) return existing;
    var svg = Studio.svg('svg', { id: 'st-texture-defs', width: 0, height: 0, 'aria-hidden': 'true', style: 'position:absolute;width:0;height:0' });
    var defs = Studio.svg('defs', null, svg);
    var deckle = Studio.svg('filter', { id: 'st-deckle', x: '-5%', y: '-5%', width: '110%', height: '110%' }, defs);
    Studio.svg('feTurbulence', { type: 'fractalNoise', baseFrequency: '0.045', numOctaves: '3', seed: '4', result: 'n' }, deckle);
    Studio.svg('feDisplacementMap', { 'in': 'SourceGraphic', in2: 'n', scale: '7', xChannelSelector: 'R', yChannelSelector: 'G' }, deckle);
    var rough = Studio.svg('filter', { id: 'st-rough', x: '-3%', y: '-3%', width: '106%', height: '106%' }, defs);
    Studio.svg('feTurbulence', { type: 'turbulence', baseFrequency: '0.02', numOctaves: '2', seed: '9', result: 'n' }, rough);
    Studio.svg('feDisplacementMap', { 'in': 'SourceGraphic', in2: 'n', scale: '3', xChannelSelector: 'R', yChannelSelector: 'G' }, rough);
    document.body.insertBefore(svg, document.body.firstChild);
    return svg;
  };

  /**
   * Film/paper grain overlay: `layers` static noise tiles with different seeds. With
   * options.boil = {from, to, fps} the visible tile steps at a fixed rate (hand-made "boil"),
   * which stays deterministic because each step is an explicit tween.
   */
  TX.grain = function (tl, options) {
    var o = options || {};
    var f = Studio.format;
    var count = o.boil ? (o.layers || 3) : 1;
    var holder = Studio.el('div', 'st-grain', null, overlayLayer());
    holder.style.opacity = String(o.opacity === undefined ? 0.07 : o.opacity);
    var tiles = [];
    for (var i = 0; i < count; i++) {
      var svg = Studio.svg('svg', { width: f.width, height: f.height, 'class': 'st-grain-tile', 'aria-hidden': 'true' }, holder);
      var filt = Studio.svg('filter', { id: 'st-grain-' + i }, svg);
      Studio.svg('feTurbulence', { type: 'fractalNoise', baseFrequency: String(o.frequency || 0.9), numOctaves: '2', seed: String((o.seed || 1) + i * 17), stitchTiles: 'stitch' }, filt);
      Studio.svg('feColorMatrix', { type: 'saturate', values: '0' }, filt);
      Studio.svg('rect', { width: '100%', height: '100%', filter: 'url(#st-grain-' + i + ')' }, svg);
      if (i > 0) svg.style.visibility = 'hidden';
      tiles.push(svg);
    }
    if (o.boil && tl) {
      var step = 1 / (o.boil.fps || 8);
      var n = Math.floor((o.boil.to - o.boil.from) / step);
      for (var k = 1; k <= n; k++) {
        var t = o.boil.from + k * step;
        var cur = tiles[k % count], prev = tiles[(k - 1) % count];
        tl.fromTo(prev, { visibility: 'visible' }, { visibility: 'hidden', duration: 0.001, immediateRender: false }, t);
        tl.fromTo(cur, { visibility: 'hidden' }, { visibility: 'visible', duration: 0.001, immediateRender: false }, t);
      }
    }
    return holder;
  };

  // ------------------------------------------------------------------ reference-derived effects
  function assign(a, b) {
    var out = {}, k;
    for (k in a) if (Object.prototype.hasOwnProperty.call(a, k)) out[k] = a[k];
    for (k in b) if (Object.prototype.hasOwnProperty.call(b, k)) out[k] = b[k];
    return out;
  }

  function paintOf(el) {
    var s = global.getComputedStyle(el);
    if (typeof SVGElement !== 'undefined' && el instanceof SVGElement) {
      return s.fill && s.fill !== 'none' ? s.fill : s.stroke;
    }
    var bg = s.backgroundColor;
    if (bg && bg !== 'transparent' && !/rgba\([^)]*,\s*0\)$/.test(bg)) return bg;
    return s.color;
  }

  /**
   * Element bloom: a disc grows out of `source` (a dot, full stop, icon) in its colour until it
   * covers the frame; the scenes cut underneath, so the colour becomes the next background (give
   * the incoming scene that background). mode 'reveal' instead opens the incoming scene inside a
   * circle centred on the source. options: {duration 0.8, ease, color, ring (leading ring colour),
   * ringLead (s), mode 'become'|'reveal', x, y (px, instead of measuring the source)}.
   */
  FX.bloom = function (tl, source, outTarget, inTarget, at, options) {
    var o = options || {};
    var f = Studio.format;
    var src = first(source);
    var box = (o.x !== undefined && o.y !== undefined) ? { cx: o.x, cy: o.y, w: 0, h: 0 } : Studio.boxAt(tl, src, at);
    var dur = o.duration || 0.8;
    var corners = [[0, 0], [f.width, 0], [0, f.height], [f.width, f.height]];
    var R = 0;
    corners.forEach(function (c) { R = Math.max(R, Math.sqrt((c[0] - box.cx) * (c[0] - box.cx) + (c[1] - box.cy) * (c[1] - box.cy))); });
    R = Math.ceil(R + 2);
    var r0 = Math.max(1, Math.min(box.w, box.h) / 2);
    if (o.mode === 'reveal') {
      var at0 = box.cx.toFixed(1) + 'px ' + box.cy.toFixed(1) + 'px';
      Studio.show(tl, inTarget, at);
      tl.fromTo(inTarget, { clipPath: 'circle(' + r0 + 'px at ' + at0 + ')' },
        { clipPath: 'circle(' + R + 'px at ' + at0 + ')', duration: dur, ease: o.ease || 'power2.inOut', immediateRender: false }, at);
      Studio.hide(tl, outTarget, at + dur);
      return at + dur;
    }
    var layers = [];
    var lead = o.ring ? (o.ringLead === undefined ? dur * 0.2 : o.ringLead) : 0;
    if (o.ring) layers.push({ color: o.ring, start: at, d: dur });
    layers.push({ color: o.color || (src ? paintOf(src) : Studio.token('--c-accent', '#c8462b')), start: at + lead, d: dur - lead });
    var discs = layers.map(function (l) {
      var disc = overlayElement('div', 'st-bloom');
      disc.style.width = disc.style.height = (2 * R) + 'px';
      disc.style.left = (box.cx - R) + 'px';
      disc.style.top = (box.cy - R) + 'px';
      disc.style.background = l.color;
      Studio.show(tl, disc, l.start);
      tl.fromTo(disc, { scale: r0 / R }, { scale: 1, duration: l.d, ease: o.ease || 'power2.in', immediateRender: false }, l.start);
      return disc;
    });
    Studio.cut(tl, outTarget, inTarget, at + dur);
    discs.forEach(function (d) { Studio.hide(tl, d, at + dur + 0.002); });
    return at + dur;
  };

  /**
   * Flash-frame cut (technique flash-frame-cut): the scenes swap under 1-2 frames of a full-frame flash, which then
   * decays. shape 'flat' fills the frame with `color`; 'radial' is a light burst centred on options.center (an element
   * of the incoming scene, measured at the cut) or options.x/y. On a light canvas a white flat flash is invisible: use
   * the accent colour or the radial shape. Photosensitivity guard: a fourth flash within any one second of the same
   * timeline throws (WCAG 2.3.1). options: {color '#ffffff', shape 'flat'|'radial', center, x, y, hold (frames, 1),
   * decay (s, 0.25), preDim (s the outgoing scene darkens first, 0), dimTo (brightness, 0.6)}. Returns the end time.
   */
  FX.flash = function (tl, outTarget, inTarget, at, options) {
    var o = options || {};
    var f = Studio.format;
    var log = tl.__stFlashes = tl.__stFlashes || [];
    var near = log.filter(function (t) { return Math.abs(t - at) < 1; });
    if (near.length >= 3) throw new Error('Studio.fx.flash: more than three flashes within one second at ' + at.toFixed(2) + ' s (WCAG 2.3.1)');
    log.push(at);
    var color = o.color || '#ffffff';
    var hold = (o.hold === undefined ? 1 : o.hold) / (f.fps || 30);
    var decay = o.decay === undefined ? 0.25 : o.decay;
    var el = overlayElement('div', 'st-flash');
    if (o.shape === 'radial') {
      var c = (o.x !== undefined && o.y !== undefined) ? { cx: o.x, cy: o.y }
        : (o.center ? Studio.boxAt(tl, o.center, at) : { cx: f.width / 2, cy: f.height / 2 });
      var r = Math.max(f.width, f.height);
      el.style.background = 'radial-gradient(circle ' + r + 'px at ' + c.cx.toFixed(1) + 'px ' + c.cy.toFixed(1) + 'px, '
        + color + ' 0%, ' + color + ' 18%, transparent 72%)';
    } else {
      el.style.background = color;
    }
    if (o.preDim && outTarget) {
      var dimTo = 'brightness(' + (o.dimTo === undefined ? 0.6 : o.dimTo) + ')';
      tl.fromTo(outTarget, { filter: 'brightness(1)' }, { filter: dimTo, duration: o.preDim, ease: 'power1.in', immediateRender: false }, at - o.preDim);
      tl.fromTo(outTarget, { filter: dimTo }, { filter: 'none', duration: 0.001, ease: 'none', immediateRender: false }, at + 0.002);
    }
    tl.fromTo(el, { autoAlpha: 0 }, { autoAlpha: 1, duration: 0.001, ease: 'none', immediateRender: false }, at);
    if (outTarget || inTarget) Studio.cut(tl, outTarget, inTarget, at + 0.001);
    tl.fromTo(el, { opacity: 1 }, { opacity: 0, duration: decay, ease: 'power2.out', immediateRender: false }, at + hold);
    tl.fromTo(el, { visibility: 'inherit' }, { visibility: 'hidden', duration: 0.001, ease: 'none', immediateRender: false }, at + hold + decay);
    return at + hold + decay;
  };

  function radiusOf(el) {
    var cs = global.getComputedStyle(el);
    return cs.borderTopLeftRadius || '0px';
  }

  function paintBg(el) {
    var bg = global.getComputedStyle(el).backgroundColor;
    return bg && bg !== 'rgba(0, 0, 0, 0)' && bg !== 'transparent' ? bg : null;
  }

  /**
   * Container transform (technique container-transform): `fromEl` (a tile, chip, button) grows into `toEl` (a card,
   * a panel, the next scene's frame). A proxy takes the source box at `at` and tweens position, size, corner radius,
   * background and shadow to the target box (measured at the end); a copy of the source content fades out in the first
   * 30 % and a copy of the target content fades in, rising, in the last 40 %, so the two contents never mix. At the end
   * the proxy hands off to the real target. Both contents are styled snapshots (the source at `at`, the target at the
   * hand-off), so do not start entrance tweens inside the target at the hand-off: the copy has already shown them.
   * options: {duration 0.65, ease 'power3.inOut', color (proxy background;
   * default: the source's, tweening to the target's), shadow (true), outTarget, inTarget (scenes to cut at the
   * hand-off)}. Returns the end time.
   */
  FX.containerTransform = function (tl, fromEl, toEl, at, options) {
    var o = options || {};
    var src = first(fromEl), dst = first(toEl);
    if (!src || !dst) throw new Error('Studio.fx.containerTransform: source or target not found');
    var dur = o.duration || 0.65;
    var ease = o.ease || 'power3.inOut';
    var A = Studio.boxAt(tl, src, at), B = Studio.boxAt(tl, dst, at + dur);
    var proxy = overlayElement('div', 'st-container');
    var bgA = o.color || paintBg(src) || Studio.token('--c-paper', '#fbfbfa');
    var bgB = o.color || paintBg(dst) || bgA;
    var outer = Studio.el('div', 'st-container-content', null, proxy);
    outer.appendChild(styledCopy(src, tl, at));
    var inner = Studio.el('div', 'st-container-content', null, proxy);
    inner.style.width = B.w + 'px';
    inner.style.height = B.h + 'px';
    var copy = styledCopy(dst, tl, at + dur);
    copy.style.position = 'static';
    copy.style.visibility = 'inherit';
    copy.style.opacity = '1';
    copy.style.transform = 'none';
    copy.style.width = '100%';
    copy.style.height = '100%';
    copy.style.margin = '0';
    copy.style.background = 'transparent';
    copy.style.boxShadow = 'none';
    inner.appendChild(copy);
    var outerChild = outer.firstChild;
    outerChild.style.position = 'static';
    outerChild.style.margin = '0';
    outerChild.style.transform = 'none';
    outerChild.style.visibility = 'inherit';
    outerChild.style.opacity = '1';
    outerChild.style.background = 'transparent';
    outerChild.style.boxShadow = 'none';
    outer.style.width = A.w + 'px';
    outer.style.height = A.h + 'px';
    var shadow = o.shadow === false ? null : ['0 0 0 rgba(15,23,42,0)', '0 ' + Studio.u(1.6).toFixed(1) + 'px ' + Studio.u(4).toFixed(1) + 'px rgba(15,23,42,0.18)'];
    var start = { left: A.x, top: A.y, width: A.w, height: A.h, borderRadius: radiusOf(src), backgroundColor: bgA };
    var end = { left: B.x, top: B.y, width: B.w, height: B.h, borderRadius: radiusOf(dst), backgroundColor: bgB, duration: dur, ease: ease, immediateRender: false };
    if (shadow) { start.boxShadow = shadow[0]; end.boxShadow = shadow[1]; }
    Studio.show(tl, proxy, at);
    Studio.hide(tl, src, at + 0.001);
    tl.fromTo(proxy, start, end, at);
    tl.fromTo(outer, { autoAlpha: 1 }, { autoAlpha: 0, duration: dur * 0.3, ease: 'power1.out', immediateRender: false }, at);
    tl.fromTo(inner, { autoAlpha: 0, y: Studio.u(0.9) }, { autoAlpha: 1, y: 0, duration: dur * 0.4, ease: 'power2.out', immediateRender: true }, at + dur * 0.6);
    var handoff = at + dur;
    if (o.outTarget || o.inTarget) Studio.cut(tl, o.outTarget, o.inTarget, handoff);
    Studio.show(tl, dst, handoff);
    Studio.hide(tl, proxy, handoff + 0.002);
    return handoff;
  };

  function stripIds(node) {
    if (node.removeAttribute) node.removeAttribute('id');
    if (node.querySelectorAll) Array.prototype.forEach.call(node.querySelectorAll('[id]'), function (n) { n.removeAttribute('id'); });
    return node;
  }

  /**
   * A copy of `el` that looks like it without depending on selectors: every node's computed style is written inline
   * (so #id and descendant rules survive the move into the overlay), then ids are dropped so selectors keep matching
   * only the original. It is a snapshot of `el` as it renders now.
   */
  function styledCopy(el, tl, t) {
    var prev = tl.time();
    tl.seek(t, true);
    var copy = el.cloneNode(true);
    var a = [el].concat(Array.prototype.slice.call(el.querySelectorAll('*')));
    var b = [copy].concat(Array.prototype.slice.call(copy.querySelectorAll('*')));
    a.forEach(function (n, i) {
      var cs = global.getComputedStyle(n), dst = b[i].style;
      for (var k = 0; k < cs.length; k++) {
        if (cs[k] !== 'visibility') dst.setProperty(cs[k], cs.getPropertyValue(cs[k]));
      }
    });
    tl.seek(prev, true);
    return stripIds(copy);
  }

  var smearSeq = 0;
  function letterId(n) {
    var s = '';
    do { s = String.fromCharCode(97 + (n % 26)) + s; n = Math.floor(n / 26) - 1; } while (n >= 0);
    return s;
  }

  /**
   * Smear: a fast directional move with stretch along the motion and a directional blur that decays
   * with speed, standing in for motion blur (no temporal supersampling). Entrance from `side` by
   * default; options.exit leaves toward `side`. options: {side 'left'|'right'|'top'|'bottom',
   * distance (u, 60), blur (px), stretch (1.6), duration (0.45), ease, stagger, exit}.
   * The blur filter is attached only while the element moves.
   */
  FX.smear = function (tl, target, at, options) {
    var o = options || {};
    var els = Studio.all(target);
    var side = o.side || (o.exit ? 'right' : 'left');
    var horizontal = side === 'left' || side === 'right';
    var sign = (side === 'left' || side === 'top') ? -1 : 1;
    var dist = Studio.u(o.distance === undefined ? 60 : o.distance);
    var blur = o.blur === undefined ? Studio.u(2.4) : o.blur;
    var stretch = o.stretch === undefined ? 1.6 : o.stretch;
    var dur = o.duration || 0.45;
    var ease = o.ease || (o.exit ? 'expo.in' : 'expo.out');
    var axis = horizontal ? 'x' : 'y', scaleAxis = horizontal ? 'scaleX' : 'scaleY';
    var stdOn = horizontal ? (blur + ' 0') : ('0 ' + blur);
    var defs = TX.defs().querySelector('defs');
    var end = at;
    els.forEach(function (el, i) {
      var t = at + i * (o.stagger || 0);
      var fid = 'st-smear-' + letterId(smearSeq++);
      var filter = Studio.svg('filter', { id: fid, x: '-60%', y: '-60%', width: '220%', height: '220%', 'color-interpolation-filters': 'sRGB' }, defs);
      var gb = Studio.svg('feGaussianBlur', { 'in': 'SourceGraphic', stdDeviation: o.exit ? '0 0' : stdOn }, filter);
      var url = 'url(#' + fid + ')';
      var moving = {}, still = {};
      moving[axis] = sign * dist; still[axis] = 0;
      moving[scaleAxis] = stretch; still[scaleAxis] = 1;
      var origin = horizontal ? (sign < 0 ? '100% 50%' : '0% 50%') : (sign < 0 ? '50% 100%' : '50% 0%');
      if (o.exit) {
        origin = horizontal ? (sign < 0 ? '0% 50%' : '100% 50%') : (sign < 0 ? '50% 0%' : '50% 100%');
        tl.fromTo(el, { filter: 'none' }, { filter: url, duration: 0.001, ease: 'none', immediateRender: false }, t);
        tl.fromTo(el, assign(still, { transformOrigin: origin }), assign(moving, { duration: dur, ease: ease, immediateRender: false }), t);
        tl.fromTo(gb, { attr: { stdDeviation: '0 0' } }, { attr: { stdDeviation: stdOn }, duration: dur, ease: ease, immediateRender: false }, t);
        tl.fromTo(el, { autoAlpha: 1 }, { autoAlpha: 0, duration: 0.001, ease: 'none', immediateRender: false }, t + dur);
      } else {
        el.style.filter = url;
        tl.fromTo(el, { autoAlpha: 0 }, { autoAlpha: 1, duration: 0.001, ease: 'none', immediateRender: true }, t);
        tl.fromTo(el, assign(moving, { transformOrigin: origin }), assign(still, { duration: dur, ease: ease, immediateRender: true }), t);
        tl.fromTo(gb, { attr: { stdDeviation: stdOn } }, { attr: { stdDeviation: '0 0' }, duration: dur, ease: ease, immediateRender: true }, t);
        tl.fromTo(el, { filter: url }, { filter: 'none', duration: 0.001, ease: 'none', immediateRender: false }, t + dur);
      }
      end = Math.max(end, t + dur);
    });
    return end;
  };

  /**
   * Grid wave: cells change state in a wave spreading from an origin (GSAP grid stagger).
   * preset 'pop' (scale in, entrance), 'flip' (quarter turn from each cell's current rotation;
   * consecutive flips chain), 'tint'
   * (options.prop from options.fromColor to options.toColor), or custom fromVars/toVars.
   * options: {grid [rows, cols] (default: the D.grid size), from 'center'|'start'|'end'|'edges'|index|[x, y],
   * amount (s), duration, ease}. Returns the end time.
   */
  FX.gridWave = function (tl, cells, at, options) {
    var o = options || {};
    var els = Studio.all(cells);
    if (!els.length) return at;
    var grid = o.grid || (els[0].parentNode && els[0].parentNode.__grid) || 'auto';
    var preset = o.preset || 'pop';
    var pair;
    if (o.fromVars) {
      pair = [o.fromVars, o.toVars];
    } else if (preset === 'flip') {
      // Snapshot rotations now: function values are read at first render, after later waves have run.
      var turn = o.turn || 90;
      var froms = els.map(function (el) { return el.__baseRot || 0; });
      els.forEach(function (el) { el.__baseRot = (el.__baseRot || 0) + turn; });
      pair = [{ rotation: function (i) { return froms[i]; } },
              { rotation: function (i) { return froms[i] + turn; }, ease: 'power2.inOut' }];
    } else if (preset === 'tint') {
      var a = {}, b = { ease: 'power1.inOut' };
      a[o.prop || 'backgroundColor'] = o.fromColor;
      b[o.prop || 'backgroundColor'] = o.toColor;
      pair = [a, b];
    } else {
      pair = [{ scale: 0, autoAlpha: 0 }, { scale: 1, autoAlpha: 1, ease: 'back.out(1.7)' }];
    }
    var dur = o.duration || 0.5, amount = o.amount === undefined ? 0.8 : o.amount;
    var to = assign(pair[1], {
      duration: dur,
      stagger: { grid: grid, from: o.from === undefined ? 'center' : o.from, amount: amount },
      immediateRender: o.entrance === undefined ? (!o.fromVars && preset === 'pop') : o.entrance
    });
    if (o.ease) to.ease = o.ease;
    tl.fromTo(els, assign(pair[0], {}), to, at);
    return at + dur + amount;
  };

  /** Stamp: a label slams down from large with a settled tilt and a small impact squash; optional shake of options.shake. Entrance. */
  FX.stamp = function (tl, target, at, options) {
    var o = options || {};
    var els = Studio.all(target);
    var rot = o.rotate === undefined ? -7 : o.rotate;
    var dur = o.duration || 0.2;
    var stagger = o.stagger || 0;
    tl.fromTo(els, { autoAlpha: 0 }, { autoAlpha: 1, duration: 0.05, ease: 'none', stagger: stagger, immediateRender: true }, at);
    tl.fromTo(els, { scale: o.fromScale || 2.6, rotation: rot * 2.5 }, { scale: 1, rotation: rot, duration: dur, ease: 'power4.in', stagger: stagger, immediateRender: true }, at);
    var hit = at + dur;
    tl.fromTo(els, { scale: 1 }, { scale: 0.93, duration: 0.05, ease: 'power1.out', stagger: stagger, immediateRender: false }, hit);
    tl.fromTo(els, { scale: 0.93 }, { scale: 1, duration: 0.16, ease: 'back.out(3)', stagger: stagger, immediateRender: false }, hit + 0.05);
    if (o.shake) {
      var amp = Studio.u(o.shakeAmount || 0.7);
      var xs = [0, amp, -amp * 0.8, amp * 0.5, 0];
      for (var i = 1; i < xs.length; i++) {
        tl.fromTo(o.shake, { x: xs[i - 1] }, { x: xs[i], duration: 0.04, ease: 'none', immediateRender: false }, hit + (i - 1) * 0.04);
      }
    }
    return hit + 0.21 + stagger * Math.max(0, els.length - 1);
  };

  /**
   * Bounce with squash and stretch: drops from `height` (u) above rest, bounces `bounces` times
   * (each rebound `decay` of the last, timed like a falling body), stretches while falling and
   * squashes on contact. Entrance (hidden until `at`); scales about the base of the element.
   */
  SP.bounce = function (tl, target, at, options) {
    var o = options || {};
    var h0 = Studio.u(o.height === undefined ? 30 : o.height);
    var n = o.bounces === undefined ? 2 : o.bounces;
    var decay = o.decay === undefined ? 0.4 : o.decay;
    var sq0 = o.squash === undefined ? 0.28 : o.squash;
    var fall0 = o.fall || 0.45;
    var end = at;
    Studio.all(target).forEach(function (el, idx) {
      var t = at + idx * (o.stagger || 0);
      tl.fromTo(el, { autoAlpha: 0 }, { autoAlpha: 1, duration: 0.001, ease: 'none', immediateRender: true }, t);
      tl.fromTo(el, { y: -h0, scaleX: 1 - sq0 * 0.35, scaleY: 1 + sq0 * 0.5, transformOrigin: '50% 100%' },
        { y: 0, scaleX: 1, scaleY: 1, duration: fall0, ease: 'power2.in', immediateRender: true }, t);
      var cur = t + fall0, h = h0, fall = fall0, sq = sq0;
      for (var k = 0; k <= n; k++) {
        tl.fromTo(el, { scaleX: 1, scaleY: 1 }, { scaleX: 1 + sq, scaleY: 1 - sq, duration: 0.05, ease: 'power1.out', immediateRender: false }, cur);
        tl.fromTo(el, { scaleX: 1 + sq, scaleY: 1 - sq }, { scaleX: 1, scaleY: 1, duration: 0.1, ease: 'power1.inOut', immediateRender: false }, cur + 0.05);
        if (k === n) { cur += 0.15; break; }
        h *= decay; fall *= Math.sqrt(decay); sq *= decay;
        tl.fromTo(el, { y: 0 }, { y: -h, duration: fall, ease: 'power2.out', immediateRender: false }, cur + 0.05);
        tl.fromTo(el, { y: -h }, { y: 0, duration: fall, ease: 'power2.in', immediateRender: false }, cur + 0.05 + fall);
        cur += 0.05 + 2 * fall;
      }
      end = Math.max(end, cur);
    });
    return end;
  };

  /**
   * Onion-skin trail: `count` ghost copies replay the same motion `lag` seconds behind, fading with
   * distance, so the path and spacing of a move stay visible. motion(tl, el, at) must add fromTo
   * tweens for `el` only and return its end time. Ghosts sit behind the element inside wrappers
   * (SVG <g> or absolutely positioned div) and are hidden `hold` s after the motion ends. Clones drop
   * the id, so style the target with classes.
   * options: {count 4, lag 0.06, opacity 0.5, hold 0.3}. Returns the end time of the original.
   */
  SP.trail = function (tl, target, at, motion, options) {
    var o = options || {};
    var el = first(target);
    var count = o.count || 4, lag = o.lag || 0.06, op = o.opacity === undefined ? 0.5 : o.opacity;
    var isSvg = typeof SVGElement !== 'undefined' && el instanceof SVGElement;
    var ghosts = [];
    for (var k = count; k >= 1; k--) {
      var wrap = isSvg ? Studio.svg('g', { 'class': 'st-trail', 'aria-hidden': 'true' }) : Studio.el('div', 'st-trail');
      if (!isSvg) wrap.setAttribute('aria-hidden', 'true');
      wrap.style.opacity = String(op * (1 - (k - 1) / count));
      var c = el.cloneNode(true);
      if (c.removeAttribute) c.removeAttribute('id');
      wrap.appendChild(c);
      el.parentNode.insertBefore(wrap, el);
      ghosts.push({ wrap: wrap, el: c, k: k });
    }
    var end = motion(tl, el, at);
    var last = end;
    ghosts.forEach(function (g) {
      last = Math.max(last, motion(tl, g.el, at + g.k * lag));
    });
    var off = last + (o.hold === undefined ? 0.3 : o.hold);
    ghosts.forEach(function (g) {
      tl.fromTo(g.wrap, { visibility: 'inherit' }, { visibility: 'hidden', duration: 0.001, ease: 'none', immediateRender: false }, off);
    });
    return end;
  };

  /**
   * Cinematic Zoom-Through: Outgoing scene plunges forward and fades,
   * while incoming scene zooms into focus from center.
   */
  FX.zoomThrough = function (tl, outTarget, inTarget, at, options) {
    var o = options || {};
    var dur = o.duration || 0.85;
    var ease = o.ease || 'power3.inOut';
    var origin = o.focus ? originOf(tl, o.focus, at) : '50% 50%';        // dive toward an element or [x%, y%] instead of the centre
    Studio.show(tl, inTarget, at);
    tl.fromTo(outTarget,
      { scale: 1, autoAlpha: 1, transformOrigin: origin },
      { scale: o.outScale || 2.2, autoAlpha: 0, transformOrigin: origin, duration: dur, ease: ease, immediateRender: false },
      at);
    tl.fromTo(inTarget,
      { scale: o.inScale || 0.45, autoAlpha: 0, transformOrigin: origin },
      { scale: 1, autoAlpha: 1, transformOrigin: origin, duration: dur, ease: ease, immediateRender: true },
      at);
    Studio.hide(tl, outTarget, at + dur);
    return at + dur;
  };

  /**
   * Coordinated element pulse: momentary scale overshoot for emphasis.
   */
  FX.pulse = function (tl, target, at, options) {
    var o = options || {};
    var els = Studio.all(target);
    var dur = o.duration || 0.4;
    var scale = o.scale || 1.1;
    var ease = o.ease || 'power2.out';
    tl.fromTo(els,
      { scale: 1 },
      { scale: scale, duration: dur * 0.45, ease: ease, yoyo: true, repeat: 1, immediateRender: false },
      at);
    return at + dur;
  };

  /**
   * Multi-element coordinated sequence: sequences items with unified easing and rhythm.
   */
  FX.coordinate = function (tl, items, at, options) {
    var o = options || {};
    var baseEase = o.ease || 'power3.out';
    var stagger = o.stagger || 0.08;
    var end = at;
    items.forEach(function (it, idx) {
      var t = at + (it.offset !== undefined ? it.offset : idx * stagger);
      var dur = it.duration || o.duration || 0.6;
      var ease = it.ease || baseEase;
      var fromVars = Object.assign({}, it.from || { autoAlpha: 0, y: Studio.u(2) });
      var toVars = Object.assign({ duration: dur, ease: ease }, it.to || { autoAlpha: 1, y: 0 });
      tl.fromTo(it.target, fromVars, toVars, t);
      end = Math.max(end, t + dur);
    });
    return end;
  };

  /**
   * Continuous virtual camera drift: slow subtle scale/position shift to eliminate frozen frames.
   */
  SP.drift = function (tl, stage, from, to, options) {
    var o = options || {};
    var st = first(stage);
    var startScale = o.startScale || 1.0;
    var endScale = o.endScale || 1.05;
    var dur = Math.max(0.1, to - from);
    tl.fromTo(st,
      { scale: startScale, transformOrigin: o.origin || '50% 50%' },
      { scale: endScale, duration: dur, ease: o.ease || 'sine.inOut', immediateRender: false },
      from);
    return to;
  };

  /**
   * Pan virtual camera to frame a specific element.
   */
  SP.panTo = function (tl, stage, target, at, options) {
    var o = options || {};
    var st = first(stage);
    var b = Studio.boxAt(tl, target, at);
    var f = Studio.format;
    var dx = (f.width / 2) - b.cx;
    var dy = (f.height / 2) - b.cy;
    var dur = o.duration || 1.2;
    var scale = o.scale || 1.2;
    return SP.camera(tl, st, at, {
      x: -dx,
      y: -dy,
      scale: scale,
      duration: dur,
      ease: o.ease || 'power3.inOut'
    });
  };

  // ------------------------------------------------------------------ shot grammar (runtime 1.19.0)
  // Camera techniques and transition presets as a named, parameterised set (table: specs/shot-grammar.json, handbook:
  // docs/shot-grammar.md). They extend SP.camera: the same stage model ([data-depth] layers, one shared camera state in
  // stage.__studioCam), so shots chain with SP.camera / SP.panTo / SP.tour. Everything is explicit fromTo tweens computed
  // from the layout and the arguments: no callbacks, no randomness, seek-safe. Status: experimental until a render-host
  // review (nothing here has been rendered through HyperFrames yet).
  Studio.shotLog = [];            // [{kind, technique, at, end, stage, target}] for QA (motion-qa direction); the renderer never reads it
  Studio.transitionLog = [];

  var CAM_REST = { x: 0, y: 0, scale: 1, rotation: 0 };
  function camOf(st) { return st.__studioCam || CAM_REST; }
  function elName(el) { return el ? (el.id ? '#' + el.id : (el.className && el.className.baseVal === undefined ? '.' + String(el.className).split(' ')[0] : el.tagName.toLowerCase())) : null; }
  function layerK(el, st) {
    var n = el;
    while (n && n !== st && n.nodeType === 1) {
      if (n.hasAttribute && n.hasAttribute('data-depth')) return SP.factor(n);
      n = n.parentNode;
    }
    return 1;
  }
  function isState(v) { return !!v && typeof v === 'object' && !v.nodeType && v.length === undefined && ('x' in v || 'y' in v || 'scale' in v || 'rotation' in v); }
  function frameCenter() { var f = Studio.format; return { x: f.width / 2, y: f.height / 2 }; }

  /**
   * Run one camera move on a stage: every [data-depth] layer (or the stage itself when it has none) tweens from camera
   * state `a` to `b`. gain is the parallax gain: layer factor k0 becomes 0.7 * (k0 / 0.7) ^ gain, so 0 moves every layer
   * as one flat plane, 1 is SP.camera's own spread and 2 or more exaggerates it (near layers faster, far layers slower, never
   * reversed). Chains through stage.__studioCam like SP.camera.
   */
  function gainK(k0, gain) { return 0.7 * Math.pow(k0 / 0.7, gain === undefined ? 1 : gain); }
  function camMove(tl, st, at, a, b, dur, ease, depth) {
    var layers = Studio.all('[data-depth]', st);
    var gain = depth;
    var firstMove = !st.__studioCam;
    function vars(c, k) { return { x: -c.x * k, y: -c.y * k, scale: 1 + (c.scale - 1) * k, rotation: c.rotation * k }; }
    function tween(el, k) {
      var to = Object.assign(vars(b, k), { duration: dur, ease: ease, immediateRender: false });
      var from = vars(a, k);
      if (el === st) { from.transformOrigin = '50% 50%'; to.transformOrigin = '50% 50%'; }
      to.immediateRender = firstMove;
      tl.fromTo(el, from, to, at);
    }
    if (!layers.length) tween(st, 1);
    else layers.forEach(function (layer) { tween(layer, gainK(SP.factor(layer), gain)); });
    st.__studioCam = { x: b.x, y: b.y, scale: b.scale, rotation: b.rotation };
    return at + dur;
  }

  /**
   * Camera x, y that put `focus` (an element, measured as it renders at `at`) in the centre of the frame at camera scale s,
   * accounting for the depth factor of the layer the focus lives in. offset [fx, fy] (frame fractions) holds it off centre.
   */
  function focusCam(tl, st, focus, at, s, offset, gain) {
    var el = first(focus), box = Studio.boxAt(tl, el, at), c0 = camOf(st), k = gainK(layerK(el, st), gain), C = frameCenter();
    var sc0 = 1 + (c0.scale - 1) * k;
    var px = C.x + (box.cx - C.x + c0.x * k) / sc0, py = C.y + (box.cy - C.y + c0.y * k) / sc0;       // where it sits with the camera at rest
    var sk = 1 + (s - 1) * k, f = Studio.format;
    var ox = ((offset && offset[0]) || 0) * f.width, oy = ((offset && offset[1]) || 0) * f.height;
    return { x: ((px - C.x) * sk - ox) / k, y: ((py - C.y) * sk - oy) / k };
  }

  function logShot(kind, technique, st, at, end, target) {
    Studio.shotLog.push({ kind: kind, technique: technique, at: at, end: end, stage: elName(st), target: elName(first(target || null)) });
  }

  /**
   * Camera technique on a stage. technique (ids as specs/shot-grammar.json camera_techniques): 'push-in', 'pull-back', 'pan',
   * 'track', 'dolly', 'parallax', 'orbit', 'whip-pan', 'zoom-through', 'match-move', 'focus-shift'. stage: an element holding
   * [data-depth] layers (parallax follows the layers' depth) or any element (it moves as one plane). Chains from the stage's
   * current camera state, so a push-in after a pan continues from where the pan stopped. Returns the end time.
   * options (all optional; units: u = 1 % of the short side, scale 1 = no zoom, intensity 0..2 scales every default distance):
   *   duration, ease, intensity (1), direction 'left'|'right'|'up'|'down', focus (element the camera frames or follows),
   *   from {x, y, scale, rotation}, to {...} (override the computed start or end state, in camera units), depth (parallax gain,
   *   1), offset [fx, fy] (hold the focus off centre, frame fractions), bleed (true: scale up just enough that a pan never
   *   shows the stage's edge), plus per technique: track {lead [fx, fy], step 0.25, scale 1.08}, orbit {arc 16 degrees,
   *   steps 8}, whip-pan {blur u 2.2}, zoom-through {fade true}, match-move {from: the previous stage}, focus-shift {layers,
   *   blur u 0.9, dim 0.55, release}.
   * A deliberate static shot is Studio.space.hold(tl, stage, at, {why}).
   */
  SP.shot = function (tl, stage, technique, at, options) {
    var o = options || {};
    var st = first(stage);
    if (!st) throw new Error('Studio.space.shot: stage not found');
    var i = o.intensity === undefined ? 1 : o.intensity;
    var f = Studio.format, U = Studio.u(1);
    var prev = camOf(st);
    var fromOpt = isState(o.from) ? o.from : null;           // match-move takes a stage in `from`, the others a camera state
    var from = Object.assign({}, prev, fromOpt || {});
    var dir = o.direction || 'left';
    var sgn = (dir === 'left' || dir === 'up') ? -1 : 1;
    var horiz = dir === 'left' || dir === 'right' || !o.direction;
    var end;
    var dg = o.depth !== undefined ? o.depth : ({ dolly: 1.9, parallax: 2.2, orbit: 1.7 }[technique] || 1);    // parallax gain
    function bleedScale(travel, dim) { return o.bleed === false ? from.scale : Math.max(from.scale, 1 + 2 * Math.abs(travel) / dim + 0.01); }
    function goal(base, extra) { return Object.assign({}, base, extra || {}, o.to || {}); }

    switch (technique) {
      case 'push-in': case 'dolly': {
        var dolly = technique === 'dolly';
        var s = (o.to && o.to.scale) || from.scale * (1 + (dolly ? 0.14 : 0.2) * i);
        var xy = o.focus ? focusCam(tl, st, o.focus, at, s, o.offset, dg) : { x: from.x, y: from.y };
        var drift = dolly && !o.focus ? sgn * U * 0.8 * i : 0;
        end = camMove(tl, st, at, from, goal(from, { scale: s, x: xy.x + drift, y: xy.y }), o.duration || (dolly ? 3.2 : 2.4), o.ease || (dolly ? 'sine.inOut' : 'power2.inOut'), dg);
        break;
      }
      case 'pull-back': {
        var s0 = (fromOpt && fromOpt.scale) || (prev.scale > 1.001 ? prev.scale : 1 + 0.24 * i);
        var a = Object.assign({}, from, { scale: s0 });
        if (o.focus && !fromOpt) { var xy0 = focusCam(tl, st, o.focus, at, s0, o.offset, dg); a.x = xy0.x; a.y = xy0.y; }
        end = camMove(tl, st, at, a, goal(CAM_REST), o.duration || 2.2, o.ease || 'power2.out', dg);
        break;
      }
      case 'pan': case 'parallax': {
        var par = technique === 'parallax';
        var travel = U * (par ? 14 : 12) * i * sgn;
        var s2 = bleedScale(travel, horiz ? f.width : f.height);
        var to = horiz ? { x: from.x + travel } : { y: from.y + travel };
        end = camMove(tl, st, at, from, goal(from, Object.assign({ scale: s2 }, to)), o.duration || (par ? 3 : 1.6), o.ease || (par ? 'sine.inOut' : 'power2.inOut'), dg);
        break;
      }
      case 'track': {
        if (!o.focus) throw new Error('Studio.space.shot track: focus (the element to follow) is required');
        var dur = o.duration || 3, n = Math.max(1, Math.ceil((dur - 0.3) / (o.step || 0.25))), s3 = o.scale || from.scale * 1.08;
        var lead = o.lead || [0.5, 0.5], C = frameCenter(), k = gainK(layerK(first(o.focus), st), dg), ramp = Math.min(0.4, dur / 3);
        var sk = 1 + (s3 - 1) * k, sc0 = 1 + (prev.scale - 1) * k, times = [], pts = [];
        // measure the whole path first: camera tweens added below would otherwise move the target being measured
        for (var j = 0; j <= n; j++) {
          var tj = at + ramp + (dur - ramp) * j / n, b = Studio.boxAt(tl, o.focus, tj);
          times.push(tj);
          pts.push({ x: C.x + (b.cx - C.x + prev.x * k) / sc0, y: C.y + (b.cy - C.y + prev.y * k) / sc0 });
        }
        var cams = pts.map(function (p, j2) {                       // a light moving average keeps the camera calmer than the target
          var lo = Math.max(0, j2 - 1), hi = Math.min(n, j2 + 1), sx = 0, sy = 0;
          for (var q = lo; q <= hi; q++) { sx += pts[q].x; sy += pts[q].y; }
          var m = hi - lo + 1;
          return { x: ((sx / m - C.x) * sk - (lead[0] - 0.5) * f.width) / k, y: ((sy / m - C.y) * sk - (lead[1] - 0.5) * f.height) / k, scale: s3, rotation: from.rotation };
        });
        camMove(tl, st, at, from, cams[0], ramp, 'power2.out', dg);
        for (var j3 = 1; j3 <= n; j3++) camMove(tl, st, times[j3 - 1], cams[j3 - 1], cams[j3], times[j3] - times[j3 - 1], 'none', dg);
        end = at + dur;
        break;
      }
      case 'orbit': {
        // an arc about the subject: the camera slides sideways, banks a little and breathes in at the middle, on a sine in-out
        // path of `steps` linear segments. Starts at the current camera state (angle 0) and ends `arc` degrees round.
        var arc = (o.arc === undefined ? 16 : o.arc) * i * sgn, steps = o.steps || 8, dur2 = o.duration || 3.6;
        var R = U * 9 * i, cur2 = from;
        for (var m2 = 1; m2 <= steps; m2++) {
          var e = 0.5 - 0.5 * Math.cos(Math.PI * m2 / steps), rad = arc * e * Math.PI / 180;
          var c2 = Object.assign({}, from, {
            x: from.x + R * Math.sin(rad) * 3.5, y: from.y + R * 0.2 * (1 - Math.cos(rad * 2)),
            rotation: from.rotation + arc * e * 0.28, scale: from.scale * (1 + 0.06 * i * Math.sin(Math.PI * m2 / steps))
          });
          if (m2 === steps && o.to) c2 = goal(c2);
          camMove(tl, st, at + dur2 * (m2 - 1) / steps, cur2, c2, dur2 / steps, 'none', dg);
          cur2 = c2;
        }
        end = at + dur2;
        break;
      }
      case 'whip-pan': {
        var tw = U * 55 * i * sgn, dur3 = o.duration || 0.34, blur = o.blur === undefined ? U * 2.2 : o.blur;
        var s4 = o.bleed ? bleedScale(tw, horiz ? f.width : f.height) : from.scale;      // a whip is over in a third of a second: overscan the stage rather than leave the camera zoomed (bleed: true to zoom)
        end = camMove(tl, st, at, from, goal(from, Object.assign({ scale: s4 }, horiz ? { x: from.x + tw } : { y: from.y + tw })), dur3, o.ease || 'power4.inOut', dg);
        tl.fromTo(st, { filter: 'blur(0px)' }, { filter: 'blur(' + blur + 'px)', duration: dur3 / 2, ease: 'power2.out', immediateRender: false }, at);
        tl.fromTo(st, { filter: 'blur(' + blur + 'px)' }, { filter: 'blur(0px)', duration: dur3 / 2, ease: 'power2.in', immediateRender: false }, at + dur3 / 2);
        tl.fromTo(st, { filter: 'blur(0px)' }, { filter: 'none', duration: 0.001, ease: 'none', immediateRender: false }, end);
        break;
      }
      case 'zoom-through': {
        var s5 = (o.to && o.to.scale) || from.scale * (1 + 2.4 * i), xy5 = o.focus ? focusCam(tl, st, o.focus, at, s5, o.offset, dg) : { x: from.x, y: from.y }, dur5 = o.duration || 1;
        end = camMove(tl, st, at, from, goal(from, { scale: s5, x: xy5.x, y: xy5.y }), dur5, o.ease || 'power3.in', dg);
        if (o.fade !== false) tl.fromTo(st, { autoAlpha: 1 }, { autoAlpha: 0, duration: dur5 * 0.35, ease: 'power1.in', immediateRender: false }, at + dur5 * 0.65);
        break;
      }
      case 'match-move': {
        var src = o.from && o.from.nodeType ? o.from : (o.from && o.from.__studioCam ? o.from : first(o.from || null));
        var carried = src && src.__studioCam;
        if (!carried) { if (global.console) global.console.warn('[studio] shot match-move: no previous camera state on the `from` stage; nothing to carry'); end = at; break; }
        var a6 = Object.assign({}, carried), dur6 = o.duration || 1.4;
        st.__studioCam = null;                                                // the incoming stage starts where the outgoing one ended
        end = camMove(tl, st, at, a6, goal(CAM_REST), dur6, o.ease || 'power2.out', dg);
        break;
      }
      case 'focus-shift': {
        var focusEl = first(o.focus || null);
        if (!focusEl) throw new Error('Studio.space.shot focus-shift: focus (the element that takes the attention) is required');
        var layers = o.layers ? Studio.all(o.layers, st) : Studio.all('[data-depth]', st);
        var keep = null, n2 = focusEl;
        while (n2 && n2 !== st) { if (n2.hasAttribute && n2.hasAttribute('data-depth')) { keep = n2; break; } n2 = n2.parentNode; }
        var blur2 = o.blur === undefined ? U * 0.9 : o.blur, dim = o.dim === undefined ? 0.55 : o.dim, dur7 = o.duration || 0.9;
        var others = layers.filter(function (l) { return l !== keep; });
        if (!others.length) throw new Error('Studio.space.shot focus-shift: no other [data-depth] layers to soften');
        var rel = !!o.release;
        tl.fromTo(others, { filter: rel ? 'blur(' + blur2 + 'px)' : 'blur(0px)', opacity: rel ? dim : 1 }, { filter: rel ? 'blur(0px)' : 'blur(' + blur2 + 'px)', opacity: rel ? 1 : dim, duration: dur7, ease: o.ease || 'power2.inOut', immediateRender: false }, at);
        if (rel) tl.fromTo(others, { filter: 'blur(0px)' }, { filter: 'none', duration: 0.001, ease: 'none', immediateRender: false }, at + dur7);
        end = at + dur7;
        break;
      }
      default:
        throw new Error('Studio.space.shot: unknown technique "' + technique + '" (specs/shot-grammar.json camera_techniques)');
    }
    logShot('camera', technique, st, at, end, o.focus);
    return end;
  };

  /** A deliberate static shot: no tween, one log entry carrying the reason (the direction QA counts it as chosen, not forgotten). */
  SP.hold = function (tl, stage, at, options) {
    var o = options || {};
    var st = first(stage);
    logShot('camera', 'hold', st, at, o.until === undefined ? at : o.until, null);
    Studio.shotLog[Studio.shotLog.length - 1].why = o.why || '';
    return at;
  };

  // ------------------------------------------------------------------ transition presets (runtime 1.19.0)
  function originOf(tl, focus, at) {
    if (!focus) return '50% 50%';
    if (Array.isArray(focus)) return focus[0] + '% ' + focus[1] + '%';
    var b = Studio.boxAt(tl, focus, at), fr = Studio.format;
    return (100 * b.cx / fr.width).toFixed(2) + '% ' + (100 * b.cy / fr.height).toFixed(2) + '%';
  }
  function layersOf(scene) {
    var el = first(scene);
    var l = el ? Studio.all('[data-depth]', el) : [];
    return l.length ? l : [el];
  }
  function depthOf(el, scene) { return el === first(scene) ? 1 : SP.factor(el); }

  /**
   * Push-through (camera push-through): the camera dives forward through the outgoing scene. Its depth layers scale up at
   * their own rates (near layers first and most), the last 45 % fades them out, and the incoming scene settles from behind
   * (0.72 -> 1) about the same focal point. options: {focus (element or [x%, y%]), duration 1, scale 2.6, inScale 0.72,
   * ease}. Needs [data-depth] layers on the outgoing scene for the parallax; without them it moves as one plane.
   */
  FX.pushThrough = function (tl, outTarget, inTarget, at, options) {
    var o = options || {};
    var dur = o.duration || 1, S = o.scale || 2.6, origin = originOf(tl, o.focus, at), ease = o.ease || 'power3.in';
    Studio.show(tl, inTarget, at);
    layersOf(outTarget).forEach(function (l) {
      var k = depthOf(l, outTarget);
      tl.fromTo(l, { scale: 1, transformOrigin: origin }, { scale: 1 + (S - 1) * k, transformOrigin: origin, duration: dur, ease: ease, immediateRender: false }, at);
    });
    tl.fromTo(outTarget, { autoAlpha: 1 }, { autoAlpha: 0, duration: dur * 0.45, ease: 'power1.in', immediateRender: false }, at + dur * 0.55);
    tl.fromTo(inTarget, { scale: o.inScale || 0.72, autoAlpha: 0, transformOrigin: origin }, { scale: 1, autoAlpha: 1, transformOrigin: origin, duration: dur * 0.75, ease: 'power3.out', immediateRender: true }, at + dur * 0.25);
    Studio.hide(tl, outTarget, at + dur);
    return at + dur;
  };

  /**
   * Directional pan: both scenes move across the frame in `direction` (the camera pans, the scenes are one continuous
   * space). Depth layers travel at their own rates, near layers furthest. options: {direction 'left'|'right'|'up'|'down'
   * (the way the camera looks: 'right' brings the incoming scene in from the right), duration 0.9, ease, blur (u, 0: set it
   * for a whip)}.
   */
  FX.pan = function (tl, outTarget, inTarget, at, options) {
    var o = options || {};
    var f = Studio.format, dur = o.duration || 0.9, ease = o.ease || 'power3.inOut', dir = o.direction || 'right';
    var horiz = dir === 'left' || dir === 'right', sgn = (dir === 'right' || dir === 'down') ? 1 : -1, span = horiz ? f.width : f.height, ax = horiz ? 'x' : 'y';
    Studio.show(tl, inTarget, at);
    layersOf(outTarget).forEach(function (l) {
      var k = 0.5 + 0.5 * depthOf(l, outTarget), a = {}, b = { duration: dur, ease: ease, immediateRender: false };
      a[ax] = 0; b[ax] = -sgn * span * k;
      tl.fromTo(l, a, b, at);
    });
    layersOf(inTarget).forEach(function (l) {
      var k = 0.5 + 0.5 * depthOf(l, inTarget), a = {}, b = { duration: dur, ease: ease, immediateRender: true };
      a[ax] = sgn * span * k; b[ax] = 0;
      tl.fromTo(l, a, b, at);
    });
    if (o.blur) {
      var px = Studio.u(o.blur);
      [outTarget, inTarget].forEach(function (sc) {
        tl.fromTo(sc, { filter: 'blur(0px)' }, { filter: 'blur(' + px + 'px)', duration: dur / 2, ease: 'power2.out', immediateRender: false }, at);
        tl.fromTo(sc, { filter: 'blur(' + px + 'px)' }, { filter: 'blur(0px)', duration: dur / 2, ease: 'power2.in', immediateRender: false }, at + dur / 2);
        tl.fromTo(sc, { filter: 'blur(0px)' }, { filter: 'none', duration: 0.001, ease: 'none', immediateRender: false }, at + dur);
      });
    }
    Studio.hide(tl, outTarget, at + dur);
    return at + dur;
  };

  /**
   * Parallax wipe: the incoming scene is revealed behind an edge (FX.wipe) while its depth layers slide in from the same
   * side at depth-proportional offsets and the outgoing layers drift the other way, so the wipe has volume. options:
   * {from 'left'|'right'|'top'|'bottom', duration 1, ease, edge (colour of a bar riding the front), spread 0.18 (frame
   * fraction the layers travel)}.
   */
  FX.parallaxWipe = function (tl, outTarget, inTarget, at, options) {
    var o = options || {};
    var f = Studio.format, dur = o.duration || 1, from = o.from || 'left', spread = o.spread === undefined ? 0.18 : o.spread;
    var horiz = from === 'left' || from === 'right', sgn = (from === 'left' || from === 'top') ? -1 : 1, span = (horiz ? f.width : f.height) * spread, ax = horiz ? 'x' : 'y';
    layersOf(inTarget).forEach(function (l) {
      var k = depthOf(l, inTarget), a = {}, b = { duration: dur, ease: o.ease || 'power3.inOut', immediateRender: true };
      a[ax] = sgn * span * k; b[ax] = 0;
      tl.fromTo(l, a, b, at);
    });
    layersOf(outTarget).forEach(function (l) {
      var k = depthOf(l, outTarget), a = {}, b = { duration: dur, ease: o.ease || 'power3.inOut', immediateRender: false };
      a[ax] = 0; b[ax] = -sgn * span * k * 0.6;
      tl.fromTo(l, a, b, at);
    });
    return FX.wipe(tl, outTarget, inTarget, at, { from: from, duration: dur, ease: o.ease, edge: o.edge, edgeWidth: o.edgeWidth });
  };

  /** n points along an SVG path at equal arc length, rotated to the start that lines up best with `ref` (so a morph does not spin). */
  function resamplePath(path, n, ref) {
    var len = path.getTotalLength(), pts = [], i;
    for (i = 0; i < n; i++) { var p = path.getPointAtLength(len * i / n); pts.push([p.x, p.y]); }
    if (ref) {
      var best = 0, bestD = Infinity;
      for (var s = 0; s < n; s++) {
        var d = 0;
        for (i = 0; i < n; i += 4) { var a = pts[(i + s) % n], b = ref[i]; d += (a[0] - b[0]) * (a[0] - b[0]) + (a[1] - b[1]) * (a[1] - b[1]); }
        if (d < bestD) { bestD = d; best = s; }
      }
      pts = pts.slice(best).concat(pts.slice(0, best));
    }
    return pts;
  }
  function polyD(pts) { return 'M' + pts.map(function (p) { return p[0].toFixed(2) + ',' + p[1].toFixed(2); }).join('L') + 'Z'; }

  /**
   * Shape morph: the outline of SVG path `fromShape` becomes the outline of `toShape` (same user space), then `toShape`
   * takes over, so a circle can become a bar or a logo mark a chart node. The morph is precomputed as `steps` chained
   * fromTo tweens between resampled outlines (no callbacks). options: {duration 0.9, ease 'power2.inOut', steps 10, samples 72,
   * fill (tween the fill from the first shape's to the second's), outTarget, inTarget (scenes to cut when it lands)}.
   * Both must be <path> (or hold one); toShape is hidden until the hand-off. Returns the end time.
   */
  FX.shapeMorph = function (tl, fromShape, toShape, at, options) {
    var o = options || {};
    var A = first(fromShape), B = first(toShape);
    function pathOf(el) { return el.tagName && el.tagName.toLowerCase() === 'path' ? el : el.querySelector('path'); }
    var pa = pathOf(A), pb = pathOf(B);
    if (!pa || !pb) throw new Error('Studio.fx.shapeMorph: both shapes must be SVG paths (or hold one)');
    var n = o.samples || 72, steps = o.steps || 10, dur = o.duration || 0.9, a = resamplePath(pa, n), b = resamplePath(pb, n, a);
    var fa = global.getComputedStyle(pa).fill, fb = global.getComputedStyle(pb).fill;
    var prevD = polyD(a), t0 = at;
    tl.fromTo(pa, { attr: { d: pa.getAttribute('d') } }, { attr: { d: prevD }, duration: 0.001, ease: 'none', immediateRender: false }, at);
    for (var s = 1; s <= steps; s++) {
      var e = global.gsap.parseEase(o.ease || 'power2.inOut')(s / steps), pts = a.map(function (p, i) { return [p[0] + (b[i][0] - p[0]) * e, p[1] + (b[i][1] - p[1]) * e]; });
      var d = polyD(pts);
      tl.fromTo(pa, { attr: { d: prevD } }, { attr: { d: d }, duration: dur / steps, ease: 'none', immediateRender: false }, at + (s - 1) * dur / steps + 0.001);
      prevD = d;
    }
    if (o.fill) tl.fromTo(pa, { fill: fa }, { fill: fb, duration: dur, ease: 'power1.inOut', immediateRender: false }, at);
    Studio.show(tl, B, at + dur + 0.002);
    Studio.hide(tl, A, at + dur + 0.002);
    if (o.outTarget && o.inTarget && first(o.outTarget) !== first(o.inTarget)) Studio.cut(tl, o.outTarget, o.inTarget, at + dur);
    return at + dur;
  };

  /**
   * Cut on action: the cut lands at the peak of a movement that continues across it. The outgoing scene accelerates in
   * `direction` for `pre` s and stretches along the move (a stand-in for motion blur); at `at` the incoming scene is already
   * moving the same way, decelerating into place. Use it when the same gesture (a swing, a step, a pour, a pointing hand)
   * exists on both sides. options: {direction 'right'|'left'|'up'|'down', pre 0.18, post 0.34, distance (u, 16), stretch 1.12,
   * blur (u, 1.4), outActor, inActor (elements to move instead of the whole scenes)}.
   */
  FX.cutOnAction = function (tl, outTarget, inTarget, at, options) {
    var o = options || {};
    var dir = o.direction || 'right', horiz = dir === 'left' || dir === 'right', sgn = (dir === 'right' || dir === 'down') ? 1 : -1, ax = horiz ? 'x' : 'y', sx = horiz ? 'scaleX' : 'scaleY';
    var pre = o.pre || 0.18, post = o.post || 0.34, dist = Studio.u(o.distance === undefined ? 16 : o.distance), stretch = o.stretch || 1.12, blur = Studio.u(o.blur === undefined ? 1.4 : o.blur);
    var outEl = o.outActor || outTarget, inEl = o.inActor || inTarget;
    var a = {}, b = { duration: pre, ease: 'power2.in', immediateRender: false };
    a[ax] = 0; b[ax] = sgn * dist; a[sx] = 1; b[sx] = stretch;
    tl.fromTo(outEl, a, b, at - pre);
    tl.fromTo(outTarget, { filter: 'blur(0px)' }, { filter: 'blur(' + blur + 'px)', duration: pre, ease: 'power2.in', immediateRender: false }, at - pre);
    Studio.cut(tl, outTarget, inTarget, at);
    var c = {}, d = { duration: post, ease: 'power3.out', immediateRender: false };
    c[ax] = -sgn * dist; d[ax] = 0; c[sx] = stretch; d[sx] = 1;
    tl.fromTo(inEl, c, d, at);
    tl.fromTo(inTarget, { filter: 'blur(' + blur + 'px)' }, { filter: 'blur(0px)', duration: post, ease: 'power3.out', immediateRender: false }, at);
    tl.fromTo(outTarget, { filter: 'blur(' + blur + 'px)' }, { filter: 'none', duration: 0.001, ease: 'none', immediateRender: false }, at + 0.001);
    tl.fromTo(inTarget, { filter: 'blur(0px)' }, { filter: 'none', duration: 0.001, ease: 'none', immediateRender: false }, at + post);
    return at + post;
  };

  /**
   * Cinematic cross-dissolve: slower than a crossfade and without its mid-dip. The incoming scene fades in over the
   * outgoing one, which stays opaque until the very end (two half-transparent scenes over the background would dip), while
   * the two drift against each other (outgoing 1 -> 1.03, incoming 1.04 -> 1) and an optional soft dip of `dipColor`
   * lifts the join. The incoming scene must be later in the DOM (above). options: {duration 1, ease 'sine.inOut', drift
   * 0.03, dip (peak opacity 0..0.4, default 0), dipColor}. Educational explainers: silent, never a whoosh.
   */
  FX.cinematicDissolve = function (tl, outTarget, inTarget, at, options) {
    var o = options || {};
    var dur = o.duration || 1, drift = o.drift === undefined ? 0.03 : o.drift, start = Math.max(0, at - dur / 2);
    tl.fromTo(inTarget, { autoAlpha: 0, scale: 1 + drift * 1.35 }, { autoAlpha: 1, scale: 1, duration: dur, ease: o.ease || 'sine.inOut', immediateRender: true }, start);
    tl.fromTo(outTarget, { scale: 1 }, { scale: 1 + drift, duration: dur, ease: 'sine.inOut', immediateRender: false }, start);
    Studio.hide(tl, outTarget, start + dur);
    if (o.dip) {
      var veil = overlayElement('div', 'st-dissolve-dip');
      veil.style.cssText += ';position:absolute;inset:0;background:' + (o.dipColor || '#000');
      Studio.show(tl, veil, start);
      tl.fromTo(veil, { opacity: 0 }, { opacity: o.dip, duration: dur / 2, ease: 'sine.in', immediateRender: false }, start);
      tl.fromTo(veil, { opacity: o.dip }, { opacity: 0, duration: dur / 2, ease: 'sine.out', immediateRender: false }, start + dur / 2);
      Studio.hide(tl, veil, start + dur);
    }
    return start + dur;
  };

  /**
   * Scene reveal: hard cut to the incoming scene, which starts framed tight on one detail (`focus`) and pulls back to the
   * whole scene, so the cut hides under the surprise of scale. An optional veil (a flat colour) lifts over the first
   * half. options: {focus, intensity (1), duration 1.8, veil (colour), ease}. The incoming scene needs [data-depth]
   * layers for parallax on the pull-back, or it moves as one plane. Returns the end time.
   */
  FX.sceneReveal = function (tl, outTarget, inTarget, at, options) {
    var o = options || {};
    Studio.cut(tl, outTarget, inTarget, at);
    if (o.veil) {
      var veil = overlayElement('div', 'st-reveal-veil');
      veil.style.cssText += ';position:absolute;inset:0;background:' + o.veil;
      Studio.show(tl, veil, at);
      tl.fromTo(veil, { opacity: 0.85 }, { opacity: 0, duration: (o.duration || 1.8) * 0.5, ease: 'power1.out', immediateRender: false }, at);
      Studio.hide(tl, veil, at + (o.duration || 1.8) * 0.5);
    }
    return SP.shot(tl, inTarget, 'pull-back', at, { focus: o.focus, intensity: o.intensity === undefined ? 1.2 : o.intensity, duration: o.duration || 1.8, ease: o.ease });
  };

  /**
   * Unified Composable Transition Architecture.
   * Priority 4: Establishes explicit semantic relationships between scenes.
   */
  Studio.transition = function (tl, outTarget, inTarget, at, options) {
    var o = options || {};
    var type = String(o.type || 'wipe').replace(/-([a-z])/g, function (m, c) { return c.toUpperCase(); });   // 'push-through' -> 'pushThrough'
    var end;
    if (type === 'matchCut' && o.focal && o.focal.from && o.focal.to) end = FX.matchCut(tl, o.focal.from, o.focal.to, outTarget, inTarget, at, o);
    else if (type === 'zoomThrough') end = FX.zoomThrough(tl, outTarget, inTarget, at, o);
    else if (type === 'pushThrough') end = FX.pushThrough(tl, outTarget, inTarget, at, o);
    else if (type === 'pan' || type === 'directionalPan') end = FX.pan(tl, outTarget, inTarget, at, o);
    else if (type === 'parallaxWipe') end = FX.parallaxWipe(tl, outTarget, inTarget, at, o);
    else if (type === 'shapeMorph') end = FX.shapeMorph(tl, o.from, o.to, at, Object.assign({ outTarget: outTarget, inTarget: inTarget }, o));
    else if (type === 'sharedElement') {
      if (!(o.focal && o.focal.from && o.focal.to)) throw new Error('Studio.transition shared-element needs focal {from, to} (the element that travels)');
      end = FX.containerTransform(tl, o.focal.from, o.focal.to, at, Object.assign({ outTarget: outTarget, inTarget: inTarget }, o));
    }
    else if (type === 'sceneReveal') end = FX.sceneReveal(tl, outTarget, inTarget, at, o);
    else if (type === 'cutOnAction') end = FX.cutOnAction(tl, outTarget, inTarget, at, o);
    else if (type === 'cinematicDissolve') end = FX.cinematicDissolve(tl, outTarget, inTarget, at, o);
    else if (type === 'flash') end = FX.flash(tl, outTarget, inTarget, at, o);
    else if (type === 'dip') end = FX.dip ? FX.dip(tl, outTarget, inTarget, at, o) : at;
    else if (type === 'bloom') end = FX.bloom(tl, o.source, outTarget, inTarget, at, o);
    else if (type === 'push') end = FX.push(tl, outTarget, inTarget, at, o);
    else if (type === 'iris') end = FX.iris(tl, outTarget, inTarget, at, o);
    else if (type === 'shapeCover') end = FX.shapeCover(tl, outTarget, inTarget, at, o);
    else if (type === 'liquid') end = FX.liquid(tl, outTarget, inTarget, at, o);
    else if (type === 'crossfade' || type === 'dissolve') end = Studio.crossfade(tl, outTarget, inTarget, at, o.duration || 0.6);
    else if (type === 'cut') end = Studio.cut(tl, outTarget, inTarget, at);
    else end = FX.wipe(tl, outTarget, inTarget, at, o);
    Studio.transitionLog.push({ type: o.type || 'wipe', at: at, end: end, out: elName(first(outTarget || null)), in: elName(first(inTarget || null)) });
    return end;
  };
})(typeof window !== 'undefined' ? window : this);
