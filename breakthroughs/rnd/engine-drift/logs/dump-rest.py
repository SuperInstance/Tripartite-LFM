import bpy, json
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_anim.bvh(filepath="/home/proart/projects/tripartite-lfm/breakthroughs/rnd/bvh-canon/fixtures/accad_swagger.bvh", axis_forward='-Z', axis_up='Y')
arm = next(o for o in bpy.context.scene.objects if o.type == 'ARMATURE')
out = {"armature_matrix_world": [list(row) for row in arm.matrix_world], "bones": {}}
for b in arm.data.bones:
    out["bones"][b.name] = {
        "matrix_local": [list(row) for row in b.matrix_local],
        "parent": b.parent.name if b.parent else None,
        "head_local": list(b.head_local),
        "tail_local": list(b.tail_local),
    }
print("JSONSTART")
print(json.dumps(out))
