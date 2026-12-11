import os

# entry for make.fun revised after reading it back
ENTRY = "Sorry I'm late — I stood in the doorway for ten minutes arguing with a thought that turned out to be a grocery list."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
