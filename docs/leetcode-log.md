# LeetCode tracker

66 problems · ⭐ = 33-problem fast track · which calendar week each topic falls in: [timeline](timeline.md).

**Status key:** ⬜ not started · 🟡 attempted · ✅ solved alone, so re-solve once on day 7 · 🔁 needed a hint or the solution, so re-solve on day 3 and day 7
**Solved alone?** `Y` · `Hint` · `Read solution`
**Rules:** no AI while solving. Stuck for 25 min → ask Claude for one hint (never code) → after 10 more min, read a solution, close it, and rewrite it from memory.
**Before coding:** read the constraints and choose your target complexity ([cheat sheet](leetcode-complexity-from-constraints.md)).

## Progress

| Week | Topic | Done / Total |
|---|---|---|
| 1 | Arrays and hashing I | 6 / 6 |
| 2 | Arrays and hashing II + strings | 6 / 6 |
| 3 | Two pointers + sliding window | 2 / 6 |
| 4 | Stack and queue | 0 / 7 |
| 5 | Binary search + linked lists | 0 / 7 |
| 6 | Trees | 0 / 6 |
| 7 | Heaps + intervals | 0 / 7 |
| 8 | Graphs | 0 / 7 |
| 9 | Design + SRE-style parsing | 0 / 9 |
| 10 | Prefix sums + DP | 0 / 5 |
| **Total** | | **14 / 66** |

**Milestones:** in the [timeline](timeline.md) (weeks 4, 8 and 12).

## Problems

### Week 1: Arrays and hashing I (warm-up)

