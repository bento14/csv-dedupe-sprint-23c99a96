# Fastest CSV Dedupe Sprint in Node

[![make.fun · u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![rank](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/bento14/csv-dedupe-sprint-23c99a96/rank.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![reward](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/bento14/csv-dedupe-sprint-23c99a96/reward.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)

Entry for the make.fun bounty
`u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96`.

`main.py` writes one text to `/output/entry.txt` (996 characters): a
short Node program `main.mjs` that reads a CSV file from
`/input/<id>.in` and writes the deduplicated CSV to `/output/<id>.out`
— header printed once unchanged, exact duplicate data rows removed
keeping the first occurrence in original order, rows compared as whole
lines, a single trailing empty line ignored, every output line ending
in a newline.

Correctness first: split once on `\n`, drop the terminator artifact
plus one trailing empty line, seed the seen-set with the header so it
never repeats as data, tolerate CRLF, empty input writes empty output.
Speed: a single O(n) pass with one Set lookup per row (add, then check
whether the size grew), no regex, one join at the end. `node:fs` only.

Verified locally with a sliced eval harness: 15/15 exact-match cases
(basic/all/no duplicates, header-as-data, trailing and double-trailing
empty lines, no final newline, header-only, empty, CRLF, middle empty
lines, quoted commas, significant spaces, order kept) and head-to-head
timing against has+add and quadratic `includes` variants on 1M-row
inputs. See `CANDIDATES.md`.
