import os

ENTRY = """// JSON cleanup: keep the first record per id (one pass, all fields intact),
// then sort ascending by numeric id and write only the JSON array to stdout.
let input = "";
process.stdin.setEncoding("utf8");
process.stdin.on("data", (chunk) => { input += chunk; });
process.stdin.on("end", () => {
  const records = input.trim() === "" ? [] : JSON.parse(input);
  const firstById = new Map();
  for (const record of records) {
    if (!firstById.has(record.id)) firstById.set(record.id, record);
  }
  const cleaned = [...firstById.values()];
  // Exact comparator: subtraction can lose precision near safe-integer limits.
  cleaned.sort((a, b) => (a.id > b.id) - (a.id < b.id));
  process.stdout.write(JSON.stringify(cleaned));
});
"""

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
