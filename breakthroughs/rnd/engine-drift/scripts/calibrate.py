#!/usr/bin/env python3
"""calibrate.py — bridge convention calibration (P2-A stage 1, protocol §5).

Runs BEFORE any verdict. Parses the exported GLB (pure stdlib), reads the BVH
file values, and calibrates the file -> glTF mapping per joint over the FULL
comparison window (all 640 frames — strictly stronger than the 4 protocol
calibration frames), then freezes the result into
reports/convention-calibration.json for the Rust reference reader.

Run: python3 scripts/calibrate.py <clip.bvh> <bridge_dir> <out_json> <frames>

Declared search space (frozen before the run):
  file joint rotation: R_j = composition of Rz(z)*Rx(x)*Ry(y) rotations of the
    file's BY-NAME channel values (Zrotation/Xrotation/Yrotation, degrees ->
    radians, f64), over the 6 extrinsic composition orders; no sign flips.
  per-joint mapping candidate: q_gltf(j) = G_j * q_file(j)   (left)
                          or: q_gltf(j) = q_file(j) * G_j   (right)
    with G_j a per-joint constant quaternion. A joint is CALIBRATABLE iff some
    (composition, side) gives a G_j constant across ALL comparison frames
    within ROT_TOL. Multiple winners: deterministic tie-break = smallest
    spread, then left before right, then lexicographic composition order.
  root translation: 48 signed permutations, scale 1.0, verified over all
    comparison frames.

Tolerances (protocol §5 amendment, declared before any verdict after the
measured f32 bone-local round-trip error of ~1.3e-3 was observed):
  rotation 1e-4 absolute per quaternion component;
  translation 1e-2 absolute file units.

Joints with no constant mapping are EXCLUDED from the certificate comparison
and their best spreads are recorded (measured negative, protocol §5).
"""
import itertools
import json
import math
import struct
import sys

ROT_TOL = 1e-4
TRANS_TOL = 1e-2


# ---------------------------------------------------------------- GLB reader
def load_glb(path):
    data = open(path, "rb").read()
    assert data[0:4] == b"glTF", "not a GLB"
    length = struct.unpack_from("<I", data, 8)[0]
    off = 12
    js = None
    bin_chunk = None
    while off + 8 <= length:
        clen, ctype = struct.unpack_from("<I4s", data, off)
        off += 8
        if ctype == b"JSON":
            js = json.loads(data[off:off + clen].decode("utf-8"))
        elif ctype == b"BIN\0":
            bin_chunk = data[off:off + clen]
        off += clen
    assert js is not None
    return js, bin_chunk or b""


def accessor_values(js, blob, acc_idx):
    acc = js["accessors"][acc_idx]
    assert acc["componentType"] == 5126, "only FLOAT accessors, got %r" % acc["componentType"]
    atype = acc["type"]
    ncomp = {"SCALAR": 1, "VEC2": 2, "VEC3": 3, "VEC4": 4, "MAT4": 16}[atype]
    count = acc["count"]
    bv = js["bufferViews"][acc["bufferView"]]
    base = bv.get("byteOffset", 0) + acc.get("byteOffset", 0)
    stride = bv.get("byteStride") or ncomp * 4
    out = []
    for i in range(count):
        o = base + i * stride
        out.append(list(struct.unpack_from("<%df" % ncomp, blob, o)))
    return out


