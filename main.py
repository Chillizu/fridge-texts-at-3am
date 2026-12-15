"""Write the fridge's 3am text to /output/entry.txt."""
import os

LINE = "Know what I need at 3am? Closure. Preferably emotional, but the door will do."

out_dir = "/output"
# The grader reads /output as another user, so keep it world-readable.
os.umask(0o022)
os.makedirs(out_dir, mode=0o755, exist_ok=True)
os.chmod(out_dir, 0o755)
# Write exact UTF-8 text with no trailing newline.
out_path = os.path.join(out_dir, "entry.txt")
with open(out_path, "w", encoding="utf-8") as f:
    f.write(LINE)
os.chmod(out_path, 0o644)
