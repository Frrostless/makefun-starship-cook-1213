import os

# Homesick starship cook recipe entry: writes the entry text to entry.txt.
# Version v4.

ENTRY = "Mother's tomato eggs, ship version. Rehydrate 2 tomato packets in half a cup of water; call it juice, don't look. Beat 3 powdered eggs with a spoon of condensed milk—she used sugar and never admitted it. Fry in galley oil till just set, fold tomatoes through, salt twice: once for taste, once because she always did. Serve over rice. Eat facing the wall where the window would be. Serves one, plus whoever she was feeding in her head."

assert 1 <= len(ENTRY) <= 500, len(ENTRY)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