# ---------------------------------------------------------------- BVH reader
# (characterization-grade reader; the certified reference path is bvh-canon)
def read_bvh(path):
    toks = open(path, "r", encoding="utf-8").read().split()
    i = 0

    def expect(w):
        nonlocal i
        assert toks[i] == w, "expected %s got %r at %d" % (w, toks[i], i)
        i += 1

    if toks[i] == "HIERARCHY":
        i += 1

    def parse_block():
        nonlocal i
        name = toks[i]
        i += 1
        expect("{")
        expect("OFFSET")
        offset = [float(toks[i]), float(toks[i + 1]), float(toks[i + 2])]
        i += 3
        channels = []
        if i < len(toks) and toks[i] == "CHANNELS":
            i += 1
            n = int(toks[i])
            i += 1
            channels = toks[i:i + n]
            i += n
        children = []
        while True:
            if i >= len(toks):
                break
            if toks[i] == "}":
                i += 1
                break
            if toks[i] == "JOINT":
                i += 1
                children.append(parse_block())
            elif toks[i] == "End":
                i += 1
                expect("Site")
                expect("{")
                expect("OFFSET")
                i += 3
                expect("}")
            else:
                raise SystemExit("calibrate: unexpected token %r" % toks[i])
        return {"name": name, "offset": offset, "channels": channels, "children": children}

    expect("ROOT")
    root = parse_block()
    expect("MOTION")
    expect("Frames:")
    frames = int(toks[i])
    i += 1
    expect("Frame")
    expect("Time:")
    frame_time = float(toks[i])
    i += 1
    joints = []
    parents = []
    chan_of = []
    offsets_flat = []
    acc = 0

    def walk(node, parent_idx):
        nonlocal acc
        idx = len(joints)
        joints.append(node["name"])
        parents.append(parent_idx)
        chan_of.append(list(node["channels"]))
        offsets_flat.append(acc)
        acc += len(node["channels"])
        for c in node["children"]:
            walk(c, idx)

    walk(root, None)
    total = acc
    values = []
    for f in range(frames):
        values.append([float(t) for t in toks[i:i + total]])
        i += total
    return {
        "frames": frames,
        "frame_time": frame_time,
        "joints": joints,
        "parents": parents,
        "chan_of": chan_of,
        "offsets": offsets_flat,
        "values": values,
        "total": total,
    }


# ---------------------------------------------------------------- math
def mat_mul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(3)) for j in range(3)] for i in range(3)]


def rot_axis(ax, rad):
    c, s = math.cos(rad), math.sin(rad)
    if ax == 0:
        return [[1, 0, 0], [0, c, -s], [0, s, c]]
    if ax == 1:
        return [[c, 0, s], [0, 1, 0], [-s, 0, c]]
    return [[c, -s, 0], [s, c, 0], [0, 0, 1]]


def mat_to_quat(R):
    tr = R[0][0] + R[1][1] + R[2][2]
    if tr > 0:
        s = math.sqrt(tr + 1.0) * 2
        q = [(R[2][1] - R[1][2]) / s, (R[0][2] - R[2][0]) / s,
             (R[1][0] - R[0][1]) / s, 0.25 * s]
    elif R[0][0] > R[1][1] and R[0][0] > R[2][2]:
        s = math.sqrt(1.0 + R[0][0] - R[1][1] - R[2][2]) * 2
        q = [0.25 * s, (R[0][1] + R[1][0]) / s,
             (R[0][2] + R[2][0]) / s, (R[2][1] - R[1][2]) / s]
    elif R[1][1] > R[2][2]:
        s = math.sqrt(1.0 + R[1][1] - R[0][0] - R[2][2]) * 2
        q = [(R[0][1] + R[1][0]) / s, 0.25 * s,
             (R[1][2] + R[2][1]) / s, (R[0][2] - R[2][0]) / s]
    else:
        s = math.sqrt(1.0 + R[2][2] - R[0][0] - R[1][1]) * 2
        q = [(R[0][2] + R[2][0]) / s, (R[1][2] + R[2][1]) / s,
             0.25 * s, (R[1][0] - R[0][1]) / s]
    n = math.sqrt(sum(c * c for c in q))
    return [c / n for c in q]


def q_mul(a, b):
    ax, ay, az, aw = a
    bx, by, bz, bw = b
    return [
        aw * bx + ax * bw + ay * bz - az * by,
        aw * by - ax * bz + ay * bw + az * bx,
        aw * bz + ax * by - ay * bx + az * bw,
        aw * bw - ax * bx - ay * by - az * bz,
    ]


def q_conj(a):
    return [-a[0], -a[1], -a[2], a[3]]


def q_err(q, qe):
    return min(max(abs(q[i] - qe[i]) for i in range(4)),
               max(abs(q[i] + qe[i]) for i in range(4)))


