# Data Structures & Algorithms

This folder contains algorithm- and data-structure-focused practice from the AI Engineer Journey. Python syntax lessons remain in `../01-python-fundamentals/`.

Exercises are organized by topic (for example, `arrays/`). Tests are kept beside the code they cover.

## File Inventory

| Exercise | File | Concept practiced | Status |
|----------|------|-------------------|--------|
| Two Sum (nested loop / brute force) | `arrays/two-sum.py` | Arrays, list indexing, nested loops, `range()`, `if`, `break`, boolean flag, O(n²) time, O(1) extra space | Completed — verified |
| Two Sum tests | `arrays/day01_test_two_sum.py` | Tests for `two_sum()` | Passes |
| Strings (`len()` example) | `arrays/day03-strings.py` | `len()` on a string | Example only (not a full exercise) |
| Even or Odd | `day_02-even-odd.py` | `%` modulus, `if`/`else`, zero and negative handling | Implemented — verified |
| Count occurrences (DSA) | `arrays/day05-count-occurrences.py` | Linear scan with a counter; O(n) time, O(1) extra space | Completed — verified |
| Frequency counting and duplicate detection (DSA) | `arrays/day06-frequency-and-duplicates.py` | `count_frequency()` with dictionary + loop, sets for unique values, `find_duplicates()` with sets; O(n) time, O(k) extra space | Completed — verified |
| Count Even Numbers (DSA) | `arrays/count-even-numbers.py` | Single loop with modulus check; O(n) time, O(1) extra space | Completed — verified |
| Count Even Numbers tests | `arrays/test_count_even_numbers.py` | Tests for `count_even_numbers()` | Passes |
| Frequency and duplicate tests | `arrays/test_day06-frequency-and-duplicates.py` | Tests for `count_frequency()` and `find_duplicates()` | Passes |
| Linear search (Day 7) | `arrays/day07-linear-search.py` | `linear_search()` with a `for` loop; checks each element one by one; returns index or `-1`; O(n) time, O(1) extra space | Completed — verified |
| Binary search (Day 7) | `arrays/day07-binary-search.py` | `binary_search()` with `low`, `high`, `mid` and a `while` loop on sorted lists; returns index or `-1`; O(log n) time, O(1) extra space | Completed — verified |
| Search comparison (Day 7) | `arrays/day07-search-comparison.md` | Linear vs binary search, sorted-data requirement, best/average/worst case table | Completed — verified |
| Linear search tests | `arrays/test_day07-linear-search.py` | Tests for `linear_search()` | Passes |
| Binary search tests | `arrays/test_day07-binary-search.py` | Tests for `binary_search()`, including even/odd-length lists | Passes |
| Bubble sort (Day 8) | `arrays/day08-bubble-sort.py` | Optimized bubble sort with swap flag; compares adjacent elements and swaps; O(n) best / O(n²) average / O(n²) worst; returns a new sorted list | Completed — verified |
| Selection sort (Day 8) | `arrays/day08-selection-sort.py` | Selection sort: finds minimum in unsorted section, swaps into place; O(n²) best / O(n²) average / O(n²) worst; returns a new sorted list | Completed — verified |
| Bubble sort tests | `arrays/test_day08-bubble-sort.py` | Tests for `bubble_sort()` | Passes |
| Selection sort tests | `arrays/test_day08-selection-sort.py` | Tests for `selection_sort()` | Passes |
| Sorting comparison (Day 8) | `arrays/day08-sorting-comparison.md` | Bubble sort vs selection sort, how each works, comparison table, why sorting is useful | Completed — verified |
| Best Time to Buy and Sell Stock (Day 9) | `arrays/day09-best-time-to-buy-and-sell-stock.py` | Single-pass maximum profit: track `minimum_price` and `maximum_profit`; O(n) time, O(1) extra space; no nested loops or sorting | Files created; tests pass |
| Contains Duplicate (Day 10) | `arrays/day10-contains-duplicate.py` | Duplicate detection using a set; O(n) time, O(n) extra space | Files created; tests pass |
| Best Time to Buy and Sell Stock tests | `arrays/test_day09_best_time_to_buy_and_sell_stock.py` | Tests for `max_profit()` covering all examples and edge cases | Passes |
| Contains Duplicate tests | `arrays/test_day10_contains_duplicate.py` | Tests for `contains_duplicate()` covering duplicates, no duplicates, empty, single element, negatives, repeats, larger input | Passes |
| Valid Anagram (Day 11) | `strings/is_anagram.py` | Anagram detection using dictionary frequency counting; O(n) time, O(k) extra space; no sorted() used | Files created; tests pass |
| Valid Anagram tests | `strings/test_day11_valid_anagram.py` | Tests for `is_anagram()` covering valid/invalid anagrams, different lengths, empty strings, single characters, repeated characters, case sensitivity | Passes |
| Valid Parentheses (Day 12) | `stacks/day12-valid-parentheses.py` | Valid parentheses using a stack (Python list) with `append()` and `pop()`. Supports `()`, `{}`, `[]`. O(n) time, O(n) extra space. | Files created; tests pass |
| Valid Parentheses tests (Day 12) | `stacks/test_day12_valid_parentheses.py` | Tests for `is_valid()` covering all 9 required cases. | Passes |
| Min Stack (Day 13) | `stacks/day13-min-stack.py` | Min stack using two stacks: one stores all values, the other tracks minimums. `push`, `pop`, `top`, and `get_min` all run in O(1) time; `get_min()` does not use built-in `min()`. | Files created; tests pass |
| Min Stack tests (Day 13) | `stacks/test_day13_min_stack.py` | Tests for `MinStack` covering positive/negative numbers, repeated minimums, popping the minimum, `top()`, empty-stack behaviour, and multi-operation sequences. | Passes |
| Evaluate Reverse Polish Notation (Day 14) | `stacks/day14-evaluate-reverse-polish-notation.py` | Evaluate RPN (postfix) expressions using a stack. Supports `+`, `-`, `*`, `/`. Division truncates toward zero. Handles negative numbers. O(n) time, O(n) space. `eval()` is NOT used. | Files created; tests pass |
| Evaluate RPN tests (Day 14) | `stacks/test_day14_evaluate_reverse_polish_notation.py` | Tests for `eval_rpn()` covering all required cases, multiplication, addition, negative intermediate results, and truncation toward zero. | Passes |

