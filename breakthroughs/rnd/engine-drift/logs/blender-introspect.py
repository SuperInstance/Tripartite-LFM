import bpy, sys
print("BLENDER", bpy.app.version_string, bpy.app.version)
# find BVH import operator
for mod, name in [("import_anim","bvh"), ("import_scene","bvh"), ("wm","bvh_import")]:
    try:
        op = getattr(getattr(bpy.ops, mod), name)
        print("IMPORT_OP", mod + "." + name, "OK")
        props = op.get_rna_type().properties
        print("  props:", [p.identifier for p in props if not p.identifier.startswith(("bl_","rna_"))][:30])
    except Exception as e:
        print("IMPORT_OP", mod + "." + name, "FAIL", type(e).__name__)
# glTF export
try:
    op = bpy.ops.export_scene.gltf
    props = op.get_rna_type().properties
    names = [p.identifier for p in props if not p.identifier.startswith(("bl_","rna_"))]
    print("EXPORT_PROPS:", names)
except Exception as e:
    print("EXPORT FAIL", e)
# animation-related export props detail
try:
    op = bpy.ops.export_scene.gltf
    for p in op.get_rna_type().properties:
        if p.identifier in ("export_animations","export_optimize_animation_size","export_frame_range","export_force_sampling","export_yup","export_apply","export_format","export_rest_position_armature","export_current_frame","export_animation_mode","export_nla_strips_merged_animation_name","export_export_convert_lighting_identities","export_image_format","export_texture_coordinates","export_deflate","export_keep_original_transform","export_extras","export_cameras","export_lights","export_skins","export_bone_filters","export_anim_scene_split","export_gn_mesh","export_use_gtn_mesh","export_single_user","export_create_col","export_hierarchy_flatten_bones","export_hierarchy_flatten_objs"):
            t = getattr(p, "default", None)
            print("  PROP", p.identifier, "=", repr(t), p.type)
except Exception as e:
    print("prop introspect fail", e)
