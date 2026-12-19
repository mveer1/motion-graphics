/*
 * Project-local 3D Tibi chest rigs for chest-training-guide (src/chest-rigs.js).
 * Uses ONLY the canonical Three.js Tibi rig & anatomy system (tibi3d.js, anatomy3d.js, exercises3d.js).
 * Zero 2D Tibi; all poses & props are pure deterministic functions of time (seek-safe).
 *
 * Kinematics are CONCEPTUAL (authored key poses), never motion capture. Label them "illustrative".
 */
(function (global) {
  'use strict';
  var Studio = global.Studio || (global.Studio = {});
  var F = Studio.kit && Studio.kit.fitness, T3 = F && F.t3d, THREE = global.THREE;
  if (!T3 || !THREE) throw new Error('chest-rigs.js requires tibi3d.js, anatomy3d.js, and three.min.js');

  var D2R = Math.PI / 180;
  var CR = global.ChestRigs = {};

  function pref(p, o) { if (!p) return o; var r = {}; for (var k in o) r[p + k] = o[k]; return r; }
  function merge() { var r = {}; for (var i = 0; i < arguments.length; i++) for (var k in arguments[i]) r[k] = arguments[i][k]; return r; }
  function lerp(a, b, s) { return a + (b - a) * s; }
  function smooth(x) { x = Math.max(0, Math.min(1, x)); return x * x * (3 - 2 * x); }
  function norm3(v) { var l = Math.hypot(v[0], v[1], v[2]) || 1; return [v[0] / l, v[1] / l, v[2] / l]; }
  function slerp3(a, b, s) {
    var d = Math.max(-1, Math.min(1, a[0] * b[0] + a[1] * b[1] + a[2] * b[2])), th = Math.acos(d), sn = Math.sin(th) || 1;
    var wa = Math.sin((1 - s) * th) / sn, wb = Math.sin(s * th) / sn;
    return [wa * a[0] + wb * b[0], wa * a[1] + wb * b[1], wa * a[2] + wb * b[2]];
  }
  function box(w, h, d, col) {
    return new THREE.Mesh(new THREE.BoxGeometry(w, h, d), new THREE.MeshLambertMaterial({ color: col }));
  }
  function rod(r, len, col) {
    return new THREE.Mesh(new THREE.CylinderGeometry(r, r, len, 14), new THREE.MeshLambertMaterial({ color: col }));
  }

  /**
   * Build an adjustable incline dumbbell/Smith bench at (x0, z0) whose backrest pivots smoothly around
   * the seat hinge (hingeX, seatTop) from 0 deg (flat) to 60 deg (steep incline).
   * Optional o.smith = true adds vertical Smith-machine upright pillars & guide rails at lockX.
   */
  function buildAdjustableBench(stage, fig, o) {
    o = o || {};
    var C = T3.colors, seatTop = o.seatTop || 175, hingeX = o.hingeX || -28, z0 = o.z || 0;
    var g = new THREE.Group();
    g.position.set(0, 0, z0);

    // Seat pad (from hingeX + 6 to hingeX + 148)
    var seatLen = 142, seatW = 135, th = 34;
    var seatPad = box(seatLen, th, seatW, C.pad);
    seatPad.position.set(hingeX + 6 + seatLen / 2, seatTop - th / 2, 0);
    g.add(seatPad);
    var seatCap = box(seatLen - 12, 6, seatW - 14, C.padTop);
    seatCap.position.set(hingeX + 6 + seatLen / 2, seatTop - 2, 0);
    g.add(seatCap);

    // Base frame & feet on floor y = 0
    var spineBeam = box(420, 14, 24, C.steelShade);
    spineBeam.position.set(hingeX - 110, 7, 0);
    g.add(spineBeam);
    var frontFoot = box(18, 10, seatW + 44, C.steelShade);
    frontFoot.position.set(hingeX + seatLen - 28, 5, 0);
    g.add(frontFoot);
    var frontPost = box(22, seatTop - th - 10, 22, C.steelShade);
    frontPost.position.set(hingeX + seatLen - 28, (seatTop - th) / 2, 0);
    g.add(frontPost);
    var rearFoot = box(18, 10, seatW + 44, C.steelShade);
    rearFoot.position.set(hingeX - 310, 5, 0);
    g.add(rearFoot);
    var hingePost = box(26, seatTop - th - 10, 26, C.steelShade);
    hingePost.position.set(hingeX + 12, (seatTop - th) / 2, 0);
    g.add(hingePost);

    // Pivoting backrest: top surface sits at local y = 0 along -x from hinge (len 316 ends below occipital hair)
    var backPivot = new THREE.Group();
    backPivot.position.set(hingeX, seatTop, 0);
    var backLen = o.backLen !== undefined ? o.backLen : 316;
    var backPad = box(backLen, th, seatW, C.pad);
    backPad.position.set(-backLen / 2, -th / 2, 0);
    backPivot.add(backPad);
    var backCap = box(backLen - 14, 6, seatW - 14, C.padTop);
    backCap.position.set(-backLen / 2, -2, 0);
    backPivot.add(backCap);
    // Support strut under backrest
    var strut = box(backLen * 0.65, 12, 16, C.steel);
    strut.position.set(-backLen * 0.42, -th - 6, 0);
    backPivot.add(strut);
    g.add(backPivot);

    // Telescoping rear support brace (moves cleanly in setAngle)
    var brace = rod(7, 1, C.steel);
    g.add(brace);

    // Optional Smith-machine frame & guide rods (fixed world plane at railX, right above upper chest at 44 deg)
    var railDefault = -113;
    var smithBar = null, smithSleeves = [];
    if (o.smith) {
      var railX = o.railX !== undefined ? o.railX : railDefault;
      var frameW = 390, frameH = 685;
      [-1, 1].forEach(function (sg) {
        var zSide = sg * frameW;
        var post = box(22, frameH, 22, C.steelShade);
        post.position.set(railX - 18, frameH / 2, zSide);
        g.add(post);
        var guide = rod(5.5, frameH - 30, C.steel);
        guide.position.set(railX, frameH / 2, zSide * 0.92);
        g.add(guide);
        var footS = box(160, 12, 28, C.steelShade);
        footS.position.set(railX - 18, 6, zSide);
        g.add(footS);
        var slv = rod(13, 38, C.steelShade);
        slv.position.set(railX, 420, zSide * 0.92);
        g.add(slv);
        smithSleeves.push({ mesh: slv, z: zSide * 0.92 });
      });
      var topBeam = box(24, 24, frameW * 2 + 24, C.steelShade);
      topBeam.position.set(railX - 18, frameH - 12, 0);
      g.add(topBeam);
      smithBar = T3.equipment.barbell({ half: frameW + 25, plate: 76, plates: 2 });
      stage.world.add(smithBar);
      fig.props.push(smithBar);
    }

    stage.world.add(g);
    fig.props.push(g);
    if (T3.restsOn) T3.restsOn(fig, backPivot);

    function setAngle(deg) {
      var rad = deg * D2R;
      backPivot.rotation.z = -rad;
      // Connect spineBeam at (hingeX - 240, 12) to backrest underside at dist 220 along -x
      var ax = hingeX - 240, ay = 12;
      var bx = hingeX - 220 * Math.cos(rad) + (th + 10) * Math.sin(rad);
      var by = seatTop + 220 * Math.sin(rad) - (th + 10) * Math.cos(rad);
      var dx = bx - ax, dy = by - ay, L = Math.hypot(dx, dy) || 1;
      brace.position.set((ax + bx) / 2, (ay + by) / 2, 0);
      brace.scale.set(1, L, 1);
      brace.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), new THREE.Vector3(dx / L, dy / L, 0));
    }
    setAngle(o.initialAngle || 0);
    return { group: g, backPivot: backPivot, setAngle: setAngle, smithBar: smithBar, smithSleeves: smithSleeves, railX: o.railX !== undefined ? o.railX : railDefault };
  }

  /**
   * 3D Incline Dumbbell Press / Angle Sweep (0 -> 30 -> 60 deg).
   * cfg: { figId, gender, z, initialAngle, reps, at, period, smith }
   */
  CR.inclineBench = function (stage, m, o) {
    o = o || {};
    var fig = stage.tibi({ gender: o.gender || 'm', id: o.figId });
    var p = fig.id ? fig.id + '.' : '';
    var z0 = o.z || 0, seatTop = 175, hingeX = -28;
    var bench = buildAdjustableBench(stage, fig, {
      seatTop: seatTop, hingeX: hingeX, z: z0,
      initialAngle: o.initialAngle || 30, smith: !!o.smith, railX: -113
    });
    if (!o.smith) {
      var dbs = [T3.equipment.dumbbell(0.95), T3.equipment.dumbbell(0.95)];
      fig.hold('L', dbs[0]); fig.hold('R', dbs[1]);
    }
    fig.roles({ pec: 3, triceps: 3, 'delt-front': 2, biceps: 1, serratus: 1 });

    // Solve rest offset once for a given backrest angle (deg) so hips sit on seat and back sits flush on pad
    function torsoAt(deg) {
      var th = Math.max(0, Math.min(68, deg)), rad = th * D2R;
      var k = th / 60;
      var pitch = -(90 - th);
      var lean = -lerp(20, 8, k);
      var neckF = lerp(12, -8, k);
      var headF = lerp(4, -2, k);
      // Hips tuck into hinge pocket as backrest rises so lumbar stays flush on backrest pad
      var hx = hingeX + 18 + 6 * Math.sin(rad);
      var hy = seatTop + 44 + 4 * Math.sin(rad);
      return {
        x: hx, y: hy, z: z0,
        pitch: pitch, yaw: 90, roll: 0, lean: lean, neckF: neckF, headF: headF,
        fxL: hx + 150, fzL: z0 - 62, fyawL: 90,
        fxR: hx + 150, fzR: z0 + 62, fyawR: 90,
        kfL: 14, kfR: 14, ikL: 1, ikR: 1, gazL: 1, gazR: 1, wrL: 0, wrR: 0
      };
    }

    // Arm press pose at backrest angle deg and rep progress s (0=bottom, 1=lockout)
    function pose(deg, s) {
      var base = torsoAt(deg), th = Math.max(0, Math.min(68, deg));
      var rad = th * D2R;
      if (o.smith) {
        // Vertical Smith guide plane at fixed world railX = -113 (right above upper chest at 44 deg; y sweeps 42 -> 204)
        var sy = lerp(42, 204, s);
        ['L', 'R'].forEach(function (sd) {
          var sg = sd === 'L' ? -1 : 1;
          base['hx' + sd] = 72;
          base['hy' + sd] = sy;
          base['hz' + sd] = sg * lerp(108, 92, s);
          base['px' + sd] = 0.25;
          base['py' + sd] = lerp(-0.18, 0.85, s);
          base['pz' + sd] = sg * 0.72;
        });
      } else {
        // Dumbbells: bottom elbows 45 deg from torso, top converges cleanly overhead
        var uB = norm3([0.56 * Math.cos(rad) + 0.14, -0.22 + 0.26 * Math.sin(rad), 0.74]);
        var uT = norm3([0.12 * Math.cos(rad), 0.985, 0.14]);
        var u = slerp3(uB, uT, s);
        var faLen = 100;
        ['L', 'R'].forEach(function (sd) {
          var sg = sd === 'L' ? -1 : 1; // lifter's left is world -z
          base['hx' + sd] = 130 * u[0];
          base['hy' + sd] = 130 * u[1] + faLen;
          base['hz' + sd] = sg * 130 * u[2];
          base['px' + sd] = u[0];
          base['py' + sd] = u[1];
          base['pz' + sd] = sg * u[2];
        });
      }
      // Smoothly weight muscle activation by bench angle + press effort (0..1)
      var effort = 0.25 + 0.75 * (1 - 0.55 * s);
      var steep = smooth((th - 30) / 30); // 0 at <=30 deg, 1 at 60 deg
      base['act.pec'] = effort * lerp(1.0, 0.42, steep);
      base['act.delt-front'] = effort * lerp(0.50, 1.0, steep);
      base['act.triceps'] = effort * 0.75;
      base['act.biceps'] = o.smith ? 0.15 : effort * 0.35;
      base['act.serratus'] = effort * 0.45;
      base['ang'] = deg;
      return pref(p, base);
    }

    m.base(pose(o.initialAngle || 30, 1));
    return {
      fig: fig,
      bench: bench,
      pose: pose,
      updateBar: function () {
        if (!bench.smithBar) return;
        var L = fig.point('handL', 0, -24, 4), R = fig.point('handR', 0, -24, 4);
        var mid = L.clone().add(R).multiplyScalar(0.5);
        var dir = R.clone().sub(L).normalize();
        bench.smithBar.position.set(bench.railX, mid.y, mid.z);
        bench.smithBar.quaternion.setFromUnitVectors(new THREE.Vector3(1, 0, 0), dir);
        bench.smithBar.updateMatrixWorld(true);
        (bench.smithSleeves || []).forEach(function (slv) {
          slv.mesh.position.set(bench.railX, mid.y, slv.z);
          slv.mesh.updateMatrixWorld(true);
        });
      },
      sync: function (v) {
        var deg = v[p + 'ang'];
        if (deg !== undefined) bench.setAngle(deg);
        if (bench.smithBar) this.updateBar();
      }
    };
  };

  /**
   * 3D Supine Dumbbell Fly on flat bench (palms facing in: gax=1, soft fixed elbow bend ~148 deg).
   * Pure function of s in [0, 1]: 0 = stretched bottom, 1 = barrel-hugging top.
   */
  CR.dumbbellFly = function (stage, m, o) {
    o = o || {};
    var fig = stage.tibi({ gender: o.gender || 'f', id: o.figId });
    var p = fig.id ? fig.id + '.' : '', z0 = o.z || 0, benchTop = 175;
    var bench = T3.equipment.bench({ x: -190, z: z0, y: benchTop, w: 135, l: 560, yaw: 90 });
    stage.world.add(bench); fig.props.push(bench);
    if (T3.restsOn) T3.restsOn(fig, bench);
    var dbs = [T3.equipment.dumbbell(0.95), T3.equipment.dumbbell(0.95)];
    fig.hold('L', dbs[0]); fig.hold('R', dbs[1]);
    fig.roles({ pec: 3, 'delt-front': 2, biceps: 2, serratus: 1 });

    // Lying flat pose (matches X3.press arch & planted feet)
    var lie = {
      x: 0, y: benchTop + 47, z: z0, pitch: -90, yaw: 90, lean: -22, neckF: 12, headF: 0,
      fxL: 150, fzL: z0 - 62, fyawL: 90, fxR: 150, fzR: z0 + 62, fyawR: 90,
      kfL: 14, kfR: 14, ikL: 1, ikR: 1, gaxL: 1, gaxR: 1, wrL: 0, wrR: 0
    };
    // Run solveArch if bench is at z=0 or reuse clean flat-arch calibration
    if (z0 === 0 && T3.solveArch) {
      var armTopTmp = { hxL: 18, hyL: 224, hzL: -34, pxL: 0.2, pyL: 0.1, pzL: -0.95, hxR: 18, hyR: 224, hzR: 34, pxR: 0.2, pyR: 0.1, pzR: 0.95 };
      var solved = T3.solveArch(fig, p, merge(lie, armTopTmp), benchTop, 20);
      lie = merge(lie, solved);
    } else {
      lie.pitch = -86; lie.y = benchTop + 45; lie.neckF = 18;
    }

    // Soft fixed elbow reach: R = 230 (elbow ~148 deg included) sweeping wide horizontal abduction -> adduction
    var R_REACH = 230;
    var wB = norm3([0.14, 0.08, 0.986]), wT = norm3([0.08, 0.988, 0.13]);
    function pose(s) {
      var u = slerp3(wB, wT, s), r = merge({}, lie);
      ['L', 'R'].forEach(function (sd) {
        var sg = sd === 'L' ? -1 : 1; // lifter's left is -z
        r['hx' + sd] = R_REACH * u[0];
        r['hy' + sd] = R_REACH * u[1];
        r['hz' + sd] = sg * R_REACH * u[2];
        // Pole slightly downward & outward so soft elbow bends cleanly away from camera
        r['px' + sd] = 0.28;
        r['py' + sd] = lerp(-0.55, 0.12, s);
        r['pz' + sd] = sg * 0.80;
      });
      // Peak pec stretch tension is highest in the bottom stretched half (Solstad 2020 / Dell'Avanzi 2026)
      var stretchLoad = 0.45 + 0.55 * (1 - 0.65 * s);
      r['act.pec'] = stretchLoad;
      r['act.delt-front'] = stretchLoad * 0.55;
      r['act.biceps'] = stretchLoad * 0.62;
      r['act.serratus'] = stretchLoad * 0.35;
      return pref(p, r);
    }

    m.base(pose(1));
    return { fig: fig, pose: pose };
  };

  /**
   * 3D Standing Chest Anatomy Cutaway: cut.chest + hi.pec + horizontal abduction/adduction sweep.
   */
  CR.cutawayPec = function (stage, m, o) {
    o = o || {};
    var fig = stage.tibi({ gender: o.gender || 'm', id: o.figId });
    var p = fig.id ? fig.id + '.' : '', z0 = o.z || 0;
    fig.roles({ pec: 3, 'delt-front': 2, triceps: 2, serratus: 2 });
    var stance = {
      x: 0, y: 370, z: z0, yaw: o.yaw || 14, pitch: 0, lean: 0, neckF: 0, headF: 0,
      fxL: 46, fzL: z0, fyawL: 6, fxR: -46, fzR: z0, fyawR: -6, kfL: 5, kfR: 5,
      ikL: 0, ikR: 0
    };
    function pose(s) {
      // s in [0, 1]: 0 = arm out wide horizontally (pec stretched), 1 = arm adducted diagonally across upper abdomen/chest
      var pl = lerp(6, 78, s);
      var sh = lerp(84, 62, s);
      return pref(p, merge(stance, {
        shL: sh, plL: pl, elL: 16, rtL: lerp(-12, 16, s), wrL: 0,
        shR: 16, plR: 26, elR: 12, rtR: 0, wrR: 0
      }));
    }
    var base = merge(pose(0.25), pref(p, {
      'cut.chest': 0, 'hi.pec': 0,
      'act.pec': 0, 'act.delt-front': 0, 'act.triceps': 0, 'act.serratus': 0
    }));
    m.base(base);
    return { fig: fig, pose: pose };
  };

  /**
   * 3D Wide- vs Narrow-hand Push-up comparison (Cogley 2005: wide vs narrow hand base).
   * Runs cleanly at (x0, z0) with floor mat.
   */
  CR.pushupBase = function (stage, m, o) {
    o = o || {};
    var id = o.wide ? 'push-up' : 'push-up';
    // Reuse kit build with custom handOut if needed via T3.scene or direct build
    var sc = T3.scene(stage, id, {
      figId: o.figId, gender: o.gender || 'm', motion: m,
      x: o.x || 0, z: o.z || 0, at: o.at || 0, reps: o.reps || 3, period: o.period || 3.0
    });
    return sc;
  };

  /** Replicate stage.floor's warm radial grid and add subtle contact shadows at every station z. */
  CR.addStationFloors = function (stage, zList) {
    if (!stage || !stage.floor || !THREE) return;
    (zList || []).forEach(function (zv) {
      if (zv === 0) return;
      var fl = new THREE.Mesh(stage.floor.geometry, stage.floor.material);
      fl.rotation.x = -Math.PI / 2;
      fl.position.set(0, 0.2, zv);
      stage.scene.add(fl);
    });
    if (stage.blob) {
      [14400, 14820, 16800].forEach(function (zp) { stage.blob(360, 210, 0, zp, 0); });
    }
  };
})(typeof window !== 'undefined' ? window : globalThis);
