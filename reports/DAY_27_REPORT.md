# Day 27 Report — Python JSON Handling + DSA Binary Tree Level Order Traversal

## Date: 2026-12-03

## Day 26 Verification

Day 26 was implemented in the latest repository commit (`08f9376`). Its files are present. The existing Python file-handling tests and BST validation tests were rerun:

- `01-python-fundamentals/test_day26_file_handling.py`: passed (10 tests, as recorded by the Day 26 report).
- `02-data-structures-algorithms/trees/test_day26_validate_bst.py`: passed (14 tests, as recorded by the Day 26 report).

## Track A — Python: JSON Handling

The lesson explains JSON as a text format used to store and exchange data, its six value types and Python equivalents, and the relationship between a JSON object and a Python dictionary. It demonstrates the built-in `json` module, `dumps()`/`loads()` for strings, `dump()`/`load()` for files, indentation, modification of loaded data, and handling `JSONDecodeError`.

The Student Records Manager can add, read, search, update, and save records. A student ID must be unique; a duplicate ID is rejected. Missing files, invalid JSON, and non-list JSON values are handled as empty records. The demo and tests use temporary folders, so they do not leave student data in the repository.

## Track B — DSA: Binary Tree Level Order Traversal (BFS)

The lesson compares BFS with the earlier DFS traversals, explains FIFO queue behavior, and uses `collections.deque` with `popleft()` instead of shifting a list with `pop(0)`. `level_order_traversal()` returns values grouped by level; `level_order_traversal_flattened()` returns a flat list. The queue trace shows each visit and updated queue.

The traversal takes O(n) time. Its auxiliary queue uses O(w) space, where w is the tree's maximum level width, with O(n) worst-case queue space. The returned level lists hold O(n) output values.

## Files Created or Completed

| Path | Purpose |
|------|---------|
| `01-python-fundamentals/day27-json-handling.py` | Day 27 JSON lesson and Student Records Manager; repaired the existing untracked draft |
| `01-python-fundamentals/test_day27_json_handling.py` | Six test functions using temporary files/folders |
| `02-data-structures-algorithms/trees/day27-level-order-traversal.py` | Day 27 BFS lesson, grouped and flattened traversal, and queue trace; repaired the existing untracked draft |
| `02-data-structures-algorithms/trees/test_day27_level_order_traversal.py` | Six test functions covering empty, single, balanced, and skewed trees |
| `learning-logs/2026/2026-12-03.md` | Day 27 learning log |
| `reports/DAY_27_SOCIAL_DRAFTS.md` | X/Twitter learning-in-public post |

## Documentation Updated

- `PROGRESS.md`
- `README.md`
- `01-python-fundamentals/README.md`
- `02-data-structures-algorithms/README.md`

## Test Results

- `python 01-python-fundamentals/test_day27_json_handling.py`: **passed**, 6 test functions.
- `python 02-data-structures-algorithms/trees/test_day27_level_order_traversal.py`: **passed**, 6 test functions.
- `python 01-python-fundamentals/test_day26_file_handling.py`: **passed**.
- `python 02-data-structures-algorithms/trees/test_day26_validate_bst.py`: **passed**.
- AST parsing of both Day 27 sources and both new test files: **passed**.

## Practice and AI Engineer Journey Status

Implementation and tests are present; personal practice and understanding remain pending. The existing Iris Model Evaluation remains in progress until you personally review the metrics. AI Engineer Journey Day 3 was not started, and no duplicate Iris project was created.

## Git Status

No Day 27 commit or push was made. The working tree contains numerous unrelated existing changes and untracked files, so only a carefully reviewed selection could be staged. The automatic approval reviewer also rejected Git index writes in this environment. The Day 27 work remains in the working tree.