## Details

### Two Sum — `arrays/two-sum.py`

Finds two indices whose values add up to a target using a nested-loop brute-force approach. Returns a tuple `(i, j)` or `None` when no pair exists.

Example: `two_sum([2, 7, 11, 15], 9)` returns `(0, 1)`.

### Even or Odd — `day_02-even-odd.py`

`even_or_odd(number)` returns `"{number} is even."` when `number % 2 == 0`, otherwise `"{number} is odd."`. Handles zero and negative integers.

Verified: `even_or_odd(8)` → `8 is even.`, `even_or_odd(7)` → `7 is odd.`, `even_or_odd(0)` → `0 is even.`, `even_or_odd(-3)` → `-3 is odd.`

### Count Occurrences — `arrays/day05-count-occurrences.py`

`count_occurrences(numbers, target)` counts how many times `target` appears in `numbers` using a single `for` loop and a counter initialized to zero. It does not use `list.count()` or `collections.Counter`.

Example: `count_occurrences([2, 5, 2, 8, 2, 10, 5], 2)` returns `3`, and the demo prints `2 appears 3 times`.

- **Why a counter and loop:** each element must be examined to decide whether it matches the target, so one counter updated in a single pass is the direct beginner-friendly approach.
- **Time complexity:** O(n) — the list is traversed once.
- **Auxiliary space complexity:** O(1) — only a fixed number of variables (counter and loop value) are used, excluding the input list.

Verified: `count_occurrences([2, 5, 2, 8, 2, 10, 5], 2)` → `3`, printing `2 appears 3 times`. All five tests in `arrays/test_day05_count_occurrences.py` pass.

