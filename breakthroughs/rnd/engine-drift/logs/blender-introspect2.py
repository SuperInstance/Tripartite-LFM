import bpy
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_anim.bvh(filepath="/home/proart/projects/tripartite-lfm/breakthroughs/rnd/bvh-canon/fixtures/accad_swagger.bvh", axis_forward='-Z', axis_up='Y')
scene = bpy.context.scene
print("SCENE", scene.frame_start, scene.frame_end, scene.render.fps, scene.render.fps_base)
arm = next(o for o in scene.objects if o.type == 'ARMATURE')
print("ARM", arm.name, "bones:", len(arm.data.bones))
print("first bones:", [b.name for b in arm.data.bones[:5]])
ad = arm.animation_data
print("has action:", bool(ad and ad.action))
act = ad.action
print("ACTION attrs:", [a for a in dir(act) if not a.startswith('_')][:40])
# slotted action API probe
try:
    print("layers:", len(act.layers))
    for li, layer in enumerate(act.layers):
        print(" layer", li, "strips:", len(layer.strips))
        for st in layer.strips:
            print("  strip", st.type, "bags:", len(st.channelbags) if hasattr(st,'channelbags') else '?')
            for cb in (st.channelbags if hasattr(st,'channelbags') else []):
                print("   bag slot:", cb.slot_handle if hasattr(cb,'slot') else '?', "fcurves:", len(cb.fcurves))
                for f in cb.fcurves[:3]:
                    print("    ", f.data_path, f.array_index, len(f.keyframe_points), f.keyframe_points[0].co[:], f.keyframe_points[-1].co[:])
except Exception as e:
    print("layer probe fail:", type(e).__name__, e)
# where is root motion: object loc fcurve or bone loc?
print("obj location:", arm.location[:])
scene.frame_set(320)
pb = arm.pose.bones.get('root')
print("root bone loc @320:", pb.location[:] if pb else None, "rot:", pb.rotation_euler[:] if pb else None, "mode:", pb.rotation_mode if pb else None)
print("object loc @320:", arm.location[:])
# fps RNA ranges
for pn in ("fps","fps_base"):
    p = bpy.types.Scene.bl_rna.properties['render']
print("scene render fps rna:")
import bpy.types
rna = bpy.types.RenderSettings.bl_rna.properties
for pn in ("fps","fps_base"):
    pr = rna[pn]
    print(" ", pn, "soft_min", pr.soft_min, "hard_min", pr.hard_min, "soft_max", pr.soft_max, "default", pr.default)
