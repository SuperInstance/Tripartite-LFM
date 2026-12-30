#!/usr/bin/env python3
"""blender_bridge.py — BVH -> glTF bridge + bridge characterization (P2-A stage 1).

Run:  blender --background --python scripts/blender_bridge.py -- <clip.bvh> <out_dir>

Declared bridge choices (PROTOCOL.md §5; Blender 5.0.1 RNA introspected at
spike start, all recorded in the output JSON — nothing silent):

  import_anim.bvh        : operator defaults axis_forward='-Z', axis_up='Y'
  scene timing           : frame range set to the action's key range;
                           render.fps = 120, render.fps_base = 0.99996, so
                           time_per_frame = fps_base/fps = 0.008333 s, the
                           file's declared FrameTime. (Measured effect on the
                           exported key times is verified by calibrate.py.)
  export_scene.gltf      :
    export_format                  = 'GLB'
    export_animations              = True
    export_optimize_animation_size = False   # KEEP exact per-frame keys
    export_yup                     = True    # basis conversion calibrated
    export_apply                   = False
    export_frame_range             = False   # full action range
    export_force_sampling          = True
    export_animation_mode          = 'ACTIONS'
    export_skins                   = True

Outputs (into <out_dir>):
  clip.glb
  bridge-characterization.json

Stdlib only. Deterministic given the same inputs.
"""
import bpy
import json
import math
import os
import sys

CALIB_FRAMES = [1, 100, 320, 639]  # BVH 0-based frames; protocol §5


def log(msg):
    print("[bridge]", msg, flush=True)


def mat3_of(m):
    return [[float(m[r][c]) for c in range(3)] for r in range(3)]


def fcurve_inventory(action):
    """Blender 5.0 slotted actions: layers -> strips -> channelbags -> fcurves.
    Falls back to legacy action.fcurves if present."""
    out = []
    if hasattr(action, "fcurves"):
        try:
            for f in action.fcurves:
                out.append({
                    "data_path": f.data_path,
                    "array_index": int(f.array_index),
                    "keys": len(f.keyframe_points),
                    "first_key": list(f.keyframe_points[0].co),
                    "last_key": list(f.keyframe_points[-1].co),
                })
            return out, "legacy"
        except Exception:
            pass
    n = 0
    for layer in action.layers:
        for strip in layer.strips:
            bags = getattr(strip, "channelbags", [])
            for bag in bags:
                for f in bag.fcurves:
                    n += 1
                    out.append({
                        "data_path": f.data_path,
                        "array_index": int(f.array_index),
                        "keys": len(f.keyframe_points),
                        "first_key": list(f.keyframe_points[0].co),
                        "last_key": list(f.keyframe_points[-1].co),
                    })
    return out, ("slotted" if n else "empty")


def read_bvh_values(path):
    """Quick stdlib BVH reader for CHARACTERIZATION ONLY (not the certified
    reference path — that is bvh-canon in the Rust harness): values per
    frame, channel names per joint (DFS), joint names (DFS), frame time."""
    with open(path, "r", encoding="utf-8") as fh:
        text = fh.read()
    toks = text.split()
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
                raise SystemExit("bridge: unexpected token %r" % toks[i])
        return {"name": name, "channels": channels, "children": children}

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

    joint_order = []
    chan_order = []

    def walk(node):
        joint_order.append(node["name"])
        chan_order.append(list(node["channels"]))
        for c in node["children"]:
            walk(c)

    walk(root)
    total = sum(len(c) for c in chan_order)
    need = frames * total
    if len(toks) - i < need:
        raise SystemExit("bridge: truncated motion data")
    values = []
    for f in range(frames):
        values.append([float(t) for t in toks[i:i + total]])
        i += total
    return values, chan_order, joint_order, frame_time


