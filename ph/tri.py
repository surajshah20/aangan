import bpy,os
for n in sorted(os.listdir('m')):
    bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=f'm/{n}/{n}.gltf');print('#',n,[(len(o.data.polygons)) for o in bpy.data.objects if o.type=='MESH'][:8],[tuple(round(q,2) for q in o.dimensions) for o in bpy.data.objects if o.type=='MESH'][:3])
