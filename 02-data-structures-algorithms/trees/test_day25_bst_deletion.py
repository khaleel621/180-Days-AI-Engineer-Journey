"""
Tests for Day 25 - Binary Search Trees: Deletion in
02-data-structures-algorithms/trees/day25-bst-deletion.py.

Covers:
    - Deleting a leaf node.
    - Deleting a node with one child.
    - Deleting a node with two children.
    - Deleting the root.
    - Deleting a value that does not exist.
    - Deleting from an empty tree.
    - Deleting the only node.
    - Checking inorder traversal after deletion.
    - Confirming BST ordering remains valid.

The implementation is loaded by file path so the tests work regardless of
the current working directory.
"""

import importlib.util
import os

# Load day25-bst-deletion.py by file path.
_module_path = os.path.join(os.path.dirname(__file__), "day25-bst-deletion.py")
_spec = importlib.util.spec_from_file_location(
    "day25_bst_deletion", _module_path)
_module = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_module)

BSTNode = _module.BSTNode
insert = _module.insert
delete_node = _module.delete_node
find_minimum = _module.find_minimum
inorder_traversal = _module.inorder_traversal
is_bst_valid = _module.is_bst_valid


def _build_bst(values):
    """Insert every value into an initially empty BST and return its root."""
    root = None
    for value in values:
        root = insert(root, value)
    return root


# -----------------------------------------------------------
# Deleting a leaf node
# -----------------------------------------------------------

def test_delete_leaf_node():
    """Deleting a leaf node removes it and keeps the tree valid."""
    root = _build_bst([50, 30, 70, 20, 40, 60, 80])
    root = delete_node(root, 20)  # 20 is a leaf
    assert inorder_traversal(root) == [30, 40, 50, 60, 70, 80]
    assert is_bst_valid(root)


def test_delete_another_leaf_node():
    """Deleting a different leaf node works correctly."""
    root = _build_bst([50, 30, 70, 20, 40, 60, 80])
    root = delete_node(root, 80)  # 80 is a leaf
    assert inorder_traversal(root) == [20, 30, 40, 50, 60, 70]
    assert is_bst_valid(root)


# -----------------------------------------------------------
# Deleting a node with one child
# -----------------------------------------------------------

def test_delete_node_with_one_child():
    """Deleting a node with one child bypasses it with its child."""
    root = _build_bst([50, 30, 70, 20, 40, 60, 80])
    # First delete 20 (leaf), so 30 has only one child (40)
    root = delete_node(root, 20)
    # Now delete 30 (one child: 40)
    root = delete_node(root, 30)
    assert inorder_traversal(root) == [40, 50, 60, 70, 80]
    assert is_bst_valid(root)


def test_delete_node_with_only_right_child():
    """Deleting a node with only a right child."""
    root = _build_bst([50, 30, 70, 20, 40, 60, 80])
    # 70 has two children (60, 80). Delete 60 first (leaf), then 70 has one child (80).
    root = delete_node(root, 60)
    root = delete_node(root, 70)
    assert inorder_traversal(root) == [20, 30, 40, 50, 80]
    assert is_bst_valid(root)


# -----------------------------------------------------------
# Deleting a node with two children
# -----------------------------------------------------------

def test_delete_node_with_two_children():
    """Deleting a node with two children uses the inorder successor."""
    root = _build_bst([50, 30, 70, 20, 40, 60, 80])
    root = delete_node(root, 50)  # root with two children
    assert inorder_traversal(root) == [20, 30, 40, 60, 70, 80]
    assert is_bst_valid(root)


def test_delete_node_with_two_children_not_root():
    """Deleting a non-root node with two children."""
    root = _build_bst([50, 30, 70, 20, 40, 60, 80])
    root = delete_node(root, 30)  # 30 has two children (20, 40)
    assert inorder_traversal(root) == [20, 40, 50, 60, 70, 80]
    assert is_bst_valid(root)


# -----------------------------------------------------------
# Deleting the root
# -----------------------------------------------------------

def test_delete_root_node():
    """Deleting the root replaces it with the inorder successor."""
    root = _build_bst([50, 30, 70, 20, 40, 60, 80])
    root = delete_node(root, 50)
    assert root.value == 60  # inorder successor of 50
    assert inorder_traversal(root) == [20, 30, 40, 60, 70, 80]
    assert is_bst_valid(root)


