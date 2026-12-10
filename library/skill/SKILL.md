---
name: bcpp-3d-asset-production
description: Make high-end stills and motion from the BBIA / hince 3D product library (40 lines, 364 shades, Blender 5.2, real scale). Find the exact shade, bring it into a studio scene by append or link, light and frame close-ups, animate caps, lids and puffs with the built-in pivots and clips, render previews first and high quality only on request, then deliver. Use when the owner asks for a 3D packshot, product close-up, turntable, cap-open or swatch motion, a virtual-studio scene with BBIA or hince products, or a GLB for web/AR. Not for building or fixing a product model; that is the library build workflow in the Blender project (AGENTS.md).
---

# BBIA / hince 3D asset production

## 1. What the library is
- **Library root** = the folder that holds `Assets/` (on the owner's Mac: the Blender project folder). Browse it in the 3D.LIBRARY app of actsone-production.
- `Assets/<Brand>/<Brand> <Line>.blend` = one file per product line with every shade. Blender 5.2, metres (shown in mm), textures packed.
- `Assets/blender_assets.cats.txt` = catalog tree `<Brand>/<Category>/<Line>` (Category = Base, Cheek, Eye or Lip).
- `catalog.json` (app: `library/catalog.json`) lists every line and shade. Shade fields: `code`, `name`, `ko`, `size_mm` (W x D x H closed), `clips`, and the web `glb` / `thumb`.
- Library standard v1 names, inside every file:

| Thing | Pattern | Example |
|---|---|---|
| Shade asset (collection) | `<PFX>_<CODE> <Shade Name>` | `LVT_V05 Brick Velvet` |
| Root empty (move/rotate the whole product) | `<PFX>_<CODE>_<Shade_Name>` | `LVT_V05_Brick_Velvet` |
| Part | `<PFX>_<CODE>_<Part>` | `LVT_V05_Cap_Shell` |
| Moving group | `<PFX>_<CODE>_<Group>_Pivot` | `LVT_V05_Cap_Pivot` |
| Clip (muted NLA track on the pivot) | `<Group>_<Verb>` | `Cap_Open`, `Lid_Open`, `Puff_Lift`, `Crayon_TwistUp` |

The root sits at the base centre, z = 0, product closed. Custom properties `bcpp_*` on the root carry brand, line, shade, Korean name, category, type, size and moving groups.

## 2. Find the shade (never guess)
1. Match **brand + line + shade code** in `catalog.json`, or search the Asset Browser: tags hold the brand, line code, shade code, shade name, category and type.
2. The owner may name a shade by its Korean name, its number or a nickname. Match `name` / `ko` / `code`. If two shades fit, ask.
3. If the product or shade is not in the library, say so. Do not substitute a near colour and do not repaint another shade. Mini and full sizes are different lines (`NBT` and `NBTM`).

## 3. Bring it into a scene
Work in **your own scene file** (a studio set or a new file). Never save into `Assets/`, and never rename anything that came from the library.

**By hand:** Preferences → File Paths → Asset Libraries → add the folder that holds the `.blend` files and `blender_assets.cats.txt`. Then in the Asset Browser pick a brand, a category and a line, and drag the shade in.
- **Append** (default) = real objects you can edit and animate. Use it for hero shots and motion.
- **Link** = a light, read-only instance. Use it for crowds, shelves and backgrounds. To swap the shade: Object Properties → Instancing → Collection.

**By script:**
```python
import bpy
lib = "<library root>/Assets/BBIA/BBIA Last Velvet Tint.blend"
with bpy.data.libraries.load(lib, link=False) as (src, dst):
    dst.collections = ["LVT_V05 Brick Velvet"]
col = dst.collections[0]
bpy.context.scene.collection.children.link(col)
root = next(o for o in col.objects if o.parent is None)       # move / rotate / scale this only
root.location = (0, 0, 0)
```
- Keep real scale. If a set needs a bigger product, move the camera, not the scale: materials such as volume, subsurface and glitter are tuned in millimetres.
- Several shades side by side: place each root by its `bcpp_size_mm` width plus a gap.

## 4. Motion
- Clips are muted NLA tracks on `…_Pivot` empties, so nothing moves on import. To use one: NLA Editor → unmute the track, then slide or scale the strip to your timing.
- Unmuting with Python in a file that is already open needs a depsgraph rebuild (re-open the file or add an object) before the clip plays.
- For your own motion, keyframe the **pivot** (cap pivot for open, root for the whole product). Do not keyframe parts directly.
- A clip shown as `-` in `bcpp_moving` has no motion yet. Animate that pivot by hand and tell the owner.

## 5. Look: studio, light, colour
- Studio sets already in the Blender project: `Studio/BBIA Tint Float Studio.blend` (4:5 floating set, silver-blue light painting) and `Studio/Livestream Studio.blend` (9:16 sale stage, no products). Append products into a **copy** of the set you need.
- **Colour management:** shade colours were approved under each line file's own scene settings (render engine, view transform). Use the same view transform for that line. If lines with different settings share one shot, check each shade against its thumbnail before you deliver.
- Final renders use Cycles.
  - **Clear plastics, glass and liquids:** Light Paths transmission ≥ 8 and total ≥ 12, or caps and gels turn dark.
  - **Macro:** real camera DOF in millimetre focus distances. Expect a very thin focus plane.
  - **Lighting:** a large soft key with rim or backlight, plus a reflection card for chrome and clear parts. Keep the set clean and in the brand palette, with no clutter.
- Do not change library materials for a look. If one must change (a wet look, for example), make a local copy of the material on the appended object and name it `<original>_Shot`.
- Logos you add yourself must come from the official files (hince: the outline SVG, never a font).

## 6. Render rules (owner)
- After every change, render a **preview** only (low resolution, few samples). Render at high quality only when the owner asks.
- Before any batch, say what you will render and how many frames or images, then wait for the OK. "Tạm ngưng" means stop every render, previews included.
- Review deliverables as a sheet: real or nukki photo | 3D render. Flag any detail you could not verify against the real product.

## 7. Web, AR and quick drafts
- Each shade also has a web GLB (Draco, Y-up, metres, origin at the base centre, product closed; clips are glTF animations with the same names) and a PNG thumbnail.
- The GLB is for previews, web and AR only:
  - procedural materials are baked;
  - flock tips are a smooth hull;
  - there is no fine bump or glitter relief.
- Never use the GLB for a final still or video; use the `.blend`.

## 8. Before you deliver
- The shade code and name in the file name match the catalog.
- Real scale is kept, the library files are untouched, and the scene file is saved next to the deliverable.
- The preview was approved before high quality. Report the render settings and the count rendered.
