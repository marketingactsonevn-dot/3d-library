"""Join explicit library SKUs to one local KV archive unit. Read-only, never applies a theme."""
import argparse
import json
import re
from pathlib import Path

# Only use known mappings. Several 3D line codes differ from the archive keys.
KEYS = dict(AP="aeg", CTB="cb", PB="ecpb", GLT="gt", NP="nlp", OGT="og", RWWL="rtwl",
            JGL="jtglb", NBT="nb", NBTM="nbm", RGGT="rgt", CMP="cmpc", SSG="ssgc",
            SSM="ssmc", RB="tdrb", LVB="lvlt")


def norm(text):
    return re.sub(r"[\W_]", "", text.casefold())


def check(catalog, folder, unit, skus):
    archive = json.loads((folder / "index.json").read_text(encoding="utf-8"))
    units = {u["id"]: u for u in archive["units"]}
    u = units[unit]
    recipes = ["brand/BRAND.md", "FORMATS.md"]
    codes = {line["line_code"]: line for line in catalog["lines"]}
    results = []
    for sku in skus:
        prefix, code = sku.split("_", 1)
        line = codes[prefix]
        if line["brand"] != archive["brand"]:
            raise ValueError(f"{sku}: brand differs from KV")
        found = [s for s in line["shades"] if s["code"] == code]
        if len(found) != 1:
            raise ValueError(f"{sku}: no unique 3D shade")
        name = found[0]["name"]
        key = KEYS.get(prefix, prefix.lower())
        if key not in units or units[key]["kind"] != "line":
            raise ValueError(f"{sku}: check the line in the KV archive manually")
        if key not in ([unit] if u["kind"] == "line" else u["lines"]):
            raise ValueError(f"{sku}: {key} is not a line of {unit}")
        chain = [units[key]]
        if chain[0].get("extends"):
            chain.insert(0, units[chain[0]["extends"]])
        for base in chain:
            recipes.extend((base["board"], base["md"]))
        if prefix == "LVB" and unit != "lvlt_black":
            raise ValueError("Check Black Edition with its collection, not a generic lip tint.")
        if prefix == "RB":
            if ("Chill Voyage" in name) != (unit == "rgt_26ss_chill_voyage"):
                raise ValueError(f"{sku}: check standard and Chill Voyage packaging")
            code, name = name.removesuffix(" Chill Voyage").split(" ", 1)
        scoped = [(c, n) for c, n, k in u["shades"]
                  if k == key or (not k and (u["kind"] == "line" or u["lines"] == [key]))]
        matches = [(c, n) for c, n in scoped if (not c or c == code) and norm(n) == norm(name)]
        results.append({"sku": sku, "name": found[0]["name"], "line": key,
                        "status": "match" if len(matches) == 1 else "review",
                        "KV": matches or [(c, n) for c, n in scoped if c == code or norm(n) == norm(name)]})
    recipes.extend((u["board"], u["md"], u["data"]))
    for rel in recipes:
        if not (folder / rel).is_file():
            raise FileNotFoundError(rel)
    return {"brand": archive["brand"], "unit": unit, "open": list(dict.fromkeys(recipes)), "products": results}


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("catalog", type=Path)
    p.add_argument("brand_folder", type=Path)
    p.add_argument("unit")
    p.add_argument("skus", nargs="+")
    a = p.parse_args()
    try:
        data = check(json.loads(a.catalog.read_text(encoding="utf-8")), a.brand_folder, a.unit, a.skus)
    except (KeyError, OSError, ValueError) as e:
        p.error(str(e))
    print(json.dumps(data, indent=2, ensure_ascii=False))
    if any(s["status"] == "review" for s in data["products"]):
        raise SystemExit(1)