### Strings — `arrays/day03-strings.py`

A minimal example: `word = "COMPUTER"; print(len(word))`. Not a complete exercise with functions or tests.

### Count Even Numbers — `arrays/count-even-numbers.py`

`count_even_numbers(numbers)` counts how many even values appear in a list using a single loop and the modulus operator (`% 2 == 0`). O(n) time, O(1) extra space. Handles empty lists, negative numbers, and zero.

Example: `count_even_numbers([12, 7, 4, 9, 6, 3, 8])` returns `4`.

Verified: all 6 tests in `arrays/test_count_even_numbers.py` pass.

### Day 7 — Searching Algorithms

#### Linear Search — `arrays/day07-linear-search.py`

`linear_search(numbers, target)` scans the list with a `for` loop, checking each element one by one from index 0. It returns the index of the target if found, or `-1` if the target is absent. It works on sorted or unsorted lists.

Example: `linear_search([10, 20, 30, 40, 50], 30)` returns `2`, and the demo prints `30 found at index 2`.

- **Time complexity:** O(n) — the list may be traversed once.
- **Auxiliary space complexity:** O(1) — only the index variable is used.
- Verified: all 7 tests in `arrays/test_day07-linear-search.py` pass.

#### Binary Search — `arrays/day07-binary-search.py`

`binary_search(numbers, target)` requires a sorted list. It keeps a search range with `low` and `high`, computes `mid = (low + high) // 2`, and halves the range each iteration of a `while` loop:
- `numbers[mid] == target` → return `mid`.
- `numbers[mid] < target` → search the right half (`low = mid + 1`).
- `numbers[mid] > target` → search the left half (`high = mid - 1`).

It returns the index if found, or `-1` if the range is empty.

Example: `binary_search([10, 20, 30, 40, 50, 60, 70], 50)` returns `4`, and the demo prints `50 found at index 4`.

- **Time complexity:** O(log n) — the search range is halved each step.
- **Auxiliary space complexity:** O(1).
- **Important:** the list must be sorted; otherwise the result can be wrong.
- Verified: all 9 tests in `arrays/test_day07-binary-search.py` pass.

#### Comparison — `arrays/day07-search-comparison.md`

Compares linear and binary search: how they work, why binary search requires sorted data, time complexity of both, and a best/average/worst case table.

### Day 11 — Valid Anagram — `strings/is_anagram.py`

`is_anagram(s, t)` determines whether two strings are anagrams using dictionary frequency counting.

**Approach:**
1. If the strings have different lengths, they cannot be anagrams → return `False`.
2. Count character frequencies in `s` using a dictionary.
3. For each character in `t`, decrement its count. If a character is missing or count goes negative → return `False`.
4. If all counts return to zero → return `True`.

Does NOT use `sorted()` or compare sorted strings.

Examples:
- `is_anagram("listen", "silent")` → `True`
- `is_anagram("hello", "world")` → `False`
- `is_anagram("anagram", "nagaram")` → `True`
- `is_anagram("rat", "car")` → `False`
- `is_anagram("a", "a")` → `True`
- `is_anagram("a", "ab")` → `False`
- `is_anagram("", "")` → `True`

- **Time complexity:** O(n) — one pass through each string.
- **Extra space complexity:** O(k) — k distinct characters stored in the dictionary.

Verified: all 14 tests in `strings/test_day11_valid_anagram.py` pass.

### Day 14 — Evaluate Reverse Polish Notation — `stacks/day14-evaluate-reverse-polish-notation.py`

`eval_rpn(tokens)` evaluates an arithmetic expression in Reverse Polish Notation (postfix) using a stack:

1. Scan tokens left to right.
2. Number token → push `int(token)` onto the stack (handles negatives like "-7").
3. Operator token (`+`, `-`, `*`, `/`) → pop the right operand first, then the left operand, apply the operator, and push the result. Operand order matters for `-` and `/`.
4. Division truncates toward zero via `int(a / b)` (not `a // b`, which floors).
5. The final value on the stack is the result. `eval()` is NOT used.

