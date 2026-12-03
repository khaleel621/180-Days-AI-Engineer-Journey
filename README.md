# AI-Engineer-Journey

A 180-day journey to becoming an AI Engineer. This repository tracks my learning progress from Python fundamentals through advanced AI engineering topics.

Alongside the AI topics, I practice Python and Data Structures & Algorithms (DSA) every day:

* **Python Fundamentals** (`01-python-fundamentals/`) — Python language basics: syntax, conditions, loops, input/output, functions, and beginner programs.
* **Data Structures & Algorithms** (`02-data-structures-algorithms/`) — Algorithmic problem-solving and data-structure practice, organized by topic.

Tests are kept alongside the code they cover. Daily notes are in `learning-logs/`, and detailed reports plus unpublished social drafts are in `reports/`.

## Repository Structure

| Folder | Description | Status |
|--------|-------------|--------|
| `01-python-fundamentals/` | Python basics and practice | In Progress |
| `02-data-structures-algorithms/` | DSA with Python | In Progress |
| `03-machine-learning/` | Machine Learning fundamentals | In Progress |
| `04-deep-learning/` | Deep Learning and neural networks | Not Started |
| `05-generative-ai/` | Generative AI | Not Started |
| `06-llm-engineering/` | LLM Engineering | Not Started |
| `07-rag-systems/` | RAG Systems | Not Started |
| `08-agentic-ai/` | Agentic AI | Not Started |
| `09-backend-and-apis/` | Backend and APIs | Not Started |
| `10-deployment-and-mlops/` | Deployment and MLOps | Not Started |
| `11-projects/` | Capstone projects | Not Started |
| `12-interview-preparation/` | Interview preparation | Not Started |
| `13-job-and-internship-preparation/` | Job and internship preparation | Not Started |
| `learning-logs/` | Daily learning logs | In Progress |
| `reports/` | Daily reports and unpublished social drafts | In Progress |

## Python Fundamentals vs Data Structures & Algorithms

**Python Fundamentals** teaches the Python language itself — variables, data types, conditions, loops, input/output, functions, and basic object-oriented programming. These exercises are about learning syntax and language features.

**Data Structures & Algorithms** focuses on problem-solving patterns — arrays, strings, searching, counting, complexity analysis, and so on. These exercises assume you already know basic Python and focus on algorithms and data structures rather than on teaching Python syntax.

Tests for each folder live beside the code they cover in that folder.

## How to Run Python Practice Files

From the repository root, run any exercise file directly with Python:

```bash
python 01-python-fundamentals/01-student-marks-analysis.py
python 01-python-fundamentals/03-multiplication-table.py
python 02-data-structures-algorithms/arrays/two-sum.py
python 02-data-structures-algorithms/day_02-even-odd.py
```

`03-multiplication-table.py` and `day_02-even-odd.py` read input from the keyboard (`input()`), so run them in an interactive terminal and type a value when prompted.

## How to Run Tests

The repository's test files use plain Python assert statements with an if __name__ == "__main__" runner, so they run directly with Python. Python's built-in unittest module is available, but these test files are designed to be executed directly:

```bash
python 01-python-fundamentals/test_student_marks.py
python 01-python-fundamentals/test_student_marks_oop.py
python 02-data-structures-algorithms/arrays/day01_test_two_sum.py
```

## Current Progress (Verified)

* **Day 1 — 2026-10-19: Student Marks Analysis** — Dictionary storage, average, topper, pass/fail counts, plus Student and MarksBook OOP classes (__init__, self). Verified: test_student_marks.py and test_student_marks_oop.py pass.
* **Day 2 — 2026-10-20: Two Sum** — Nested-loop solution in 02-data-structures-algorithms/arrays/two-sum.py. Verified: day01_test_two_sum.py passes.
* **Day 5 — 2026-10-28: Python Functions + DSA Counting Occurrences** — `add_numbers(a, b)` in `01-python-fundamentals/day05-functions.py` (verified: `Sum: 30`, tests pass) and `count_occurrences(numbers, target)` in `02-data-structures-algorithms/arrays/day05-count-occurrences.py` (verified: `2 appears 3 times`, O(n) time, O(1) extra space, tests pass).
* **Day 6 — 2026-10-29: Dictionaries, Sets, Frequency Counting, and Duplicate Detection** — student marks dictionary (access, add, update, loop) in `01-python-fundamentals/day06-dictionaries.py` (tests pass); `count_frequency(numbers)` and `find_duplicates(numbers)` in `02-data-structures-algorithms/arrays/day06-frequency-and-duplicates.py` (tests pass).
* **Day 7 — 2026-11-01: Linear Search, Binary Search, and Time Complexity** — `linear_search()` with a `for` loop returning the index or `-1` in `02-data-structures-algorithms/arrays/day07-linear-search.py` (verified: `30 found at index 2`, tests pass); `binary_search()` with `low`/`high`/`mid` on sorted lists in `02-data-structures-algorithms/arrays/day07-binary-search.py` (verified: `50 found at index 4`, tests pass); algorithm comparison in `day07-search-comparison.md`.
* **Day 8 — 2026-11-02: Sorting Algorithms — Bubble Sort and Selection Sort** — `bubble_sort()` with nested loops, adjacent comparison, swap, and optimized early-exit via swap flag in `02-data-structures-algorithms/arrays/day08-bubble-sort.py` (verified: `[5, 3, 8, 1, 2]` → `[1, 2, 3, 5, 8]`, tests pass); `selection_sort()` finding the minimum in the unsorted section and swapping into place in `02-data-structures-algorithms/arrays/day08-selection-sort.py` (verified: `[64, 25, 12, 22, 11]` → `[11, 12, 22, 25, 64]`, tests pass); sorting comparison in `day08-sorting-comparison.md` with best/average/worst case table.
* **Day 2 Practice Continuation — 2026-10-25: Even/Odd and Multiplication Table** — day_02-even-odd.py and 03-multiplication-table.py implemented and behavior verified. `test_day02-conditions-loops.py` now correctly loads from the DSA folder path and all tests pass.
* **DSA array counting** — `count-even-numbers.py` (in `02-data-structures-algorithms/arrays/`) implemented and verified. `test_count_even_numbers.py` passes all test cases.
* **Python + DSA Day 27 — 2026-12-03: JSON Handling and Binary Tree Level Order Traversal (BFS)** — JSON student-record manager in `01-python-fundamentals/day27-json-handling.py` and queue-based level order traversal in `02-data-structures-algorithms/trees/day27-level-order-traversal.py`. Both test files pass (6 test functions each). Learner practice remains pending.

