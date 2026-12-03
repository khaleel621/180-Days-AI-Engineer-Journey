# Progress Tracking

## Day 1 — 2026-10-19: Python Fundamentals

| Exercise | Status | Details |
|----------|--------|---------|
| Student Marks Analysis | Completed | Dictionary, average, topper, pass/fail count; OOP `Student` and `MarksBook` classes (`__init__`/`self`), edge cases and invalid input handling. Verified: `test_student_marks.py` and `test_student_marks_oop.py` pass. |

### Concepts Learned
- [x] Dictionary storage and iteration
- [x] `for` loops over `.values()` and `.items()`
- [x] `if` conditions
- [x] f-string formatting
- [x] Classes and objects (`Student`, `MarksBook`)
- [x] `__init__` constructor and `self` parameter

## Day 2 — 2026-10-20: Python + DSA

| Exercise | Status | Details |
|----------|--------|---------|
| Two Sum (Nested Loop) | Completed | Nested loops, `range()`, `break`, found flag. File: `02-data-structures-algorithms/arrays/two-sum.py`. Verified: `day01_test_two_sum.py` passes. |

### Concepts Learned
- [x] List indexing
- [x] `range()` function
- [x] `if` conditions
- [x] `break` statement
- [x] Boolean flag pattern
- [x] Time complexity analysis (O(n²))

## Day 2 Practice Continuation — Conditions, Loops & Problem-Solving (2026-10-25)

| Exercise | Status | Details |
|----------|--------|---------|
| Even or Odd | Completed — verified | `even_or_odd(number)` in `02-data-structures-algorithms/arrays/day_02-even-odd.py`. Handles `% 2`, positive, zero, and negative integers. `test_day02-conditions-loops.py` now correctly loads from the DSA folder path and all tests pass. |
| Multiplication Table | Completed — verified | `multiplication_table(number)` in `01-python-fundamentals/03-multiplication-table.py`. Uses a `for` loop and `range(1, 11)`. Covered by `test_day02-conditions-loops.py` which now passes. |

### Concepts Practiced
- [x] Modulus (`%`) for even/odd checks
- [x] `for` loops with `range()`
- [x] Conditional counting with an initialized counter

## Day 2 — DSA: Array Counting

| Exercise | Status | Details |
|----------|--------|---------|
| Count Even Numbers (DSA) | Completed — verified | `count_even_numbers(numbers)` in `02-data-structures-algorithms/arrays/count-even-numbers.py`. Single loop with modulus check; O(n) time, O(1) extra space. Handles empty list, negative numbers, and zero. Verified: `test_count_even_numbers.py` passes (6 test cases). |

## Day 2 — 2026-10-20: Machine Learning

| Exercise | Status | Details |
|----------|--------|---------|
| Pandas and EDA | Completed | Data exploration with Pandas |
| Iris Classification — Model Training | Completed | Training accuracy observed in a verification run (Python 3.13.9, scikit-learn 1.9.1): 0.9750 |
| Iris Classification — Model Evaluation | In Progress | Script written; execution verified in a separate session on 2026-10-23; test accuracy observed: 1.0000 (30 test samples). Results may vary across environments; your personal review and exercise completion remain pending. |

### Concepts Learned (ML)
- [x] Pandas DataFrame operations
- [x] Exploratory data analysis (EDA)
- [x] Loading datasets from `sklearn.datasets`
- [x] Train/test split with `train_test_split`
- [x] Logistic Regression with `sklearn.linear_model`
- [x] Accuracy calculation with `accuracy_score`
- [ ] Confusion matrix interpretation
- [ ] Classification report (precision, recall, F1-score)
- [ ] Model evaluation verification

## Day 5 — 2026-10-28: Python Functions + DSA Counting Occurrences

| Exercise | Status | Details |
|----------|--------|---------|
| Add Two Numbers | Completed — verified | `add_numbers(a, b)` in `01-python-fundamentals/day05-functions.py`. Defines with `def`, takes two numeric parameters, returns their sum without printing inside the function, includes basic numeric input validation. Demo prints `Sum: 30` for 10 and 20. Verified: `test_day05_functions.py` passes (10+20=30, 0+0=0, -5+2=-3). |
| Count Occurrences (DSA) | Completed — verified | `count_occurrences(numbers, target)` in `02-data-structures-algorithms/arrays/day05-count-occurrences.py`. Initializes a counter to zero, uses a `for` loop, increments on a match, returns the count; no `.count()` or `collections.Counter`. Handles empty lists and absent targets (0). Demo prints `2 appears 3 times` for `[2, 5, 2, 8, 2, 10, 5]` with target `2`. Complexity: O(n) time, O(1) extra space. Verified: `test_day05_count_occurrences.py` passes (all 5 cases). |

### Concepts Learned

- [x] Defining functions with `def` and calling them
- [x] Parameters and arguments
- [x] `return` values vs `print()` output
- [x] Basic input validation (`isinstance` check)
- [x] Linear scan with an initialized counter
- [x] Time complexity O(n) and auxiliary space O(1)

## Day 6 — 2026-10-29: Dictionaries, Sets, Frequency Counting, and Duplicate Detection

| Exercise | Status | Details |
|----------|--------|---------|
| Student Marks Dictionary | Completed — verified | Dictionary access, add, update, and loop in `01-python-fundamentals/day06-dictionaries.py`. Verified: `test_day06_dictionaries.py` passes (5 tests: access, add, update, missing student, loop). |
| Count Frequencies | Completed — verified | `count_frequency(numbers)` in `02-data-structures-algorithms/arrays/day06-frequency-and-duplicates.py`. Loop + dictionary, no `list.count()` or `collections.Counter`. Handles empty list and negative/zero values. Verified: tests pass. |
| Understand Sets | Completed — verified | `set()` keeps only unique values; display order is not guaranteed. Demonstrated in `day06-frequency-and-duplicates.py`. |
| Detect Duplicates | Completed — verified | `find_duplicates(numbers)` in `02-data-structures-algorithms/arrays/day06-frequency-and-duplicates.py`. Loop + sets; each duplicate appears once, in order of first repeated detection. Handles empty list, unique-only input, all-same input, multiple duplicates, negatives, and zero. Verified: tests pass (10 cases). |

### Concepts Learned

