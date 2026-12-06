"""One-off script: append new ingredients to src/data/data/ingredients.json.

Density is derived from a typical weight per US cup (236.588 ml) or per US teaspoon
(4.929 ml) as published in USDA FoodData Central household measures and common
baking weight charts. Run once from the repo root: python scripts/add-ingredients-2026-12.py
"""
import json
from pathlib import Path

CUP_ML = 236.5882365
TSP_ML = 4.92892159

USDA = "USDA FoodData Central household measures."
BAKING = "Published baking ingredient weight charts."

# slug, name, synonyms, category, grams, per ("cup"|"tsp"), note, source
NEW = [
    # baking
    ("rice-flour", "Rice flour", ["white rice flour"], "baking", 158, "cup", "Finely milled white rice flour; gluten-free baking staple. Brown rice flour weighs about the same.", USDA),
    ("coconut-flour", "Coconut flour", [], "baking", 112, "cup", "Very absorbent and light; recipes use far less of it than wheat flour.", BAKING),
    ("oat-flour", "Oat flour", [], "baking", 92, "cup", "Homemade oat flour from blended oats is fluffier and can weigh less.", BAKING),
    ("rye-flour", "Rye flour", ["medium rye flour"], "baking", 106, "cup", "Medium rye; dark and pumpernickel rye flours are similar by weight.", BAKING),
    ("semolina", "Semolina", ["semolina flour"], "baking", 163, "cup", "Coarse durum wheat; heavier per cup than all-purpose flour.", BAKING),
    ("tapioca-starch", "Tapioca starch", ["tapioca flour"], "baking", 113, "cup", "Light, fine starch used for thickening and gluten-free blends.", BAKING),
    ("potato-starch", "Potato starch", [], "baking", 152, "cup", "Much denser than tapioca starch - do not swap them cup for cup.", BAKING),
    ("arrowroot", "Arrowroot powder", ["arrowroot starch"], "baking", 128, "cup", "Neutral-flavored thickener; use about the same weight as cornstarch.", BAKING),
    ("vital-wheat-gluten", "Vital wheat gluten", [], "baking", 120, "cup", "Concentrated wheat protein used to strengthen bread dough.", BAKING),
    ("buckwheat-flour", "Buckwheat flour", [], "baking", 120, "cup", "Gluten-free despite the name; earthy flavor.", BAKING),
    ("chickpea-flour", "Chickpea flour", ["gram flour", "besan"], "baking", 92, "cup", "Sift before measuring; it clumps easily.", USDA),
    ("self-rising-flour", "Self-rising flour", [], "baking", 113, "cup", "Contains baking powder and salt; slightly lighter than all-purpose flour per cup.", BAKING),
    ("cream-of-tartar", "Cream of tartar", ["potassium bitartrate"], "baking", 3.1, "tsp", "Usually measured by the teaspoon to stabilize egg whites.", USDA),
    ("matcha-powder", "Matcha powder", ["green tea powder"], "baking", 2.0, "tsp", "Very light powder; sift to avoid lumps.", BAKING),
    ("coconut-sugar", "Coconut sugar", [], "baking", 150, "cup", "Coarser and lighter than granulated sugar by volume.", BAKING),
    ("turbinado-sugar", "Turbinado sugar", ["raw sugar", "demerara"], "baking", 180, "cup", "Large crystals pack less tightly than granulated sugar.", BAKING),
    ("superfine-sugar", "Superfine sugar", ["caster sugar", "baker's sugar"], "baking", 190, "cup", "Finer crystals pack slightly tighter than granulated sugar.", BAKING),
    ("shredded-coconut", "Shredded coconut", ["sweetened coconut flakes"], "baking", 85, "cup", "Sweetened shredded coconut, lightly packed. Unsweetened desiccated is a little lighter.", BAKING),
    ("raisins", "Raisins", [], "baking", 149, "cup", "Loosely packed; pressing them down adds weight quickly.", BAKING),
    ("dried-cranberries", "Dried cranberries", ["craisins"], "baking", 113, "cup", "Sweetened dried cranberries, loosely packed.", BAKING),
    ("white-chocolate-chips", "White chocolate chips", [], "baking", 170, "cup", "Same weight per cup as standard semisweet chips.", BAKING),
    ("milk-powder", "Nonfat dry milk powder", ["powdered milk"], "baking", 140, "cup", "Instant milk powder; non-instant powder is denser.", BAKING),
    # dairy
    ("buttermilk", "Buttermilk", [], "dairy", 242, "cup", "Slightly denser than water; measure like milk.", USDA),
    ("evaporated-milk", "Evaporated milk", [], "dairy", 252, "cup", "Concentrated milk; not the same as sweetened condensed milk.", USDA),
    ("cottage-cheese", "Cottage cheese", [], "dairy", 226, "cup", "Small-curd, 4% fat. Large curd packs with more air.", USDA),
    ("shredded-mozzarella", "Shredded mozzarella", [], "dairy", 112, "cup", "Loosely packed shreds; packing can add 20% or more.", USDA),
    ("crumbled-feta", "Crumbled feta", [], "dairy", 150, "cup", "Loosely filled crumbles.", USDA),
    ("almond-milk", "Almond milk", [], "dairy", 240, "cup", "Unsweetened almond milk; measure like water.", USDA),
    ("oat-milk", "Oat milk", [], "dairy", 244, "cup", "Barista blends with added oil weigh about the same.", USDA),
    ("coconut-milk", "Coconut milk (canned)", [], "dairy", 226, "cup", "Stir canned coconut milk well; the cream separates.", USDA),
    # oils & fats
    ("ghee", "Ghee", ["clarified butter"], "oils-fats", 213, "cup", "Measured melted; ghee is lighter than solid butter because the water is removed.", USDA),
    ("margarine", "Margarine", [], "oils-fats", 227, "cup", "Stick margarine weighs the same per cup as butter.", USDA),
    # legumes
    ("lentils", "Lentils (dry)", ["red lentils", "green lentils", "brown lentils"], "legumes", 192, "cup", "Dry, uncooked lentils. One cup dry yields about 2.5 cups cooked.", USDA),
    ("chickpeas-dry", "Chickpeas (dry)", ["garbanzo beans"], "legumes", 200, "cup", "Dry, uncooked chickpeas. They roughly triple in volume when cooked.", USDA),
    ("black-beans-dry", "Black beans (dry)", [], "legumes", 194, "cup", "Dry, uncooked beans.", USDA),
    # grains
    ("millet", "Millet", [], "grains", 200, "cup", "Raw hulled millet.", USDA),
    ("wild-rice", "Wild rice", [], "grains", 160, "cup", "Raw wild rice; long grains leave more air gaps.", USDA),
    ("polenta", "Polenta", ["coarse cornmeal", "corn grits"], "grains", 160, "cup", "Coarse-ground dry polenta. Fine cornmeal is lighter per cup.", USDA),
    ("elbow-macaroni", "Elbow macaroni (dry)", ["macaroni"], "grains", 105, "cup", "Dry pasta shapes trap air - weigh pasta when accuracy matters.", USDA),
    ("cooked-white-rice", "Cooked white rice", [], "grains", 158, "cup", "Long-grain white rice, cooked and loosely fluffed.", USDA),
    ("cooked-quinoa", "Cooked quinoa", [], "grains", 185, "cup", "Cooked and fluffed quinoa.", USDA),
    # nuts & seeds
    ("cashews", "Cashews", [], "nuts-seeds", 137, "cup", "Whole cashews; chopped cashews weigh more per cup.", USDA),
    ("pistachios", "Pistachios (shelled)", [], "nuts-seeds", 123, "cup", "Shelled kernels.", USDA),
    ("hazelnuts", "Hazelnuts", ["filberts"], "nuts-seeds", 135, "cup", "Whole hazelnuts.", USDA),
    ("pumpkin-seeds", "Pumpkin seeds", ["pepitas"], "nuts-seeds", 129, "cup", "Hulled pepitas.", USDA),
    ("hemp-seeds", "Hemp seeds (hulled)", ["hemp hearts"], "nuts-seeds", 160, "cup", "Hulled hemp hearts.", USDA),
    ("almond-butter", "Almond butter", [], "nuts-seeds", 256, "cup", "Stir natural almond butter before measuring.", USDA),
    ("tahini", "Tahini", ["sesame paste"], "nuts-seeds", 240, "cup", "Stir well; the oil separates and changes density.", USDA),
    ("sliced-almonds", "Sliced almonds", [], "nuts-seeds", 92, "cup", "Thin slices hold a lot of air - much lighter than whole almonds.", USDA),
    # spices
    ("ground-ginger", "Ground ginger", [], "spices", 1.8, "tsp", "Dried ground ginger, not fresh.", USDA),
    ("ground-nutmeg", "Ground nutmeg", [], "spices", 2.2, "tsp", "Freshly grated nutmeg is fluffier and lighter.", USDA),
    ("ground-turmeric", "Ground turmeric", [], "spices", 3.0, "tsp", "Dense, fine powder.", USDA),
    ("dried-oregano", "Dried oregano", [], "spices", 1.0, "tsp", "Leaf oregano; ground oregano is about twice as heavy.", USDA),
    ("vanilla-extract", "Vanilla extract", [], "spices", 4.2, "tsp", "Alcohol-based, so slightly lighter than water.", USDA),
    ("minced-garlic", "Minced garlic", ["garlic"], "spices", 2.8, "tsp", "Fresh minced garlic. One clove is roughly 1 teaspoon minced.", USDA),
    # liquids & condiments
    ("mayonnaise", "Mayonnaise", ["mayo"], "liquids", 220, "cup", "Full-fat mayonnaise; light mayo is slightly heavier.", USDA),
    ("fish-sauce", "Fish sauce", [], "liquids", 288, "cup", "Salty and dense - heavier than water.", USDA),
    ("apple-cider-vinegar", "Apple cider vinegar", ["ACV"], "liquids", 239, "cup", "Nearly the same density as water.", USDA),
    ("lime-juice", "Lime juice", [], "liquids", 242, "cup", "Fresh lime juice.", USDA),
    ("balsamic-vinegar", "Balsamic vinegar", [], "liquids", 255, "cup", "Sugars make it denser than other vinegars; reduced glaze is heavier still.", USDA),
    ("tomato-paste", "Tomato paste", [], "liquids", 262, "cup", "Thick concentrate; level spoons carefully.", USDA),
    ("applesauce", "Applesauce", [], "liquids", 244, "cup", "Unsweetened applesauce; a common oil and egg substitute in baking.", USDA),
    ("pumpkin-puree", "Pumpkin puree", ["canned pumpkin"], "liquids", 245, "cup", "Plain canned pumpkin, not pumpkin pie filling.", USDA),
    ("mashed-banana", "Mashed banana", [], "liquids", 225, "cup", "About 2-3 medium ripe bananas make one cup mashed.", USDA),
    ("jam", "Jam", ["jelly", "preserves"], "liquids", 320, "cup", "Fruit jam or preserves; much denser than water because of sugar.", USDA),
]


