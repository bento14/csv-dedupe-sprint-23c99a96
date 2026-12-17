# Candidates — csv-dedupe-23c99a96

Skill: eval-frameworks (sliced task dataset, deterministic exact-match
grader, reproducible runner, per-slice metrics, head-to-head variant
gate; no aggregate-only reporting).

## Variants (head-to-head, same harness)
- A size-trick (chosen): one Set lookup per row — `seen.add(row)`, keep
  the row iff `seen.size` grew. Single O(n) pass.
- B has+add: two lookups per new row. Equally correct, more work per row.
- C `out.includes(row)`: O(n^2); 20k rows 50% dup median 328ms vs
  3.4ms for A (~100x slower), skipped at 1M rows. Rejected.

## Correctness slices (exact match, entry program run as main.mjs)
15/15 PASS: basic-dup, no-dup, all-dup, header-as-data (header seeded
in seen-set, never repeats), trailing-empty (one ignored),
double-trailing (one kept), no-final-newline, header-only,
header-only-noeol, empty, crlf, middle-empty, quoted-commas,
spaces-significant, order-kept.

## Perf slices (median of 5, split+join included, this machine)
- 1M rows 50% dup: A 465ms, B 543ms.
- 1M rows 0% dup: A 1480ms, B 856ms (noisy shared machine; earlier run
  A 993ms vs B 1303ms — both O(n) Set variants, order flips under load;
  A kept for the one-lookup-per-row guarantee).
- 20k rows 50% dup: A 3.4ms, B 3.5ms, C 328ms.

## Gate
Entry text 996 characters (limit 1..1000), UTF-8, not whitespace-only;
`main.py` asserts this before writing `/output/entry.txt`.
