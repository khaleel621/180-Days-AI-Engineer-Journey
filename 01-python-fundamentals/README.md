# Python Fundamentals

This folder contains Python language fundamentals practice for the AI Engineer Journey. It covers beginner programming exercises: variables, data types, conditions, loops, input/output, functions, and basic object-oriented programming.

Algorithm-focused problems (for example Two Sum, array counting) belong in `../02-data-structures-algorithms/`, not here.

## Exercises in This Folder

| Exercise | File | What it teaches |
|----------|------|-----------------|
| Student Marks Analysis | `01-student-marks-analysis.py` | Dictionary storage and iteration, average calculation, topper identification, pass/fail counting, f-strings. Also defines the `Student` and `MarksBook` OOP classes (`__init__`, `self`) with edge-case and invalid-input handling. |
| Multiplication Table | `03-multiplication-table.py` | `for` loops, `range(1, 11)`, functions, and user input. Prints a multiplication table from 1 to 10 for a given integer. |
| Day 5: Functions | `day05-functions.py` | Defining functions with `def`, parameters, `return` values, `print()` vs `return`, calling a function, and basic input validation. Exercise: `add_numbers(a, b)` returns the sum (example: 10 + 20 = 30). |
| Day 6: Dictionaries | `day06-dictionaries.py` | Dictionaries: student names mapped to marks; access a student's marks, add a new student, update existing marks, and loop through names and marks with `.items()`. |
| Day 9: List Comprehensions | `day09-list-comprehensions.py` | List comprehensions: `square_numbers(numbers)` returns squares via `[x * x for x in numbers]`; `filter_even_numbers(numbers)` returns even values via `[x for x in numbers if x % 2 == 0]`. Original list is not modified. No `map()` or `filter()` used. |
| Day 10: Tuples and Sets | `day10-tuples-and-sets.py` | Tuples: ordered, immutable collections with indexing. Sets: unordered collections of unique values with add/remove and set operations. Includes `tuple_information(items)` and `remove_duplicates(numbers)` exercises. |
| Day 11: Dictionaries and Frequency Counting | `day11-dictionaries-frequency.py` | Dictionaries: key-value pairs, creating, accessing, adding, updating, removing. Methods: keys(), values(), items(), get(), update(), pop(). Dictionary iteration. Frequency counting with dictionaries. Includes `calculate_total_marks(marks)` and `character_frequency(text)` exercises. |
| Day 12: Exception Handling | `day12-exception-handling.py` | Exception handling with try/except/else/finally. Includes `safe_divide(a, b)` (handles division by zero) and `convert_to_integer(value)` (handles invalid input with ValueError). |
| Day 13: File Handling | `day13-file-handling.py` | File handling: `save_student_details()` writes student details in write mode; `read_file()` reads complete file content and handles `FileNotFoundError`; `append_student_subject()` appends in append mode without overwriting existing content. Uses `with open()`. |
| Day 14: Modules and Packages | `day14-modules-and-packages.py` (plus helper `math_operations.py`) | Modules and packages: `calculate_circle_area(radius)` uses `math.pi`; `generate_random_number()` uses `random.randint(1, 100)`; importing from a custom module demonstrated with `import`, `from ... import`, and `... as`. `math_operations.py` provides `add`, `subtract`, `multiply`, `divide` (division by zero handled). |
| Day 15: Classes and Objects | `day15-oop-classes-and-objects.py` | Classes and objects: `Student` (`__init__`, `display_details`, `is_passed` with marks >= 40) and `BankAccount` (`__init__`, `deposit`, `withdraw`, `get_balance`) with input validation and object independence. |
| Day 16: Inheritance, Method Overriding and super() | `day16-inheritance-and-method-overriding.py` | Inheritance: `Manager(Employee)` uses `super().__init__()` and overrides `display_details()`; `Dog(Animal)` and `Cat(Animal)` override `make_sound()`; `Rectangle(Shape)` and `Circle(Shape)` override `area()` (circle uses `math.pi`); `ValueError` validation for dimensions; each object's attributes are independent. |
| Day 17: Encapsulation and Access Modifiers | `day17-encapsulation.py` | Encapsulation: public `account_holder_name`, protected `_account_number`, private `__balance`; `deposit()`, `withdraw()`, `get_balance()`; getters and setters with validation; `ValueError` for invalid amounts and insufficient funds. |
| Day 19: OOP Abstraction | `day19-oop-abstraction.py` | Abstraction: abstract base class `Shape` with abstract method `area()` using `ABC` and `abstractmethod`; concrete `Rectangle` (length × width) and `Circle` (π × radius²); abstract class cannot be instantiated directly. |
| Day 20: OOP Encapsulation | `day20-oop-encapsulation.py` | Encapsulation: public `account_holder_name`, protected `_account_number`, private `__balance`; `deposit()`, `withdraw()`, `display_balance()`; getters and setters with validation; prevents negative deposits and overdrafts. |
| Day 22: Magic Methods (Dunder Methods) | `day22-magic-methods.py` | Magic methods: `__init__`, `__str__`, `__repr__`, `__len__`, `__eq__`; input validation; explains why `__add__` is not appropriate for a `Book` (`book1 + book2` has no clear meaning). |
| Day 23: OOP Composition | `day23-composition.py` | Composition ("has-a"): one class holds an object of another class as an attribute (Engine, Book, Address, Lamp/Fan); why to use it; inheritance vs composition; swapping parts at runtime; beginner-friendly comments, exercises and a `main()` demo. |
| Day 24: Modules and Packages | `day24-modules-and-packages.py` (plus package `day24_shop/`) | Modules and packages: what a module/package is, `import`, `from ... import`, `... as`, `__init__.py`, module vs package, organizing a small project. `day24_shop/` package with `products.py`, `billing.py`, `receipt.py`; `billing.py` imports from `products.py`. Beginner-friendly comments, real-world shop example, expected outputs, exercises and common mistakes. |
| Day 25: Exception Handling | `day25-exception-handling.py` | Exception handling: what exceptions are, syntax errors vs runtime exceptions, try/except/else/finally, multiple exception types, `raise`, common exceptions (ValueError, TypeError, ZeroDivisionError, IndexError, KeyError, FileNotFoundError), custom exceptions. Practical app: Customer Account Manager with KeyError, ValueError, custom InsufficientFundsError, ZeroDivisionError, IndexError, FileNotFoundError, finally block. |
| Day 26: File Handling | `day26-file-handling.py` | File handling: what file handling is, why we need files, `open()` function, file modes (r/w/a/x), reading (read/readline/readlines), writing (write), appending, `with` statement, file paths, file exceptions (FileNotFoundError), text files, CSV module (`csv.writer`/`csv.reader`). Practical app: Student Records Manager with create, read, append, missing-file handling, and CSV read/write. |
| Day 27: JSON Handling | `day27-json-handling.py` | JSON types and Python equivalents; `json.dumps()`/`loads()` and `dump()`/`load()`; indentation; `JSONDecodeError`; student-record create, read, search, update, and unique-id duplicate prevention. Demo data uses a temporary directory. Learner practice pending. |