def test_delete_root_of_single_node_tree():
    """Deleting the root of a single-node tree returns None."""
    root = BSTNode(42)
    root = delete_node(root, 42)
    assert root is None
    assert inorder_traversal(root) == []


# -----------------------------------------------------------
# Deleting a value that does not exist
# -----------------------------------------------------------

def test_delete_nonexistent_value():
    """Deleting a value not in the tree leaves the tree unchanged."""
    root = _build_bst([50, 30, 70, 20, 40, 60, 80])
    original_inorder = inorder_traversal(root)
    root = delete_node(root, 999)
    assert inorder_traversal(root) == original_inorder
    assert is_bst_valid(root)


# -----------------------------------------------------------
# Deleting from an empty tree
# -----------------------------------------------------------

def test_delete_from_empty_tree():
    """Deleting from an empty tree returns None."""
    root = None
    root = delete_node(root, 1)
    assert root is None
    assert inorder_traversal(root) == []


# -----------------------------------------------------------
# Deleting the only node
# -----------------------------------------------------------

def test_delete_only_node():
    """Deleting the only node in the tree returns None."""
    root = BSTNode(7)
    root = delete_node(root, 7)
    assert root is None


# -----------------------------------------------------------
# Checking inorder traversal after deletion
# -----------------------------------------------------------

def test_inorder_after_multiple_deletions():
    """Inorder traversal stays sorted after multiple deletions."""
    root = _build_bst([50, 30, 70, 20, 40, 60, 80])
    root = delete_node(root, 20)   # leaf
    root = delete_node(root, 30)   # one child
    root = delete_node(root, 50)   # two children (root)
    result = inorder_traversal(root)
    assert result == [40, 60, 70, 80]
    assert result == sorted(result)  # inorder is always sorted


# -----------------------------------------------------------
# Confirming BST ordering remains valid
# -----------------------------------------------------------

def test_bst_ordering_valid_after_all_deletions():
    """BST ordering property holds after every deletion case."""
    root = _build_bst([50, 30, 70, 20, 40, 60, 80])

    root = delete_node(root, 20)
    assert is_bst_valid(root)

    root = delete_node(root, 80)
    assert is_bst_valid(root)

    root = delete_node(root, 50)
    assert is_bst_valid(root)

    root = delete_node(root, 30)
    assert is_bst_valid(root)

    root = delete_node(root, 40)
    assert is_bst_valid(root)

    root = delete_node(root, 60)
    assert is_bst_valid(root)

    root = delete_node(root, 70)
    assert root is None
    assert is_bst_valid(root)


# -----------------------------------------------------------
# find_minimum helper
# -----------------------------------------------------------

def test_find_minimum_returns_leftmost_node():
    """find_minimum returns the leftmost node in a subtree."""
    root = _build_bst([50, 30, 70, 20, 40, 60, 80])
    min_node = find_minimum(root)
    assert min_node.value == 20


def test_find_minimum_on_right_subtree():
    """find_minimum on the right subtree of 50 returns 60."""
    root = _build_bst([50, 30, 70, 20, 40, 60, 80])
    min_node = find_minimum(root.right)  # right subtree root is 70
    assert min_node.value == 60


def test_find_minimum_empty_tree():
    """find_minimum on None returns None."""
    assert find_minimum(None) is None


if __name__ == "__main__":
    test_delete_leaf_node()
    test_delete_another_leaf_node()
    test_delete_node_with_one_child()
    test_delete_node_with_only_right_child()
    test_delete_node_with_two_children()
    test_delete_node_with_two_children_not_root()
    test_delete_root_node()
    test_delete_root_of_single_node_tree()
    test_delete_nonexistent_value()
    test_delete_from_empty_tree()
    test_delete_only_node()
    test_inorder_after_multiple_deletions()
    test_bst_ordering_valid_after_all_deletions()
    test_find_minimum_returns_leftmost_node()
    test_find_minimum_on_right_subtree()
    test_find_minimum_empty_tree()

    print("All test_day25_bst_deletion tests passed!")