- [x] Dictionary key/value pairs, access by key, add, update, `.items()` iteration
- [x] Frequency counting with a dictionary and one loop
- [x] Sets store unique values; sets are unordered
- [x] Duplicate detection with `seen` and `already_recorded` sets
- [x] `list.count()` and `collections.Counter` intentionally not used
- [x] O(n) time and O(k) auxiliary space for counting and duplicate detection

## Day 7 — 2026-11-01: Linear Search, Binary Search, and Time Complexity

| Exercise | Status | Details |
|----------|--------|---------|
| Linear Search | Completed — verified | `linear_search(numbers, target)` in `02-data-structures-algorithms/arrays/day07-linear-search.py`. Uses a `for` loop, checks each element one by one, returns the index if found and `-1` otherwise. Works on sorted or unsorted lists. Demo prints `30 found at index 2` for `[10, 20, 30, 40, 50]` with target `30`. Verified: `test_day07-linear-search.py` passes (7 tests). |
| Binary Search | Completed — verified | `binary_search(numbers, target)` in `02-data-structures-algorithms/arrays/day07-binary-search.py`. Requires a sorted list; uses `low`, `high`, `mid = (low + high) // 2` and a `while` loop; returns the index if found and `-1` otherwise. Demo prints `50 found at index 4` for `[10, 20, 30, 40, 50, 60, 70]` with target `50`. Verified: `test_day07-binary-search.py` passes (9 tests). |
| Search Comparison | Completed — verified | Beginner-friendly comparison in `02-data-structures-algorithms/arrays/day07-search-comparison.md`: how each algorithm works, why binary search requires sorted data, time complexity, and a best/average/worst case table. |

### Concepts Learned

- [x] Linear search: one `for` loop, check each element, return index or `-1`; O(n) time, O(1) extra space.
- [x] Binary search: `low`, `high`, `mid`, `while low <= high`, halve the range each step; O(log n) time, O(1) extra space.
- [x] Binary search requires sorted data; linear search does not.
- [x] Best case O(1) for both; average/worst O(n) for linear, O(log n) for binary.
- [x] Time complexity introduction: best, average, and worst case.

## Day 8 — 2026-11-02: Sorting Algorithms — Bubble Sort and Selection Sort

| Exercise | Status | Details |
|----------|--------|---------|
| Bubble Sort | Completed — verified | `bubble_sort(numbers)` in `02-data-structures-algorithms/arrays/day08-bubble-sort.py`. Uses nested loops, compares adjacent elements, swaps when in wrong order. Optimized with a swap flag to stop early if no swaps occur (best case O(n)). Returns a new sorted list; the original list is not modified. Demo: `[5, 3, 8, 1, 2]` → `[1, 2, 3, 5, 8]`. Verified: `test_day08-bubble-sort.py` passes (9 tests). |
| Selection Sort | Completed — verified | `selection_sort(numbers)` in `02-data-structures-algorithms/arrays/day08-selection-sort.py`. Finds the smallest element in the unsorted section and swaps it into the correct position at the boundary. Returns a new sorted list; the original list is not modified. Demo: `[64, 25, 12, 22, 11]` → `[11, 12, 22, 25, 64]`. Verified: `test_day08-selection-sort.py` passes (9 tests). |
| Sorting Comparison | Completed — verified | Beginner-friendly comparison in `02-data-structures-algorithms/arrays/day08-sorting-comparison.md`: what sorting means, how bubble sort works, how selection sort works, key differences, why sorting is useful, and a best/average/worst case time complexity table. |

### Concepts Learned

- [x] Bubble sort: nested loops, adjacent element comparison, swapping, O(n²) average/worst, O(n) best with early-exit optimization.
- [x] Selection sort: find minimum in unsorted section, swap into boundary position, O(n²) for all cases, at most n−1 swaps.
- [x] Both algorithms return a new sorted list without modifying the original.
- [x] Time complexity table: best/average/worst case for both algorithms.
- [x] Writing automated tests for edge cases: empty list, single element, duplicates, negatives, zeros, already sorted, reverse sorted.

## Day 9 — 2026-11-03: Python List Comprehensions + DSA Best Time to Buy and Sell Stock

| Exercise | Status | Details |
|----------|--------|---------|
| square_numbers(numbers) | Files created; tests pass | `square_numbers(numbers)` in `01-python-fundamentals/day09-list-comprehensions.py`. Uses a list comprehension `[x * x for x in numbers]` to return a new list of squares. Original list is not modified. Verified: `test_day09_list_comprehensions.py` passes (8 tests). |
| filter_even_numbers(numbers) | Files created; tests pass | `filter_even_numbers(numbers)` in `01-python-fundamentals/day09-list-comprehensions.py`. Uses a list comprehension with `if` condition `[x for x in numbers if x % 2 == 0]` to return only even numbers. Original list is not modified. Verified: `test_day09_list_comprehensions.py` passes (8 tests). |
| Best Time to Buy and Sell Stock (max_profit) | Files created; tests pass | `max_profit(prices)` in `02-data-structures-algorithms/arrays/day09-best-time-to-buy-and-sell-stock.py`. Single-pass algorithm tracking `minimum_price` and `maximum_profit`. O(n) time, O(1) extra space. Verified: `test_day09_best_time_to_buy_and_sell_stock.py` passes (11 tests). |

### Concepts Learned — Python Day 9

- [ ] List comprehensions: `[expression for item in iterable if condition]`
- [ ] `square_numbers()` — transform each element with a comprehension
- [ ] `filter_even_numbers()` — filter with an `if` condition in a comprehension
- [ ] `map()` and `filter()` intentionally not used
- [ ] Input list not modified — a new list is returned

### Concepts Learned — DSA Day 9

- [ ] Single-pass maximum profit: track `minimum_price` and `maximum_profit`
- [ ] Buy day must be before sell day — only earlier prices are considered for buying
- [ ] Minimum price updated during traversal to unlock future profits
- [ ] Time complexity: O(n); extra space complexity: O(1)
- [ ] No nested loops or sorting used

### Learner Practice Status

- Python Day 9 list comprehensions: Implementation and tests created and verified. **Learner practice pending.**
- DSA Day 9 stock profit: Implementation and tests created and verified. **Learner practice pending.**
- AI Journey Day 2 model evaluation: Script exists; execution blocked by missing scikit-learn in this environment. **Personal review pending.**

