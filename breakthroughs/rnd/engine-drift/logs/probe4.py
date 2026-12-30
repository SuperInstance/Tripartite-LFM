import bpy, json, math
from mathutils import Vector, Matrix
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_anim.bvh(filepath="/home/proart/projects/tripartite-lfm/breakthroughs/rnd/bvh-canon/fixtures/accad_swagger.bvh", axis_forward='-Z', axis_up='Y')
arm = next(o for o in bpy.context.scene.objects if o.type == 'ARMATURE')
root = arm.data.bones['root']
out = {'rest_matrix_local': [list(row) for row in root.matrix_local],
       'obj_matrix_world': [list(row) for row in arm.matrix_world]}
for s in (1, 2, 3, 320, 640):
    bpy.context.scene.frame_set(s)
    pb = arm.pose.bones['root']
    m = pb.matrix  # armature-space pose matrix
    out[str(s)] = {
        'loc': list(pb.location),
        'euler': list(pb.rotation_euler),
        'quat': list(pb.rotation_quaternion),
        'matrix_trans': [m[0][3], m[1][3], m[2][3]],
        'matrix_rot': [[m[r][c] for c in range(3)] for r in range(3)],
    }
print("JSONSTART")
print(json.dumps(out))
