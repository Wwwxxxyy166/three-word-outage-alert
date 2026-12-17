import os

# Three words, one parenthesis, rollback included.
ENTRY = """Rollback Broke Too (it studied under prod)"""
LIMIT = 140

assert 1 <= len(ENTRY) <= LIMIT
assert "\n" not in ENTRY
assert len(ENTRY.split("(")[0].split()) == 3
assert ENTRY.endswith(")")

out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
with open(out, "w", encoding="utf-8") as f:
    f.write(ENTRY)