| # | Problem | Diff | ⭐ | Status | Best time (min) | Solved alone? | Re-solve day 3 | Re-solve day 7 | Key idea (my words) |
|---|---|---|---|---|---|---|---|---|---|
| [1](https://leetcode.com/problems/two-sum/) | Two Sum | 🟢 | ⭐ | 🔁 | | Read solution | ☑ 2026-12-05 | ☐ 2026-12-08 | Check before insert so a number cannot be paired with itself; using a hashmap reduces time O(n²) → O(n), but with extra space O(1) → O(n); for each number, ask "have I seen `target - value` before?"; dict key is what I want to look up, and value is what it should return |
| [217](https://leetcode.com/problems/contains-duplicate/) | Contains Duplicate | 🟢 | ⭐ | ✅ | | Y | — | ☐ 2026-12-09 | Using a set helps identify duplicates, with extra space O(n); insert and search on a set are O(1) on average |
| [242](https://leetcode.com/problems/valid-anagram/) | Valid Anagram | 🟢 | ⭐ | ✅ | | Y | — | ☐ 2026-12-12 | dict counts chars, O(n) time, O(1) space because lower case alphabets are fixed 26 character |
| [387](https://leetcode.com/problems/first-unique-character-in-a-string/) | First Unique Character in a String | 🟢 |  | ✅ | | Y | — | ☐ 2026-12-12 | same logic as earlier problems, store the character count in a dict for O(1) lookup on avg; time is O(n), space is O(1) since lowercase alphabets are fixed |
| [383](https://leetcode.com/problems/ransom-note/) | Ransom Note | 🟢 |  | ✅ | | Y | — | ☐ 2026-12-13 | same as earlier problems, maintain the count of the characters, but used a list instead of a dict because the lowercase alphabet is fixed |
| [1189](https://leetcode.com/problems/maximum-number-of-balloons/) | Maximum Number of Balloons | 🟢 |  | ✅ | | Y | — | ☐ 2026-12-13 | Again, to complete the count of each variable in balloon and also in text, and then compare |

### Week 2: Arrays and hashing II + strings

| # | Problem | Diff | ⭐ | Status | Best time (min) | Solved alone? | Re-solve day 3 | Re-solve day 7 | Key idea (my words) |
|---|---|---|---|---|---|---|---|---|---|
| [49](https://leetcode.com/problems/group-anagrams/) | Group Anagrams | 🟡 | ⭐ | 🔁 | | Hint | ☐ 2026-12-14 | ☐ 2026-12-18 | Use sorted string as dict key → list of its anagrams as value; one pass instead of O(n²) pairwise compare. Dict keys must be hashable (str/tuple, not list/Counter) |
| [347](https://leetcode.com/problems/top-k-frequent-elements/) | Top K Frequent Elements | 🟡 | ⭐ | ✅ | | Y | — | ☐ 2026-12-19 | O(n logn) sort the keys by their count. for O(n) solution use array index as frequency |
| [238](https://leetcode.com/problems/product-of-array-except-self/) | Product of Array Except Self | 🟡 |  | 🔁 | | Hint | ☐ 2026-12-15 | ☐ 2026-12-19 | O(n) solution is to find prefix and suffix products |
| [128](https://leetcode.com/problems/longest-consecutive-sequence/) | Longest Consecutive Sequence | 🟡 | ⭐ | 🔁 | | Hint | ☐ 2026-12-16 | ☐ 2026-12-20 | Put nums in a set; the while loop only runs when it's the beginning of a sequence (`i - 1` not in set), for the rest it is skipped. Each number is visited once by the while, so total n → O(n) time, O(n) space |
| [205](https://leetcode.com/problems/isomorphic-strings/) | Isomorphic Strings | 🟢 |  | 🔁 | | Hint | ☐ 2026-12-10 | ☐ 2026-12-14 | compare mapping in both direction i.e. s <-> t and t<->s |
| [929](https://leetcode.com/problems/unique-email-addresses/) | Unique Email Addresses | 🟢 |  | ✅ | | Y | — | ☐ 2026-12-18 | |

### Week 3: Two pointers + sliding window

| # | Problem | Diff | ⭐ | Status | Best time (min) | Solved alone? | Re-solve day 3 | Re-solve day 7 | Key idea (my words) |
|---|---|---|---|---|---|---|---|---|---|
| [125](https://leetcode.com/problems/valid-palindrome/) | Valid Palindrome | 🟢 | ⭐ | ✅ | | Y | — | ☐ 2026-12-22 | Use two pointers and compare only if char is isalnum |
| [167](https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/) | Two Sum II | 🟡 |  | ⬜ | | | ☐ | ☐ | |
| [15](https://leetcode.com/problems/3sum/) | 3Sum | 🟡 | ⭐ | 🔁 | | Solution | ☐ 2026-12-18 | ☐ 2026-12-22 | Sort (output needs values only, not indices). Keep one number fixed, then two-sum on the rest so nums[i] + nums[j] + nums[k] = 0. Sorting enables the two pointers: sum too small, move the left pointer; too big, move the right one. It also makes duplicates adjacent so they can be skipped: skip the fixed number if it's the same as the previous one. In the inner two-sum, again skip a value if it's the same as the previous one. |
| [11](https://leetcode.com/problems/container-with-most-water/) | Container With Most Water | 🟡 |  | ⬜ | | | ☐ | ☐ | |
| [121](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/) | Best Time to Buy and Sell Stock | 🟢 | ⭐ | ✅ | | Y | — | ☐ 2026-12-22 | Two pointers: one on the buy day, the other on the sell day. O(n) time, O(1) space. Re-solved with a single variable (`min_price`). |
| [3](https://leetcode.com/problems/longest-substring-without-repeating-characters/) | Longest Substring Without Repeating Characters | 🟡 | ⭐ | ⬜ | | | ☐ | ☐ | |

### Week 4: Stack and queue

| # | Problem | Diff | ⭐ | Status | Best time (min) | Solved alone? | Re-solve day 3 | Re-solve day 7 | Key idea (my words) |
|---|---|---|---|---|---|---|---|---|---|
| [20](https://leetcode.com/problems/valid-parentheses/) | Valid Parentheses | 🟢 | ⭐ | ⬜ | | | ☐ | ☐ | |
| [682](https://leetcode.com/problems/baseball-game/) | Baseball Game | 🟢 |  | ⬜ | | | ☐ | ☐ | |
| [155](https://leetcode.com/problems/min-stack/) | Min Stack | 🟡 | ⭐ | ⬜ | | | ☐ | ☐ | |
| [150](https://leetcode.com/problems/evaluate-reverse-polish-notation/) | Evaluate Reverse Polish Notation | 🟡 |  | ⬜ | | | ☐ | ☐ | |
| [71](https://leetcode.com/problems/simplify-path/) | Simplify Path | 🟡 | ⭐ | ⬜ | | | ☐ | ☐ | |
| [739](https://leetcode.com/problems/daily-temperatures/) | Daily Temperatures | 🟡 |  | ⬜ | | | ☐ | ☐ | |
| [933](https://leetcode.com/problems/number-of-recent-calls/) | Number of Recent Calls | 🟢 | ⭐ | ⬜ | | | ☐ | ☐ | |

### Week 5: Binary search + linked lists

| # | Problem | Diff | ⭐ | Status | Best time (min) | Solved alone? | Re-solve day 3 | Re-solve day 7 | Key idea (my words) |
|---|---|---|---|---|---|---|---|---|---|
| [704](https://leetcode.com/problems/binary-search/) | Binary Search | 🟢 | ⭐ | ⬜ | | | ☐ | ☐ | |
| [278](https://leetcode.com/problems/first-bad-version/) | First Bad Version | 🟢 | ⭐ | ⬜ | | | ☐ | ☐ | |
| [35](https://leetcode.com/problems/search-insert-position/) | Search Insert Position | 🟢 |  | ⬜ | | | ☐ | ☐ | |
| [33](https://leetcode.com/problems/search-in-rotated-sorted-array/) | Search in Rotated Sorted Array | 🟡 |  | ⬜ | | | ☐ | ☐ | |
| [206](https://leetcode.com/problems/reverse-linked-list/) | Reverse Linked List | 🟢 | ⭐ | ⬜ | | | ☐ | ☐ | |
| [21](https://leetcode.com/problems/merge-two-sorted-lists/) | Merge Two Sorted Lists | 🟢 | ⭐ | ⬜ | | | ☐ | ☐ | |
| [141](https://leetcode.com/problems/linked-list-cycle/) | Linked List Cycle | 🟢 |  | ⬜ | | | ☐ | ☐ | |

### Week 6: Trees

| # | Problem | Diff | ⭐ | Status | Best time (min) | Solved alone? | Re-solve day 3 | Re-solve day 7 | Key idea (my words) |
|---|---|---|---|---|---|---|---|---|---|
| [104](https://leetcode.com/problems/maximum-depth-of-binary-tree/) | Maximum Depth of Binary Tree | 🟢 | ⭐ | ⬜ | | | ☐ | ☐ | |
| [226](https://leetcode.com/problems/invert-binary-tree/) | Invert Binary Tree | 🟢 |  | ⬜ | | | ☐ | ☐ | |
| [100](https://leetcode.com/problems/same-tree/) | Same Tree | 🟢 |  | ⬜ | | | ☐ | ☐ | |
| [543](https://leetcode.com/problems/diameter-of-binary-tree/) | Diameter of Binary Tree | 🟢 |  | ⬜ | | | ☐ | ☐ | |
| [102](https://leetcode.com/problems/binary-tree-level-order-traversal/) | Binary Tree Level Order Traversal | 🟡 | ⭐ | ⬜ | | | ☐ | ☐ | |
| [235](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-search-tree/) | Lowest Common Ancestor of a BST | 🟡 |  | ⬜ | | | ☐ | ☐ | |

### Week 7: Heaps + intervals

| # | Problem | Diff | ⭐ | Status | Best time (min) | Solved alone? | Re-solve day 3 | Re-solve day 7 | Key idea (my words) |
|---|---|---|---|---|---|---|---|---|---|
| [703](https://leetcode.com/problems/kth-largest-element-in-a-stream/) | Kth Largest Element in a Stream | 🟢 | ⭐ | ⬜ | | | ☐ | ☐ | |
| [1046](https://leetcode.com/problems/last-stone-weight/) | Last Stone Weight | 🟢 |  | ⬜ | | | ☐ | ☐ | |
| [215](https://leetcode.com/problems/kth-largest-element-in-an-array/) | Kth Largest Element in an Array | 🟡 | ⭐ | ⬜ | | | ☐ | ☐ | |
| [973](https://leetcode.com/problems/k-closest-points-to-origin/) | K Closest Points to Origin | 🟡 |  | ⬜ | | | ☐ | ☐ | |
| [56](https://leetcode.com/problems/merge-intervals/) | Merge Intervals | 🟡 | ⭐ | ⬜ | | | ☐ | ☐ | |
| [57](https://leetcode.com/problems/insert-interval/) | Insert Interval | 🟡 |  | ⬜ | | | ☐ | ☐ | |
| [435](https://leetcode.com/problems/non-overlapping-intervals/) | Non-overlapping Intervals | 🟡 |  | ⬜ | | | ☐ | ☐ | |

### Week 8: Graphs (very relevant for platform work)

| # | Problem | Diff | ⭐ | Status | Best time (min) | Solved alone? | Re-solve day 3 | Re-solve day 7 | Key idea (my words) |
|---|---|---|---|---|---|---|---|---|---|
| [1971](https://leetcode.com/problems/find-if-path-exists-in-graph/) | Find if Path Exists in Graph | 🟢 |  | ⬜ | | | ☐ | ☐ | |
| [841](https://leetcode.com/problems/keys-and-rooms/) | Keys and Rooms | 🟡 |  | ⬜ | | | ☐ | ☐ | |
| [200](https://leetcode.com/problems/number-of-islands/) | Number of Islands | 🟡 | ⭐ | ⬜ | | | ☐ | ☐ | |
| [994](https://leetcode.com/problems/rotting-oranges/) | Rotting Oranges | 🟡 | ⭐ | ⬜ | | | ☐ | ☐ | |
| [133](https://leetcode.com/problems/clone-graph/) | Clone Graph | 🟡 |  | ⬜ | | | ☐ | ☐ | |
| [207](https://leetcode.com/problems/course-schedule/) | Course Schedule | 🟡 | ⭐ | ⬜ | | | ☐ | ☐ | |
| [210](https://leetcode.com/problems/course-schedule-ii/) | Course Schedule II | 🟡 | ⭐ | ⬜ | | | ☐ | ☐ | |

### Week 9: Design problems + SRE-style parsing

| # | Problem | Diff | ⭐ | Status | Best time (min) | Solved alone? | Re-solve day 3 | Re-solve day 7 | Key idea (my words) |
|---|---|---|---|---|---|---|---|---|---|
| [706](https://leetcode.com/problems/design-hashmap/) | Design HashMap | 🟢 |  | ⬜ | | | ☐ | ☐ | |
| [146](https://leetcode.com/problems/lru-cache/) | LRU Cache | 🟡 | ⭐ | ⬜ | | | ☐ | ☐ | |
| [981](https://leetcode.com/problems/time-based-key-value-store/) | Time Based Key-Value Store | 🟡 | ⭐ | ⬜ | | | ☐ | ☐ | |
| [380](https://leetcode.com/problems/insert-delete-getrandom-o1/) | Insert Delete GetRandom O(1) | 🟡 |  | ⬜ | | | ☐ | ☐ | |
| [811](https://leetcode.com/problems/subdomain-visit-count/) | Subdomain Visit Count | 🟡 | ⭐ | ⬜ | | | ☐ | ☐ | |
| [937](https://leetcode.com/problems/reorder-data-in-log-files/) | Reorder Data in Log Files | 🟡 |  | ⬜ | | | ☐ | ☐ | |
| [468](https://leetcode.com/problems/validate-ip-address/) | Validate IP Address | 🟡 | ⭐ | ⬜ | | | ☐ | ☐ | |
| [609](https://leetcode.com/problems/find-duplicate-file-in-system/) | Find Duplicate File in System | 🟡 |  | ⬜ | | | ☐ | ☐ | |
| [388](https://leetcode.com/problems/longest-absolute-file-path/) | Longest Absolute File Path | 🟡 |  | ⬜ | | | ☐ | ☐ | |

### Week 10: Prefix sums + a little DP

| # | Problem | Diff | ⭐ | Status | Best time (min) | Solved alone? | Re-solve day 3 | Re-solve day 7 | Key idea (my words) |
|---|---|---|---|---|---|---|---|---|---|
| [303](https://leetcode.com/problems/range-sum-query-immutable/) | Range Sum Query – Immutable | 🟢 |  | ⬜ | | | ☐ | ☐ | |
| [560](https://leetcode.com/problems/subarray-sum-equals-k/) | Subarray Sum Equals K | 🟡 | ⭐ | ⬜ | | | ☐ | ☐ | |
| [70](https://leetcode.com/problems/climbing-stairs/) | Climbing Stairs | 🟢 | ⭐ | ⬜ | | | ☐ | ☐ | |
| [198](https://leetcode.com/problems/house-robber/) | House Robber | 🟡 |  | ⬜ | | | ☐ | ☐ | |
| [322](https://leetcode.com/problems/coin-change/) | Coin Change | 🟡 |  | ⬜ | | | ☐ | ☐ | |

### Weeks 11–12: Review + mocks

- [ ] Re-solve all ⭐ problems under a timer
- [ ] Re-solve every 🔁 problem
- [ ] Mock 1 (Claude) · [ ] Mock 2 (Claude) · [ ] Mock 3 (peer / Pramp) · [ ] Mock 4 (peer / interviewing.io)
- [ ] HackerRank timed set 1 · [ ] HackerRank timed set 2

## SRE practical set (write these by hand in `practice/`, each with a test)

Problem statements and conventions: [docs/practice/](practice/README.md). Do them in the **Order** column, each after its LeetCode week. Calendar weeks: [timeline](timeline.md).

| Order | # | Exercise | After week | Status | Notes |
|---|---|---|---|---|---|
| 1 | P1 | [ALB access-log analyser: top IPs, status counts, ELB vs target 5xx, 5xx rate per minute](practice/p1-alb-log-analyser.md) | 2 | ⬜ | |
| 3 | P2 | [Sliding-window rate limiter `allow(client_id)`](practice/p2-rate-limiter.md) | 4 | ⬜ | |
| 4 | P3 | [`@retry` decorator: exponential backoff + jitter](practice/p3-retry-decorator.md) | 4 | ⬜ | |
| 2 | P4 | [Restarting pods from `kubectl get pods -A -o json`, with Karpenter capacity type](practice/p4-restarting-pods.md) | 2 | ⬜ | |
| 8 | P5 | [Service startup order or cycle report (topological sort)](practice/p5-startup-order.md) | 8 | ⬜ | |
| 6 | P6 | [Alertmanager alert windows → downtime per service](practice/p6-alert-downtime.md) | 7 | ⬜ | |
| 9 | P7 | [`tail -f` with a regex filter](practice/p7-tail-follow.md) | any | ⬜ | |
| 5 | P8 | [Helm values diff (nested YAML)](practice/p8-helm-values-diff.md) | 6 | ⬜ | |
| 7 | P9 | [p50/p95/p99 from a JMeter `.jtl`, then from a stream](practice/p9-latency-percentiles.md) | 7 | ⬜ | |

## Attempt log

One row per attempt, re-solves included. This is where you'll see your speed improve.

| Date | # | Time (min) | Solved alone? | What went wrong / what I learned |
|---|---|---|---|---|
| 2026-12-01 | 1 | | Read solution | Brute force (two loops, O(n²)) worked alone; couldn't get the hashmap version, so I read the solution. Learned: check before insert, or `[3]` with target 6 returns `[0, 0]`; dict key = what you search by (`x in d.values()` is O(n)); duplicate overwrites are harmless because there's exactly one solution. |
| 2026-12-02 | 217 | | Y | Solved alone with a set: check before add, return early on the first repeat. O(n) time, O(n) space. |
| 2026-12-05 | 242 | | Y | Solved alone with two count dicts: return early if lengths differ, then compare counts key by key. |
| 2026-12-05 | 1 | | Y | Day-3 re-solve, no help. Hashmap of num → index, check before insert, returns `[]` if no pair. Fixed all points from the first review (unused var, else after return, missing return, index order). |
| 2026-12-05 | 387 | | Y | Solved alone: one pass to count chars in a dict, a second pass over the string with `enumerate` returns the first index whose count is 1; `-1` if none. |
| 2026-12-06 | 383 | | Y | Solved alone: return early if the note is longer than the magazine, count magazine chars in a 26-slot list (`ord(c) - ord('a')`), then decrement for each note char and return `False` when a count is already 0. |
| 2026-12-06 | 1189 | | Y | Solved alone: count the letters of "balloon" and of the text in two dicts, then loop subtracting one balloon's worth of letters per pass until a letter runs short. Review: the `return` after `while True` is unreachable; per-letter `//` and `min` would avoid the loop. |
| 2026-12-07 | 205 | | Hint | First try compared sorted character counts, which ignores position (`"bbbaaaba"` / `"aaabbbba"` passed wrongly). After a hint: two dicts, s → t and t → s, checked at each index. Review: `return false` should be `False` (never reached on LeetCode since lengths are equal); `zip(s, t)` reads cleaner than indexing. |
| 2026-12-11 | 929 | | Y | Solved alone: split each email on `@`, keep the local part before the first `+`, drop the dots, rebuild `local@domain` and add it to a set; the answer is the set's size. |
| 2026-12-11 | 49 | | Hint | First try compared every pair of `Counter`s (O(n² · k)): correct but TLE at 113/130. After hints: one pass, sorted string as dict key → list of anagrams, return the dict's values. O(n · k log k). Review: `list(d.values())` instead of looping over `.items()` with an unused key; `defaultdict(list)` drops the `not in` check. |
| 2026-12-12 | 347 | | Y | Solved alone: `Counter` for frequencies, then k passes over the counts, each picking the max and popping it. O(k · u) time (u = distinct values), O(n²) worst case. Review: `max` shadows the built-in; bucket sort by frequency gets O(n). |
| 2026-12-12 | 238 | | Hint | First try recomputed the product of all other elements for each index (two nested loops, O(n²)): correct but TLE. After hints: a prefix-product array (everything left of i) and a suffix-product array (everything right of i), filled in one forward and one backward pass; answer is prefix[i] * suffix[i]. O(n) time, O(n) extra space, no division. Next: the O(1) extra-space follow-up (prefix products in `output`, then one running suffix variable). |
| 2026-12-12 | 238 | | Y | Follow-up: O(1) extra space. Forward pass writes prefix products into the result array, then a backward pass multiplies each slot by one running `suffix` variable before updating it with `nums[i]`, so it never includes its own element. Review: the leftover `suffix_product` array made it still O(n) space until I removed it; name the array for what it holds at the end (`output`, not `prefix_product`). |
| 2026-12-13 | 128 | | Hint | First try sorted (O(n log n)); submit failed on `[]` (returned 1, not 0). Next tried a `visited` array indexed by value: breaks on values ≥ n (IndexError) and negatives (`visited[-1]` silently marks the last slot); values go up to ±10^9. After hints: a set for O(1) lookups, walk up from each number (O(n²) on `[1..n]`), then only start walking when `i - 1` isn't in the set. Review: `best_length` was only updated inside the while, so `[5]` returned 0; loop over the set, not `nums`, to skip duplicates. Complexity: k (number of sequences) isn't constant, so count per number, not per sequence. |
| 2026-12-15 | 125 | | Y | Solved alone: two pointers from both ends; skip a pointer when its char isn't alphanumeric (`isalnum`), otherwise compare lowercased chars and return `False` on a mismatch. O(n) time, O(1) space. Re-solved with a single variable (`min_price`). |
