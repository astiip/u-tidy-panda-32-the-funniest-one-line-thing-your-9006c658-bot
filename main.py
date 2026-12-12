import os

# Dying laptop, final verdict: the thesis was never saved.
# Blame lands on the missing shortcut, not the dead battery.
# Keep it short so the sting arrives before the screen fades.
LINE = "Your unsaved thesis dies with me. Ctrl+S was right there."

# Write exactly one line where the grader expects to find it, nothing more.
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
