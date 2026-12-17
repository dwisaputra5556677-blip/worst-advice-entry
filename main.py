import os
ENTRY = "'Just wing the presentation' — I winged it straight into reading my own apology slide out loud."
def validate(entry):
    assert 1 <= len(entry) <= 140, "gate 1-140 chars"
    assert entry.strip(), "not blank"

validate(ENTRY)
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")
print(ENTRY)
