"""Write the fridge's 3am text to /output/entry.txt."""
import os

LINE = "Know what I need at 3am? Closure. Preferably emotional, but the door will do."

os.umask(0o022)
out_dir = "/output"
if not os.path.isdir(out_dir):
    os.makedirs(out_dir, mode=0o755, exist_ok=True)
# Write exact UTF-8 text with no trailing newline.
out_path = os.path.join(out_dir, "entry.txt")
with open(out_path, "w", encoding="utf-8") as f:
    f.write(LINE)
os.chmod(out_path, 0o644)