Examples:
- `eval_rpn(["2", "1", "+", "3", "*"])` → `9`  ((2 + 1) * 3)
- `eval_rpn(["4", "13", "5", "/", "+"])` → `6`  (4 + truncate(13 / 5) = 4 + 2)
- `eval_rpn(["-7", "2", "/"])` → `-3`  (truncate(-3.5) = -3)
- `eval_rpn(["10","6","9","3","+","-11","*","/","*","17","+","5","+"])` → `22`

- **Time complexity:** O(n) — each token is processed once; stack operations are O(1).
- **Extra space complexity:** O(n) — the stack may hold up to n values.

Verified: all 11 tests in `stacks/test_day14_evaluate_reverse_polish_notation.py` pass.

### Day 15 — Next Greater Element — `stacks/day15-next-greater-element.py`

`next_greater_element(numbers)` finds the first strictly greater element to the right of every element using a stack:

1. Create a result list filled with `-1` and an empty stack.
2. Traverse the input from right to left.
3. For the current element, pop every stack value that is not greater than it (`<= current`).
4. If the stack is not empty, its top is the next greater element; otherwise the result is `-1`.
5. Push the current element onto the stack.
6. Return the result list.

Duplicate values are handled correctly: equal values are popped, so the answer is strictly greater (`[5, 5, 5] -> [-1, -1, -1]`). The original input list is never modified.

- **Time complexity:** O(n) — each element is pushed once and popped at most once.
- **Extra space complexity:** O(n) — the stack and result list hold up to n values.

Examples:
- `next_greater_element([4, 5, 2, 10, 8])` → `[5, 10, 10, -1, -1]`
- `next_greater_element([1, 2, 3, 4])` → `[2, 3, 4, -1]`
- `next_greater_element([4, 3, 2, 1])` → `[-1, -1, -1, -1]`
- `next_greater_element([5, 5, 5])` → `[-1, -1, -1]`
- `next_greater_element([2, 1, 3])` → `[3, 3, -1]`
- `next_greater_element([])` → `[]`

Verified: all 11 tests in `stacks/test_day15_next_greater_element.py` pass.

