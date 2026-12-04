/*
 * Brahma Begins Creation - Custom Puranic Figures & Scenic SVG Architecture
 * Builds deterministic, seek-safe illustrated figures on Studio.kit.mythic (Narayana on Ananta Shesha
 * and Chaturmukha Four-Faced Brahma) plus layered rag-paper cosmic props.
 */
(function (global) {
  'use strict';

  var Studio = global.Studio || (global.Studio = {});
  var KIT = Studio.kit = Studio.kit || {};
  var M = KIT.mythic = KIT.mythic || {};
  var FIG = M.figures = M.figures || {};

  var INK = '#261911';
  var GOLD = { b: '#D9A13B', s: '#9C6D1E', h: '#F7DB82' };

  function f1(n) { return Math.round(n * 10) / 10; }
  function bez(pts, isClosed, k) {
    var n = pts.length;
    if (n < 2) return '';
    var t = (k === undefined ? 1 : k) / 6;
    var get = function (i) { return isClosed ? pts[((i % n) + n) % n] : pts[Math.max(0, Math.min(n - 1, i))]; };
    var tan = function (i) {
      var p = get(i);
      if (p[2] || (!isClosed && (i <= 0 || i >= n - 1))) {
        if (p[2]) return [0, 0];
        var q = i <= 0 ? get(1) : get(n - 2);
        return i <= 0 ? [(q[0] - p[0]) * t, (q[1] - p[1]) * t] : [(p[0] - q[0]) * t, (p[1] - q[1]) * t];
      }
      var a = get(i - 1), b = get(i + 1);
      return [(b[0] - a[0]) * t, (b[1] - a[1]) * t];
    };
    var s = 'M' + f1(pts[0][0]) + ' ' + f1(pts[0][1]);
    var segs = isClosed ? n : n - 1;
    for (var i = 0; i < segs; i++) {
      var p1 = get(i), p2 = get(i + 1), m1 = tan(i), m2 = tan(i + 1);
      s += 'C' + f1(p1[0] + m1[0]) + ' ' + f1(p1[1] + m1[1]) + ' ' + f1(p2[0] - m2[0]) + ' ' + f1(p2[1] - m2[1]) + ' ' + f1(p2[0]) + ' ' + f1(p2[1]);
    }
    return isClosed ? s + 'Z' : s;
  }
  function ellipse(cx, cy, rx, ry, rot) {
    var a = (rot || 0) * Math.PI / 180, c = Math.cos(a), s = Math.sin(a);
    var p1 = [cx - rx * c, cy - rx * s], p2 = [cx + rx * c, cy + rx * s];
    return 'M' + f1(p1[0]) + ' ' + f1(p1[1]) + 'A' + f1(rx) + ' ' + f1(ry) + ' ' + f1(rot || 0) + ' 1 0 ' + f1(p2[0]) + ' ' + f1(p2[1]) +
      'A' + f1(rx) + ' ' + f1(ry) + ' ' + f1(rot || 0) + ' 1 0 ' + f1(p1[0]) + ' ' + f1(p1[1]) + 'Z';
  }
  function circle(cx, cy, r) { return ellipse(cx, cy, r, r, 0); }
  function closed(pts, k) { return bez(pts, true, k); }
  function open(pts, k) { return bez(pts, false, k); }
  function mirrorX(pts, cx) { return pts.map(function (p) { return [cx - (p[0] - cx), p[1], p[2]]; }); }
  function symAt(halfDx, cx) {
    var r = halfDx.map(function (p) { return [cx + p[0], p[1], p[2]]; });
    var l = halfDx.slice(1, -1).reverse().map(function (p) { return [cx - p[0], p[1], p[2]]; });
    return closed(r.concat(l));
  }

  function kiritaCrown(cx, baseY, topY, wB, wT) {
    var tiers = 4, h = baseY - topY;
    var stepPts = [[cx - wB, baseY]];
    for (var i = 0; i < tiers; i++) {
      var u0 = i / tiers, u1 = (i + 1) / tiers;
      var w0 = wB - (wB - wT) * u0, w1 = wB - (wB - wT) * u1;
      var y0 = baseY - h * u0, y1 = baseY - h * u1;
      stepPts.push([cx - w0, y0 - 2], [cx - w1 * 0.96, y1 + 3]);
    }
    stepPts.push([cx - 5, topY - 10], [cx, topY - 22, 1], [cx + 5, topY - 10]);
    for (var j = tiers - 1; j >= 0; j--) {
      var v0 = j / tiers, v1 = (j + 1) / tiers;
      var rw0 = wB - (wB - wT) * v0, rw1 = wB - (wB - wT) * v1;
      var ry0 = baseY - h * v0, ry1 = baseY - h * v1;
      stepPts.push([cx + rw1 * 0.96, ry1 + 3], [cx + rw0, ry0 - 2]);
    }
    stepPts.push([cx + wB, baseY]);
    var lay = [
      { clip: true, fill: GOLD.s, d: closed([[cx + 4, topY - 20], [cx + wB + 12, topY - 20], [cx + wB + 12, baseY + 6], [cx + 8, baseY + 6]]) },
      { clip: true, fill: GOLD.h, op: 0.72, d: closed([[cx - wB + 4, baseY - 2], [cx - wT + 4, topY + 6], [cx - 4, topY - 16], [cx - 8, baseY - 2]]) }
    ];
    for (var t = 1; t < tiers; t++) {
      var bt = t / tiers, yy = baseY - h * bt, ww = wB - (wB - wT) * bt;
      lay.push({ stroke: GOLD.s, sw: 1.3, d: open([[cx - ww, yy], [cx, yy + 3], [cx + ww, yy]]) });
    }
    lay.push({ fill: GOLD.h, d: closed([[cx, baseY - 4, 1], [cx - wB - 4, baseY + 2], [cx - wB + 6, baseY - 12], [cx, baseY - 18, 1], [cx + wB - 6, baseY - 12], [cx + wB + 4, baseY + 2]]) });
    lay.push({ fill: '#B8321F', d: ellipse(cx, baseY - 9, 4.5, 6.2) });
    lay.push({ stroke: GOLD.s, sw: 1, d: ellipse(cx, baseY - 9, 4.5, 6.2) });
    return { d: closed(stepPts), lay: lay };
  }

  // =========================================================================
  // 1. Garbhodakasayi Vishnu (Narayana) reclining upon Ananta Shesha
  //    ViewBox 640 x 440 | Ananta Shesha 5-hoods left, cloud-dark 4-armed Vishnu
  // =========================================================================
  FIG['narayana-shesha'] = function () {
    var parts = [];
    var SK = { sk: '#3D5F82', sh: '#243C57', hl: '#6C94BA', dp: '#172739', rim: '#F2CA78' };
    var SHESHA = { b: '#D6CEBA', s: '#958C77', h: '#F3EEE2', belly: '#3D5D5C' };
    var PITA = { b: '#E2A329', s: '#AD7212', h: '#FAD776' };

    // A. Serpent body & triple undulating bolster coils
    var coilBack = closed([[68, 326], [116, 272], [230, 258], [390, 260], [520, 276], [568, 320], [552, 362], [430, 384], [210, 386], [88, 368]]);
    var coilMid = closed([[82, 340], [160, 294], [320, 290], [492, 304], [550, 336], [534, 376], [396, 396], [190, 398], [94, 376]]);
    var coilFore = closed([[92, 360], [204, 328], [392, 326], [534, 344], [574, 372], [546, 398], [392, 412], [176, 412], [96, 390]]);
    var tail = closed([[536, 356], [584, 332], [612, 294], [600, 262], [584, 276], [578, 308], [546, 338]]);

    parts.push({
      id: 'shesha-tail',
      pivot: [545, 352],
      fill: SHESHA.b,
      d: tail,
      layers: [
        { clip: true, fill: SHESHA.s, d: closed([[546, 340], [596, 286], [620, 286], [614, 320], [560, 368]]) },
        { clip: true, stroke: GOLD.h, sw: 1.5, op: 0.65, d: open([[582, 330], [608, 292], [598, 266]]) }
      ]
    });

    parts.push({
      id: 'shesha-coils',
      pivot: [320, 345],
      fill: SHESHA.b,
      d: coilBack + ' ' + coilMid + ' ' + coilFore,
      layers: [
        { clip: true, fill: SHESHA.s, d: closed([[100, 356], [560, 356], [580, 416], [86, 416]]) },
        { clip: true, fill: SHESHA.belly, op: 0.72, d: closed([[112, 346], [516, 346], [532, 368], [108, 368]]) },
        { clip: true, stroke: SHESHA.s, sw: 1.6, op: 0.75, d: open([[98, 348], [210, 316], [392, 314], [536, 336]]) + ' ' + open([[112, 372], [244, 348], [412, 348], [532, 366]]) },
        { clip: true, stroke: SHESHA.h, sw: 2.2, op: 0.8, d: open([[122, 284], [240, 268], [392, 270], [512, 286]]) + ' ' + open([[132, 338], [260, 326], [408, 326], [516, 340]]) }
      ]
    });

    // B. Five sculpted cobra hoods flaring left behind Narayana
    var hoodSpecs = [
      { dx: -44, dy: -6, rot: -26, s: 0.82 },
      { dx: -22, dy: -22, rot: -13, s: 0.91 },
      { dx: 0, dy: -30, rot: 0, s: 1.0 },
      { dx: 24, dy: -22, rot: 13, s: 0.91 },
      { dx: 46, dy: -4, rot: 25, s: 0.82 }
    ];
    var hCx = 132, hCy = 178;
    var hoodsD = [], hoodInnerD = [], hoodJewels = [], hoodEyes = [], hoodMark = [];
    hoodSpecs.forEach(function (hs) {
      var a = hs.rot * Math.PI / 180, ca = Math.cos(a), sa = Math.sin(a);
      var xf = function (lx, ly) {
        var xx = lx * hs.s, yy = ly * hs.s;
        return [hCx + hs.dx + xx * ca - yy * sa, hCy + hs.dy + xx * sa + yy * ca];
      };
      var outerPts = [xf(-8, 66), xf(-18, 22), xf(-32, -8), xf(-26, -42), xf(0, -64, 1), xf(26, -42), xf(32, -8), xf(18, 22), xf(8, 66)];
      hoodsD.push(closed(outerPts));
      var innerPts = [xf(-4, 58), xf(-16, 12), xf(-20, -18), xf(0, -48, 1), xf(20, -18), xf(16, 12), xf(4, 58)];
      hoodInnerD.push(closed(innerPts));
      var gm = xf(0, -34);
      hoodJewels.push(circle(gm[0], gm[1], 4.2 * hs.s));
      var el = xf(-10, -14), er = xf(10, -14);
      hoodEyes.push(circle(el[0], el[1], 2.2 * hs.s) + ' ' + circle(er[0], er[1], 2.2 * hs.s));
      hoodMark.push(open([xf(-10, -4), xf(0, 6), xf(10, -4)]));
    });
    parts.push({
      id: 'shesha-hoods',
      pivot: [132, 260],
      fill: SHESHA.b,
      d: hoodsD.join(' '),
      layers: [
        { clip: true, fill: SHESHA.belly, op: 0.85, d: hoodInnerD.join(' ') },
        { stroke: SHESHA.s, sw: 1.5, op: 0.7, d: hoodInnerD.join(' ') },
        { stroke: SHESHA.h, sw: 1.8, op: 0.8, d: hoodMark.join(' ') },
        { fill: '#C8321F', d: hoodJewels.join(' ') },
        { stroke: GOLD.h, sw: 1.1, d: hoodJewels.join(' ') },
        { fill: GOLD.h, d: hoodEyes.join(' ') }
      ]
    });

    // C. Back-right and Back-left royal arms holding Shankha (conch) & Chakra (discus)
    var armBackR = closed([[194, 212], [176, 174], [190, 144], [208, 152], [198, 178], [216, 206]]);
    var armBackL = closed([[254, 198], [282, 162], [298, 134], [314, 144], [296, 178], [268, 210]]);
    parts.push({
      id: 'arm-shankha',
      pivot: [204, 208],
      fill: SK.sk,
      d: armBackR,
      layers: [
        { clip: true, fill: SK.sh, d: closed([[190, 144], [218, 144], [218, 214], [196, 214]]) },
        { fill: GOLD.b, d: circle(198, 152, 8) }
      ]
    });
    if (M.weapons && M.weapons.shankha) {
      parts = parts.concat(M.weapons.place(M.weapons.shankha({ h: 52 }), { id: 'emblem-shankha', parent: 'arm-shankha', at: [192, 128], angle: -18, scale: 0.85 }));
    }

    parts.push({
      id: 'arm-chakra',
      pivot: [262, 204],
      fill: SK.sk,
      d: armBackL,
      layers: [
        { clip: true, fill: SK.hl, op: 0.55, d: closed([[254, 198], [298, 134], [306, 140], [264, 204]]) },
        { fill: GOLD.b, d: circle(304, 142, 8) }
      ]
    });
    if (M.weapons && M.weapons.chakra) {
      parts = parts.concat(M.weapons.place(M.weapons.chakra({ r: 24 }), { id: 'emblem-chakra', parent: 'arm-chakra', at: [316, 114], angle: 10, scale: 0.95 }));
    }

    // D. Reclining torso & Pitambara silk legs resting across coils
    var dhotiLegs = closed([
      [272, 260], [340, 250], [428, 256], [516, 278], [526, 304], [494, 326], [386, 326], [286, 316], [262, 290]
    ]);
    parts.push({
      id: 'pitambara',
      pivot: [360, 286],
      fill: PITA.b,
      d: dhotiLegs,
      layers: [
        { clip: true, fill: PITA.s, d: closed([[260, 298], [528, 298], [528, 336], [260, 336]]) },
        { clip: true, fill: PITA.h, op: 0.65, d: closed([[284, 260], [440, 256], [450, 272], [288, 276]]) },
        { clip: true, stroke: '#9E2A22', sw: 3.4, d: open([[502, 276], [508, 322]]) + ' ' + open([[278, 264], [292, 314]]) },
        { clip: true, stroke: PITA.s, sw: 1.4, op: 0.7, d: open([[318, 264], [344, 318]]) + ' ' + open([[372, 262], [398, 320]]) + ' ' + open([[432, 262], [454, 322]]) }
      ]
    });

    // Crossing feet with golden anklets & lotus soles
    parts.push({
      id: 'feet',
      pivot: [518, 298],
      fill: SK.sk,
      d: closed([[508, 282], [540, 276], [552, 288], [534, 306], [508, 304]]) + ' ' + closed([[514, 302], [546, 300], [556, 312], [538, 326], [512, 322]]),
      layers: [
        { fill: '#D98E7E', op: 0.7, d: ellipse(544, 287, 6, 8) + ' ' + ellipse(547, 311, 6, 8) },
        { stroke: GOLD.h, sw: 3, d: open([[512, 280], [514, 302]]) + ' ' + open([[515, 302], [515, 322]]) }
      ]
    });

    // Reclining broad torso curved gracefully up to the left elbow pillow
    var torsoD = closed([
      [172, 232], [202, 198], [244, 196], [286, 218], [326, 246], [336, 266], [318, 294], [268, 304], [212, 294], [176, 264]
    ]);
    parts.push({
      id: 'torso',
      pivot: [250, 250],
      fill: SK.sk,
      d: torsoD,
      layers: [
        { clip: true, fill: SK.sh, d: closed([[172, 256], [340, 266], [340, 312], [170, 312]]) },
        { clip: true, fill: SK.hl, op: 0.55, d: ellipse(240, 224, 34, 18, 12) },
        // Vaishnava yajnopavita, vaijayanti pearl garland, Kaustubha jewel
        { clip: true, stroke: '#F4ECDA', sw: 2.2, d: open([[206, 200], [248, 242], [292, 288]]) },
        { clip: true, stroke: '#F2CA78', sw: 2.6, d: open([[194, 212], [238, 250], [282, 266], [250, 222]]) },
        { fill: '#C8321F', d: ellipse(226, 228, 5, 6.5) },
        { stroke: GOLD.h, sw: 1.5, d: ellipse(226, 228, 5, 6.5) },
        { stroke: SK.rim, sw: 1.6, op: 0.72, d: open([[198, 202], [244, 198], [292, 224]]) }
      ]
    });

    // E. Resting lower-left arm cradling head & front-right arm resting along thigh holding Gada
    parts.push({
      id: 'arm-pillow',
      pivot: [192, 222],
      fill: SK.sk,
      d: closed([[194, 212], [156, 242], [136, 252], [148, 268], [184, 254], [202, 224]]) + ' ' + closed([[136, 252], [122, 224], [134, 194], [150, 198], [146, 232], [154, 254]]),
      layers: [{ fill: GOLD.b, d: circle(152, 256, 6.5) }]
    });
    parts.push({
      id: 'arm-gada',
      pivot: [272, 226],
      fill: SK.sk,
      d: closed([[260, 218], [306, 244], [352, 258], [356, 272], [300, 264], [252, 234]]),
      layers: [{ fill: GOLD.b, d: circle(278, 234, 6) + ' ' + circle(348, 264, 5.5) }]
    });
    if (M.weapons && M.weapons.gada) {
      parts = parts.concat(M.weapons.place(M.weapons.gada({ h: 86 }), { id: 'emblem-gada', parent: 'arm-gada', at: [392, 266], angle: 82, scale: 0.9 }));
    }

    // F. Head & towering gilded Kirita crown tilted slightly resting on hand
    var hx = 172, hy = 178;
    parts.push({
      id: 'head',
      parent: 'torso',
      pivot: [hx, hy + 24],
      fill: SK.sk,
      d: closed([[hx - 24, hy - 14], [hx, hy - 26], [hx + 24, hy - 14], [hx + 26, hy + 12], [hx + 16, hy + 28], [hx - 14, hy + 28], [hx - 26, hy + 12]]),
      layers: [
        { clip: true, fill: SK.sh, d: closed([[hx + 4, hy - 28], [hx + 30, hy - 28], [hx + 30, hy + 32], [hx + 2, hy + 32]]) },
        // Peaceful half-lidded yogic gaze (Yoganidra / Yoga-sutra stillness)
        { stroke: INK, sw: 1.8, d: open([[hx - 18, hy + 1], [hx - 9, hy + 5], [hx - 2, hy + 2]]) + ' ' + open([[hx + 4, hy + 2], [hx + 12, hy + 5], [hx + 20, hy + 1]]) },
        { stroke: '#F4ECDA', sw: 2.2, d: open([[hx - 4, hy - 18], [hx - 2, hy - 6], [hx + 2, hy - 6], [hx + 4, hy - 18]]) },
        { stroke: '#C8321F', sw: 1.6, d: open([[hx, hy - 16], [hx, hy - 7]]) },
        { stroke: INK, sw: 1.2, op: 0.7, d: open([[hx - 6, hy + 17], [hx, hy + 20], [hx + 7, hy + 17]]) },
        { fill: GOLD.b, d: circle(hx - 26, hy + 14, 5.2) + ' ' + circle(hx + 26, hy + 14, 5.2) }
      ]
    });
    var kr = kiritaCrown(hx - 2, hy - 18, hy - 86, 24, 15);
    parts.push({ id: 'kirita', parent: 'head', pivot: [hx, hy - 18], fill: GOLD.b, d: kr.d, layers: kr.lay });

    // Glowing navel origin anchor (from where the external stalk sprouts in s4!)
    parts.push({
      id: 'navel-bud',
      parent: 'torso',
      pivot: [306, 266],
      fill: '#E27A6E',
      d: closed([[296, 270], [306, 250, 1], [316, 270], [306, 276]]),
      layers: [{ fill: '#F7DB82', d: circle(306, 263, 4.5) }]
    });

    return {
      viewBox: [640, 440],
      parts: parts,
      headCentre: [hx, hy],
      navelAt: [306, 264],
      meta: {
        id: 'narayana-shesha',
        name: 'Garbhodakasayi Narayana on Ananta Shesha',
        tradition: 'indian',
        emblems: ['conch (shankha)', 'discus (chakra)', 'mace (gada)', 'navel lotus (padma)', 'five-hooded Ananta Shesha', 'pitambara', 'kirita']
      }
    };
  };

  // =========================================================================
  // 2. Chaturmukha Brahma seated in Padmasana on the Thousand-Petalled Lotus
  //    ViewBox 480 x 620 | Three visible frontal heads + rear crown finial,
  //    Akshamala (rosary), Kamandalu (pot), Palm-leaf Vedas, Lotus, Hamsa emblem
  // =========================================================================
  FIG['brahma-chaturmukha'] = function () {
    var parts = [];
    var cx = 240;
    var SK = { sk: '#DC9F5C', sh: '#B47435', hl: '#F2C58A', dp: '#7A471A', rim: '#FFF0B8' };
    var SAFFRON = { b: '#DE982F', s: '#AA6C16', h: '#F7C96B' };
    var LOTUS = { b: '#E28A7E', s: '#BC6157', h: '#F7BBAE' };
    var H = M.human && M.human.parts ? M.human.parts : null;

    // A. Lotus Seat + Hamsa (Swan) Emblem Crest
    var petalsBack = [], petalsFront = [];
    for (var i = -6; i <= 6; i++) {
      var px = cx + i * 22;
      petalsBack.push(closed([[px - 14, 494], [px - 10, 468], [px, 448, 1], [px + 10, 468], [px + 14, 494]]));
      petalsFront.push(closed([[px - 13, 492], [px - 9, 514], [px, 534, 1], [px + 9, 514], [px + 13, 492]]));
    }
    var plinth = closed([[cx - 138, 528, 1], [cx + 138, 528, 1], [cx + 128, 566, 1], [cx + 146, 566, 1], [cx + 146, 586, 1], [cx - 146, 586, 1], [cx - 146, 566, 1], [cx - 128, 566, 1]]);
    // Sacred Swan (Hamsa) silhouette in white-ivory & gold centered on plinth
    var hamsa = closed([
      [cx - 24, 558], [cx - 12, 548], [cx - 4, 540], [cx + 4, 534], [cx + 10, 538], [cx + 6, 544],
      [cx + 2, 552], [cx + 22, 550], [cx + 30, 546, 1], [cx + 18, 560], [cx - 18, 560]
    ]);
    parts.push({
      id: 'pedestal',
      pivot: [cx, 555],
      fill: '#AE8348',
      d: plinth,
      layers: [
        { clip: true, fill: '#865F2E', d: closed([[cx + 36, 524], [cx + 150, 524], [cx + 150, 592], [cx + 50, 592]]) },
        { fill: '#573B23', d: closed([[cx - 40, 532, 1], [cx + 40, 532, 1], [cx + 40, 564, 1], [cx - 40, 564, 1]]) },
        { fill: '#F7EFE0', d: hamsa },
        { fill: GOLD.b, d: closed([[cx + 8, 537], [cx + 14, 539], [cx + 9, 541]]) }
      ]
    });
    parts.push({
      id: 'lotus-seat',
      parent: 'pedestal',
      pivot: [cx, 492],
      fill: LOTUS.b,
      d: closed([[cx - 156, 488], [cx - 120, 464], [cx + 120, 464], [cx + 156, 488], [cx + 144, 528], [cx - 144, 528]]),
      layers: [
        { fill: LOTUS.h, d: petalsBack.join(' ') },
        { stroke: LOTUS.s, sw: 1.1, d: petalsBack.join(' ') },
        { fill: LOTUS.b, d: petalsFront.join(' ') },
        { stroke: LOTUS.s, sw: 1.1, d: petalsFront.join(' ') },
        { clip: true, fill: LOTUS.s, op: 0.42, d: closed([[cx + 42, 444], [cx + 165, 444], [cx + 165, 540], [cx + 58, 540]]) }
      ]
    });

    // B. Padmasana Crossed Legs in Saffron-Gold Silk Dhoti
    parts.push({
      id: 'pelvis',
      parent: 'pedestal',
      pivot: [cx, 452],
      fill: SAFFRON.b,
      d: symAt([[0, 398], [46, 395], [88, 405], [126, 428], [142, 456], [134, 476], [102, 486], [0, 484]], cx),
      layers: [
        { clip: true, fill: SAFFRON.s, d: closed([[cx + 38, 396], [cx + 148, 396], [cx + 148, 492], [cx + 56, 492]]) },
        { clip: true, stroke: '#9E2A22', sw: 3.6, d: open([[cx - 130, 456], [cx, 468], [cx + 130, 456]]) },
        { clip: true, stroke: SAFFRON.h, sw: 2, op: 0.75, d: open([[cx - 98, 412], [cx - 48, 444], [cx + 48, 444], [cx + 98, 412]]) },
        // Bare soles resting upward
        { fill: SK.sk, d: ellipse(cx - 88, 442, 22, 9, -18) + ' ' + ellipse(cx + 88, 448, 22, 9, 18) },
        { fill: '#D98E7E', op: 0.72, d: ellipse(cx - 88, 441, 16, 5.5, -18) + ' ' + ellipse(cx + 88, 447, 16, 5.5, 18) }
      ]
    });

    // C. Sculpted Golden Torso + Yajnopavita + Inner Chest Lotus ('heart-lotus' illuminated on ta-pa!)
    var torsoD = symAt([
      [0, 188], [22, 190], [48, 206], [84, 214], [94, 236], [82, 276],
      [62, 336], [56, 376], [62, 404], [0, 408]
    ], cx);
    parts.push({
      id: 'torso',
      parent: 'pelvis',
      pivot: [cx, 398],
      fill: SK.sk,
      d: torsoD,
      layers: [
        { clip: true, fill: SK.sh, d: closed([[cx + 28, 196], [cx + 100, 196], [cx + 100, 414], [cx + 34, 414], [cx + 44, 290]]) },
        { clip: true, fill: SK.hl, op: 0.58, d: ellipse(cx - 32, 250, 26, 22) },
        { clip: true, stroke: '#F4ECDA', sw: 2.8, d: open([[cx - 56, 208], [cx - 10, 272], [cx + 48, 366]]) },
        { clip: true, stroke: GOLD.h, sw: 2.6, d: open([[cx - 34, 206], [cx, 232], [cx + 34, 206]]) },
        { fill: GOLD.b, d: closed([[cx, 228, 1], [cx + 10, 240], [cx, 254, 1], [cx - 10, 240]]) },
        { fill: '#B8321F', d: circle(cx, 240, 3.6) },
        { clip: true, stroke: '#9E2A22', sw: 5, d: open([[cx - 60, 392], [cx, 400], [cx + 60, 392]]) },
        { clip: true, stroke: GOLD.h, sw: 1.5, d: open([[cx - 60, 392], [cx, 400], [cx + 60, 392]]) }
      ]
    });
    // Dedicated chest inner-light emblem (animated at s6 'ta-pa' epiphany!)
    parts.push({
      id: 'heart-lotus',
      parent: 'torso',
      pivot: [cx, 278],
      fill: '#FAD776',
      d: circle(cx, 278, 15),
      layers: [
        { fill: '#FFF4C8', d: closed([[cx, 254, 1], [cx + 8, 272], [cx + 18, 278, 1], [cx + 8, 286], [cx, 300, 1], [cx - 8, 286], [cx - 18, 278, 1], [cx - 8, 272]]) },
        { stroke: '#D97B29', sw: 1.4, d: circle(cx, 278, 11) }
      ]
    });

    // D. Upper Arms: Right raises Akshamala (rosary beads); Left holds Kamandalu (ascetic water pot)
    parts.push({
      id: 'arm2-r',
      parent: 'torso',
      behind: true,
      pivot: [cx - 76, 224],
      fill: SK.sk,
      d: closed([[cx - 72, 214], [cx - 122, 238], [cx - 140, 198], [cx - 134, 152], [cx - 118, 156], [cx - 118, 192], [cx - 104, 214], [cx - 68, 232]]),
      layers: [
        { fill: GOLD.b, d: ellipse(cx - 106, 224, 9, 5, 20) + ' ' + ellipse(cx - 125, 166, 8, 4.5, 4) },
        // Beaded golden-rudraksha Akshamala loop dangling cleanly from upper right hand
        { stroke: '#7A3E1D', sw: 2.8, d: ellipse(cx - 130, 128, 12, 22) },
        { fill: GOLD.h, d: [0, 1, 2, 3, 4, 5, 6, 7].map(function (idx) {
          var th = idx * Math.PI / 4;
          return circle(cx - 130 + 12 * Math.cos(th), 128 + 22 * Math.sin(th), 2.8);
        }).join(' ') }
      ]
    });

    parts.push({
      id: 'arm2-l',
      parent: 'torso',
      behind: true,
      pivot: [cx + 76, 224],
      fill: SK.sk,
      d: closed([[cx + 72, 214], [cx + 122, 238], [cx + 140, 198], [cx + 134, 152], [cx + 118, 156], [cx + 118, 192], [cx + 104, 214], [cx + 68, 232]]),
      layers: [
        { fill: SK.sh, op: 0.75, d: closed([[cx + 100, 200], [cx + 144, 150], [cx + 144, 240], [cx + 96, 240]]) },
        { fill: GOLD.b, d: ellipse(cx + 106, 224, 9, 5, -20) + ' ' + ellipse(cx + 125, 166, 8, 4.5, -4) }
      ]
    });
    // Bronze Kamandalu pot in upper left hand
    parts.push({
      id: 'emblem-kamandalu',
      parent: 'arm2-l',
      pivot: [cx + 128, 146],
      fill: '#B6773B',
      d: closed([
        [cx + 118, 140], [cx + 110, 126], [cx + 116, 114], [cx + 124, 108],
        [cx + 122, 98], [cx + 134, 98], [cx + 132, 108], [cx + 142, 116],
        [cx + 146, 128], [cx + 138, 142], [cx + 128, 146]
      ]),
      layers: [
        { clip: true, fill: '#F0BC7A', op: 0.65, d: ellipse(cx + 120, 125, 7, 11) },
        { stroke: '#5B3A1E', sw: 1.6, d: open([[cx + 124, 98], [cx + 128, 90], [cx + 136, 94]]) },
        { fill: GOLD.h, d: closed([[cx + 138, 120], [cx + 150, 106], [cx + 152, 110], [cx + 140, 126]]) }
      ]
    });

    // E. Lower Arms: Lower-right cradles tied Veda manuscripts (pustaka); Lower-left holds blooming lotus
    parts.push({
      id: 'arm-r',
      parent: 'torso',
      pivot: [cx - 76, 228],
      fill: SK.sk,
      d: closed([[cx - 86, 226], [cx - 108, 294], [cx - 102, 344], [cx - 64, 376], [cx - 52, 360], [cx - 82, 330], [cx - 88, 292], [cx - 68, 240]]),
      layers: [{ fill: GOLD.b, d: circle(cx - 86, 286, 6) + ' ' + circle(cx - 60, 364, 6) }]
    });
    parts.push({
      id: 'emblem-vedas',
      parent: 'arm-r',
      pivot: [cx - 56, 368],
      fill: '#EFE3C6',
      d: closed([[cx - 86, 356, 1], [cx - 26, 348, 1], [cx - 22, 374, 1], [cx - 82, 382, 1]]),
      layers: [
        { fill: '#8A2316', d: closed([[cx - 58, 351, 1], [cx - 48, 350, 1], [cx - 44, 378, 1], [cx - 54, 379, 1]]) },
        { stroke: '#6E5034', sw: 1.1, d: open([[cx - 82, 365], [cx - 24, 357]]) + ' ' + open([[cx - 80, 372], [cx - 23, 364]]) },
        { stroke: '#5B3A22', sw: 1.4, d: closed([[cx - 86, 356, 1], [cx - 26, 348, 1], [cx - 22, 374, 1], [cx - 82, 382, 1]]) }
      ]
    });

    parts.push({
      id: 'arm-l',
      parent: 'torso',
      pivot: [cx + 76, 228],
      fill: SK.sk,
      d: closed([[cx + 86, 226], [cx + 108, 294], [cx + 102, 344], [cx + 64, 376], [cx + 52, 360], [cx + 82, 330], [cx + 88, 292], [cx + 68, 240]]),
      layers: [{ fill: GOLD.b, d: circle(cx + 86, 286, 6) + ' ' + circle(cx + 60, 364, 6) }]
    });
    if (M.weapons && M.weapons.padma) {
      parts = parts.concat(M.weapons.place(M.weapons.padma({ h: 56 }), { id: 'emblem-padma', parent: 'arm-l', at: [cx + 54, 342], angle: 12, scale: 0.9 }));
    }

    // F. Three Visible Heads + Tall Jata-Makuta Crowns (Left, Right behind; Center front)
    function makeSideHead(id, dir) {
      var ox = cx + dir * 44, hy = 152;
      var kSide = kiritaCrown(ox, hy - 22, hy - 74, 19, 11);
      var pts = [
        [ox - dir * 20, hy - 24], [ox + dir * 16, hy - 20], [ox + dir * 24, hy - 2],
        [ox + dir * 28, hy + 6, 1], [ox + dir * 22, hy + 10], [ox + dir * 21, hy + 22],
        [ox + dir * 4, hy + 30], [ox - dir * 18, hy + 22]
      ];
      parts.push({
        id: id,
        parent: 'torso',
        behind: true,
        pivot: [cx + dir * 18, 174],
        fill: dir > 0 ? SK.sh : SK.sk,
        d: closed(pts),
        layers: [
          { fill: '#EDE4D3', d: closed([[ox + dir * 6, hy + 18], [ox + dir * 22, hy + 20], [ox + dir * 18, hy + 44], [ox + dir * 4, hy + 42]]) },
          { stroke: INK, sw: 1.6, d: open([[ox + dir * 8, hy - 2], [ox + dir * 16, hy - 4], [ox + dir * 21, hy - 1]]) },
          { fill: GOLD.b, d: kSide.d },
          { stroke: GOLD.s, sw: 1, d: kSide.d }
        ]
      });
    }
    makeSideHead('head-r', -1);
    makeSideHead('head-l', 1);

    // Center Head with meditative face, white-silver beard & vertical golden jata-makuta crown
    var chY = 148;
    parts.push({
      id: 'head-c',
      parent: 'torso',
      pivot: [cx, 182],
      fill: SK.sk,
      d: symAt([[0, 112], [22, 114], [32, 126], [34, 144], [30, 162], [18, 176], [0, 180]], cx),
      layers: [
        { clip: true, fill: SK.sh, d: closed([[cx + 10, 112], [cx + 38, 112], [cx + 38, 184], [cx + 8, 184], [cx + 16, 150]]) },
        // Peaceful half-lowered contemplative eyes
        { stroke: INK, sw: 1.9, d: open([[cx - 21, 141], [cx - 14, 144.5], [cx - 7, 141.5]]) + ' ' + open([[cx + 7, 141.5], [cx + 14, 144.5], [cx + 21, 141]]) },
        { stroke: '#2A1B12', sw: 2.1, d: open([[cx - 22, 134], [cx - 13, 131], [cx - 6, 134]]) + ' ' + open([[cx + 6, 134], [cx + 13, 131], [cx + 22, 134]]) },
        // Tilak on forehead
        { stroke: '#F7EFE0', sw: 1.8, d: open([[cx - 7, 126], [cx, 127], [cx + 7, 126]]) + ' ' + open([[cx - 6, 130], [cx, 131], [cx + 6, 130]]) },
        { fill: '#C8321F', d: circle(cx, 129, 2.2) },
        // Sculpted white-gold mustache & sage beard
        { fill: '#F1E8D8', d: closed([[cx - 18, 166], [cx - 8, 162], [cx, 165], [cx + 8, 162], [cx + 18, 166], [cx + 13, 194], [cx, 206, 1], [cx - 13, 194]]) },
        { stroke: '#BFB29B', sw: 1.1, d: open([[cx - 7, 170], [cx - 5, 192]]) + ' ' + open([[cx, 172], [cx, 198]]) + ' ' + open([[cx + 7, 170], [cx + 5, 192]]) },
        // Kundala earrings
        { fill: GOLD.b, d: circle(cx - 34, 154, 5.5) + ' ' + circle(cx + 34, 154, 5.5) }
      ]
    });
    var kCen = kiritaCrown(cx, 118, 52, 28, 17);
    parts.push({ id: 'crown-c', parent: 'head-c', pivot: [cx, 118], fill: GOLD.b, d: kCen.d, layers: kCen.lay });

    return {
      viewBox: [480, 620],
      parts: parts,
      headCentre: [cx, chY],
      meta: {
        id: 'brahma-chaturmukha',
        name: 'Four-Faced Brahma (Chaturmukha)',
        tradition: 'indian',
        emblems: ['four faces (three frontal + rear finial)', 'Vedas (pustaka)', 'rosary (akshamala)', 'water pot (kamandalu)', 'lotus throne & bud (padma)', 'hamsa swan']
      }
    };
  };

  // =========================================================================
  // 3. Deterministic Cosmic & Puranic Scenic Builders for Scenes s2..s8
  // =========================================================================
  function wavePath(W, y0, amp, crests, phase, H) {
    var pts = ['M-20 ' + f1(H + 20) + ' L-20 ' + f1(y0)];
    var N = 48;
    for (var i = 0; i <= N; i++) {
      var u = i / N, x = -20 + u * (W + 40);
      var y = y0 + Math.sin(u * crests * Math.PI * 2 + phase) * amp + Math.cos(u * crests * Math.PI * 4 - phase * 0.7) * (amp * 0.28);
      pts.push('L' + f1(x) + ' ' + f1(y));
    }
    pts.push('L' + f1(W + 20) + ' ' + f1(H + 20) + ' Z');
    return pts.join(' ');
  }

  function makeIndigoWaves(parent, W, H, opts) {
    var o = opts || {};
    var box = Studio.el('div', 'sc-waves-wrap', null, parent);
    box.style.cssText = 'position:absolute;inset:0;pointer-events:none;overflow:hidden;';
    var layers = [
      { y: o.yBack || H * 0.56, amp: 14, crests: 3.5, ph: 0.4, fill: '#2D486D', rim: '#7091B8', op: 0.85 },
      { y: o.yMid || H * 0.62, amp: 18, crests: 3.0, ph: 1.7, fill: '#1F3656', rim: '#A3BCD6', op: 0.94 },
      { y: o.yFore || H * 0.68, amp: 20, crests: 2.5, ph: 3.1, fill: '#152740', rim: '#E9C679', op: 1.0 }
    ];
    var waveEls = layers.map(function (L, idx) {
      var svg = Studio.svg('svg', { viewBox: '0 0 ' + W + ' ' + H, width: W, height: H, 'aria-hidden': 'true' }, box);
      svg.style.cssText = 'position:absolute;left:-6%;top:0;width:112%;height:100%;';
      Studio.svg('path', { d: wavePath(W, L.y, L.amp, L.crests, L.ph, H), fill: L.fill, opacity: L.op }, svg);
      Studio.svg('path', { d: wavePath(W, L.y, L.amp, L.crests, L.ph, L.y + 3.5), fill: L.rim, opacity: idx === 2 ? 0.48 : 0.28 }, svg);
      return svg;
    });
    return { el: box, layers: waveEls };
  }

  function makeGunaMandala(parent, size) {
    var cx = size / 2, cy = size / 2;
    var wrap = Studio.el('div', 'sc-mandala-wrap', null, parent);
    wrap.style.cssText = 'position:relative;width:' + size + 'px;height:' + size + 'px;';

    var makeRing = function (rOuter, rInner, color, stroke, dash, tag) {
      var g = Studio.el('div', 'sc-guna-item', null, wrap);
      g.style.cssText = 'position:absolute;inset:0;';
      var svg = Studio.svg('svg', { viewBox: '0 0 ' + size + ' ' + size, width: size, height: size, 'aria-hidden': 'true' }, g);
      var pathRing = circle(cx, cy, rOuter) + ' ' + circle(cx, cy, rInner);
      Studio.svg('path', { d: pathRing, fill: color, 'fill-rule': 'evenodd', opacity: 0.22 }, svg);
      Studio.svg('circle', { cx: cx, cy: cy, r: rOuter, fill: 'none', stroke: stroke, 'stroke-width': 3.2, 'stroke-dasharray': dash || 'none' }, svg);
      // Ornamental triangular yantra petals round rim
      var petals = 12;
      for (var k = 0; k < petals; k++) {
        var ang = (k / petals) * Math.PI * 2;
        var px = cx + Math.cos(ang) * (rOuter - 6), py = cy + Math.sin(ang) * (rOuter - 6);
        Studio.svg('circle', { cx: f1(px), cy: f1(py), r: 4.5, fill: stroke }, svg);
      }
      if (tag) {
        var tx = Studio.svg('text', {
          x: cx, y: cy - rOuter + 24, 'text-anchor': 'middle',
          fill: '#1E1B16', 'font-family': 'IBM Plex Mono, monospace', 'font-size': '14', 'font-weight': '700'
        }, svg);
        tx.textContent = tag;
      }
      return g;
    };

    var itemPradhana = makeRing(size * 0.46, size * 0.40, '#8A7E6E', '#5E5243', '10 6', 'PRADHANA');
    var itemSattva = makeRing(size * 0.37, size * 0.30, '#E9B44C', '#B87E16', null, 'SATTVA · CLARITY');
    var itemRajas = makeRing(size * 0.27, size * 0.20, '#C8462B', '#A32D17', null, 'RAJAS · MOTION');
    var itemTamas = makeRing(size * 0.17, size * 0.10, '#1E3A5F', '#142742', null, 'TAMAS · SHADOW');

    // Five Elemental pentad & Central Mahat Seed
    var coreEl = Studio.el('div', 'sc-guna-seed', null, wrap);
    coreEl.style.cssText = 'position:absolute;left:50%;top:50%;width:' + f1(size * 0.22) + 'px;height:' + f1(size * 0.22) + 'px;margin-left:-' + f1(size * 0.11) + 'px;margin-top:-' + f1(size * 0.11) + 'px;';
    var csvg = Studio.svg('svg', { viewBox: '0 0 120 120', width: '100%', height: '100%', 'aria-hidden': 'true' }, coreEl);
    var defs = Studio.svg('defs', null, csvg);
    var gr = Studio.svg('radialGradient', { id: 'seed-gold-grad', cx: '38%', cy: '32%', r: '68%' }, defs);
    Studio.svg('stop', { offset: '0%', 'stop-color': '#FFF7CC' }, gr);
    Studio.svg('stop', { offset: '48%', 'stop-color': '#F2B83C' }, gr);
    Studio.svg('stop', { offset: '100%', 'stop-color': '#B86E14' }, gr);
    Studio.svg('circle', { cx: 60, cy: 60, r: 44, fill: 'url(#seed-gold-grad)', stroke: '#7A480D', 'stroke-width': 2.5 }, csvg);
    var elmColors = ['#7D5A3C', '#2E5A88', '#C8462B', '#6FA898', '#E6BF63'];
    for (var e = 0; e < 5; e++) {
      var a = (e / 5) * Math.PI * 2 - Math.PI / 2;
      Studio.svg('circle', { cx: f1(60 + Math.cos(a) * 51), cy: f1(60 + Math.sin(a) * 51), r: 7.5, fill: elmColors[e], stroke: '#261911', 'stroke-width': 1.5 }, csvg);
    }

    return {
      el: wrap,
      items: [itemPradhana, itemSattva, itemRajas, itemTamas],
      seed: coreEl
    };
  }

  function makeLotusStalk(parent, W, H, opts) {
    var o = opts || {};
    var svg = Studio.svg('svg', { viewBox: '0 0 ' + W + ' ' + H, width: W, height: H, 'aria-hidden': 'true' }, parent);
    svg.style.cssText = 'position:absolute;inset:0;pointer-events:none;';
    var cx = W * 0.5;
    var y0 = o.yBottom || H * 0.68, y1 = o.yTop || H * 0.36;
    var stalkD = 'M' + f1(cx) + ' ' + f1(y0) +
      ' C' + f1(cx - 34) + ' ' + f1(y0 - (y0 - y1) * 0.32) + ', ' +
      f1(cx + 30) + ' ' + f1(y0 - (y0 - y1) * 0.68) + ', ' +
      f1(cx) + ' ' + f1(y1);
    var outerPath = Studio.svg('path', { d: stalkD, fill: 'none', stroke: '#1E5238', 'stroke-width': '16', 'stroke-linecap': 'round' }, svg);
    var innerPath = Studio.svg('path', { d: stalkD, fill: 'none', stroke: '#4C9162', 'stroke-width': '9', 'stroke-linecap': 'round' }, svg);
    var veinPath = Studio.svg('path', { d: stalkD, fill: 'none', stroke: '#9ED19B', 'stroke-width': '2.4', 'stroke-linecap': 'round' }, svg);

    // Radiant lotus corolla at apex y1
    var corolla = Studio.svg('g', { id: 'stalk-corolla' }, svg);
    var outerPetals = [];
    for (var i = -4; i <= 4; i++) {
      var angle = i * 16;
      var rad = angle * Math.PI / 180;
      var px = cx + Math.sin(rad) * 42, py = y1 - 8 + Math.abs(i) * 4;
      outerPetals.push(closed([
        [cx + i * 7, y1 + 12],
        [px - 18, py - 8],
        [px + i * 3, py - 44, 1],
        [px + 18, py - 8]
      ]));
    }
    Studio.svg('path', { d: outerPetals.join(' '), fill: '#E28A7E', stroke: '#8F3C34', 'stroke-width': '1.6' }, corolla);
    Studio.svg('path', { d: ellipse(cx, y1 - 12, 46, 16), fill: '#F7DB82', stroke: '#9C6D1E', 'stroke-width': '1.4' }, corolla);
    Studio.svg('circle', { cx: cx, cy: y1 - 14, r: 22, fill: '#F4CBC2', opacity: 0.75 }, corolla);

    Studio.draw.prepare(outerPath);
    Studio.draw.prepare(innerPath);
    Studio.draw.prepare(veinPath);

    return { svg: svg, paths: [outerPath, innerPath, veinPath], corolla: corolla };
  }

  function makeCompassOverlay(parent, size) {
    var cx = size / 2, cy = size / 2, r = size * 0.43;
    var svg = Studio.svg('svg', { viewBox: '0 0 ' + size + ' ' + size, width: size, height: size, 'aria-hidden': 'true' }, parent);
    svg.style.cssText = 'position:relative;display:block;';
    Studio.svg('circle', { cx: cx, cy: cy, r: r, fill: 'none', stroke: '#9C6D1E', 'stroke-width': '1.8', 'stroke-dasharray': '8 6', opacity: 0.65 }, svg);
    Studio.svg('circle', { cx: cx, cy: cy, r: r * 0.78, fill: 'none', stroke: '#2B4C7E', 'stroke-width': '1.2', opacity: 0.4 }, svg);

    var quarters = [
      { id: 'east', deg: 0, label: 'E' },
      { id: 'south', deg: 90, label: 'S' },
      { id: 'west', deg: 180, label: 'W' },
      { id: 'north', deg: 270, label: 'N' }
    ];
    var arcs = {};
    quarters.forEach(function (q) {
      var a0 = (q.deg - 28) * Math.PI / 180, a1 = (q.deg + 28) * Math.PI / 180;
      var x0 = cx + r * Math.cos(a0), y0 = cy + r * Math.sin(a0);
      var x1 = cx + r * Math.cos(a1), y1 = cy + r * Math.sin(a1);
      var dArc = 'M' + f1(x0) + ' ' + f1(y0) + ' A' + f1(r) + ' ' + f1(r) + ' 0 0 1 ' + f1(x1) + ' ' + f1(y1);
      var arc = Studio.svg('path', { d: dArc, fill: 'none', stroke: '#D9A13B', 'stroke-width': '7', 'stroke-linecap': 'round' }, svg);
      Studio.draw.prepare(arc);
      var am = q.deg * Math.PI / 180;
      var lx = cx + (r + 22) * Math.cos(am), ly = cy + (r + 22) * Math.sin(am) + 5;
      var tx = Studio.svg('text', { x: f1(lx), y: f1(ly), 'text-anchor': 'middle', fill: '#7A4E14', 'font-family': 'IBM Plex Mono, monospace', 'font-weight': '700', 'font-size': '18' }, svg);
      tx.textContent = q.label;
      arcs[q.id] = arc;
    });
    return { svg: svg, arcs: arcs };
  }

  function makeStemShaftChamber(parent, W, H) {
    var box = Studio.el('div', 'sc-stem-chamber', null, parent);
    box.style.cssText = 'position:relative;width:' + W + 'px;height:' + H + 'px;overflow:hidden;border-radius:calc(var(--u)*1.4);border:2px solid rgba(156,109,30,0.4);background:linear-gradient(180deg, #1A2F2C 0%, #101C26 100%);';
    // Three ribbed internal stalk bands sliding vertically with parallax
    var ribGroup = Studio.el('div', 'sc-stem-ribs', null, box);
    ribGroup.style.cssText = 'position:absolute;left:0;right:0;top:-50%;height:260%;';
    var svg = Studio.svg('svg', { viewBox: '0 0 ' + W + ' ' + f1(H * 2.6), width: '100%', height: '100%', 'aria-hidden': 'true' }, ribGroup);
    Studio.svg('rect', { x: W * 0.14, y: 0, width: W * 0.72, height: H * 2.6, fill: '#203E36' }, svg);
    for (var y = 30; y < H * 2.6; y += 76) {
      Studio.svg('path', {
        d: 'M' + f1(W * 0.14) + ' ' + y + ' Q' + f1(W * 0.5) + ' ' + (y + 22) + ' ' + f1(W * 0.86) + ' ' + y,
        fill: 'none', stroke: '#4A7C60', 'stroke-width': '3', opacity: 0.65
      }, svg);
      Studio.svg('circle', { cx: f1(W * (0.28 + ((y / 76) % 3) * 0.22)), cy: y + 18, r: 5, fill: '#79AD8D', opacity: 0.4 }, svg);
    }
    // Descending golden light bead representing Brahma plunging inside the stem
    var explorer = Studio.svg('svg', { viewBox: '0 0 80 80', width: '56', height: '56', 'aria-hidden': 'true' }, box);
    explorer.style.cssText = 'position:absolute;left:50%;top:18%;margin-left:-28px;';
    Studio.svg('circle', { cx: 40, cy: 40, r: 22, fill: '#F7DB82', opacity: 0.35 }, explorer);
    Studio.svg('circle', { cx: 40, cy: 40, r: 11, fill: '#F2B83C', stroke: '#FFF7D6', 'stroke-width': '2' }, explorer);
    return { el: box, ribs: ribGroup, orb: explorer };
  }

  function makeThreeWorldsCosmos(parent, W, H) {
    var box = Studio.el('div', 'sc-three-worlds', null, parent);
    box.style.cssText = 'position:relative;width:' + W + 'px;height:' + H + 'px;';
    var svg = Studio.svg('svg', { viewBox: '0 0 ' + W + ' ' + H, width: W, height: H, 'aria-hidden': 'true' }, box);

    var tiers = [
      { id: 'svar', y: H * 0.24, w: W * 0.76, orbs: 4, fill: '#F5CD6A', stroke: '#9C6D1E', label: 'SVAR · HEAVENS' },
      { id: 'bhuvar', y: H * 0.56, w: W * 0.86, orbs: 5, fill: '#E8A87C', stroke: '#8F3C34', label: 'BHUVAR · SKY' },
      { id: 'bhu', y: H * 0.88, w: W * 0.96, orbs: 5, fill: '#93B88C', stroke: '#2D5939', label: 'BHU · EARTH' }
    ];
    var tierEls = tiers.map(function (t) {
      var g = Studio.svg('g', { id: 'world-tier-' + t.id }, svg);
      var x0 = (W - t.w) / 2, r = t.w / 2, ry = H * 0.23;
      Studio.svg('path', {
        d: 'M' + f1(x0) + ' ' + f1(t.y) + ' A' + f1(r) + ' ' + f1(ry) + ' 0 0 1 ' + f1(x0 + t.w) + ' ' + f1(t.y) + ' Z',
        fill: t.fill, stroke: t.stroke, 'stroke-width': '2.2', opacity: 0.95
      }, g);
      // 4 + 5 + 5 = 14 living realms along upper crest
      for (var k = 0; k < t.orbs; k++) {
        var frac = (k + 0.5) / t.orbs - 0.5;
        var ox = W / 2 + frac * t.w * 0.78;
        var oy = t.y - ry * Math.sqrt(Math.max(0.08, 1 - Math.pow(frac * 1.55, 2))) + 2;
        Studio.svg('circle', { cx: f1(ox), cy: f1(oy), r: 5.0, fill: '#FFF7E0', stroke: t.stroke, 'stroke-width': '1.2' }, g);
      }
      var tx = Studio.svg('text', {
        x: f1(W / 2), y: f1(t.y - ry * 0.24), 'text-anchor': 'middle',
        fill: '#1E1B16', 'font-family': 'IBM Plex Mono, monospace', 'font-weight': '700', 'font-size': '19'
      }, g);
      tx.textContent = t.label;
      return g;
    });
    return { el: box, tiers: tierEls };
  }

  Studio.CreationArt = {
    makeIndigoWaves: makeIndigoWaves,
    makeGunaMandala: makeGunaMandala,
    makeLotusStalk: makeLotusStalk,
    makeCompassOverlay: makeCompassOverlay,
    makeStemShaftChamber: makeStemShaftChamber,
    makeThreeWorldsCosmos: makeThreeWorldsCosmos
  };
})(typeof window !== 'undefined' ? window : this);
