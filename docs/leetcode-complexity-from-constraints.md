# Picking a time complexity from the input constraints

Read the **Constraints** section before writing any code. The largest input size tells you
the slowest algorithm that will still pass the time limit.

## The rule of thumb

A judge runs roughly **10⁸ simple operations per second** in C++/Java, and roughly
**10⁷ in Python**. LeetCode gives slower languages more time, but plan with the Python number.
Put the largest `n` into your Big-O and check the result:

- about 10⁷ or less → safe
- about 10⁸ → risky in Python
- 10⁹ or more → Time Limit Exceeded (TLE)

| Largest `n` | Slowest complexity that passes | Typical approach |
|---|---|---|
| ≤ 10–12 | O(n!) | try every ordering (permutations) |
| ≤ 20–25 | O(2ⁿ) | try every subset |
| ≤ 100–500 | O(n³) | three nested loops |
| ≤ 10³–5·10³ | O(n²) | two nested loops (check every pair) |
| ≤ 10⁴ | O(n²) is borderline, O(n log n) is safe | pairs only if each step is cheap |
| ≤ 10⁵–10⁶ | O(n log n) or O(n) | sort first, or one pass with a dict or set |
| ≤ 10⁸ | O(n) with a very small constant, or better | maths or a single tight loop |
| ≤ 10⁹–10¹⁸ | O(log n) or O(1) | halve the range each step, or a formula |

## How to use it

1. Find the largest variable in the constraints (`nums.length`, `s.length`, number of strings × string length).
2. Write down the complexity of your first idea and put that `n` into it.
3. If the result is about 10⁸ or more, look for a faster idea **before** coding.
4. If the constraint is small, don't over-engineer: the simple solution is fine.

## Things to watch

- **Several inputs:** with `n` strings of length up to `m`, the real input size is `n·m`.
  O(n·m) means "read every character once".
- **Hidden costs inside a loop:** `x in list`, `list.index`, `s[i:j]` (slicing copies), `s + t`
  (concatenation builds a new string) and `sorted(...)` are not O(1). Put one inside a loop and
  O(n) becomes O(n²) or O(n² log n).
- **Small alphabet:** if the input is only lowercase letters, a count table has 26 slots,
  which is O(1) extra space.
- **Recursion depth:** Python's default limit is about 1000 calls, so deep recursion on large `n` fails.
- **Space limits matter too:** an O(n²) table with n = 10⁵ is 10¹⁰ cells, which is far too much memory.

## Examples from my log

| # | Constraint | Brute force | Verdict |
|---|---|---|---|
| 1 Two Sum | `n ≤ 10⁴` | O(n²) ≈ 10⁸ | borderline: passed, but the O(n) hashmap is the real answer |
| 217 Contains Duplicate | `n ≤ 10⁵` | O(n²) ≈ 10¹⁰ | TLE: needs a set (O(n)) or sorting (O(n log n)) |
| 242 Valid Anagram | `len ≤ 5·10⁴` | compare sorted strings, O(n log n) | fine; a count dict, O(n), is also fine |
| 205 Isomorphic Strings | `len ≤ 5·10⁴` | O(n) with two dicts | fine |
| 929 Unique Email Addresses | `≤ 100` emails, `≤ 100` chars each | at most 10⁴ characters | anything passes; write the clearest code |
