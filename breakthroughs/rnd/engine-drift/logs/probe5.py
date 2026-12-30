import bpy
op = bpy.ops.export_scene.gltf
rt = op.get_rna_type()
for p in rt.properties:
    if p.identifier == 'export_format':
        print('type:', p.type)
        print('enum_items:', [(it.identifier, it.name) for it in p.enum_items])
        try:
            print('enum_items_static:', [(it.identifier, it.name) for it in p.enum_items_static])
        except Exception as e:
            print('static fail:', e)
        # try to see what values are accepted
        for v in ('GLB', 'GLTF_SEPARATE', 'GLTF_EMBEDDED', 'FBX'):
            try:
                print(v, '->', p.enum_items.find(v.identifier if hasattr(p.enum_items,'find') else v))
            except Exception as e:
                pass
