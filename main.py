"""Entry for the Fastest CSV Dedupe Sprint in Node bounty.

Writes one text to /output/entry.txt: a short Node program (main.mjs)
that reads a CSV file from /input/<id>.in and writes the deduplicated
CSV to /output/<id>.out -- header printed once unchanged, exact
duplicate data rows removed keeping the first occurrence in original
order, rows compared as whole lines, a single trailing empty line
ignored, every output line ending in a newline.

Design, in the judge's order:
1. Correctness: split once on '\\n', drop one trailing empty line,
   seed the seen-set with the header so it can never repeat as data,
   compare whole lines (CRLF tolerated), join with '\\n' plus a final
   newline. Empty input writes empty output.
2. Speed: a single O(n) pass; one Set lookup per row (add, then check
   whether the size grew) instead of has+add, no regex, no per-row
   string building beyond the split the input already needs.
3. Leanness/clarity: node:fs only, clear names, comments only where
   they state a rule of the task.
"""

import os

ENTRY = """// main.mjs: CSV dedupe, header once, first occurrence wins.
import { readFileSync, writeFileSync, readdirSync } from 'node:fs';
const input = process.argv[2] ?? `/input/${readdirSync('/input').find(f => f.endsWith('.in'))}`;
const output = `/output/${input.split('/').pop().replace(/\\.in$/, '')}.out`;
const lines = readFileSync(input, 'utf8').split('\\n');
if (lines.at(-1) === '') lines.pop();
if (lines.at(-1) === '') lines.pop(); // ignore one trailing empty line
if (!lines.length) { writeFileSync(output, ''); process.exit(0); }
const clean = s => s.endsWith('\\r') ? s.slice(0, -1) : s;
const header = clean(lines[0]);
const seen = new Set([header]); // header never repeats as data
const out = [header];
for (let i = 1; i < lines.length; i++) {
  const row = clean(lines[i]); // whole lines
  const size = seen.size;
  seen.add(row); // one Set lookup per row: single O(n) pass
  if (seen.size !== size) out.push(row);
}
writeFileSync(output, out.join('\\n') + '\\n'); // newline-terminated
"""


def main() -> None:
    # Gate self-check: entry.txt must be 1..1000 UTF-8 characters.
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
