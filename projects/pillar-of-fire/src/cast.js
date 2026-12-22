/*
 * Cast for "The race to the end of a pillar of fire" (Shiva Purana, Vidyeshvara Samhita 6-9).
 * Project-local puppet specs for M.puppet({figure: PILLAR_CAST.hamsa()}): Brahma as a swan,
 * Vishnu as a boar (Varaha), the ketaki flower, plus the flame-edged pillar outline.
 * Checked against the Chola Lingodbhavamurti (Met 62.81): swan at the summit, boar at the base.
 * Deterministic: no Math.random, no time.
 */
(function (global) {
  'use strict';

  function r2(v) { return Math.round(v * 100) / 100; }
  function poly(pts) { return 'M' + pts.map(function (p) { return r2(p[0]) + ' ' + r2(p[1]); }).join('L') + 'Z'; }

  /** Brahma as the hamsa: a swan in flight heading right, neck forward; wings flap about the shoulder. */
  function hamsa() {
    return {
      viewBox: [300, 240],
      meta: { name: 'Brahma as the hamsa (swan)', tradition: 'indian', emblems: ['swan flying upward'], check: ['swan, not a duck or goose-like caricature'] },
      parts: [
        { id: 'body', pivot: [150, 150], tf: 'translate(0 40)', fill: '#FFFDF7',
          d: 'M40 112 C70 92 140 84 195 92 C215 95 222 108 210 120 C180 138 100 140 60 128 C48 124 40 118 40 112 Z' +
             'M46 110 L12 94 L26 110 L8 122 L30 120 L14 134 L50 122 Z',
          layers: [
            { d: 'M60 126 C100 136 170 134 206 120 C196 130 160 140 110 140 C84 140 66 134 60 126 Z', fill: '#E9DDC4', op: 0.9 },
            { d: 'M20 98 L44 110 M18 120 L44 116 M22 130 L48 120', stroke: '--c-gold', sw: 1.4 }
          ] },
        { id: 'wing-back', parent: 'body', behind: true, pivot: [150, 98], fill: '#EFE4CC',
          d: 'M170 98 C156 60 140 24 120 -16 C128 10 120 14 110 10 C120 34 112 38 100 34 C112 56 104 60 92 58 C116 84 138 98 150 106 Z',
          detail: 'M150 96 C138 76 124 56 108 34 M146 100 C134 86 122 72 110 58' },
        { id: 'neck', parent: 'body', pivot: [200, 100], fill: '#FFFDF7',
          d: 'M194 92 C220 84 238 70 252 60 C258 56 268 54 274 58 C279 62 277 68 270 71 C258 74 246 84 234 97 C224 107 212 112 204 114 Z' },
        { id: 'beak', parent: 'neck', pivot: [274, 62], fill: '--c-saffron',
          d: 'M273 57 L296 64 L276 69 Z',
          layers: [{ d: 'M266 61 A2.4 2.4 0 1 0 266.1 61 Z', fill: '--c-ink' }] },
        { id: 'wing-front', parent: 'body', pivot: [156, 100], fill: '#FFFDF7',
          d: 'M176 100 C150 64 116 26 64 -10 C84 18 78 24 64 20 C84 42 76 48 60 46 C80 66 72 72 56 72 C92 92 122 104 144 112 Z',
          layers: [
            { d: 'M150 106 C120 90 92 78 64 70 C96 88 124 102 144 112 Z', fill: '#EFE4CC', op: 0.85 }
          ],
          detail: 'M166 100 C140 68 108 36 74 8 M158 104 C130 80 100 58 70 40 M150 108 C124 92 96 80 66 68' }
      ]
    };
  }

  /** Vishnu as Varaha: a dark boar in profile facing right; legs dig about the hips, head bows. */
  function varaha() {
    var bristle = [];
    for (var i = 0; i <= 12; i++) bristle.push([96 + i * 12, (i % 2 ? 50 : 40) + Math.abs(6 - i) * 0.8]);
    return {
      viewBox: [320, 200],
      meta: { name: 'Vishnu as Varaha (boar)', tradition: 'indian', emblems: ['boar digging downward', 'tusk'], check: ['dark, cloud-coloured boar; dignified, never comic'] },
      parts: [
        { id: 'leg-back-far', pivot: [104, 140], fill: '#232C3A',
          d: 'M96 134 L118 134 L122 172 L128 188 L108 188 L104 172 Z' },
        { id: 'leg-front-far', pivot: [214, 140], fill: '#232C3A',
          d: 'M206 134 L228 134 L236 172 L242 188 L222 188 L216 172 Z' },
        { id: 'body', pivot: [160, 110], fill: '#36425A',
          d: 'M58 92 C66 60 118 44 180 48 C222 50 244 62 252 82 L262 98 C262 122 250 140 220 146 L92 146 C66 144 52 122 58 92 Z',
          layers: [
            { d: poly([[90, 60]].concat(bristle).concat([[250, 70], [240, 62], [180, 54], [120, 56]])), fill: '#1E2533', op: 0.9 },
            { d: 'M70 120 C110 140 200 142 250 116 C240 136 220 146 200 146 L92 146 C78 144 70 134 70 120 Z', fill: '#2A3346', op: 0.9 },
            { d: 'M120 96 C150 104 190 102 222 92', stroke: '#56627E', sw: 1.4 }
          ] },
        { id: 'tail', parent: 'body', pivot: [60, 96], fill: '#36425A',
          d: 'M60 92 C46 90 40 100 42 112 C46 104 52 100 60 102 Z' },
        { id: 'head', parent: 'body', pivot: [246, 84], fill: '#3E4B65',
          d: 'M236 64 C262 58 288 74 300 98 L314 110 C318 118 314 126 304 126 L286 127 C270 129 254 124 242 114 Z',
          layers: [
            { d: 'M304 108 C312 110 316 116 314 122 C310 126 304 126 300 122 C300 116 300 110 304 108 Z', fill: '#2A3346' },
            { d: 'M272 80 A2.6 2.6 0 1 0 272.1 80 Z', fill: '--c-gold-light' }
          ] },
        { id: 'ear', parent: 'head', pivot: [254, 66], fill: '#2A3346',
          d: 'M246 68 L258 42 L266 70 Z' },
        { id: 'tusk', parent: 'head', pivot: [292, 118], fill: '#FBF4E2',
          d: 'M298 118 C308 108 310 96 304 88 C302 100 296 110 286 116 Z' },
        { id: 'leg-back', parent: 'body', pivot: [96, 140], fill: '#36425A',
          d: 'M84 134 L110 134 L108 174 L114 190 L92 190 L88 174 Z' },
        { id: 'leg-front', parent: 'body', pivot: [226, 140], fill: '#36425A',
          d: 'M214 134 L238 134 L242 174 L248 190 L226 190 L222 174 Z' }
      ]
    };
  }

  /** The ketaki (screw-pine, Pandanus odorifer): long narrow cream bracts round a pale gold spadix. */
  function ketaki() {
    var bracts = [], specs = [[-30, 200, 46], [28, 190, 44], [-12, 250, 50], [12, 240, 48], [0, 270, 40]];
    specs.forEach(function (s) {
      var a = s[0] * Math.PI / 180, L = s[1], wd = s[2], pts = [];
      for (var k = 0; k <= 14; k++) {
        var t = k / 14, half = Math.sin(t * Math.PI) * wd * (1 - t * 0.55) * 0.5 + 1.2, y = -t * L;
        pts.push([half, y]);
      }
      for (var q = 13; q > 0; q--) {
        var t2 = q / 14, half2 = Math.sin(t2 * Math.PI) * wd * (1 - t2 * 0.55) * 0.5 + 1.2;
        pts.push([-half2, -t2 * L]);
      }
      bracts.push(poly(pts.map(function (p) {
        var bend = Math.pow(-p[1] / L, 2) * 26 * (s[0] < 0 ? -1 : (s[0] > 0 ? 1 : 0));
        var x = p[0] + bend;
        return [60 + x * Math.cos(a) - p[1] * Math.sin(a), 290 + x * Math.sin(a) + p[1] * Math.cos(a)];
      })));
    });
    return {
      viewBox: [120, 300],
      meta: { name: 'Ketaki flower', tradition: 'indian', emblems: ['long cream bracts'], check: ['reads as a flower, not a feather or a leaf'] },
      parts: [
        { id: 'bracts', pivot: [60, 290], fill: '#F7EBC8', d: bracts.join(' '),
          detail: 'M60 288 L52 80 M60 288 L72 92 M60 288 L60 60' },
        { id: 'spadix', parent: 'bracts', pivot: [60, 290], fill: '#E2B44A',
          d: 'M56 290 C52 230 54 170 60 130 C66 170 68 230 64 290 Z',
          layers: [{ d: 'M58 250 L62 250 M57 220 L63 220 M57 190 L63 190 M58 160 L62 160', stroke: '#B8862A', sw: 1 }] },
        { id: 'stem', parent: 'bracts', behind: true, pivot: [60, 290], fill: '#6E8B4E',
          d: 'M56 286 L64 286 L62 300 L58 300 Z' }
      ]
    };
  }

  /**
   * The pillar of fire as one path in a w x h box: a straight core with flame tongues licking up
   * both edges. seed varies the tongues; `phase` (0-1) shifts them so two copies can alternate
   * (stepped flame life without timers).
   */
  function pillarPath(w, h, seed, phase) {
    var s = seed || 1, ph = phase || 0, t = w * 0.2, step = w * 0.5;
    var n = Math.ceil(h / step) + 1;
    function rnd(i) { var x = Math.sin((i + 1) * 12.9898 + s * 78.233) * 43758.5453; return x - Math.floor(x); }
    function cy(v) { return r2(Math.max(0, Math.min(h, v))); }
    // Right edge, bottom to top: each tongue bulges out, flicks up to a tip and curls back in.
    var dd = 'M' + r2(t) + ' ' + r2(h) + 'L' + r2(w - t) + ' ' + r2(h);
    for (var i = 0; i < n; i++) {
      var y0 = h - i * step + ph * step, y1 = y0 - step, out = t * (0.7 + rnd(i) * 0.5);
      dd += 'C' + r2(w - t + out * 0.9) + ' ' + cy(y0 - step * 0.15) + ' ' + r2(w - t + out * 0.6) + ' ' + cy(y0 - step * 0.6) + ' ' + r2(w - t + out) + ' ' + cy(y1 - step * 0.25);
      dd += 'C' + r2(w - t + out * 0.2) + ' ' + cy(y1 + step * 0.1) + ' ' + r2(w - t) + ' ' + cy(y1 + step * 0.15) + ' ' + r2(w - t) + ' ' + cy(y1);
    }
    dd += 'L' + r2(w - t) + ' 0L' + r2(t) + ' 0';
    // Left edge, top to bottom, mirrored tongues offset by half a step.
    for (var j = n - 1; j >= 0; j--) {
      var b0 = h - j * step + ph * step - step * 0.5, b1 = b0 - step, o2 = t * (0.7 + rnd(j + 40) * 0.5);
      dd += 'L' + r2(t) + ' ' + cy(b1);
      dd += 'C' + r2(t) + ' ' + cy(b1 + step * 0.15) + ' ' + r2(t - o2 * 0.2) + ' ' + cy(b1 + step * 0.1) + ' ' + r2(t - o2) + ' ' + cy(b1 - step * 0.25);
      dd += 'C' + r2(t - o2 * 0.6) + ' ' + cy(b0 - step * 0.6) + ' ' + r2(t - o2 * 0.9) + ' ' + cy(b0 - step * 0.15) + ' ' + r2(t) + ' ' + cy(b0);
    }
    return dd + 'L' + r2(t) + ' ' + r2(h) + 'Z';
  }

  global.PILLAR_CAST = { hamsa: hamsa, varaha: varaha, ketaki: ketaki, pillarPath: pillarPath };
})(window);