## Day 10 — 2026-11-05: Python Tuples and Sets + DSA Contains Duplicate

| Exercise | Status | Details |
|----------|--------|---------|
| tuple_information(items) | Files created; tests pass | `tuple_information(items)` in `01-python-fundamentals/day10-tuples-and-sets.py`. Returns count, first, last elements. Handles empty tuple safely. Verified: `test_day10_tuples_and_sets.py` passes (7 tests). |
| remove_duplicates(numbers) | Files created; tests pass | `remove_duplicates(numbers)` in `01-python-fundamentals/day10-tuples-and-sets.py`. Uses a set to remove duplicates. Original input not modified. Verified: `test_day10_tuples_and_sets.py` passes (7 tests). |
| contains_duplicate(numbers) | Files created; tests pass | `contains_duplicate(numbers)` in `02-data-structures-algorithms/arrays/day10-contains-duplicate.py`. Set-based duplicate detection. O(n) time, O(n) extra space. Verified: `test_day10_contains_duplicate.py` passes (9 tests). |

### Concepts Learned — Python Day 10

- [ ] Tuples: ordered, immutable collections created with `()`
- [ ] Tuple indexing: positive (from 0) and negative (from -1)
- [ ] Immutability: tuples cannot be modified after creation
- [ ] Sets: unordered collections of unique values created with `{}` or `set()`
- [ ] Set operations: add, remove, discard, pop, union, intersection, difference, symmetric difference
- [ ] Sets do not guarantee original ordering
- [ ] `tuple_information(items)` — count, first, last; empty tuple handled safely
- [ ] `remove_duplicates(numbers)` — set-based dedup, input not modified

### Concepts Learned — DSA Day 10

- [ ] Contains Duplicate: detect if any value appears at least twice
- [ ] Set-based approach: check membership in a set while iterating
- [ ] A set stores only unique values
- [ ] Time complexity: O(n) — one pass through the list
- [ ] Extra space complexity: O(n) — the set may store up to n elements

## Day 11 — 2026-11-06: Python Dictionary Methods and Frequency Counting + DSA Valid Anagram

| Exercise | Status | Details |
|----------|--------|---------|
| calculate_total_marks(marks) | Files created; tests pass | `calculate_total_marks(marks)` in `01-python-fundamentals/day11-dictionaries-frequency.py`. Sums all values in a dictionary. Verified: `test_day11_dictionaries_frequency.py` passes. |
| character_frequency(text) | Files created; tests pass | `character_frequency(text)` in `01-python-fundamentals/day11-dictionaries-frequency.py`. Counts character frequencies using a dictionary. Verified: `test_day11_dictionaries_frequency.py` passes. |
| is_anagram(s, t) | Files created; tests pass | `is_anagram(s, t)` in `02-data-structures-algorithms/strings/is_anagram.py`. Dictionary frequency counting, O(n) time, O(k) extra space, no sorted(). Verified: `test_day11_valid_anagram.py` passes (14 tests). |

### Concepts Learned — Python Day 11

- [ ] Dictionaries: key-value pairs created with `{}`
- [ ] Creating dictionaries: empty, with items, mixed types
- [ ] Accessing values: square brackets `[]` and `.get()`
- [ ] Adding values: assignment `dict[key] = value`
- [ ] Updating values: assignment and `.update()`
- [ ] Removing entries: `.pop()` and `del`
- [ ] `.keys()` — view of all keys
- [ ] `.values()` — view of all values
- [ ] `.items()` — view of all key-value pairs
- [ ] Dictionary iteration: iterating over keys directly
- [ ] Frequency counting: using a dictionary to count occurrences
- [ ] `calculate_total_marks(marks)` — sum of all dictionary values
- [ ] `character_frequency(text)` — character frequency dictionary

### Concepts Learned — DSA Day 11

- [ ] Valid Anagram: determine if two strings are anagrams
- [ ] Dictionary frequency counting: count characters in first string, decrement with second
- [ ] Early length check: different lengths cannot be anagrams
- [ ] No `sorted()` used
- [ ] Time complexity: O(n) — one pass through each string
- [ ] Extra space complexity: O(k) — k distinct characters

## Day 12 — 2026-11-09: Python Exception Handling + DSA Valid Parentheses

| Exercise | Status | Details |
|----------|--------|---------|
| `safe_divide(a, b)` | Files created; tests pass | `safe_divide(a, b)` in `01-python-fundamentals/day12-exception-handling.py`. Divides `a` by `b` using try/except/else/finally. Catches `ZeroDivisionError` and returns a clear message instead of crashing. Verified: `test_day12_exception_handling.py` passes (10 tests). |
| `convert_to_integer(value)` | Files created; tests pass | `convert_to_integer(value)` in `01-python-fundamentals/day12-exception-handling.py`. Converts valid input to an integer and catches `ValueError`, returning a clear message for invalid input. Verified: `test_day12_exception_handling.py` passes (10 tests). |
| `is_valid(s)` | Files created; tests pass | `is_valid(s)` in `02-data-structures-algorithms/stacks/day12-valid-parentheses.py`. Valid parentheses using a stack implemented with a Python list (`append()`/`pop()`). Supports `()`, `{}`, `[]`. O(n) time, O(n) space. Verified: `test_day12_valid_parentheses.py` passes (9 tests). |

### Concepts Learned — Python Day 12

- [ ] Exception handling with `try`, `except`, `else`, and `finally` blocks.
- [ ] Catching `ZeroDivisionError` during division.
- [ ] Catching `ValueError` during integer conversion.
- [ ] Returning clear error messages instead of crashing.
- [ ] `finally` block always runs, useful for cleanup.

### Concepts Learned — DSA Day 12

- [ ] Valid Parentheses: determine whether brackets are correctly matched.
- [ ] Stack implemented with a Python list.
- [ ] `append()` pushes opening brackets; `pop()` removes the most recent one (LIFO).
- [ ] Matching pairs `()`, `{}`, `[]` using a closing-to-opening dictionary.
- [ ] Empty string is valid; unmatched or mis-nested brackets are invalid.
- [ ] Time complexity: O(n) — one pass through the string.
- [ ] Extra space complexity: O(n) — the stack may hold up to n opening brackets.
- [ ] No `sorted()`, no regular expressions, no counting instead of a stack.

## Day 13 — 2026-11-10: Python File Handling + DSA Min Stack