## How to Run Each Exercise

From the repository root:

```bash
python 01-python-fundamentals/01-student-marks-analysis.py
python 01-python-fundamentals/03-multiplication-table.py
python 01-python-fundamentals/day05-functions.py
python 01-python-fundamentals/day06-dictionaries.py
python 01-python-fundamentals/day09-list-comprehensions.py
python 01-python-fundamentals/day10-tuples-and-sets.py
python 01-python-fundamentals/day11-dictionaries-frequency.py
python 01-python-fundamentals/day24-modules-and-packages.py
python 01-python-fundamentals/day25-exception-handling.py
python 01-python-fundamentals/day26-file-handling.py
python 01-python-fundamentals/day27-json-handling.py
```

`03-multiplication-table.py` prompts for an integer and prints its multiplication table from 1 to 10.

## Tests

Tests live beside the exercises they cover and run directly with Python:

| Test file | Covers | How to run | Result |
|-----------|--------|------------|--------|
| `test_student_marks.py` | Dictionary-based Student Marks Analysis | `python 01-python-fundamentals/test_student_marks.py` | Passes |
| `test_student_marks_oop.py` | `Student` and `MarksBook` OOP classes | `python 01-python-fundamentals/test_student_marks_oop.py` | Passes |
| `test_day02-conditions-loops.py` | Conditions and loops practice | `python 01-python-fundamentals/test_day02-conditions-loops.py` | Passes |
| `test_day05_functions.py` | `add_numbers()` in `day05-functions.py` | `python 01-python-fundamentals/test_day05_functions.py` | Passes |
| `test_day06_dictionaries.py` | Dictionary demo in `day06-dictionaries.py` | `python 01-python-fundamentals/test_day06_dictionaries.py` | Passes |
| `test_day09_list_comprehensions.py` | `square_numbers()` and `filter_even_numbers()` in `day09-list-comprehensions.py` | `python 01-python-fundamentals/test_day09_list_comprehensions.py` | Passes |
| `test_day10_tuples_and_sets.py` | `tuple_information()` and `remove_duplicates()` in `day10-tuples-and-sets.py` | `python 01-python-fundamentals/test_day10_tuples_and_sets.py` | Passes |
| `test_day11_dictionaries_frequency.py` | `calculate_total_marks()` and `character_frequency()` in `day11-dictionaries-frequency.py` | `python 01-python-fundamentals/test_day11_dictionaries_frequency.py` | Passes |
| `test_day12_exception_handling.py` | `safe_divide()` and `convert_to_integer()` in `day12-exception-handling.py` | `python 01-python-fundamentals/test_day12_exception_handling.py` | Passes |
| `test_day13_file_handling.py` | `save_student_details()`, `read_file()`, `append_student_subject()` in `day13-file-handling.py` | `python 01-python-fundamentals/test_day13_file_handling.py` | Passes |
| `test_day14_modules_and_packages.py` | `calculate_circle_area()`, `generate_random_number()`, and imports from `math_operations.py` in `day14-modules-and-packages.py` | `python 01-python-fundamentals/test_day14_modules_and_packages.py` | Passes |
| `test_day15_oop_classes_and_objects.py` | `Student` and `BankAccount` classes | `python 01-python-fundamentals/test_day15_oop_classes_and_objects.py` | Passes |
| `test_day16_inheritance_and_method_overriding.py` | `Employee`, `Manager`, `Animal`/`Dog`/`Cat`, `Shape`/`Rectangle`/`Circle` | `python 01-python-fundamentals/test_day16_inheritance_and_method_overriding.py` | Passes |
| `test_day17_encapsulation.py` | `BankAccount` class: public/protected/private access, deposit/withdraw validation, getters/setters, object independence | `python 01-python-fundamentals/test_day17_encapsulation.py` | Passes |
| `test_day19_oop_abstraction.py` | `Shape`, `Rectangle`, `Circle` classes; abstract class cannot be instantiated; Rectangle area = 50; Circle area ≈ 78.54 | `python 01-python-fundamentals/test_day19_oop_abstraction.py` | Not yet run |
| `test_day20_oop_encapsulation.py` | `BankAccount` class: public/protected/private attributes, deposit/withdraw validation, getters/setters | `python 01-python-fundamentals/test_day20_oop_encapsulation.py` | Passes |
| `test_day21_class_and_static_methods.py` | `Student` class: instance/class/static methods, class variable, pass/fail static method | `python 01-python-fundamentals/test_day21_class_and_static_methods.py` | Passes |
| `test_day22_magic_methods.py` | `Book` class: `__init__`, `__str__`, `__repr__`, `__len__`, `__eq__`; `__add__` explained as not appropriate for books; invalid-input handling | `python 01-python-fundamentals/test_day22_magic_methods.py` | Passes |
| `test_day24_modules_and_packages.py` | `day24_shop` package: import styles, package structure, `calculate_total`, `apply_discount`, `format_receipt`, `get_product`, `list_products` | `python 01-python-fundamentals/test_day24_modules_and_packages.py` | Passes |
| `test_day25_exception_handling.py` | `get_balance()`, `withdraw()`, `calculate_interest_rate()`, `get_account_by_index()`, `read_customer_file()`, `process_withdrawal()`, `safe_convert()`, `InsufficientFundsError` | `python 01-python-fundamentals/test_day25_exception_handling.py` | Passes |
| `test_day26_file_handling.py` | `create_student_record()`, `add_student_record()`, `read_student_records()`, `create_student_csv()`, `read_student_csv()`, `file_exists()` | `python 01-python-fundamentals/test_day26_file_handling.py` | Passes |
| `test_day27_json_handling.py` | JSON conversion, file read/write, student record operations, missing/invalid files, empty records | `python 01-python-fundamentals/test_day27_json_handling.py` | Passes (6 test functions) |

