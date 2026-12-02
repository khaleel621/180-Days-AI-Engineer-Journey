"""
Day 26 - Python Fundamentals: File Handling (Read, Write, Append, Create, CSV)

Topic: File Handling

This file teaches beginner-friendly file handling concepts and builds a
Student Records Manager that demonstrates:

  - Creating a student records file
  - Adding student information
  - Reading and displaying saved records
  - Appending new records without deleting existing ones
  - Handling a file that does not exist
  - Using the `with` statement to manage files safely
  - Reading and writing CSV files using Python's `csv` module

The `with` statement is used throughout so files are closed automatically,
even if an error occurs while reading or writing.

Learner practice is pending - completing the exercises yourself is required
to mark this day complete.
"""

# ============================================================================
# 1. WHAT IS FILE HANDLING?
# ============================================================================
# File handling means storing data in a file on disk so it can be read back
# later, even after the program finishes running.
#
# Without file handling, all data is kept in memory (RAM). When the program
# ends, the memory is cleared and all data is lost. Files let us save data
# permanently so we can use it the next time we run the program.

# ============================================================================
# 2. WHY DO WE NEED FILES IN PROGRAMMING?
# ============================================================================
# - Persistence: data survives after the program ends.
# - Sharing: other programs or people can read the same file.
# - Large datasets: files can hold more data than fits in memory.
# - Configuration: programs can read settings from a file.
# - Logs: programs can write what happened for later review.
# ============================================================================
# 3. OPENING FILES USING open()
# ============================================================================
# The open() function opens a file and returns a file object.
#
#     file = open("students.txt", "r")
#
# Arguments:
#   - First argument: the file path (name of the file).
#   - Second argument: the mode (how we want to use the file).
#
# Always close the file when you are done. The `with` statement (shown below)
# does this automatically.

# ============================================================================
# 4. FILE MODES
# ============================================================================
# | Mode | Meaning                                               |
# |------|-------------------------------------------------------|
# | "r"  | Read: open for reading (default). File must exist.    |
# | "w"  | Write: open for writing. Creates file if missing,     |
# |      | overwrites existing content (use with care!).         |
# | "a"  | Append: open for writing at the end of the file.      |
# |      | Creates file if missing, does NOT overwrite existing. |
# | "x"  | Create: creates a new file. Fails if file exists.     |

# ============================================================================
# 5. READING FILES
# ============================================================================
# | Method      | What it returns                                |
# |-------------|------------------------------------------------|
# | read()      | The whole file content as one big string.      |
# | readline()  | One line at a time (including the newline).    |
# | readlines() | All lines as a list of strings.                |

# ============================================================================
# 6. WRITING CONTENT USING write()
# ============================================================================
# file.write("Hello, world!\n")
# write() does NOT add a newline automatically — you must include "\n"
# yourself if you want one.

# ============================================================================
# 7. APPENDING CONTENT TO EXISTING FILES
# ============================================================================
# Append mode ("a") adds new content at the end of the file without touching
# anything already in it.

# ============================================================================
# 8. THE with STATEMENT
# ============================================================================
# Using `with` guarantees the file is closed automatically when the block
# ends, even if an exception occurs.
#
#     with open("students.txt", "r") as file:
#         content = file.read()
#     # file is closed here automatically
#
# Without `with`, you must remember to call file.close() yourself.

# ============================================================================
# 9. FILE PATHS
# ============================================================================
# A file path tells Python where the file is located.
#   - "students.txt"            -> same folder as the script (relative path)
#   - "data/students.txt"       -> subfolder (relative path)
#   - "C:\\Users\\Name\\students.txt" -> full absolute path (Windows)
# Use forward slashes or raw strings on Windows to avoid escape issues.

# ============================================================================
# 10. HANDLING FILE-RELATED EXCEPTIONS
# ============================================================================
# Common file exceptions:
#   - FileNotFoundError: the file does not exist.
#   - PermissionError: you do not have permission to read/write the file.
#   - IOError: general input/output error.
# Use try/except to handle these gracefully instead of crashing.