| Exercise | Status | Details |
|----------|--------|---------|
| Save student details (write mode) | Files created; tests pass | `save_student_details(filename, name, marks)` in `01-python-fundamentals/day13-file-handling.py`. Writes student name and marks using `with open()` in write mode. Verified: `test_day13_file_handling.py` passes (7 tests). |
| Read file content | Files created; tests pass | `read_file(filename)` in `01-python-fundamentals/day13-file-handling.py`. Reads and returns complete file content; handles `FileNotFoundError`. Verified: `test_day13_file_handling.py` passes (7 tests). |
| Append student subject | Files created; tests pass | `append_student_subject(filename, subject)` in `01-python-fundamentals/day13-file-handling.py`. Appends using `with open()` in append mode without overwriting existing content. Verified: `test_day13_file_handling.py` passes (7 tests). |
| Min Stack | Files created; tests pass | `MinStack` class in `02-data-structures-algorithms/stacks/day13-min-stack.py`. Two-stack approach: `stack` stores all values, `min_stack` tracks minimums. `push`, `pop`, `top`, `get_min` run in O(1); `get_min()` does not use built-in `min()`. Empty stack returns None. Verified: `test_day13_min_stack.py` passes (9 tests). |

### Concepts Learned — Python Day 13

- [ ] File handling with `with open()` in write (`"w"`), read (`"r"`), and append (`"a"`) modes.
- [ ] Writing student details to a file.
- [ ] Reading complete file content.
- [ ] Catching `FileNotFoundError` for missing files.
- [ ] Appending content without overwriting existing content.
- [ ] The `with` statement closes files automatically.

### Concepts Learned — DSA Day 13

- [ ] Min Stack using two stacks.
- [ ] One stack stores all values; the second tracks minimum values.
- [ ] `push(value)` updates `min_stack` when `value <= current minimum` (handles repeated minimums).
- [ ] `pop()` removes from `min_stack` when the popped value equals the current minimum.
- [ ] `top()` returns the top value without removing it.
- [ ] `get_min()` returns the top of `min_stack` without using built-in `min()`.
- [ ] All four operations run in O(1) time.
- [ ] Empty-stack behaviour: `pop()`, `top()`, `get_min()` return None.
- [ ] Time complexity: O(1); Space complexity: O(n).

## Day 14 — 2026-11-11: Python Modules and Packages + DSA Reverse Polish Notation

| Exercise | Status | Details |
|----------|--------|---------|
| Python: Modules and Packages | Implemented — verified | `calculate_circle_area(radius)` using `math.pi` and `generate_random_number()` using `random.randint(1, 100)` in `01-python-fundamentals/day14-modules-and-packages.py`; importing from custom module `math_operations.py` (`add`, `subtract`, `multiply`, `divide` with division-by-zero handling) demonstrated via `import`, `from ... import`, and `... as`. Verified: `test_day14_modules_and_packages.py` passes (12 tests). |
| DSA: Evaluate Reverse Polish Notation | Implemented — verified | `eval_rpn(tokens)` using a stack in `02-data-structures-algorithms/stacks/day14-evaluate-reverse-polish-notation.py`; supports `+`, `-`, `*`, `/`; correct operand order; division truncates toward zero; handles negative numbers; does not use `eval()`. Verified: `test_day14_evaluate_reverse_polish_notation.py` passes (11 tests), including all six required cases. |

### Concepts Learned — Python Day 14

- [ ] `import math` and `math.pi` for mathematical constants.
- [ ] `import random` and `random.randint(1, 100)` for random integers.
- [ ] `import module` — access functions with `module.function()`.
- [ ] `from module import function` — import specific functions directly.
- [ ] `from module import function as alias` — import with an alias using `as`.
- [ ] Custom helper module `math_operations.py` with `add`, `subtract`, `multiply`, `divide`; division by zero returns a clear error message.
- [ ] Negative radius input raises `ValueError`.

### Concepts Learned — DSA Day 14

- [ ] Reverse Polish Notation (postfix): operators follow their operands.
- [ ] Use a stack (Python list with `append`/`pop`).
- [ ] Push numbers; on an operator, pop the right operand first, then the left operand, compute, and push the result.
- [ ] Operand order matters for `-` and `/`.
- [ ] Division truncates toward zero via `int(a / b)` (not `a // b`).
- [ ] Negative tokens like "-7" are handled by `int()`.
- [ ] `eval()` is NOT used.
- [ ] Time complexity: O(n); Space complexity: O(n).

## Day 15 — 2026-11-13: Python OOP (Classes and Objects) + DSA Next Greater Element (Stack)

| Exercise | Status | Details |
|----------|--------|---------|
| `Student` class | Files created; tests pass | `Student(name, marks)` in `01-python-fundamentals/day15-oop-classes-and-objects.py`. Stores name and marks; `display_details()` prints the student's details; `is_passed()` returns `True` when marks are at least 40, `False` otherwise. Invalid name/marks raise `ValueError`. Verified: `test_day15_oop_classes_and_objects.py` passes (17 tests). |
| `BankAccount` class | Files created; tests pass | `BankAccount(owner, balance)` in `01-python-fundamentals/day15-oop-classes-and-objects.py`. Stores owner and balance; `deposit()` accepts positive amounts; `withdraw()` accepts positive amounts within the balance; `get_balance()` returns the balance. Invalid transactions and insufficient balance raise `ValueError` and leave the balance unchanged. Verified: `test_day15_oop_classes_and_objects.py` passes (17 tests). |
| `next_greater_element(numbers)` | Files created; tests pass | `next_greater_element()` in `02-data-structures-algorithms/stacks/day15-next-greater-element.py`. Stack-based next greater element with right-to-left traversal; O(n) time, O(n) space; handles duplicates, empty input, and does not modify the input. Verified: `test_day15_next_greater_element.py` passes (11 tests). |

### Concepts Learned — Python Day 15

- [ ] Classes and objects: `class` keyword, `__init__` constructor, `self`.
- [ ] Instance attributes: each object stores its own data.
- [ ] Methods: `display_details()`, `is_passed()`, `deposit()`, `withdraw()`, `get_balance()`.
- [ ] Input validation with `ValueError` and clear error messages.
- [ ] Object independence: changing one object never affects another object.

### Concepts Learned — DSA Day 15