| Daily Temperatures (Day 16) | `stacks/day16-daily-temperatures.py` | Monotonic stack of indices; left-to-right traversal; zero-initialized result; O(n) time, O(n) space | Implemented — tests verified |
| Daily Temperatures tests | `stacks/test_day16_daily_temperatures.py` | Tests for `daily_temperatures()` | Passes |
| Largest Rectangle in Histogram (Day 17) | `stacks/day17-largest-rectangle.py` | Monotonic increasing stack of indices; sentinel height of 0; O(n) time, O(n) extra space | Implemented — tests verified |
| Largest Rectangle tests | `stacks/test_day17_largest_rectangle.py` | Tests for `largest_rectangle()` | Passes |
| Sliding Window Maximum (Day 19) | `arrays/day19-sliding-window-maximum.py` | `max_sliding_window(numbers, k)` using `collections.deque`; monotonic deque of indices; O(n) time, O(k) space; ValueError for invalid k; empty input returns [] | Files created; tests not yet run |
| Sliding Window Maximum tests | `arrays/test_day19_sliding_window_maximum.py` | Tests for `max_sliding_window()` covering all 5 required cases and edge cases | Not yet run |
| Minimum Window Substring (Day 20) | `strings/day20-minimum-window-substring.py` | Sliding window + frequency dictionary for the smallest substring of `s` containing all characters of `t` (including duplicates); O(|s| + |t|) time, O(|s| + |t|) space | Files created; tests pass |
| Minimum Window Substring tests | `strings/test_day20_minimum_window_substring.py` | Tests for `min_window()` covering normal case, no valid window, exact match, duplicate characters, empty input, and single-character input | Passes |
| Kth Largest Element / Heap (Day 21) | `heaps/day21-kth-largest-element.py` | `find_kth_largest(nums, k)` using a min-heap of size k via `heapq`; handles duplicates, validates k; O(n log k) time, O(k) space | Files created; tests pass |
| Kth Largest Element tests | `heaps/test_day21_kth_largest_element.py` | Tests for normal case, duplicates, K=1, K=len(nums), single element, invalid k | Passes |
| Top K Frequent Elements (Day 22) | `heaps/day22-top-k-frequent-elements.py` | `top_k_frequent_sorting()` and `top_k_frequent_heap()`: dictionary frequency counting, sorting vs min-heap approaches, duplicate handling, invalid k validation; O(n + m log m) / O(n + m log k) time, O(m) (+ O(k)) space | Files created; tests pass |
| Top K Frequent Elements tests | `heaps/test_day22_top_k_frequent_elements.py` | Tests for normal case, duplicates, equal frequency, negatives, single element, k=1, k=distinct, invalid k | Passes |
| Binary Trees: Introduction and Traversals (Day 23) | `trees/day23-binary-tree-traversals.py` | Binary tree, root/parent/child/leaf nodes, height and depth, inorder/preorder/postorder traversals as separate functions, example tree with expected outputs, edge cases (empty tree, single node, larger tree) | Files created; tests pass |
| Binary Trees tests (Day 23) | `trees/test_day23_binary_tree_traversals.py` | Tests for inorder, preorder and postorder traversals, empty tree, single-node tree, larger tree, height and depth | Passes |
| Binary Search Trees: Search and Insertion (Day 24) | `trees/day24-binary-search-tree.py` | BST node, ordering property, `insert()`, `search()`, inorder traversal, recursion, time complexity O(h), duplicate rule (left subtree), edge cases (empty tree, single node, missing value, duplicates) | Files created; tests pass |
| Binary Search Trees tests (Day 24) | `trees/test_day24_binary_search_tree.py` | Tests for insert multiple values, search existing/missing, empty BST, duplicates, inorder sorted order | Passes |
| Binary Search Trees: Deletion (Day 25) | `trees/day25-bst-deletion.py` | `delete_node()` with three cases (leaf, one child, two children), `find_minimum()` helper, inorder successor, BST ordering property preserved, deletion time complexity O(h). Reuses BST infrastructure from Day 24. | Files created; tests pass |
| Binary Search Trees: Deletion tests (Day 25) | `trees/test_day25_bst_deletion.py` | Tests for leaf, one child, two children, root, nonexistent value, empty tree, only node, inorder after deletion, BST validity | Passes |
| Validate Binary Search Tree (Day 26) | `trees/day26-validate-binary-search-tree.py` | `is_valid_bst()` with min/max boundary recursion, `TreeNode` class, duplicate rule (left subtree), time complexity O(n), space complexity O(h). Examples: valid BST, invalid deep descendant, empty tree, single node, multi-level, duplicates on left/right. | Files created; tests pass |
| Validate BST tests (Day 26) | `trees/test_day26_validate_bst.py` | Tests for valid BST, invalid deep descendant, empty tree, single node, left/right subtrees, invalid immediate children, duplicates | Passes |
| Binary Tree Level Order Traversal (BFS, Day 27) | `trees/day27-level-order-traversal.py` | FIFO queue with `collections.deque`; returns values grouped by level and as a flat list; O(n) time, O(w) auxiliary queue space, and O(n) output; includes a queue trace. Learner practice pending. | Implemented; tests pass |
| Level order traversal tests (Day 27) | `trees/test_day27_level_order_traversal.py` | Empty, single, two-level, multi-level, left-skewed, right-skewed, grouped and flattened output | Passes (6 test functions) |

## Files Not Present

The following files are referenced in older notes but do **not** currently exist:

* `arrays/test_two_sum.py` — replaced by `arrays/day01_test_two_sum.py`

## How to Run

From the repository root:

