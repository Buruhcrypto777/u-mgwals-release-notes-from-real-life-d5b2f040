import os

ENTRY = "BUG-301 — 3 a.m. wake-up marked 'working as intended' after 214 consecutive nights."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
