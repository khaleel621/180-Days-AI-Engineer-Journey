# Day 25 Report — Python Exception Handling & DSA Binary Search Trees — Deletion

## Date: 2026-11-24

## Topics Covered

### Track A — Python: Exception Handling (Comprehensive)

- What a Python exception is: a runtime error that disrupts normal program flow.
- Syntax errors vs runtime exceptions: syntax errors are caught before the program runs; runtime exceptions happen while the program is executing.
- Why exception handling is important: prevents crashes, provides clear error messages, keeps the program running, enables cleanup.
- `try` and `except`: code that might fail goes in `try`; the handler goes in `except`.
- Handling multiple exception types: multiple `except` blocks, Python runs the first matching one.
- `else` with try-except: runs only when no exception occurred.
- `finally`: always runs, whether or not an exception occurred; used for cleanup.
- Raising exceptions with `raise`: deliberately raising exceptions for input validation.
- Common exceptions: `ValueError`, `TypeError`, `ZeroDivisionError`, `IndexError`, `KeyError`, `FileNotFoundError`.
- Creating custom exceptions: inheriting from `Exception` (e.g., `InsufficientFundsError`).
- Practical application: Customer Account Manager demonstrating all concepts.
- Implemented in `01-python-fundamentals/day25-exception-handling.py`: `InsufficientFundsError` (custom), `get_balance()`, `withdraw()`, `calculate_interest_rate()`, `get_account_by_index()`, `read_customer_file()`, `process_withdrawal()`, `safe_convert()`, `run_demos()`.

### Track B — DSA: Binary Search Trees — Deletion

- Why deletion is different from insertion: insertion always adds a leaf; deletion requires rearranging the tree to maintain the ordering property.
- Case 1: Deleting a leaf node (no children) — simply remove it.
- Case 2: Deleting a node with one child — bypass the node, connect parent to child.
- Case 3: Deleting a node with two children — find the inorder successor (minimum of right subtree), copy its value, delete the successor.
- The inorder successor: the smallest value in the right subtree.
- `find_minimum()` helper: finds the leftmost node in a subtree.
- Maintaining the BST ordering property after deletion: left subtree <= node.value < right subtree.
- Deletion time complexity: O(h) where h is tree height; O(log n) balanced, O(n) skewed.
- Day 24 duplicate rule preserved: equal values go to the LEFT subtree.
- Reuses BSTNode, insert, search, inorder_traversal from Day 24.
- Implemented in `02-data-structures-algorithms/trees/day25-bst-deletion.py`: `find_minimum()`, `delete_node()`, `is_bst_valid()`, `build_tree_for_deletion_demo()`, `print_tree()`, `main()`.

### Track C — Machine Learning: Iris Model Evaluation (In Progress)

- Did NOT start AI Journey Day 3. Did NOT create a duplicate Iris project.
- Iris Model Evaluation remains **In Progress** pending your personal review and confirmation.

## Files Created

| Path | Purpose |
|------|---------|
| `01-python-fundamentals/day25-exception-handling.py` | Source: all 10 exception topics + Customer Account Manager practical app |
| `01-python-fundamentals/test_day25_exception_handling.py` | Tests for exception handling (16 tests) |
| `02-data-structures-algorithms/trees/day25-bst-deletion.py` | Source: `find_minimum()`, `delete_node()`, `is_bst_valid()`, deletion demo + edge cases |
| `02-data-structures-algorithms/trees/test_day25_bst_deletion.py` | Tests for BST deletion (16 tests) |
| `learning-logs/2026/2026-11-24.md` | Learning log for Day 25 |
| `reports/DAY_25_REPORT.md` | This report |
| `reports/DAY_25_SOCIAL_DRAFTS.md` | X/Twitter post draft (prepared for review only) |

## Files Modified

| Path | Purpose |
|------|---------|
| `01-python-fundamentals/README.md` | Added Day 25 exercise row, test row, how-to-run line, learner-practice-pending entry |
| `02-data-structures-algorithms/README.md` | Added Day 25 trees rows + how-to-run lines |
| `PROGRESS.md` | Added Day 25 Python + DSA entries; Iris Model Evaluation remains In Progress |

## Test Results

All tests executed and verified:
- `01-python-fundamentals/test_day25_exception_handling.py`: **16 tests passed**
- `02-data-structures-algorithms/trees/test_day25_bst_deletion.py`: **16 tests passed**

## Practice Completion Status

| Track | Topic | Status |
|-------|-------|--------|
| Python | Day 25 Exception Handling | Files created, tests verified (16 passed). **Learner practice pending.** |
| DSA | Day 25 Binary Search Trees — Deletion | Files created, tests verified (16 passed). **Learner practice pending.** |
| ML | Iris Model Evaluation | Script complete. **In Progress** — pending your personal review and confirmation. |

Personal practice is NOT marked complete. It remains pending until you confirm completion.

Important: Iris Model Evaluation must remain In Progress until you personally confirm you understand the evaluation results. Do not mark Day 3 of the AI Engineer Journey or any future topic as completed.

## X / Twitter Learning-in-Public Post

Day 25 of my 180-day journey: Python Exception Handling (try/except/else/finally, raise, custom exceptions, all common exception types) and DSA Binary Search Trees — Deletion (leaf, one child, two children, inorder successor). All 32 tests verified. Personal learner practice still pending. #Python #DSA #AIEngineer #LearningInPublic