# ============================================================================
# 11. WORKING WITH TEXT FILES
# ============================================================================
# Text files store human-readable text. Python reads them as strings by
# default when opened in text mode ("r", "w", "a").

# ============================================================================
# 12. READING AND WRITING CSV FILES USING THE csv MODULE
# ============================================================================
# CSV (Comma-Separated Values) files store tabular data. Each line is a row,
# and values in a row are separated by commas.
#
# Python's csv module helps read and write CSV files correctly, especially
# when values contain commas, quotes, or newlines.
#
#     import csv
#     with open("students.csv", "w", newline="") as file:
#         writer = csv.writer(file)
#         writer.writerow(["Name", "Marks", "Grade"])
#         writer.writerow(["Alice", "85", "A"])
#
#     with open("students.csv", "r", newline="") as file:
#         reader = csv.reader(file)
#         for row in reader:
#             print(row)


# ---------------------------------------------------------------------------
# STUDENT RECORDS MANAGER
# ---------------------------------------------------------------------------
# A small program that stores student records in a text file and a CSV file.
# Demonstrates create, read, append, and missing-file handling.

import csv
import os


STUDENT_RECORDS_FILE = "day26_student_records.txt"
STUDENT_CSV_FILE = "day26_student_records.csv"


def create_student_record(filename, name, marks, grade):
    """
    Create (or overwrite) a student records file and write one student's
    information into it using write mode ("w").

    Args:
        filename: Path to the text file.
        name: Student's name (string).
        marks: Student's marks (number or string).
        grade: Student's grade (string, e.g. "A", "B", "C").

    Returns:
        None. The file is created/overwritten with the student record.
    """
    with open(filename, "w") as file:
        # "w" = write mode. Creates the file if missing, overwrites if present.
        file.write("Student Records Manager\n")
        file.write("=" * 30 + "\n")
        file.write(f"Name: {name}\n")
        file.write(f"Marks: {marks}\n")
        file.write(f"Grade: {grade}\n")
    print(f"Created '{filename}' with record for {name}.")


def add_student_record(filename, name, marks, grade):
    """
    Append a new student record to the end of an existing file using append
    mode ("a"). Existing content is NOT overwritten.

    Args:
        filename: Path to the text file.
        name: Student's name (string).
        marks: Student's marks (number or string).
        grade: Student's grade (string).

    Returns:
        None. The record is appended to the file.
    """
    with open(filename, "a") as file:
        # "a" = append mode. Adds content at the end without overwriting.
        file.write("-" * 30 + "\n")
        file.write(f"Name: {name}\n")
        file.write(f"Marks: {marks}\n")
        file.write(f"Grade: {grade}\n")
    print(f"Appended record for {name} to '{filename}'.")


def read_student_records(filename):
    """
    Read and display all student records from a file.

    Handles FileNotFoundError so a missing file does not crash the program.

    Args:
        filename: Path to the text file.

    Returns:
        The file content as a string if the file exists, or an error message
        string if the file does not exist.
    """
    try:
        with open(filename, "r") as file:
            # "r" = read mode. Reads the entire file content.
            content = file.read()
        return content
    except FileNotFoundError:
        return f"Error: file '{filename}' not found. No student records yet."


def create_student_csv(filename, students):
    """
    Write student records to a CSV file using the csv module.

    Args:
        filename: Path to the CSV file.
        students: List of tuples (name, marks, grade).

    Returns:
        None. The CSV file is created/overwritten.
    """
    with open(filename, "w", newline="") as file:
        # newline="" prevents blank rows on Windows when writing CSV.
        writer = csv.writer(file)
        # Header row
        writer.writerow(["Name", "Marks", "Grade"])
        # Data rows
        for name, marks, grade in students:
            writer.writerow([name, marks, grade])
    print(f"Created CSV '{filename}' with {len(students)} student records.")


