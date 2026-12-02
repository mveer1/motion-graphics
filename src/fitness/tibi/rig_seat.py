"""Deep-flexion seat: a pose-driven shape key for the side-view buttock (Motion Lab, 2026-11-29), applied in place on import.

Why. The side pelvis is one rigid piece: the shorts' rear bulge, the gluteal muscle plane and the flat hem are drawn in the
pelvis frame, and the pelvis frame turns with the trunk. In a squat the trunk leans forward 40-55 degrees, which carries
that rear bulge UP the back (above the hip) and leaves the hem as a flat, squared-off corner under it. Seen from the side
the rear contour was a vertical edge with a hard corner: a box, with no buttock behind and below the hip, and no gluteal
fold between the buttock and the back of the thigh (review of lifting-faster-runner, 2026-11-28).

What. In life the gluteal mass is carried by the femur as the hip flexes: it slides down behind the hip and sits in the
corner between the trunk and the thigh, round, with a crease where it meets the hamstring. So the deep shape is authored
in two frames. `pelvis_deep` keeps the trunk and trims the rear-lower corner that the lean would carry up. `thigh_deep`
adds a rounded seat pad in the THIGH frame (above the thigh's top edge, which lands behind and below the hip once the thigh
is flexed) and pulls the shorts-leg's rear edge in so a notch (the gluteal fold) stays open between the two.

Both are full art variants of the same segments (pieces: base, mus, lines, cloth, hem), so they share the activation planes
(`glute` lights the new plane too) and export like any other segment key. The weight that blends them in is a pure function
of hip flexion, `DEEP_SEAT` below, exported to the runtime so build2.py (static art) and sculpt.js (animated art) agree.

Authored for the near leg of the side view; the far leg uses the same art, dimmed like the rest of the far limb.
"""
import rig as M
import rig_f as F
from rig import blob

# hip flexion (degrees between the pelvis axis and the thigh axis): 0 standing, ~54 a quarter squat, ~100 parallel, 126+ deep.
# weight = smoothstep(on, full, flexion): flat art below `on`, deep art from `full`.
DEEP_SEAT = dict(on=62.0, full=100.0)


def weight(flexion):
    """0..1 share of the deep-seat art at a hip flexion in degrees (same rule as sculpt.js deepSeatWeight)."""
    x = (abs(flexion) - DEEP_SEAT['on']) / (DEEP_SEAT['full'] - DEEP_SEAT['on'])
    x = 0.0 if x < 0 else (1.0 if x > 1 else x)
    return x * x * (3 - 2 * x)


def opacities(flexion):
    """(flat, deep) art opacities. The deep art fades IN over the first half of the weight while the flat art stays opaque, and the
    flat art fades OUT over the second half: the middle of the move shows the union of the two shapes, never a see-through ghost."""
    w = weight(flexion)
    deep = min(1.0, w * 2)
    flat = 1.0 - max(0.0, w * 2 - 1)
    return flat, deep


# ------------------------------------------------------------------ male
# pelvis frame (pivot (0, 330), hip joint (0, 388)): the rear edge stops at the sacrum and tucks forward under the cheek instead
# of dropping to a flat hem; the front (hip flexor, crotch) is untouched.
_PEL_SHORTS_M = [(-52, 326), (-57, 341), (-58, 356), (-50, 368), (-36, 380), (-18, 396), (8, 408), (28, 408), (42, 398),
                 (47, 372), (47, 346), (48, 326), (0, 327)]
# thigh frame (pivot = hip (0, 388); the thigh hangs along +y at rest): the seat pad sits above the thigh's top edge (y < 376).
_SEAT_M = [(23, 355), (13, 336), (-6, 328), (-28, 335), (-42, 348), (-48, 369), (-41, 382), (-14, 388), (19, 380)]
# the shorts-leg without the squared rear corner: the fold is the notch between this edge and the pad's underside
_SLEG_M = [(-14, 404), (-32, 420), (-45, 438), (-44, 446), (-20, 450), (8, 450), (34, 447), (38, 430), (36, 404), (28, 384), (8, 374), (-4, 386)]

def _deep(sd, shorts, seat, sleg):
    p, t = sd['pelvis'], sd['thigh']
    cloth_p = [(nm, shorts if nm == 'shorts' else pts, sk) for nm, pts, sk in p['cloth']]
    mus_p = [(nm, pts) for nm, pts in p['mus'] if nm != 'glute']      # the cheek layer carries the glute plane in the deep pose
    sd['pelvis_deep'] = dict(p, cloth=cloth_p, mus=mus_p)
    sd['thigh_deep'] = dict(t, cloth=[(nm, sleg if nm == 'shortsleg' else pts, sk) for nm, pts, sk in t['cloth']])
    # the seat itself: a thigh-frame layer painted AFTER the pelvis, so the cheek lies over the trunk's shorts like one garment.
    # Its base is a zero-area sliver (the generator needs one; nothing is painted), and its glute plane takes the activation colour.
    cx, cy = sum(q[0] for q in seat) / len(seat), sum(q[1] for q in seat) / len(seat)
    glute = [(cx + (q[0] - cx) * .84, cy + (q[1] - cy) * .84) for q in seat]      # the muscle plane: the cheek, inset a little
    sd['thigh_seat'] = dict(piv=t['piv'], base=([(0, 388), (1, 388), (2, 388)], set()), mus=[('glute', glute)], lines=[],
                            cloth=[('cheek', seat, set())], sh=[], bones=[], bone_lines=[])


_deep(M.SIDE, _PEL_SHORTS_M, _SEAT_M, _SLEG_M)

# ------------------------------------------------------------------ female
# her thigh is the male thigh morphed the same way the standard female thigh is (x about the limb axis, 0.92), so the seat pad
# and the shorts-leg follow; her pelvis is hand-authored (waist 94, shorts 151 wide), so her trimmed shorts are too.
_PEL_SHORTS_F = [(-52, 328), (-60, 342), (-66, 356), (-66, 370), (-58, 382), (-44, 392), (-24, 400), (8, 404), (28, 401), (41, 390),
                 (46, 368), (45, 346), (44, 326), (0, 327)]
F.SIDE_F['pelvis_deep'] = dict(F.SIDE_F['pelvis'],
    cloth=[(nm, _PEL_SHORTS_F if nm == 'shorts' else pts, sk) for nm, pts, sk in F.SIDE_F['pelvis']['cloth']],
    mus=[(nm, pts) for nm, pts in F.SIDE_F['pelvis']['mus'] if nm != 'glute'])
F.SIDE_F['thigh_deep'] = F.morph(M.SIDE['thigh_deep'], F.ax(0, .92))
F.SIDE_F['thigh_seat'] = F.morph(M.SIDE['thigh_seat'], F.ax(0, .92))
