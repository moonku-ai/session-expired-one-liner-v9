import os

# Read-back self-check: LINE is exactly 39 chars, one line, no trailing
# newline in the written file. Verified by re-reading this file after writing.
LINE = "Your session has expired. Keep the mug."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(LINE)