- [ ] Next Greater Element: first strictly greater element to the right; `-1` when none exists.
- [ ] Stack implemented with a Python list (`append()`/`pop()`).
- [ ] Traversing the input from right to left.
- [ ] Monotonic decreasing stack: each element pushed once, popped at most once.
- [ ] Duplicate values: equal values are not "greater", so they are popped.
- [ ] Time complexity: O(n); Space complexity: O(n).
- [ ] The original input list is not modified.

## Day 16 — 2026-11-14: Python + DSA

| Exercise | Status | Details |
|----------|--------|---------|
| Python: Inheritance, Method Overriding and super() | Implemented — tests verified | `Employee`, `Manager(Employee)`, `Animal`/`Dog`/`Cat`, `Shape`/`Rectangle`/`Circle` in `01-python-fundamentals/day16-inheritance-and-method-overriding.py`. `super()` used in `Manager`; method overriding demonstrated; dimensions validated with `ValueError`; `math.pi` for circle area. Verified: `test_day16_inheritance_and_method_overriding.py` passes (24 tests). |
| DSA: Daily Temperatures (Monotonic Stack) | Implemented — tests verified | `daily_temperatures(temperatures)` in `02-data-structures-algorithms/stacks/day16-daily-temperatures.py`. Monotonic stack storing indices, left-to-right traversal, zero-initialized result. Verified: `test_day16_daily_temperatures.py` passes (10 tests). |

### Concepts Learned — Python Day 16

- [ ] Parent and child classes; inheritance (`Manager` extends `Employee`).
- [ ] `super()` to call the parent `__init__` for inherited attributes.
- [ ] Method overriding: child redefines a parent method (`display_details`, `make_sound`, `area`).
- [ ] Each object's attributes are independent.
- [ ] `math.pi` for circle area.
- [ ] Input validation with `ValueError` and documented error behaviour.

### Concepts Learned — DSA Day 16

- [ ] Daily Temperatures: days until a warmer temperature; `0` when none exists.
- [ ] Monotonic stack storing indices (not temperatures).
- [ ] Left-to-right traversal of the input.
- [ ] Result list initialized with zeros.
- [ ] Input list not modified; no nested-loop main solution.
- [ ] Time complexity: O(n); Space complexity: O(n).

## Day 17 — 2026-11-15: Python OOP Encapsulation and Largest Rectangle in Histogram

| Exercise | Status | Details |
|----------|--------|---------|
| OOP Encapsulation — BankAccount | Implemented — tests verified | `01-python-fundamentals/day17-encapsulation.py`: public `account_holder_name`, protected `_account_number`, private `__balance`, `deposit()`, `withdraw()`, `get_balance()`, getter/setter for the account holder name, input validation with `ValueError`. Verified: `test_day17_encapsulation.py` passes (14 tests). |
| Largest Rectangle in Histogram | Implemented — tests verified | `02-data-structures-algorithms/stacks/day17-largest-rectangle.py`: `largest_rectangle(heights)` using a monotonic increasing stack; O(n) time, O(n) extra space; handles empty, single-element, equal, increasing, decreasing and mixed heights. `[2, 1, 5, 6, 2, 3] -> 10`. Verified: `test_day17_largest_rectangle.py` passes (9 tests). |

### Concepts Learned — Python Day 17
- [x] Encapsulation: bundling data and methods, hiding internal state.
- [x] Public attributes: accessible from outside the class.
- [x] Protected attributes (`_name`): internal by convention, not blocked.
- [x] Private attributes (`__name`): name-mangled, not directly accessible from outside.
- [x] Getters and setters: controlled read/write access with validation.
- [x] `ValueError` for invalid deposit/withdrawal amounts and insufficient funds.

### Concepts Learned — DSA Day 17
- [x] Largest Rectangle in Histogram: the widest rectangle is limited by the shortest bar in its span.
- [x] Monotonic increasing stack of indices (heights increase bottom to top).
- [x] Sentinel height of 0 flushes the remaining stack at the end.
- [x] When a bar is popped, its rectangle spans from the new stack top + 1 to the current index - 1.
- [x] Each index pushed once and popped at most once: O(n) time, O(n) space.

## Day 18 — 2026-11-16: Python OOP (Polymorphism, Overloading, Overriding) and Trapping Rain Water (Two Pointers)

| Exercise | Status | Details |
|----------|--------|---------|
| Python: Polymorphism, Method Overloading and Method Overriding | Implemented — tests verified | `01-python-fundamentals/day18-polymorphism.py`: Animal/Dog/Cat/Cow hierarchy with `make_sound()` overriding; `animal_sound()` polymorphic function; `Calculator.add()` using `*args` for Python-style overloading; `DogDuck`/`CatDuck`/`RobotDuck` with `make_it_speak()` for duck typing. Verified: `test_day18_polymorphism.py` passes (15 tests). |
| DSA: Trapping Rain Water (Two Pointers) | Implemented — tests verified | `02-data-structures-algorithms/two-pointers/day18-trapping-rain-water.py`: `trap(height)` using two pointers; O(n) time, O(1) extra space; handles empty, single-element, increasing, decreasing, equal heights, and multiple water-trapping sections. `[] -> 0`, `[5] -> 0`, `[1,2,3,4] -> 0`, `[4,3,2,1] -> 0`, `[3,0,2,0,4] -> 7`, `[0,1,0,2,1,0,1,3,2,1,2,1] -> 6`. Verified: `test_day18_trapping_rain_water.py` passes (9 tests). |

### Concepts Learned — Python Day 18

- [x] Polymorphism: one interface (method name) with many different implementations; same method call behaves differently depending on the object.
- [x] Method overriding: child class redefines a parent class method (`Dog.make_sound()`, `Cat.make_sound()`, `Cow.make_sound()` override `Animal.make_sound()`).
- [x] Method overloading in Python: Python does not support traditional overloading; use `*args` / `**kwargs`, default arguments, or `isinstance()` checks instead.
- [x] Duck typing: "If it walks like a duck and quacks like a duck, it's a duck" — any object with a `.speak()` method works with `make_it_speak()`, regardless of inheritance.
- [x] Multiple objects tested for each polymorphic function.

### Concepts Learned — DSA Day 18

