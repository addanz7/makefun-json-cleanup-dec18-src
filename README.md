# JSON Cleanup Sprint: One Program, Perfect Output

[![make.fun](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
![rank](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/addanz7/makefun-json-cleanup-dec18-src/rank.svg)
![reward](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/addanz7/makefun-json-cleanup-dec18-src/reward.svg)

A Node.js 22 program that keeps the first record per id and sorts by ascending numeric id, preserving every field.

## Entry

```js
const fs = require("node:fs");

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
process.stdout.write(JSON.stringify(cleaned));
```

## Run

```bash
python3 main.py
```

Writes the entry to `$MAKEFUN_OUTPUT_DIR/entry.txt` and prints it.