def main():
    argv = sys.argv[sys.argv.index("--") + 1:]
    bvh_path, out_dir = argv[0], argv[1]
    os.makedirs(out_dir, exist_ok=True)

    info = {
        "blender_version": bpy.app.version_string,
        "blender_version_tuple": list(bpy.app.version),
        "import_operator": "bpy.ops.import_anim.bvh",
        "import_defaults": {},
        "calibration_frames_bvh0based": CALIB_FRAMES,
        "scene_fps_declared": {"fps": 120, "fps_base": 1.00004,
                               "effective_fps": 120 * 1.00004,
                               "time_per_frame_s": 1.0 / (120 * 1.00004),
                               "note": "MEASURED: the 5.0.1 glTF exporter converts frames"
                                       " with dt = 1/(fps*fps_base) (multiplication), so"
                                       " fps_base=1.00004 gives dt = 0.0083330000..., the"
                                       " file's declared FrameTime 0.008333."},
    }

    bpy.ops.wm.read_factory_settings(use_empty=True)

    imp_props = bpy.ops.import_anim.bvh.get_rna_type().properties
    kwargs = {}
    for p in imp_props:
        if p.identifier in ("axis_forward", "axis_up"):
            info["import_defaults"][p.identifier] = p.default
            kwargs[p.identifier] = p.default
    log("import kwargs: %r" % kwargs)
    bpy.ops.import_anim.bvh(filepath=bvh_path, **kwargs)

    scene = bpy.context.scene
    info["scene_before"] = {
        "frame_start": scene.frame_start, "frame_end": scene.frame_end,
        "fps": scene.render.fps, "fps_base": scene.render.fps_base,
    }

    arm = next((o for o in scene.objects if o.type == "ARMATURE"), None)
    if arm is None:
        raise SystemExit("bridge: no armature imported")
    ad = arm.animation_data
    if not (ad and ad.action):
        raise SystemExit("bridge: armature has no action")
    action = ad.action
    info["action_name"] = action.name
    info["action_is_layered"] = bool(action.is_action_layered)
    fcurves, api_flavour = fcurve_inventory(action)
    info["fcurve_api"] = api_flavour
    info["fcurve_count"] = len(fcurves)
    info["fcurves"] = fcurves
    info["bones"] = [
        {"name": b.name, "parent": b.parent.name if b.parent else None}
        for b in arm.data.bones
    ]
    key_min = min((f["first_key"][0] for f in fcurves), default=None)
    key_max = max((f["last_key"][0] for f in fcurves), default=None)
    info["action_key_range"] = [key_min, key_max]
    log("fcurves: %d (%s), key range %r" % (len(fcurves), api_flavour, info["action_key_range"]))

    # scene timing: action range + declared fps for export time conversion
    if key_min is not None:
        scene.frame_start = int(key_min)
        scene.frame_end = int(key_max)
    scene.render.fps = 120
    scene.render.fps_base = 1.00004
    info["scene_after"] = {
        "frame_start": scene.frame_start, "frame_end": scene.frame_end,
        "fps": scene.render.fps, "fps_base": scene.render.fps_base,
    }
    log("scene after: %r" % info["scene_after"])

    # --- frame mapping via root-bone WORLD translation norms ----------------
    # (norms are invariant to the axis permutation the importer applies;
    #  pb.location is bone-local and confounded by the rest orientation, so
    #  we use pb.matrix's translation, which is armature-space world pos.)
    bvh_vals, bvh_chan_order, bvh_joint_order, file_frame_time = read_bvh_values(bvh_path)
    info["bvh_file"] = {
        "frames": len(bvh_vals),
        "frame_time": file_frame_time,
        "total_channels": len(bvh_chan_order[0]) + sum(len(c) for c in bvh_chan_order[1:]),
        "joint_order": bvh_joint_order,
        "root_channels": bvh_chan_order[0],
    }
    root_bone = arm.data.bones[0].name
    info["root_bone"] = root_bone

    def world_trans(s):
        scene.frame_set(s)
        pb = arm.pose.bones[root_bone]
        m = pb.matrix
        return (float(m[0][3]), float(m[1][3]), float(m[2][3]))

    pos_idx = [k for k, c in enumerate(bvh_chan_order[0]) if c.endswith("position")]
    assert len(pos_idx) == 3, "root position channels not found"
    best = None
    runner_up = None
    for s_off in (-1, 0, 1, 2):
        for f_off in (-1, 0, 1):
            errs = []
            ok = True
            for f in CALIB_FRAMES:
                s = f + s_off
                ff = f + f_off
                if s < scene.frame_start or s > scene.frame_end or ff < 0 or ff >= len(bvh_vals):
                    ok = False
                    break
                t = world_trans(s)
                fv = bvh_vals[ff]
                fn = math.sqrt(sum(fv[ci] ** 2 for ci in pos_idx))
                tn = math.sqrt(sum(x * x for x in t))
                errs.append(abs(fn - tn))
            if not ok:
                continue
            mean = sum(errs) / len(errs)
            if best is None or mean < best[0]:
                runner_up = best
                best = (mean, s_off, f_off, errs)
            elif runner_up is None or mean < runner_up[0]:
                runner_up = (mean, s_off, f_off, errs)
    if best is None:
        raise SystemExit("bridge: frame mapping not found")
    mean_err, s_off, f_off, errs = best
    info["frame_mapping"] = {
        "scene_frame_offset": s_off,
        "bvh_file_frame_offset": f_off,
        "rule": "scene_frame = bvh_frame + %d ; file_frame = bvh_frame + %d" % (s_off, f_off),
        "mean_abs_norm_error": mean_err,
        "per_frame_norm_errors": errs,
        "runner_up": (list(runner_up[:3]) + [runner_up[3]]) if runner_up else None,
        "unique": (runner_up is None) or (runner_up[0] > 10 * mean_err),
    }
    log("frame mapping: %r" % info["frame_mapping"]["rule"])
    log("  mean norm err %.3e, unique=%s" % (mean_err, info["frame_mapping"]["unique"]))

    # --- per-bone world readings at calibration frames ----------------------
    readings = []
    for f in CALIB_FRAMES:
        s = f + s_off
        if s < scene.frame_start or s > scene.frame_end:
            continue
        scene.frame_set(s)
        per_bone = {}
        for b in arm.data.bones:
            pb = arm.pose.bones.get(b.name)
            if pb is None:
                continue
            m = pb.matrix
            per_bone[b.name] = {
                "rot_euler": [float(pb.rotation_euler[0]), float(pb.rotation_euler[1]), float(pb.rotation_euler[2])],
                "rot_mode": pb.rotation_mode,
                "world_trans": [float(m[0][3]), float(m[1][3]), float(m[2][3])],
                "world_rot": mat3_of(m),
            }
        readings.append({"bvh_frame": f, "scene_frame": s, "bones": per_bone})
    info["calibration_readings"] = readings

    # --- export glTF ---------------------------------------------------------
    exp_props = bpy.ops.export_scene.gltf.get_rna_type().properties
    exp_names = {p.identifier for p in exp_props}
    # NB: export_format's enum is a dynamic callback in Blender 5.0; RNA
    # introspection returns [] even though 'GLB' is a valid value (verified in
    # the exporter source: addons_core/io_scene_gltf2/__init__.py:140). We
    # therefore attempt 'GLB' directly and fall back to GLTF_SEPARATE.
    info["export_format_enum_introspection"] = "empty (dynamic callback)"

    declared = {
        "export_format": "GLB",
        "export_animations": True,
        "export_optimize_animation_size": False,
        "export_yup": True,
        "export_apply": False,
        "export_frame_range": False,
        "export_force_sampling": True,
        "export_animation_mode": "ACTIONS",
        "export_skins": True,
        "export_anim_slide_to_zero": True,  # key f at t = f*dt (pinned-grid aligned)
    }
    for k, v in declared.items():
        if k not in exp_names:
            log("WARNING: export option %s does not exist" % k)
    info["export_options"] = {k: v for k, v in declared.items() if k in exp_names}
    info["export_option_defaults_not_overridden"] = {}
    for p in exp_props:
        if p.identifier in (
            "export_negative_frame", "export_anim_slide_to_zero", "export_bake_animation",
            "export_merge_animation", "export_anim_single_armature", "export_reset_pose_bones",
            "export_armature_object_remove", "export_leaf_bone", "export_rest_position_armature",
            "export_current_frame", "export_frame_step", "export_hierarchy_flatten_bones",
            "export_hierarchy_flatten_objs", "export_def_bones", "export_extras",
            "export_sampling_interpolation_fallback",
        ):
            info["export_option_defaults_not_overridden"][p.identifier] = getattr(p, "default", None)

    glb_path = os.path.join(out_dir, "clip.glb")
    try:
        bpy.ops.export_scene.gltf(filepath=glb_path, **info["export_options"])
    except Exception as e:
        log("GLB export failed (%s); falling back to GLTF_SEPARATE" % e)
        info["export_options"]["export_format"] = "GLTF_SEPARATE"
        glb_path = os.path.join(out_dir, "clip.gltf")
        bpy.ops.export_scene.gltf(filepath=glb_path, **info["export_options"])
    info["glb_path"] = glb_path
    info["glb_bytes"] = os.path.getsize(glb_path)
    info["glb_siblings"] = sorted(
        f for f in os.listdir(out_dir) if f.startswith("clip.")
    )
    log("exported %s (%d bytes)" % (glb_path, info["glb_bytes"]))

    scene.frame_set(scene.frame_start)
    with open(os.path.join(out_dir, "bridge-characterization.json"), "w") as fh:
        json.dump(info, fh, indent=1, sort_keys=True)
    log("wrote bridge-characterization.json")


if __name__ == "__main__":
    main()
