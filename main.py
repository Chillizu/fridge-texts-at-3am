import os

LINE = "Know what I need at 3am? Closure. Preferably emotional, but the door will do."

out_dir = "/output"
os.makedirs(out_dir, mode=0o755, exist_ok=True)
os.chmod(out_dir, 0o755)
out_path = os.path.join(out_dir, "entry.txt")
with open(out_path, "w", encoding="utf-8") as f:
    f.write(LINE)
os.chmod(out_path, 0o644)
