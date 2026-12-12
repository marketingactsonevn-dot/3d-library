"""Resolve an exact catalog SKU, optionally append it to an unsaved working scene.
No writes or network calls. Import append_product from a Blender job via runpy.
"""
import argparse
import json
import sys
from pathlib import Path


def resolve(base, sku):
    """base is the unpacked kit, the Blender project, or the static app root."""
    base = Path(base).expanduser().resolve()
    for rel in ("catalog.json", "Export/web/catalog.json", "library/catalog.json"):
        path = base / rel
        if path.is_file():
            break
    else:
        raise FileNotFoundError("Expected catalog.json, Export/web/catalog.json or library/catalog.json")
    rows = json.loads(path.read_text(encoding="utf-8"))["lines"]
    pairs = [(l, s) for l in rows for s in l["shades"]
             if l["line_code"] + "_" + s["code"] == sku]
    if len(pairs) != 1:
        raise ValueError(f"{sku!r} matched {len(pairs)} entries. Check the prefix and leading zeros.")
    line, shade = pairs[0]
    f = (base / line["blend"]).resolve()
    if base not in f.parents or f.suffix.lower() != ".blend" or not f.is_file():
        raise FileNotFoundError(f"Missing or invalid native file for {sku}")
    return dict(sku=sku, brand=line["brand"], line=line["line"], status=line.get("status"),
                name=shade["name"], code=shade["code"], size_mm=shade["size_mm"],
                clips=shade["clips"], blend=str(f))


def append_product(base, sku, xyz=(0, 0, 0), parent=None):
    """Append exactly one editable collection. xyz is the base position in metres."""
    import bpy
    rec = resolve(base, sku)
    scene = bpy.context.scene
    if abs(scene.unit_settings.scale_length - 1) > 1e-6:
        raise ValueError("Work in a 1 unit = 1 m scene before importing the product")
    if bpy.data.filepath and Path(bpy.data.filepath).resolve() == Path(rec["blend"]):
        raise ValueError("Open a job scene, not the source product file")
    if parent is None:
        parent = scene.collection
    if parent != scene.collection and parent not in scene.collection.children_recursive:
        raise ValueError("Target collection is outside the current scene")
    with bpy.data.libraries.load(rec["blend"], link=False) as (source, target):
        matches = [n for n in source.collections if n.startswith(sku + " ")]
        if len(matches) != 1:
            raise ValueError(f"{sku}: expected one shade collection, found {matches}")
        target.collections = matches
    collection = target.collections[0]
    roots = [o for o in collection.objects if o.parent is None]
    if len(roots) != 1 or roots[0].type != "EMPTY":
        raise ValueError(f"{sku}: check the root hierarchy before placing")
    root = roots[0]
    for key, field in (("bcpp_brand", "brand"), ("bcpp_line", "line"),
                       ("bcpp_shade_code", "code"), ("bcpp_shade", "name")):
        if root.get(key) != rec[field]:
            raise ValueError(f"{sku}: source and catalog disagree on {key}")
    if (root.location - collection.instance_offset).length > 0.00001 or any(
            abs(v - 1) > 0.00001 for v in root.scale):
        raise ValueError(f"{sku}: unexpected origin or scale")
    parent.children.link(collection)
    root.location = xyz
    collection.instance_offset = root.location
    bpy.context.view_layer.update()
    return root, collection


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("root")
    p.add_argument("sku", nargs="+")
    args = p.parse_args(sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else None)
    print(json.dumps([resolve(args.root, sku) for sku in args.sku], ensure_ascii=False, indent=2))