def density(grams: float, per: str) -> float:
    ml = CUP_ML if per == "cup" else TSP_ML
    return round(grams / ml, 2)


NL = "\r\n"


def to_block(entry: dict) -> str:
    """Format one entry in the file's existing style (2-space indent, inline arrays, CRLF)."""
    j = lambda v: json.dumps(v, ensure_ascii=False)
    d = entry["density_g_ml"]
    lines = [
        "  {",
        f'    "slug": {j(entry["slug"])},',
        f'    "name": {j(entry["name"])},',
        f'    "synonyms": {j(entry["synonyms"])},',
        f'    "category": {j(entry["category"])},',
        '    "defaultVariant": "default",',
        f'    "variants": [{{"key": "default", "label": "Standard", "density_g_ml": {d}}}],',
        f'    "notes": {j(entry["notes"])},',
        f'    "sources": {j(entry["sources"])}',
        "  }",
    ]
    return NL.join(lines)


def main() -> None:
    path = Path("src/data/data/ingredients.json")
    raw = path.read_bytes().decode("utf-8")
    data = json.loads(raw)
    existing = {item["slug"] for item in data}
    blocks = []
    for slug, name, syn, cat, grams, per, note, src in NEW:
        if slug in existing:
            continue
        blocks.append(to_block({
            "slug": slug, "name": name, "synonyms": syn, "category": cat,
            "density_g_ml": density(grams, per), "notes": note, "sources": [src],
        }))
    if not blocks:
        print("nothing to add")
        return
    body = raw.rstrip()
    assert body.endswith("]")
    body = body[:-1].rstrip()
    out = body + "," + NL + ("," + NL).join(blocks) + NL + "]" + NL
    json.loads(out)  # validate
    path.write_bytes(out.encode("utf-8"))
    print(f"added {len(blocks)}, total {len(data) + len(blocks)}")


if __name__ == "__main__":
    main()