## Python Syntax Practice vs DSA Practice

This folder is for **Python language syntax practice**. Algorithmic problem-solving — arrays, searching, counting, complexity analysis — belongs in `02-data-structures-algorithms/`. For example, the loop-based even-number counting exercise is DSA work and is stored under `02-data-structures-algorithms/`, not here.

## Files Not Present

The following files are referenced in older notes but do **not** currently exist in this folder:

* `04-count-even-numbers.py` — no longer present
* `student-marks-input-practice.py` — not present
* `day04-strings.py` — not present

## Planned — Not Started

- Word Frequency Counter

These exercises are planned for future practice but have not been started yet.

## Completed — Learner Practice Pending

- Safe Division — implemented in Day 12 (`day12-exception-handling.py` as `safe_divide(a, b)`); tests pass. Learner practice is pending, so the day is not marked complete yet.
- File Handling — implemented in Day 13 (`day13-file-handling.py` as `save_student_details()`, `read_file()`, `append_student_subject()`); tests pass. Learner practice is pending, so the day is not marked complete yet.
- Modules and Packages — implemented in Day 14 (`day14-modules-and-packages.py` with helper `math_operations.py`); tests pass. Learner practice is pending, so the day is not marked complete yet.
- Classes and Objects — implemented in Day 15 (`day15-oop-classes-and-objects.py`); tests pass. Learner practice is pending, so the day is not marked complete yet.
- Inheritance, Method Overriding and super() — implemented in Day 16 (`day16-inheritance-and-method-overriding.py`); tests pass. Learner practice is pending, so the day is not marked complete yet.
- Encapsulation and Access Modifiers — implemented in Day 17 (`day17-encapsulation.py`); tests pass. Learner practice is pending, so the day is not marked complete yet.
- OOP Abstraction — implemented in Day 19 (`day19-oop-abstraction.py`); tests written. Learner practice is pending, so the day is not marked complete yet.
- OOP Encapsulation — implemented in Day 20 (`day20-oop-encapsulation.py`); tests pass. Learner practice is pending, so the day is not marked complete yet.
- Class Methods and Static Methods — implemented in Day 21 (`day21-class-and-static-methods.py`); tests pass. Learner practice is pending, so the day is not marked complete yet.
- Magic Methods (Dunder Methods) — implemented in Day 22 (`day22-magic-methods.py`); tests pass. Learner practice is pending, so the day is not marked complete yet.
- OOP Composition — implemented in Day 23 (`day23-composition.py`); tests pass. Learner practice is pending, so the day is not marked complete yet.
- Modules and Packages — implemented in Day 24 (`day24-modules-and-packages.py` with package `day24_shop/`); tests pass (17 tests). Learner practice is pending, so the day is not marked complete yet.
- Exception Handling — implemented in Day 25 (`day25-exception-handling.py`); tests pass (16 tests). Learner practice is pending, so the day is not marked complete yet.
- File Handling — implemented in Day 26 (`day26-file-handling.py`); tests pass (10 tests). Learner practice is pending, so the day is not marked complete yet.
- JSON Handling — implemented in Day 27 (`day27-json-handling.py`); tests pass (6 test functions). Learner practice is pending, so the day is not marked complete yet.
