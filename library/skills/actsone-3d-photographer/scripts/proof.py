"""Make a local comparison sheet and a file receipt. Python 3 + Pillow.
Input images are read-only. No uploads, automatic acceptance or colour correction.
"""
import argparse
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageOps, ImageStat, ImageCms
from io import BytesIO


def load(path):
    with Image.open(path) as f:
        img = ImageOps.exif_transpose(f)
        rgba = img.convert("RGBA")
        rgb = img.convert("RGB")
        icc = img.info.get("icc_profile")
        if icc:
            rgb = ImageCms.profileToProfile(rgb, ImageCms.ImageCmsProfile(BytesIO(icc)),
                                            ImageCms.createProfile("sRGB"), outputMode="RGB")
        rgb.putalpha(rgba.getchannel("A"))
        return rgb, "converted to sRGB" if icc else "assumed sRGB"


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out", required=True, type=Path, help="New folder for this proof")
    p.add_argument("--sku", action="append", required=True, help="Repeat for each SKU in the shot")
    p.add_argument("--reference", type=Path)
    p.add_argument("--nukki", type=Path, action="append", default=[])
    p.add_argument("--clay", type=Path, required=True)
    p.add_argument("--render", type=Path, required=True)
    p.add_argument("--realistic", type=Path)
    p.add_argument("--style", type=Path)
    p.add_argument("--source-id", help="Selected Flow media ID for the realistic pass")
    p.add_argument("--style-id", help="Selected Flow media ID for the optional restyle")
    p.add_argument("--sample", action="append", default=[], metavar="stage:part:x0,y0,x1,y1",
                   help="Pixel box in the oriented original. Example stage names: nukki1, render, realistic.")
    a = p.parse_args()
    if a.out.exists():
        p.error("Choose a fresh output directory. Existing proofs are preserved.")
    if a.style and not a.realistic:
        p.error("Style needs the matching realistic pass.")
    if (a.source_id and not a.realistic) or (a.style_id and not a.style):
        p.error("A media ID must have a corresponding image.")
    if a.nukki and len(a.nukki) != len(a.sku):
        p.error("Give one nukki per SKU in the same order or omit the nukki set.")
    images = {"reference": a.reference, **{f"nukki{i+1}": f for i, f in enumerate(a.nukki)},
              "clay": a.clay, "render": a.render, "realistic": a.realistic, "style": a.style}
    samples = {}
    for entry in a.sample:
        stage, part, coords = entry.split(":")
        if not images.get(stage) or (stage, part) in samples:
            p.error("Unknown stage or duplicate sample: " + entry)
        samples[stage, part] = tuple(map(int, coords.split(",")))
    records, thumbs, seen, warnings = {}, [], set(), []
    ref_ratio = None
    for stage, f in images.items():
        if not f:
            continue
        im, profile = load(f)
        w, h = im.size
        digest = hashlib.sha256(f.read_bytes()).hexdigest()
        record = dict(file=f.name, sha256=digest, size=[w, h], profile=profile)
        if stage.startswith("nukki"):
            record["sku"] = a.sku[int(stage[5:])-1]
        if stage in ("clay", "render", "realistic", "style"):
            if digest in seen:
                p.error(f"{stage}: identical source file used for two stages.")
            seen.add(digest)
            if not ref_ratio:
                ref_ratio = w / h
            if stage == "render" and [w, h] != records["clay"]["size"]:
                p.error("Clay and render need the same pixel canvas.")
            if abs(w / h / ref_ratio - 1) > .01:
                warnings.append(f"{stage}: aspect differs from Clay by more than 1%. Review the crop.")
        if stage in ("realistic", "style"):
            record["media_id"] = a.source_id if stage == "realistic" else a.style_id
            if not record["media_id"]:
                warnings.append(stage + ": add the media ID if this result came from Flow.")
        for (key, part), box in samples.items():
            if key != stage:
                continue
            if not (len(box) == 4 and 0 <= box[0] < box[2] <= w and 0 <= box[1] < box[3] <= h):
                p.error(f"{key}/{part}: sample outside {w}x{h}")
            patch = im.crop(box)
            mask = patch.getchannel("A").point(lambda x: 255 if x >= 250 else 0)
            if not mask.getbbox():
                p.error(f"{key}/{part}: no opaque pixels")
            record.setdefault("sRGB", {})[part] = dict(box=box, median=ImageStat.Stat(
                patch.convert("RGB"), mask).median)
        records[stage] = record
        im.thumbnail((344, 448), Image.Resampling.LANCZOS)
        thumbs.append((stage, im, w, h))
    cols = len(thumbs) if len(thumbs) <= 5 else (len(thumbs)+1)//2 if len(thumbs) <= 10 else 5
    sheet = Image.new("RGB", (cols * 368, ((len(thumbs)+cols-1)//cols)*516), "#f4f3ef")
    d = ImageDraw.Draw(sheet)
    for i, (stage, im, w, h) in enumerate(thumbs):
        x, y = i % cols * 368, i // cols * 516
        d.text((x+12, y+9), stage.upper()+"   "+records[stage].get("sku",""), fill="#125d5a", font_size=16)
        d.text((x+12, y+484), f"{w} x {h}", fill="#393934", font_size=14)
        sheet.paste(im, (x+(368-im.width)//2, y+34+(448-im.height)//2), im)
    receipt = dict(sku=a.sku, stages=records, warnings=warnings, review="pending visual check")
    a.out.mkdir(parents=True, exist_ok=False)
    sheet.save(a.out / "proof.jpg", quality=91)
    (a.out / "proof.json").write_text(json.dumps(receipt, ensure_ascii=False, indent=2), encoding="utf-8")
    print(a.out, *warnings, sep="\n")


if __name__ == "__main__":
    main()
