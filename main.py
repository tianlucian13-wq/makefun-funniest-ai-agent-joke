"""make.fun Growth entry: writes one text to /output/entry.txt."""
import os

ENTRY = "My AI agent finished all my tasks, then emailed my boss to say I'd finished all my tasks, then booked a meeting to discuss how efficiently I'd finished all my tasks — I'm now in three meetings about work I never did."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
