# Day 26 Report — Python File Handling & DSA Validate Binary Search Tree

## Date: 2026-12-02

## Topics Covered

### Track A — Python: File Handling

- What a Python file is: persistent storage on disk that survives after the program ends.
- Why we need files: persistence, sharing, large datasets, configuration, logs.
- `open()` function: opens a file and returns a file object; takes file path and mode.
- File modes: `"r"` (read), `"w"` (write), `"a"` (append), `"x"` (create).
- Reading files: `read()` (whole content), `readline()` (one line), `readlines()` (list of lines).
- Writing content: `write()` writes a string; does not add `"\n"` automatically.
- Appending content: `"a"` mode adds to end without overwriting existing content.
- The `with` statement: automatic file closure, even on errors.
- File paths: relative and absolute paths; Windows path considerations.
- File-related exceptions: `FileNotFoundError`, `PermissionError`, `IOError`; try/except handling.
- Text files: human-readable text, read as strings by default.
- CSV files: `csv` module with `csv.writer()` and `csv.reader()`; `newline=""` recommended on Windows.
- Practical app: Student Records Manager demonstrating create, read, append, missing-file handling, and CSV read/write.
- Implemented in `01-python-fundamentals/day26-file-handling.py`: `create_student_record()`, `add_student_record()`, `read_student_records()`, `create_student_csv()`, `read_student_csv()`, `file_exists()`, `main()`.

### Track B — DSA: Validate Binary Search Tree

- What a valid BST means: every node satisfies the BST ordering property relative to ALL ancestors.
- BST ordering property: left subtree values <= node.value < right subtree values.
- Documented duplicate rule: equal values go to the LEFT subtree (consistent with Day 24/25).
- Why checking only immediate children is insufficient: deep descendants can violate ancestor boundaries.
- Minimum and maximum boundaries: track allowed value range during recursion; boundaries narrow each step.
- `is_valid_bst()`: public entry point that starts recursion with (-inf, inf) boundaries.
- `_is_valid_bst_helper()`: recursive helper with min/max boundaries and `max_inclusive` flag for duplicate support.
- How value ranges change: left recursion sets max=node.value (inclusive); right recursion sets min=node.value (exclusive).
- Time complexity: O(n) where n is number of nodes. Space complexity: O(h) where h is tree height.
- Implemented in `02-data-structures-algorithms/trees/day26-validate-binary-search-tree.py`: `TreeNode`, `is_valid_bst()`, `_is_valid_bst_helper()`, `build_bst()`, `insert_bst()`, `print_tree()`, `main()`.

### Track C — Machine Learning: Iris Model Evaluation (In Progress)

- Did NOT start AI Journey Day 3. Did NOT create a duplicate Iris project.
- Iris Model Evaluation remains **In Progress** pending your personal review and confirmation.

## Files Created

| Path | Purpose |
|------|---------|
| `01-python-fundamentals/day26-file-handling.py` | Source: all 12 file handling topics + Student Records Manager practical app |
| `01-python-fundamentals/test_day26_file_handling.py` | Tests for file handling (10 tests) |
| `02-data-structures-algorithms/trees/day26-validate-binary-search-tree.py` | Source: `TreeNode`, `is_valid_bst()`, `_is_valid_bst_helper()`, demo with 7 examples |
| `02-data-structures-algorithms/trees/test_day26_validate_bst.py` | Tests for BST validation (14 tests) |
| `learning-logs/2026/2026-12-02.md` | Learning log for Day 26 |
| `reports/DAY_26_REPORT.md` | This report |
| `reports/DAY_26_SOCIAL_DRAFTS.md` | X/Twitter post draft (prepared for review only) |

## Files Modified

| Path | Purpose |
|------|---------|
| `01-python-fundamentals/README.md` | Added Day 26 exercise row, test row, how-to-run line, learner-practice-pending entry |
| `02-data-structures-algorithms/README.md` | Added Day 26 trees rows + how-to-run lines |
| `PROGRESS.md` | Added Day 26 Python + DSA entries; Iris Model Evaluation remains In Progress |

## Test Results

All tests executed and verified:
- `01-python-fundamentals/test_day26_file_handling.py`: **10 tests passed**
- `02-data-structures-algorithms/trees/test_day26_validate_bst.py`: **14 tests passed**

## Practice Completion Status

| Track | Topic | Status |
|-------|-------|--------|
| Python | Day 26 File Handling | Files created, tests verified (10 passed). **Learner practice pending.** |
| DSA | Day 26 Validate Binary Search Tree | Files created, tests verified (14 passed). **Learner practice pending.** |
| ML | Iris Model Evaluation | Script complete. **In Progress** — pending your personal review and confirmation. |

Personal practice is NOT marked complete. It remains pending until you confirm completion.

Important: Iris Model Evaluation must remain In Progress until you personally confirm you understand the evaluation results. Do not mark Day 3 of the AI Engineer Journey or any future topic as completed.

## X / Twitter Learning-in-Public Post

Day 26 of my 180-day journey: Python File Handling (read/write/append/create modes, with statement, exceptions, CSV module, Student Records Manager) and DSA Validate Binary Search Tree (min/max boundaries, recursion, why immediate-child check fails). 24 tests verified. Personal learner practice still pending. #Python #DSA #AIEngineer #LearningInPublic