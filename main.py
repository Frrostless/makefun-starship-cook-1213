import os

# Homesick starship cook recipe entry: writes the entry text to entry.txt.
# Version v3.

ENTRY = "Sister's birthday cake, year three. Crushed biscuits, cocoa, condensed milk, pressed into the lid of a storage tin. One candle from the emergency kit; blow it out before the smoke sensor files a report. She is 14 now, or 17—relativity keeps moving her birthday. I sing anyway, quietly, so the night shift won't join in. Save her the corner piece. I always save her the corner piece."

assert 1 <= len(ENTRY) <= 500, len(ENTRY)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
