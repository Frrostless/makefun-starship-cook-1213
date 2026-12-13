import os

# Homesick starship cook recipe entry: writes the entry text to entry.txt.
# Final version v5.

ENTRY = "Grandma's dumplings, galley edition. Flour-and-water wrappers, rolled with a coolant canister. Filling: rehydrated cabbage, protein crumble, ginger powder, too much white pepper—she measured pepper by mood. Pleat 12, boil till they float, then one minute more, her rule. She counted mine and said the ugly ones taste honest. There are 12. I counted twice. Nobody here knows why that matters, so I eat slowly."

assert 1 <= len(ENTRY) <= 500, len(ENTRY)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
