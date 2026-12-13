import os

# Homesick starship cook recipe entry: writes the entry text to entry.txt.
# Version v2.

ENTRY = "Auntie's plum soup without plums. Simmer dried hibiscus and 4 sugar cubes in 2 cups water till it turns the red of her porch light. Add lemon powder, a pinch of salt, ice from the coolant tray (the clean one). She served it when the heat broke us. Out here nothing breaks the heat; the ship is always 21 degrees. Drink it cold anyway. Homesickness is a temperature you set yourself."

assert 1 <= len(ENTRY) <= 500, len(ENTRY)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