* **Day 14 — 2026-11-11: Python Modules and Packages + DSA Evaluate Reverse Polish Notation** — `calculate_circle_area(radius)` using `math.pi`, `generate_random_number()` using `random.randint(1, 100)`, and importing from a custom module (`math_operations.py`) via `import`, `from ... import`, and `... as` in `01-python-fundamentals/day14-modules-and-packages.py` (verified: `test_day14_modules_and_packages.py` passes); `eval_rpn(tokens)` using a stack with `+`, `-`, `*`, `/`, division truncating toward zero, and negative-number handling in `02-data-structures-algorithms/stacks/day14-evaluate-reverse-polish-notation.py` (verified: `test_day14_evaluate_reverse_polish_notation.py` passes). Learner practice pending.

* **Day 15 — 2026-11-13: Python OOP (Classes and Objects) + DSA Next Greater Element (Stack)** — `Student` and `BankAccount` classes (`__init__`, instance attributes, `is_passed` with marks >= 40, deposit/withdraw with validation) in `01-python-fundamentals/day15-oop-classes-and-objects.py` (verified: `test_day15_oop_classes_and_objects.py` passes); `next_greater_element()` using a stack with right-to-left traversal in `02-data-structures-algorithms/stacks/day15-next-greater-element.py` (verified: `test_day15_next_greater_element.py` passes). Learner practice pending.

* **Day 16 — 2026-11-14: Python OOP (Inheritance, Method Overriding and super()) + DSA Daily Temperatures (Monotonic Stack)** — `Employee`, `Manager(Employee)`, `Animal`/`Dog`/`Cat`, and `Shape`/`Rectangle`/`Circle` with `super()`, method overriding, `math.pi`, and `ValueError` validation in `01-python-fundamentals/day16-inheritance-and-method-overriding.py` (verified: `test_day16_inheritance_and_method_overriding.py` passes); `daily_temperatures()` using a monotonic stack storing indices with left-to-right traversal in `02-data-structures-algorithms/stacks/day16-daily-temperatures.py` (verified: `test_day16_daily_temperatures.py` passes). Learner practice pending.

* **Day 17 — 2026-11-15: Python OOP (Encapsulation and Access Modifiers) + DSA Largest Rectangle in Histogram (Monotonic Stack)** — `BankAccount` with public `account_holder_name`, protected `_account_number`, private `__balance`, `deposit()`, `withdraw()`, `get_balance()`, getters/setters, and `ValueError` validation in `01-python-fundamentals/day17-encapsulation.py` (verified: `test_day17_encapsulation.py` passes); `largest_rectangle(heights)` using a monotonic increasing stack with O(n) time and O(n) extra space in `02-data-structures-algorithms/stacks/day17-largest-rectangle.py` (verified: `test_day17_largest_rectangle.py` passes). Learner practice pending.
* **Day 20 — 2026-11-19: Python OOP Encapsulation + DSA Minimum Window Substring** — `BankAccount` class with a private `__balance`, `deposit()`, `withdraw()`, `display_balance()`, getters/setters with validation (prevents negative deposits and overdrafts) in `01-python-fundamentals/day20-oop-encapsulation.py` (verified: `test_day20_oop_encapsulation.py` passes); `min_window(s, t)` sliding window with a frequency dictionary returning the smallest substring of `s` containing all characters of `t` (including duplicates) in `02-data-structures-algorithms/strings/day20-minimum-window-substring.py` (verified: `test_day20_minimum_window_substring.py` passes). Learner practice pending.

Python + DSA day numbers are separate from the AI Engineer Journey counter. AI Journey Day 2 (Iris Model Evaluation) remains in progress pending your personal review; AI Journey Day 3 has not started.

## Documentation

* [PROGRESS.md](PROGRESS.md) — Detailed progress tracking
* [ROADMAP.md](ROADMAP.md) — 180-day AI Engineering roadmap
* [01-python-fundamentals/README.md](01-python-fundamentals/README.md) — Python fundamentals exercises
* [02-data-structures-algorithms/README.md](02-data-structures-algorithms/README.md) — DSA exercises
* [learning-logs/2026/](learning-logs/2026/) — Daily learning logs
* [reports/](reports/) — Daily reports and unpublished social drafts

