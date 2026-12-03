"""
Day 27 - Python Fundamentals: JSON Handling

JSON means JavaScript Object Notation. It is a text format that apps use to
save and exchange structured data, for example a web API response or an app's
settings. JSON is not a Python dictionary, but Python's built-in json module
converts between JSON text and Python values.

JSON value                 Python value
"hello"                    str
42 or 3.5                  int or float
true / false               True / False
["Math", "Science"]        list (JSON array)
{"name": "Ada"}            dict (JSON object)
null                       None

The Student Records Manager below stores a list of dictionaries in a JSON
file. A student's id must be unique. Adding an existing id is rejected; the
existing record is left unchanged.

Run this file to see the examples. Its demonstration uses a temporary folder
and removes its sample data when it finishes. Learner practice is still
pending until you complete the exercises yourself.
"""

import json
import os
import tempfile


# ---------------------------------------------------------------------------
# JSON text and Python objects
# ---------------------------------------------------------------------------
def to_json_text(python_value, indent=None):
    """Return JSON text for a Python value by using json.dumps()."""
    return json.dumps(python_value, indent=indent)


def from_json_text(json_text):
    """Return a Python value from JSON text by using json.loads()."""
    return json.loads(json_text)


# dumps() and loads() work with strings in memory. The letter "s" means
# "string": dumps writes JSON text into a string, and loads reads a string.
#
# dump() and load() work with open files. dump writes JSON into a file object;
# load reads JSON from a file object. All four functions convert JSON values
# to the matching Python types shown in the table above.


# ---------------------------------------------------------------------------
# Student Records Manager
# ---------------------------------------------------------------------------
def load_students(filename):
    """Load a list of student dictionaries from a JSON file.

    A missing file, invalid JSON, or a JSON value that is not a list is treated
    as an empty record list. Invalid JSON is reported with a short message.
    """
    if not os.path.exists(filename):
        return []

    try:
        with open(filename, "r", encoding="utf-8") as file:
            students = json.load(file)
    except json.JSONDecodeError:
        print(f"Warning: {filename!r} contains invalid JSON; using no records.")
        return []

    if not isinstance(students, list):
        print(f"Warning: {filename!r} must contain a JSON list; using no records.")
        return []
    return students


def save_students(filename, students):
    """Write student records to a readable JSON file using json.dump()."""
    with open(filename, "w", encoding="utf-8") as file:
        json.dump(students, file, indent=2)


def add_student(filename, student_id, name, age, grade):
    """Add a record unless its id is already in use.

    The unique-id rule prevents two records from representing the same
    student. Returns True if saved and False when a duplicate id is found.
    """
    students = load_students(filename)
    for student in students:
        if student.get("id") == student_id:
            return False

    students.append({
        "id": student_id,
        "name": name,
        "age": age,
        "grade": grade,
    })
    save_students(filename, students)
    return True


def read_students(filename):
    """Return all records and print a simple table for the learner."""
    students = load_students(filename)
    if not students:
        print("No student records found.")
        return students

    print(f"{'ID':<5} {'Name':<15} {'Age':<5} {'Grade':<6}")
    print("-" * 35)
    for student in students:
        print(f"{student.get('id', '?'):<5} "
              f"{student.get('name', '?'):<15} "
              f"{student.get('age', '?'):<5} "
              f"{student.get('grade', '?'):<6}")
    return students


def search_student(filename, student_id):
    """Return the matching record, or None when its id is not found."""
    for student in load_students(filename):
        if student.get("id") == student_id:
            return student
    return None


def update_student(filename, student_id, name=None, age=None, grade=None):
    """Update supplied fields on a record; return False if id is missing."""
    students = load_students(filename)
    for student in students:
        if student.get("id") == student_id:
            if name is not None:
                student["name"] = name
            if age is not None:
                student["age"] = age
            if grade is not None:
                student["grade"] = grade
            save_students(filename, students)
            return True
    return False


# ---------------------------------------------------------------------------
# Example, expected output, and learner exercises
# ---------------------------------------------------------------------------
def main():
    # JSON is text: Python True/None become JSON true/null.
    sample = {"name": "Ada", "age": 20, "active": True, "nickname": None}
    compact_text = to_json_text(sample)
    pretty_text = to_json_text(sample, indent=2)
    print("Python dictionary:", sample)
    print("JSON string:", compact_text)
    print("Pretty JSON (indent=2):")
    print(pretty_text)
    print("Loaded back into Python:", from_json_text(compact_text))

    # Use a temporary folder so the demo does not leave personal or generated
    # records in the repository.
    with tempfile.TemporaryDirectory(prefix="day27_json_demo_") as folder:
        filename = os.path.join(folder, "students.json")
        print("\nAdd Ada:", add_student(filename, 1, "Ada", 20, "A"))
        print("Add Grace:", add_student(filename, 2, "Grace", 21, "B"))
        print("Duplicate id is rejected:",
              add_student(filename, 1, "Another Ada", 19, "C"))
        print("Search id 2:", search_student(filename, 2))
        print("Update id 2:", update_student(filename, 2, grade="A"))
        print("Saved records:")
        read_students(filename)

        # json.loads raises JSONDecodeError for broken JSON. The file manager
        # catches that error and safely starts with an empty list.
        invalid_filename = os.path.join(folder, "broken.json")
        with open(invalid_filename, "w", encoding="utf-8") as file:
            file.write('{"name": ')
        print("Invalid JSON records:", load_students(invalid_filename))

        missing_filename = os.path.join(folder, "not-created.json")
        print("Missing file records:", load_students(missing_filename))

    print("\nExpected examples:")
    print("  add Ada: True; duplicate id: False")
    print("  search id 2: {'id': 2, 'name': 'Grace', 'age': 21, 'grade': 'B'}")
    print("  missing or invalid file: []")
    print("\nCommon mistakes:")
    print("  - JSON uses true/false/null; Python uses True/False/None.")
    print("  - Use json.loads(text), not json.load(text), for a string.")
    print("  - Use json.load(file), not json.loads(file), for an open file.")
    print("  - JSON object keys must be strings, usually written with double quotes.")
    print("  - Catch JSONDecodeError when input text may be malformed.")
    print("\nTry it: add a delete_student() function and test a duplicate id.")
    print("Learner practice is pending; run and explain each example yourself.")


if __name__ == "__main__":
    main()
