import os

# Homesick starship cook recipe entry: writes the entry text to entry.txt.
# Version v1.

ENTRY = "Grandpa's scallion pancakes, minus scallions. Mix flour, warm water, salt; rest 20 minutes while the ship hums in B-flat, almost his kitchen radio. Roll thin, brush with oil, scatter freeze-dried chives and pretend. Pan-fry till blistered. Tear, don't cut—he tore. Dip in soy and vinegar, 2 to 1. If the first one burns, that's his too. He always ate the burnt one so we wouldn't."

assert 1 <= len(ENTRY) <= 500, len(ENTRY)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
