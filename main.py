import os

# Last words, laptop voice: blame the unsaved file, not the battery.
# Short on purpose: the punchline lands before the screen goes dark.
LINE = "Your unsaved thesis dies with me. Ctrl+S was right there."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
