"""
Tests for Day 26 - File Handling in
01-python-fundamentals/day26-file-handling.py.

Covers:
    - Reading an existing file.
    - Writing to a file.
    - Appending content without overwriting.
    - Creating a new file.
    - Handling missing files.
    - Reading and writing CSV records.
    - Temporary files so tests do not modify important project data.

The implementation is loaded by file path so the tests work regardless
of the current working directory.
"""

import importlib.util
import os
import tempfile

# Load day26-file-handling.py by file path.
_module_path = os.path.join(os.path.dirname(__file__), "day26-file-handling.py")
_spec = importlib.util.spec_from_file_location("day26_file_handling", _module_path)
_module = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_module)

create_student_record = _module.create_student_record
add_student_record = _module.add_student_record
read_student_records = _module.read_student_records
create_student_csv = _module.create_student_csv
read_student_csv = _module.read_student_csv
file_exists = _module.file_exists


def _temp_file_path(suffix=".txt"):
    """Create a temporary file path and return it."""
    fd, path = tempfile.mkstemp(suffix=suffix)
    os.close(fd)
    return path


def _remove_file(path):
    """Remove a file if it exists, ignoring errors."""
    try:
        os.remove(path)
    except OSError:
        pass


# ---------------------------------------------------------------------------
# create_student_record + read_student_records tests
# ---------------------------------------------------------------------------

def test_create_and_read_student_record():
    """Writing a student record then reading it back should preserve all
    fields (name, marks, grade)."""
    path = _temp_file_path()
    try:
        create_student_record(path, "Alice", 85, "A")
        content = read_student_records(path)
        assert "Alice" in content
        assert "85" in content
        assert "A" in content
        assert "Student Records Manager" in content
    finally:
        _remove_file(path)


def test_write_mode_overwrites_existing_content():
    """Write mode ('w') overwrites any existing content instead of appending."""
    path = _temp_file_path()
    try:
        create_student_record(path, "Bob", 90, "B")
        create_student_record(path, "Carol", 78, "C")
        content = read_student_records(path)
        assert "Carol" in content
        assert "78" in content
        assert "Bob" not in content
    finally:
        _remove_file(path)


def test_read_existing_file():
    """Reading an existing file returns its complete content."""
    path = _temp_file_path()
    try:
        with open(path, "w") as file:
            file.write("Hello, file handling!\n")
        content = read_student_records(path)
        assert content == "Hello, file handling!\n"
    finally:
        _remove_file(path)


def test_read_missing_file():
    """Reading a missing file must not crash; a clear message is returned."""
    path = _temp_file_path()
    _remove_file(path)
    result = read_student_records(path)
    assert isinstance(result, str)
    assert "not found" in result.lower()
    assert path in result


# ---------------------------------------------------------------------------
# add_student_record tests (append mode)
# ---------------------------------------------------------------------------

def test_append_student_record():
    """Appending a student record adds it to the end of the file."""
    path = _temp_file_path()
    try:
        create_student_record(path, "Alice", 85, "A")
        add_student_record(path, "Bob", 78, "B")
        content = read_student_records(path)
        assert "Bob" in content
        assert "78" in content
    finally:
        _remove_file(path)


def test_append_preserves_previous_content():
    """Appending must not overwrite existing content."""
    path = _temp_file_path()
    try:
        create_student_record(path, "Alice", 85, "A")
        add_student_record(path, "Bob", 78, "B")
        add_student_record(path, "Charlie", 92, "A+")
        content = read_student_records(path)
        assert "Alice" in content
        assert "85" in content
        assert "Bob" in content
        assert "Charlie" in content
        assert "92" in content
    finally:
        _remove_file(path)


# ---------------------------------------------------------------------------
# create_student_csv + read_student_csv tests
# ---------------------------------------------------------------------------

def test_create_and_read_csv():
    """Writing student records to CSV then reading them back should preserve
    all rows including the header."""
    path = _temp_file_path(suffix=".csv")
    try:
        students = [
            ("Alice", 85, "A"),
            ("Bob", 78, "B"),
        ]
        create_student_csv(path, students)
        rows = read_student_csv(path)
        assert isinstance(rows, list)
        assert rows[0] == ["Name", "Marks", "Grade"]
        assert ["Alice", "85", "A"] in rows
        assert ["Bob", "78", "B"] in rows
    finally:
        _remove_file(path)


def test_read_missing_csv():
    """Reading a missing CSV file must not crash; a clear message is returned."""
    path = _temp_file_path(suffix=".csv")
    _remove_file(path)
    result = read_student_csv(path)
    assert isinstance(result, str)
    assert "not found" in result.lower()


# ---------------------------------------------------------------------------
# file_exists tests
# ---------------------------------------------------------------------------

def test_file_exists_returns_true_for_existing_file():
    """file_exists() returns True for a file that exists."""
    path = _temp_file_path()
    try:
        assert file_exists(path) is True
    finally:
        _remove_file(path)


def test_file_exists_returns_false_for_missing_file():
    """file_exists() returns False for a file that does not exist."""
    path = _temp_file_path()
    _remove_file(path)
    assert file_exists(path) is False


if __name__ == "__main__":
    test_create_and_read_student_record()
    test_write_mode_overwrites_existing_content()
    test_read_existing_file()
    test_read_missing_file()
    test_append_student_record()
    test_append_preserves_previous_content()
    test_create_and_read_csv()
    test_read_missing_csv()
    test_file_exists_returns_true_for_existing_file()
    test_file_exists_returns_false_for_missing_file()
    print("All test_day26_file_handling tests passed!")