- [x] Trapping Rain Water: compute how much water can be trapped after raining given an elevation map.
- [x] Two Pointers approach: `left` and `right` pointers start at the ends and move inward.
- [x] Track `left_max` and `right_max` — the highest bar seen so far from each side.
- [x] Always process the side with the smaller bar; water level is limited by the lower of the two maximums.
- [x] O(n) time: each index visited at most once. O(1) space: only a few integer variables.

## Day 20 — 2026-11-19: Python OOP Encapsulation + DSA Minimum Window Substring

| Exercise | Status | Details |
|----------|--------|---------|
| Python: OOP Encapsulation (BankAccount) | Completed — tests pass | `day20-oop-encapsulation.py`: `BankAccount` with private `__balance`, `deposit()`, `withdraw()`, `display_balance()`, getters/setters with validation; prevents negative deposits and overdrafts. Verified: `test_day20_oop_encapsulation.py` passes. |
| DSA: Minimum Window Substring | Completed — tests pass | `day20-minimum-window-substring.py`: sliding window + frequency dictionary; smallest substring of `s` containing all characters of `t` (including duplicates); returns `""` when no valid window exists. Verified: `test_day20_minimum_window_substring.py` passes. |

### Concepts Learned
- [x] Public, protected and private attributes
- [x] Private variables using double underscores (name mangling)
- [x] Getters and setters with validation
- [x] Why encapsulation is useful (guards object invariants)
- [x] Sliding window + frequency dictionary approach
- [x] Expand and shrink the window; handle duplicate characters; empty-input handling
- [x] Time complexity O(|s| + |t|), space complexity O(|s| + |t|)

### Learner Practice Status

- Python Day 9 list comprehensions: Implementation and tests created and verified. **Learner practice pending.**
- DSA Day 9 stock profit: Implementation and tests created and verified. **Learner practice pending.**
- Python Day 10 tuples and sets: Implementation and tests created and verified. **Learner practice pending.**
- DSA Day 10 contains duplicate: Implementation and tests created and verified. **Learner practice pending.**
- Python Day 11 dictionaries and frequency counting: Implementation and tests created and verified. **Learner practice pending.**
- DSA Day 11 valid anagram: Implementation and tests created and verified. **Learner practice pending.**
- Python Day 12 exception handling: Implementation and tests created and verified. **Learner practice pending.**
- DSA Day 12 valid parentheses: Implementation and tests created and verified. **Learner practice pending.**
- Python Day 13 file handling: Implementation and tests created and verified. **Learner practice pending.**
- DSA Day 13 min stack: Implementation and tests created and verified. **Learner practice pending.**
- Python Day 14 modules and packages: Implementation and tests created and verified. **Learner practice pending.**
- DSA Day 14 evaluate reverse polish notation: Implementation and tests created and verified. **Learner practice pending.**
- Python Day 15 classes and objects: Implementation and tests created and verified. **Learner practice pending.**
- DSA Day 15 next greater element: Implementation and tests created and verified. **Learner practice pending.**
- Python Day 16 inheritance and method overriding: Implementation and tests created and verified. **Learner practice pending.**
- DSA Day 16 daily temperatures: Implementation and tests created and verified. **Learner practice pending.**
- Python Day 17 encapsulation: Implementation and tests created and verified. **Learner practice pending.**
- DSA Day 17 largest rectangle: Implementation and tests created and verified. **Learner practice pending.**
- Python Day 18 polymorphism: Implementation and tests created and verified. **Learner practice pending.**
- DSA Day 18 trapping rain water: Implementation and tests created and verified. **Learner practice pending.**
- Python Day 19 OOP abstraction: Implementation and tests created. **Learner practice pending.**
- DSA Day 19 sliding window maximum: Implementation and tests created. **Learner practice pending.**
- Python Day 20 OOP encapsulation: Implementation and tests created and verified. **Learner practice pending.**
- DSA Day 20 minimum window substring: Implementation and tests created and verified. **Learner practice pending.**
- Python Day 21 class and static methods: Implementation and tests created and verified. **Learner practice pending.**
- DSA Day 21 heap / kth largest element: Implementation and tests created and verified. **Learner practice pending.**
- Python Day 22 magic methods (dunder methods): Implementation and tests created and verified. **Learner practice pending.**
- DSA Day 22 top K frequent elements: Implementation and tests created and verified. **Learner practice pending.**
## Day 22 — 2026-11-21: Python Magic Methods + DSA Top K Frequent Elements

| Exercise | Status | Details |
|----------|--------|---------|
| Magic Methods (Dunder Methods) | Completed — verified | `Book` class with `title`, `author`, `pages`; `__init__()` with input validation, `__str__()`, `__repr__()`, `__len__()`, `__eq__()`; `__add__()` explained as not appropriate for books (no clear meaning for `book1 + book2`). File: `01-python-fundamentals/day22-magic-methods.py`. Verified: `test_day22_magic_methods.py` passes (14 tests). |
| Top K Frequent Elements | Completed — verified | `top_k_frequent_sorting()` and `top_k_frequent_heap()` in `02-data-structures-algorithms/heaps/day22-top-k-frequent-elements.py`; dictionary frequency counting, sorting vs heap approaches, duplicate handling, invalid k validation, time and space complexity. Verified: `test_day22_top_k_frequent_elements.py` passes (14 tests). |

### Concepts Learned (Python)
- [x] Magic/dunder methods: `__init__`, `__str__`, `__repr__`, `__len__`, `__eq__`, `__add__`
- [x] Python calls magic methods behind built-ins (`print`, `len`, `==`, `+`)
- [x] `__str__` for users vs `__repr__` for developers
- [x] `__eq__` returning `NotImplemented` for unrelated types
- [x] Input validation with `TypeError`/`ValueError`
- [x] Why `__add__` is not appropriate for `Book` (no clear meaning)

### Concepts Learned (DSA)
- [x] Frequency counting with dictionaries
- [x] Dictionary + sorting solution: O(n + m log m) time, O(m) space
- [x] Heap-based solution with `heapq`: O(n + m log k) time, O(m) + O(k) space
- [x] Duplicate handling; negative numbers as dictionary keys
- [x] Validating k (integer, 1 <= k <= distinct count)
- [x] Ties: any valid set of k elements is acceptable

## Day 23 — 2026-11-22: Python OOP Composition + DSA Binary Trees