def read_student_csv(filename):
    """
    Read and display student records from a CSV file.

    Handles FileNotFoundError so a missing file does not crash the program.

    Args:
        filename: Path to the CSV file.

    Returns:
        List of rows (each row is a list of strings) if the file exists,
        or an error message string if the file does not exist.
    """
    try:
        with open(filename, "r", newline="") as file:
            # newline="" is recommended when reading CSV files.
            reader = csv.reader(file)
            rows = list(reader)
        return rows
    except FileNotFoundError:
        return f"Error: CSV file '{filename}' not found."


def file_exists(filename):
    """
    Check whether a file exists using os.path.exists().

    Args:
        filename: Path to the file.

    Returns:
        True if the file exists, False otherwise.
    """
    return os.path.exists(filename)


# ============================================================================
# DEMO / MAIN
# ============================================================================

def main():
    print("=" * 60)
    print("Day 26 - Python Fundamentals: File Handling")
    print("Student Records Manager Demo")
    print("=" * 60)
    print()

    # --- Step 1: Create a student records file (write mode) ----------------
    print("--- Step 1: Create student records file (write mode 'w') ---")
    create_student_record(
        STUDENT_RECORDS_FILE,
        "Alice",
        85,
        "A",
    )
    print()

    # --- Step 2: Read and display the file ---------------------------------
    print("--- Step 2: Read and display saved records ---")
    content = read_student_records(STUDENT_RECORDS_FILE)
    print(content)
    print()

    # --- Step 3: Append new records without deleting existing ones ---------
    print("--- Step 3: Append new records (append mode 'a') ---")
    add_student_record(STUDENT_RECORDS_FILE, "Bob", 78, "B")
    add_student_record(STUDENT_RECORDS_FILE, "Charlie", 92, "A+")
    print()

    # --- Step 4: Read again to confirm previous content remains ------------
    print("--- Step 4: Read all records after appending ---")
    updated_content = read_student_records(STUDENT_RECORDS_FILE)
    print(updated_content)
    print()

    # --- Step 5: Handle a file that does not exist -------------------------
    print("--- Step 5: Try reading a missing file ---")
    missing = read_student_records("does_not_exist.txt")
    print(missing)
    print()

    # --- Step 6: CSV demonstration -----------------------------------------
    print("--- Step 6: CSV reading and writing with the csv module ---")
    students_list = [
        ("Alice", 85, "A"),
        ("Bob", 78, "B"),
        ("Charlie", 92, "A+"),
    ]
    create_student_csv(STUDENT_CSV_FILE, students_list)
    csv_rows = read_student_csv(STUDENT_CSV_FILE)
    print("CSV rows:")
    for row in csv_rows:
        print("  ", row)
    print()

    # --- Step 7: Check if a file exists ------------------------------------
    print("--- Step 7: Check if files exist ---")
    print(f"'{STUDENT_RECORDS_FILE}' exists: {file_exists(STUDENT_RECORDS_FILE)}")
    print(f"'missing_file.txt' exists: {file_exists('missing_file.txt')}")
    print()

    print("=" * 60)
    print("Learner practice: try the exercises below to mark Day 26 complete.")
    print("=" * 60)


# ---------------------------------------------------------------------------
# PRACTICAL EXERCISES (try these yourself)
# ---------------------------------------------------------------------------
#
# Exercise 1:
#   Write a function count_students(filename) that reads the student records
#   text file and returns how many student records it contains (count lines
#   starting with "Name:").
#
# Exercise 2:
#   Write a function find_student(filename, name) that searches the text file
#   for a student by name and returns their marks and grade, or "Not found"
#   if the student is not in the file.
#
# Exercise 3:
#   Write a function add_student_csv(filename, name, marks, grade) that
#   APPENDS a single student row to an existing CSV file without rewriting
#   the whole file (use append mode "a" with csv.writer).
#
# Exercise 4:
#   Without running the code, predict what happens if you call
#   create_student_record() twice on the same file. Then run it and check.
#
# Exercise 5:
#   Modify add_student_record() so it also accepts an optional "email"
#   parameter and writes it to the file when provided.


if __name__ == "__main__":
    main()