# ---------------------------------------------------------------- main
def main():
    bvh_path, bridge_dir, out_path = sys.argv[1], sys.argv[2], sys.argv[3]
    n_frames = int(sys.argv[4]) if len(sys.argv) > 4 else 640

    js, blob = load_glb(bridge_dir + "/clip.glb")
    char = json.load(open(bridge_dir + "/bridge-characterization.json"))
    bvh = read_bvh(bvh_path)

    result = {
        "glb_bytes": char.get("glb_bytes"),
        "bvh_frames": bvh["frames"],
        "bvh_frame_time": bvh["frame_time"],
        "frame_mapping": char["frame_mapping"]["rule"],
        "comparison_window_frames": n_frames,
        "tolerances": {"rotation": ROT_TOL, "translation": TRANS_TOL},
        "search_space": {
            "rotation": "6 extrinsic composition orders x {left,right} per-joint constant G, "
                        "constancy over all %d comparison frames" % n_frames,
            "translation": "48 signed permutations, scale 1.0, over all frames",
            "tie_break": "smallest spread, then left before right, then lexicographic composition",
        },
    }

    # ---- exported channels ----
    nodes = js.get("nodes", [])
    node_name = {i: n.get("name", "#%d" % i) for i, n in enumerate(nodes)}
    rot_by_joint = {}
    trans_by_joint = {}
    interp_set = set()
    prop_set = set()
    key_counts = set()
    for a in js.get("animations", []):
        samplers = a["samplers"]
        for ch in a["channels"]:
            s = samplers[ch["sampler"]]
            t = ch["target"]
            interp = s.get("interpolation", "LINEAR")
            interp_set.add(interp)
            prop_set.add(t["path"])
            times = accessor_values(js, blob, s["input"])
            vals = accessor_values(js, blob, s["output"])
            key_counts.add(len(vals))
            j = node_name.get(t["node"])
            if j in bvh["joints"]:
                if t["path"] == "rotation":
                    rot_by_joint.setdefault(j, []).append({"times": times, "values": vals})
                elif t["path"] == "translation":
                    trans_by_joint.setdefault(j, []).append({"times": times, "values": vals})
    result["interpolations"] = sorted(interp_set)
    result["props"] = sorted(prop_set)
    result["key_counts"] = sorted(key_counts)
    result["channel_count"] = sum(len(v) for v in rot_by_joint.values()) + \
        sum(len(v) for v in trans_by_joint.values())

    # ---- file data helpers ----
    jidx = {jn: k for k, jn in enumerate(bvh["joints"])}

    def joint_angles(f, jn):
        k = jidx[jn]
        row = bvh["values"][f]
        base = bvh["offsets"][k]
        chans = bvh["chan_of"][k]
        vals = {"X": None, "Y": None, "Z": None}
        for ci, cname in enumerate(chans):
            if cname.endswith("rotation"):
                vals[cname[0]] = row[base + ci]
        assert all(v is not None for v in vals.values()), "joint %s missing rotations" % jn
        return vals["Z"], vals["X"], vals["Y"]

    PERMS = list(itertools.permutations("xyz"))

    def quat_composed(perm, z, x, y):
        ang = {"x": x, "y": y, "z": z}
        R = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
        for ax in perm:
            R = mat_mul(R, rot_axis({"x": 0, "y": 1, "z": 2}[ax], math.radians(ang[ax])))
        return mat_to_quat(R)

    # ---- per-joint G calibration over the full window ----
    calibratable = {}
    excluded = {}
    for jn in sorted(rot_by_joint):
        vals = rot_by_joint[jn][0]["values"]
        n = min(n_frames, len(vals))
        winners = []
        best_spread = None
        for perm in PERMS:
            # precompute q_file over the window for this composition
            qfs = []
            for f in range(n):
                z, x, y = joint_angles(f, jn)
                qfs.append(quat_composed(perm, z, x, y))
            for side in ("left", "right"):
                G0 = None
                spread = 0.0
                for f in range(n):
                    qe = vals[f]
                    qf = qfs[f]
                    if side == "left":
                        G = q_mul(qe, q_conj(qf))
                    else:
                        G = q_mul(q_conj(qf), qe)
                    if G0 is None:
                        G0 = G
                    else:
                        spread = max(spread, q_err(G0, G))
                if best_spread is None or spread < best_spread:
                    best_spread = spread
                if spread <= ROT_TOL:
                    winners.append({
                        "perm": "".join(perm), "side": side,
                        "spread": spread, "G": G0,
                    })
        if winners:
            winners.sort(key=lambda w: (w["spread"], 0 if w["side"] == "left" else 1, w["perm"]))
            chosen = winners[0]
            # motion energy over the window (for the report)
            z0, x0, y0 = joint_angles(0, jn)
            zN, xN, yN = joint_angles(n - 1, jn)
            calibratable[jn] = {
                "perm": chosen["perm"], "side": chosen["side"],
                "G": [round(v, 12) for v in chosen["G"]],
                "spread": chosen["spread"],
                "n_winners": len(winners),
                "motion_energy_deg_first_last": [round(z0, 4), round(x0, 4), round(y0, 4),
                                                  round(zN, 4), round(xN, 4), round(yN, 4)],
            }
        else:
            excluded[jn] = {"best_spread": best_spread}
    result["rotation_calibratable"] = calibratable
    result["rotation_excluded"] = excluded

    # ---- translation calibration (root position) over the full window ----
    root_pos_channels = [ci for ci, c in enumerate(bvh["chan_of"][0]) if c.endswith("position")]
    trans_best = None
    if "root" in trans_by_joint:
        vals = trans_by_joint["root"][0]["values"]
        n = min(n_frames, len(vals))
        for perm in itertools.permutations(range(3)):
            for signs in itertools.product((1, -1), repeat=3):
                maxerr = 0.0
                for f in range(n):
                    row = bvh["values"][f]
                    base = bvh["offsets"][0]
                    fp = [row[base + root_pos_channels[k]] for k in range(3)]
                    mapped = [signs[k] * fp[perm[k]] for k in range(3)]
                    ev = vals[f]
                    e = max(abs(mapped[k] - ev[k]) for k in range(3))
                    if e > maxerr:
                        maxerr = e
                if maxerr <= TRANS_TOL and (trans_best is None or maxerr < trans_best["max_err"]):
                    trans_best = {"perm": list(perm), "signs": list(signs), "max_err": maxerr}
    result["translation_mapping"] = trans_best

    # ---- key-time alignment ----
    ft = bvh["frame_time"]
    worst_align = 0.0
    firsts = set()
    dts = set()
    for jn, chans in rot_by_joint.items():
        ts = [t[0] for t in chans[0]["times"]]
        firsts.add(round(ts[0], 9))
        if len(ts) > 1:
            dts.add(round(ts[1] - ts[0], 9))
        for f in range(0, n_frames, 7):
            if f < len(ts):
                worst_align = max(worst_align, abs(ts[f] - f * ft))
    result["key_time"] = {
        "first_times": sorted(firsts),
        "distinct_dt": sorted(dts)[:5],
        "declared_frame_time": ft,
        "worst_abs_alignment_error_sampled": worst_align,
    }

    ok = bool(trans_best) and len(calibratable) > 0
    result["status"] = "CALIBRATED" if ok else "CALIBRATION-FAILED"
    result["calibratable_joints"] = sorted(calibratable)
    json.dump(result, open(out_path, "w"), indent=1, sort_keys=True)
    print("calibrate: %s" % result["status"])
    print("  calibratable rotation joints (%d): %s" % (len(calibratable), sorted(calibratable)))
    for jn in sorted(calibratable):
        c = calibratable[jn]
        print("    %-10s perm=%s side=%s spread=%.2e winners=%d" %
              (jn, c["perm"], c["side"], c["spread"], c["n_winners"]))
    print("  excluded (%d): %s" % (len(excluded), sorted(excluded)))
    print("  translation mapping: %s" % json.dumps(trans_best))
    print("  key-time alignment worst (sampled): %.3e" % worst_align)


if __name__ == "__main__":
    main()