| Exercise | Status | Details |
|----------|--------|---------|
| OOP – Composition | Completed — verified | `01-python-fundamentals/day23-composition.py`: Engine/Car, Book/Library, Address/Student, Room/Lamp/Fan examples teaching composition ("has-a"), why to use it, inheritance vs composition, one class containing another object, and swapping parts at runtime. Includes beginner-friendly comments, exercises and a `main()` demo. Verified: `test_day23_composition.py` passes (16 tests). |
| Binary Trees – Introduction and Traversals | Completed — verified | `02-data-structures-algorithms/trees/day23-binary-tree-traversals.py`: BinaryTreeNode, root/parent/child/leaf nodes, height and depth, inorder/preorder/postorder traversals as separate functions, example tree with expected outputs, edge cases (empty tree, single node, larger tree). Verified: `test_day23_binary_tree_traversals.py` passes (15 tests). |

### Concepts Learned (Python)
- [x] Composition: one class ("whole") holds an object of another class ("part") as an attribute ("has-a" relationship)
- [x] Why use composition: code reuse, small focused classes, loose coupling, swappable parts at runtime
- [x] Difference between inheritance ("is-a") and composition ("has-a")
- [x] How one class can contain an object of another class (store it as self.<attribute> in __init__)
- [x] Real-world examples: Car+Engine, Library+Book, Student+Address, Room+Lamp+Fan

### Concepts Learned (DSA)
- [x] Binary tree: each node has at most two children (left and right)
- [x] Root, parent, child and leaf nodes
- [x] Height and depth of a tree
- [x] Inorder traversal (Left, Root, Right)
- [x] Preorder traversal (Root, Left, Right)
- [x] Postorder traversal (Left, Right, Root)
- [x] Edge cases: empty tree, single-node tree, larger tree

## Day 24 — 2026-11-23: Python Modules and Packages + DSA Binary Search Trees

| Exercise | Status | Details |
|----------|--------|---------|
| Python: Modules and Packages | Implemented — verified | `01-python-fundamentals/day24-modules-and-packages.py`: teaches module/package concepts (import, from...import, as, __init__.py, module vs package, organizing a small project) with the `day24_shop/` package (`products.py`, `billing.py`, `receipt.py`, `__init__.py`). `billing.py` imports from `products.py` inside the same package. Beginner-friendly comments, real-world shop example, expected outputs, exercises, common mistakes. Verified: `test_day24_modules_and_packages.py` passes (17 tests). |
| DSA: Binary Search Trees – Search and Insertion | Implemented — verified | `02-data-structures-algorithms/trees/day24-binary-search-tree.py`: `BSTNode` class, `insert()` with documented duplicate rule (left subtree), `search()` using ordering property, `inorder_traversal()` for sorted-order verification, example tree, edge cases (empty tree, single node, missing value, duplicates). Recursion and time complexity O(h) explained. Verified: `test_day24_binary_search_tree.py` passes (14 tests). |

### Concepts Learned (Python)
- [x] Module: a `.py` file with reusable variables, functions, classes
- [x] Why use modules: reuse, organization, maintainability, collaboration
- [x] `import module` — access functions with `module.function()`
- [x] `from module import function` — import specific functions directly
- [x] `from module import function as alias` — alias with `as`
- [x] Package: folder of modules marked by `__init__.py`
- [x] Module vs package difference
- [x] `__init__.py` makes a folder a package and re-exports names
- [x] Organizing a small project: `day24_shop/` package with modules importing from each other
- [x] Common beginner mistakes: wrong folder, missing `__init__.py`, circular imports, `from module import *`, confusing module vs package

### Concepts Learned (DSA)
- [x] Binary Search Tree: binary tree with an ordering rule
- [x] Binary tree vs BST: BST values are ordered; binary tree has no ordering rule
- [x] BST ordering property: left subtree <= node.value < right subtree
- [x] Search: skip one subtree each step; returns node or None
- [x] Insert: follow search path; `insert(None, value)` creates single-node tree
- [x] Recursion: each call handles one node, base case is None
- [x] Time complexity: O(h); balanced = O(log n), skewed = O(n)
- [x] Edge cases: empty tree, single node, missing value, duplicates
- [x] Duplicate rule (documented): equal values go to the LEFT subtree
- [x] Inorder traversal verifies sorted order

## Day 27 — 2026-12-03: Python JSON Handling + DSA Binary Tree Level Order Traversal

| Exercise | Status | Details |
|----------|--------|---------|
| Python: JSON Handling | Implemented; tests verified | `01-python-fundamentals/day27-json-handling.py`: JSON types, Python/JSON conversion, `dump`/`dumps` and `load`/`loads`, indentation, invalid JSON, and a student-record manager with unique-id duplicate prevention. Verified: `test_day27_json_handling.py` passes (6 test functions). Learner practice pending. |
| DSA: Binary Tree Level Order Traversal (BFS) | Implemented; tests verified | `02-data-structures-algorithms/trees/day27-level-order-traversal.py`: FIFO `deque`, grouped and flattened level order output, queue trace, empty and single-node handling; O(n) time, O(w) auxiliary queue space plus O(n) returned output. Verified: `test_day27_level_order_traversal.py` passes (6 test functions). Learner practice pending. |

### Concepts to Practice — Python Day 27
- [ ] JSON values and their Python equivalents
- [ ] Convert between Python values and JSON strings with `dumps()` / `loads()`
- [ ] Read and write JSON files with `load()` / `dump()` and `indent`
- [ ] Handle `JSONDecodeError`, missing files, and empty records
- [ ] Add, search, update, and uniquely identify student records
- [ ] Explain the difference between `dump()` / `dumps()` and `load()` / `loads()`

### Concepts to Practice — DSA Day 27
- [ ] Explain BFS, level order traversal, and how they differ from DFS
- [ ] Explain FIFO queue behavior and why `deque` is used instead of `list.pop(0)`
- [ ] Trace the queue while visiting each level left to right
- [ ] Return grouped and flattened traversal output
- [ ] Explain O(n) time and O(w) auxiliary space
- [ ] Test empty, single-node, balanced, and skewed trees

Learner practice for both Day 27 tracks remains pending. AI Engineer Journey Day 2 remains in progress pending your Iris metrics review; AI Journey Day 3 has not started.

## Day 26 — 2026-12-02: Python File Handling + DSA Validate Binary Search Tree

