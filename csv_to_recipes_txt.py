import csv
import ast
import sys

# Increase field size limit for large fields (ingredients/directions lists)
csv.field_size_limit(sys.maxsize)

INPUT_CSV = 'recipes.csv'        # path to your RecipeNLG csv
OUTPUT_TXT = 'recipes.txt'       # output file for training
MAX_RECIPES = 5000                # limit recipes (set to None for all)
MAX_OUTPUT_BYTES = 1_000_000      # stop once output reaches ~1MB (set to None to disable)

def parse_list_field(field):
    """RecipeNLG stores ingredients/directions as stringified Python lists."""
    try:
        items = ast.literal_eval(field)
        if isinstance(items, list):
            return items
    except (ValueError, SyntaxError):
        pass
    # fallback: just return as single item
    return [field]

def format_recipe(title, ingredients, directions):
    lines = []
    lines.append(f"Recipe: {title.strip()}")
    lines.append("Ingredients:")
    for ing in ingredients:
        ing = ing.strip()
        if ing:
            lines.append(f"- {ing}")
    lines.append("Instructions:")
    for i, step in enumerate(directions, 1):
        step = step.strip()
        if step:
            lines.append(f"{i}. {step}")
    lines.append("###")
    return "\n".join(lines)

def main():
    count = 0
    bytes_written = 0
    with open(INPUT_CSV, 'r', encoding='utf-8', newline='') as infile, \
         open(OUTPUT_TXT, 'w', encoding='utf-8') as outfile:

        reader = csv.DictReader(infile)

        # RecipeNLG columns: title, ingredients, directions, link, source, NER
        for row in reader:
            title = row.get('title', '')
            ingredients_raw = row.get('ingredients', '[]')
            directions_raw = row.get('directions', '[]')

            if not title:
                continue

            ingredients = parse_list_field(ingredients_raw)
            directions = parse_list_field(directions_raw)

            if not ingredients or not directions:
                continue

            recipe_text = format_recipe(title, ingredients, directions)
            outfile.write(recipe_text + "\n")
            bytes_written += len(recipe_text.encode('utf-8')) + 1

            count += 1
            if count % 50000 == 0:
                print(f"Processed {count} recipes...")

            if MAX_RECIPES is not None and count >= MAX_RECIPES:
                break

            if MAX_OUTPUT_BYTES is not None and bytes_written >= MAX_OUTPUT_BYTES:
                print(f"Reached ~{bytes_written} bytes, stopping.")
                break

    print(f"Done. Wrote {count} recipes to {OUTPUT_TXT}")

if __name__ == '__main__':
    main()
