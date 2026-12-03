"""Tests for Day 27 JSON handling; every file lives in a temporary folder."""

import importlib.util
import json
import os
import tempfile


_source = os.path.join(os.path.dirname(__file__), "day27-json-handling.py")
_spec = importlib.util.spec_from_file_location("day27_json_handling", _source)
_module = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_module)


def test_python_value_to_json_text_and_back():
    original = {
        "name": "Ada",
        "age": 20,
        "active": True,
        "courses": ["Math", "Science"],
        "nickname": None,
    }
    text = _module.to_json_text(original)
    assert isinstance(text, str)
    assert '"active": true' in text
    assert '"nickname": null' in text
    assert _module.from_json_text(text) == original


def test_invalid_json_string_raises_json_decode_error():
    try:
        _module.from_json_text('{"name": }')
    except json.JSONDecodeError:
        pass
    else:
        raise AssertionError("Invalid JSON text should raise JSONDecodeError")


def test_save_and_load_students_file():
    with tempfile.TemporaryDirectory(prefix="day27_json_test_") as folder:
        path = os.path.join(folder, "students.json")
        records = [{"id": 1, "name": "Ada", "age": 20, "grade": "A"}]
        _module.save_students(path, records)
        assert _module.load_students(path) == records
        with open(path, "r", encoding="utf-8") as file:
            assert "\n  {" in file.read()  # indent=2 creates readable JSON.


def test_add_search_and_prevent_duplicate_id():
    with tempfile.TemporaryDirectory(prefix="day27_json_test_") as folder:
        path = os.path.join(folder, "students.json")
        assert _module.add_student(path, 1, "Ada", 20, "A") is True
        assert _module.add_student(path, 2, "Grace", 21, "B") is True
        assert _module.add_student(path, 1, "Duplicate", 99, "F") is False
        assert _module.search_student(path, 1) == {
            "id": 1, "name": "Ada", "age": 20, "grade": "A"
        }
        assert _module.search_student(path, 99) is None
        assert len(_module.load_students(path)) == 2


def test_update_student_fields():
    with tempfile.TemporaryDirectory(prefix="day27_json_test_") as folder:
        path = os.path.join(folder, "students.json")
        _module.add_student(path, 7, "Lin", 18, "B")
        assert _module.update_student(path, 7, grade="A", age=19) is True
        assert _module.search_student(path, 7) == {
            "id": 7, "name": "Lin", "age": 19, "grade": "A"
        }
        assert _module.update_student(path, 8, grade="A") is False


def test_missing_invalid_and_empty_records_files():
    with tempfile.TemporaryDirectory(prefix="day27_json_test_") as folder:
        missing = os.path.join(folder, "missing.json")
        assert _module.load_students(missing) == []

        invalid = os.path.join(folder, "invalid.json")
        with open(invalid, "w", encoding="utf-8") as file:
            file.write("{not json}")
        assert _module.load_students(invalid) == []

        empty = os.path.join(folder, "empty.json")
        _module.save_students(empty, [])
        assert _module.load_students(empty) == []
        assert _module.read_students(empty) == []


if __name__ == "__main__":
    test_python_value_to_json_text_and_back()
    test_invalid_json_string_raises_json_decode_error()
    test_save_and_load_students_file()
    test_add_search_and_prevent_duplicate_id()
    test_update_student_fields()
    test_missing_invalid_and_empty_records_files()
    print("All Day 27 JSON handling tests passed!")
