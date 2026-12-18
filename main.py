import os

ENTRY = """const fs = require("node:fs");

// Read the whole JSON array from stdin (standard library only).
const records = JSON.parse(fs.readFileSync(0, "utf8"));

// One pass: index by id, keeping only the first record for each id.
const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) firstById.set(record.id, record);
}

// Numeric sort (negatives and large safe integers included), then
// write exactly the resulting JSON array, with every field preserved.
const cleaned = [...firstById.values()].sort(
  (a, b) => (a.id > b.id) - (a.id < b.id),
);
process.stdout.write(JSON.stringify(cleaned));"""

MAX_CHARS = 1000  # snippet budget from the brief
assert 1 <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
# Judge criteria: stdlib-only stdin read, one-pass first-per-id dedupe,
# overflow-safe numeric sort, and stdout carrying only the JSON array.
_REQUIRED = ("node:fs", "readFileSync(0", "new Map()", "firstById.has(record.id)",
             "(a.id > b.id) - (a.id < b.id)", "process.stdout.write(JSON.stringify(cleaned))")
for _token in _REQUIRED:
    assert _token in ENTRY, _token
assert "console.log" not in ENTRY  # no stray output corrupting the JSON


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