| Exercise | Status | Details |
|----------|--------|---------|
| Python: File Handling | Files created, tests verified | `01-python-fundamentals/day26-file-handling.py`: covers all 12 file handling topics (what/why, open(), modes r/w/a/x, read/readline/readlines, write, append, with statement, file paths, exceptions, text files, CSV module). Practical app: Student Records Manager with create, read, append, missing-file handling, CSV read/write. Verified: `test_day26_file_handling.py` passes (10 tests). |
| DSA: Validate Binary Search Tree | Files created, tests verified | `02-data-structures-algorithms/trees/day26-validate-binary-search-tree.py`: `TreeNode` class, `is_valid_bst()` with min/max boundary recursion, `_is_valid_bst_helper()` with `max_inclusive` flag for duplicate support. Examples: valid BST, invalid deep descendant, empty tree, single node, multi-level, duplicates on left/right. Verified: `test_day26_validate_bst.py` passes (14 tests). |

### Concepts Learned — Python Day 26
- [ ] File handling: persistent storage on disk
- [ ] `open()` with file path and mode arguments
- [ ] File modes: `"r"` (read), `"w"` (write), `"a"` (append), `"x"` (create)
- [ ] Reading: `read()`, `readline()`, `readlines()`
- [ ] Writing: `write()` (no automatic newline)
- [ ] Appending: `"a"` mode preserves existing content
- [ ] `with` statement: automatic file closure
- [ ] File paths: relative vs absolute
- [ ] File exceptions: `FileNotFoundError`, `PermissionError`, `IOError`
- [ ] Text files: read as strings by default
- [ ] CSV module: `csv.writer()`, `csv.reader()`, `newline=""`
- [ ] Student Records Manager: create, read, append, missing-file handling, CSV read/write

### Concepts Learned — DSA Day 26
- [ ] Valid BST: every node satisfies ordering property relative to ALL ancestors
- [ ] BST ordering property: left subtree <= node.value < right subtree values
- [ ] Documented duplicate rule: equal values go to LEFT subtree
- [ ] Why immediate-children check is insufficient: deep descendants can violate ancestor boundaries
- [ ] Min/max boundaries: track allowed value range during recursion
- [ ] `is_valid_bst()`: entry point with (-inf, inf) boundaries
- [ ] `_is_valid_bst_helper()`: recursive helper with `max_inclusive` flag for duplicates
- [ ] Value ranges change: left recursion sets max=node.value (inclusive); right recursion sets min=node.value (exclusive)
- [ ] Time complexity: O(n); Space complexity: O(h)

## Day 25 — 2026-11-24: Python Exception Handling + DSA BST Deletion

| Exercise | Status | Details |
|----------|--------|---------|
| Python: Exception Handling (Comprehensive) | Files created, tests verified | `01-python-fundamentals/day25-exception-handling.py`: covers all 10 exception topics (what exceptions are, syntax vs runtime, try/except/else/finally, multiple exception types, raise, common exceptions: ValueError/TypeError/ZeroDivisionError/IndexError/KeyError/FileNotFoundError, custom exceptions). Practical app: Customer Account Manager demonstrating KeyError, ValueError, custom InsufficientFundsError, ZeroDivisionError, IndexError, FileNotFoundError, finally block. Verified: `test_day25_exception_handling.py` passes (16 tests). |
| DSA: Binary Search Trees — Deletion | Files created, tests verified | `02-data-structures-algorithms/trees/day25-bst-deletion.py`: reuses BSTNode/insert/search/inorder_traversal from Day 24 (imported by file path). Adds `delete_node()` (3 cases: leaf, one child, two children) and `find_minimum()` helper. Preserves Day 24 duplicate rule (duplicates go left). Maintains BST ordering property after deletion. Verified: `test_day25_bst_deletion.py` passes (16 tests). |

### Concepts Learned — Python Day 25
- [x] Exceptions are runtime errors that disrupt normal program flow
- [x] Syntax errors are found before running; runtime exceptions occur during execution
- [x] Exception handling prevents crashes and enables graceful error recovery
- [x] `try`/`except` blocks catch and handle specific exceptions
- [x] Multiple `except` blocks handle different exception types
- [x] `else` block runs only when no exception occurs
- [x] `finally` block always runs, useful for cleanup
- [x] `raise` keyword deliberately raises exceptions for input validation
- [x] Common exceptions: ValueError, TypeError, ZeroDivisionError, IndexError, KeyError, FileNotFoundError
- [x] Custom exceptions created by inheriting from `Exception`

### Concepts Learned — DSA Day 25
- [x] Deletion is harder than insertion because removing a node can leave a "hole"
- [x] Case 1: Leaf node — simply remove it (return None to parent)
- [x] Case 2: One child — bypass the node, connect parent directly to child
- [x] Case 3: Two children — find inorder successor (min of right subtree), copy its value, delete the successor
- [x] Inorder successor: smallest value in the right subtree (leftmost node)
- [x] `find_minimum()` helper traverses left children to find the minimum
- [x] BST ordering property preserved: left subtree <= node.value < right subtree
- [x] Deletion time complexity: O(h) where h is tree height; O(log n) balanced, O(n) skewed

- AI Journey Day 2 model evaluation: Script exists; execution blocked by missing scikit-learn in this environment. **Personal review pending.**

## Upcoming / Planned

| Exercise | Status | Notes |
|----------|--------|-------|
| Word Frequency Counter | Planned — Not Started | Not practiced yet |
| Safe Division | Implemented — Day 12 | Implemented in Day 12 as `safe_divide(a, b)` in `01-python-fundamentals/day12-exception-handling.py`; tests pass. Learner practice pending. |

## Topic Folders

| Folder | Status |
|--------|--------|
| `01-python-fundamentals` | In Progress (Day 26 created; learner practice pending) |
| `02-data-structures-algorithms` | In Progress (Day 26 created; learner practice pending) |
| `03-machine-learning` | In Progress |
| `04-deep-learning` | Not Started |
| `05-generative-ai` | Not Started |
| `06-llm-engineering` | Not Started |
| `07-rag-systems` | Not Started |
| `08-agentic-ai` | Not Started |
| `09-backend-and-apis` | Not Started |
| `10-deployment-and-mlops` | Not Started |
| `11-projects` | Not Started |
| `12-interview-preparation` | Not Started |
| `13-job-and-internship-preparation` | Not Started |
