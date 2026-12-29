import os

LINE = "Hozier, 'Work Song': 412 plays in three years, always the last 40 seconds on the 11:47 night bus home from the hospital, where I still hear my sister humming the harmony she invented beside me."

assert LINE.isascii()
assert 1 <= len(LINE) <= 200

out_dir = os.environ.get("OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="ascii") as f:
    f.write(LINE)
