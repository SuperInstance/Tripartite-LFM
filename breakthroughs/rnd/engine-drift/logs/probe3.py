import bpy, json, math
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_anim.bvh(filepath="/home/proart/projects/tripartite-lfm/breakthroughs/rnd/bvh-canon/fixtures/accad_swagger.bvh", axis_forward='-Z', axis_up='Y')
arm = next(o for o in bpy.context.scene.objects if o.type == 'ARMATURE')
out = {}
for s in (1, 2, 3, 320, 640):
    bpy.context.scene.frame_set(s)
    pb = arm.pose.bones['root']
    m = pb.matrix_basis
    out[s] = {
        'loc': list(pb.location),
        'euler': list(pb.rotation_euler),
        'quat': list(pb.rotation_quaternion),
        'matrix': [list(row) for row in m],
    }
print(json.dumps(out))