```bash
python 02-data-structures-algorithms/arrays/two-sum.py
python 02-data-structures-algorithms/day_02-even-odd.py
python 02-data-structures-algorithms/arrays/day05-count-occurrences.py
python 02-data-structures-algorithms/arrays/day06-frequency-and-duplicates.py
python 02-data-structures-algorithms/arrays/day07-linear-search.py
python 02-data-structures-algorithms/arrays/day07-binary-search.py
python 02-data-structures-algorithms/arrays/day01_test_two_sum.py
python 02-data-structures-algorithms/arrays/test_day05_count_occurrences.py
python 02-data-structures-algorithms/arrays/test_day06-frequency-and-duplicates.py
python 02-data-structures-algorithms/arrays/test_day07-linear-search.py
python 02-data-structures-algorithms/arrays/test_day07-binary-search.py
python 02-data-structures-algorithms/arrays/day08-bubble-sort.py
python 02-data-structures-algorithms/arrays/day08-selection-sort.py
python 02-data-structures-algorithms/arrays/test_day08-bubble-sort.py
python 02-data-structures-algorithms/arrays/test_day08-selection-sort.py
python 02-data-structures-algorithms/arrays/day09-best-time-to-buy-and-sell-stock.py
python 02-data-structures-algorithms/arrays/test_day09_best_time_to_buy_and_sell_stock.py
python 02-data-structures-algorithms/arrays/day10-contains-duplicate.py
python 02-data-structures-algorithms/arrays/test_day10_contains_duplicate.py
python 02-data-structures-algorithms/strings/is_anagram.py
python 02-data-structures-algorithms/strings/test_day11_valid_anagram.py
python 02-data-structures-algorithms/stacks/day12-valid-parentheses.py
python 02-data-structures-algorithms/stacks/test_day12_valid_parentheses.py
python 02-data-structures-algorithms/stacks/day13-min-stack.py
python 02-data-structures-algorithms/stacks/test_day13_min_stack.py
python 02-data-structures-algorithms/stacks/day14-evaluate-reverse-polish-notation.py
python 02-data-structures-algorithms/stacks/test_day14_evaluate_reverse_polish_notation.py
python 02-data-structures-algorithms/stacks/day15-next-greater-element.py
python 02-data-structures-algorithms/stacks/test_day15_next_greater_element.py
python 02-data-structures-algorithms/stacks/day16-daily-temperatures.py
python 02-data-structures-algorithms/stacks/test_day16_daily_temperatures.py
python 02-data-structures-algorithms/stacks/day17-largest-rectangle.py
python 02-data-structures-algorithms/stacks/test_day17_largest_rectangle.py
python 02-data-structures-algorithms/arrays/day19-sliding-window-maximum.py
python 02-data-structures-algorithms/arrays/test_day19_sliding_window_maximum.py
python 02-data-structures-algorithms/strings/day20-minimum-window-substring.py
python 02-data-structures-algorithms/strings/test_day20_minimum_window_substring.py
python 02-data-structures-algorithms/heaps/day21-kth-largest-element.py
python 02-data-structures-algorithms/heaps/test_day21_kth_largest_element.py
python 02-data-structures-algorithms/heaps/day22-top-k-frequent-elements.py
python 02-data-structures-algorithms/heaps/test_day22_top_k_frequent_elements.py
python 02-data-structures-algorithms/trees/day23-binary-tree-traversals.py
python 02-data-structures-algorithms/trees/test_day23_binary_tree_traversals.py
python 02-data-structures-algorithms/trees/day24-binary-search-tree.py
python 02-data-structures-algorithms/trees/test_day24_binary_search_tree.py
python 02-data-structures-algorithms/trees/day25-bst-deletion.py
python 02-data-structures-algorithms/trees/test_day25_bst_deletion.py
python 02-data-structures-algorithms/trees/day26-validate-binary-search-tree.py
python 02-data-structures-algorithms/trees/test_day26_validate_bst.py
python 02-data-structures-algorithms/trees/day27-level-order-traversal.py
python 02-data-structures-algorithms/trees/test_day27_level_order_traversal.py
```

`day_02-even-odd.py` reads input from the keyboard; run it in an interactive terminal.
