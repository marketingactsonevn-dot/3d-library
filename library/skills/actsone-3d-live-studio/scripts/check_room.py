"""Read a 3D.LIBRARY studio in background Blender. No save and no render.
Usage: blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P check_room.py -- H2 room.blend
"""
import json
import sys
from collections import Counter
from pathlib import Path
import bpy
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Vector


def require(condition, message):
    if not condition:
        raise ValueError(message)


def inspect_room(code, path):
    require(bpy.app.background, "Use background Blender so your open scene is not replaced.")
    bpy.ops.wm.open_mainfile(filepath=str(Path(path).resolve()), load_ui=False, use_scripts=False)
    matches = [s for s in bpy.data.scenes if s.name != "Clay" and s.get("room_code") == code]
    require(len(matches) == 1, "Check the room_code, scene and brand. Open the native studio file.")
    scene = matches[0]
    bpy.context.window.scene = scene
    beauty = scene.view_layers["Beauty"]
    bpy.context.window.view_layer = beauty
    beauty.update()
    clay = bpy.data.scenes["Clay"]
    require(scene.camera and scene.camera == clay.camera, "The studio and Clay cameras differ.")
    require(clay.view_layers[0].material_override and not beauty.material_override,
            "Check the Clay override and the original Beauty materials.")
    r = scene.render
    w, h = r.resolution_x, r.resolution_y
    require(w * 16 == h * 9 and r.pixel_aspect_x == r.pixel_aspect_y and not r.use_border,
            "Restore 9:16, square pixels and the full render area.")
    require((w, h) == (clay.render.resolution_x, clay.render.resolution_y),
            "Clay and Beauty canvas dimensions differ.")
    require(r.film_transparent and r.image_settings.color_mode == "RGBA"
            and r.image_settings.file_format == "PNG", "Set transparent film and PNG RGBA for OBS.")
    bg = scene.view_layers["OBS • Room"].layer_collection
    fg = scene.view_layers["OBS • Counter"].layer_collection
    wall, desk = "01   •   ROOM", "02   •   COUNTER"
    require(bg.children[desk].exclude and not bg.children[wall].exclude
            and not fg.children[desk].exclude and fg.children[wall].indirect_only
            and not fg.children[wall].exclude, "Check ROOM/COUNTER visibility on the two OBS layers.")
    screen = bg.children[wall].children["TV  /  image only"]
    meshes = [o for o in screen.collection.objects if o.type == "MESH"]
    require(len(meshes) == 1, "Identify the active TV image surface.")
    tv = meshes[0]
    # Do not infer aspect from the material name. Even landscape TVs may say 4x5.
    points = [world_to_camera_view(scene, scene.camera, tv.matrix_world @ Vector(v)) for v in tv.bound_box]
    require(all(p.z > 0 for p in points), "TV behind camera.")
    xs, ys = [p.x * w for p in points], [(1 - p.y) * h for p in points]
    x, y, dx, dy = min(xs), min(ys), max(xs) - min(xs), max(ys) - min(ys)
    require(dx > 0 and dy > 0 and x >= 0 and y >= 0 and max(xs) <= w and max(ys) <= h, "TV clipped.")
    cropped = {}
    for phone in (19.5, 20):
        pad = max(0, (w - h * 9 / phone) / 2)
        cropped[str(phone)] = {"side_px": round(pad, 1), "TV_inside": x >= pad and x + dx <= w - pad}
    products = []
    for obj in scene.objects:
        item = obj.instance_collection or obj
        if not item.get("bcpp_line_code") or not item.get("bcpp_shade_code"):
            continue
        mounts = [m for m in (wall, desk) if obj.name in scene.collection.children[m].all_objects]
        require(len(mounts) == 1, f"{obj.name}: place under ROOM or COUNTER, never both or scene root.")
        mount = mounts[0]
        require(obj.name in beauty.objects, f"{obj.name}: excluded from Beauty.")
        require((obj.name in scene.view_layers["OBS • Room"].objects) == (mount == wall),
                f"{obj.name}: check product visibility in the OBS background.")
        if mount == desk:
            require(obj.name in scene.view_layers["OBS • Counter"].objects,
                    f"{obj.name}: missing in the OBS foreground.")
        require(obj.name not in clay.view_layers[0].objects,
                f"{obj.name}: exclude this product in the Clay layer, not the shared collection.")
        require(all(abs(v - 1) <= 1e-5 for v in obj.matrix_world.to_scale()),
                f"{obj.name}: check product scale.")
        products.append([mount, item["bcpp_line_code"] + "_" + item["bcpp_shade_code"]])

    # Blender also lists one weak source path per appended data-block.
    # Subtract only those occurrences, never ignore all .blend dependencies.
    paths = Counter(bpy.utils.blend_paths(absolute=False, packed=False))
    origins = Counter(item.library_weak_reference.filepath for item in bpy.data.user_map()
                      if item.library_weak_reference)
    return {"room": code, "scene": scene.name, "canvas": [w, h], "percent": r.resolution_percentage,
            "TV_xywh_top_left_full": [round(v) for v in (x, y, dx, dy)],
            "TV_aspect": round(dx / dy, 3), "TV_holdout": screen.holdout,
            "center_crops": cropped, "detected_products": products,
            "links": len(bpy.data.libraries), "unpacked_paths": sum((paths - origins).values()),
            "append_references": sum((paths & origins).values()),
            "review": "Check actual alpha, host, signage, UI, and all sides by eye."}


if __name__ == "__main__":
    room, file = sys.argv[sys.argv.index("--") + 1:]
    print("ROOM_CHECK", json.dumps(inspect_room(room, file), ensure_ascii=False))
