"""
Tests for Day 26 - Validate Binary Search Tree in
02-data-structures-algorithms/trees/day26-validate-binary-search-tree.py.

Covers:
    - Valid BST.
    - Invalid BST (deep descendant violates ancestor's rule).
    - Empty tree.
    - Single-node tree.
    - Left and right subtrees.
    - Deep descendant violating BST ordering.
    - Duplicate values (documented rule: duplicates go to the LEFT).

The implementation is loaded by file path so the tests work regardless
of the current working directory.
"""

import importlib.util
import os

# Load day26-validate-binary-search-tree.py by file path.
_module_path = os.path.join(os.path.dirname(__file__),
                            "day26-validate-binary-search-tree.py")
_spec = importlib.util.spec_from_file_location(
    "day26_validate_bst", _module_path)
_module = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_module)

TreeNode = _module.TreeNode
is_valid_bst = _module.is_valid_bst
build_bst = _module.build_bst

# -----------------------------------------------------------
# Helper: build a tree manually for specific shapes
# -----------------------------------------------------------

def _build_valid_bst():
    """Build a valid BST: [50, 30, 70, 20, 40, 60, 80]"""
    root = TreeNode(50)
    root.left = TreeNode(30)
    root.right = TreeNode(70)
    root.left.left = TreeNode(20)
    root.left.right = TreeNode(40)
    root.right.left = TreeNode(60)
    root.right.right = TreeNode(80)
    return root


def _build_invalid_deep_violation():
    """
    Build an invalid BST where a deep descendant violates an ancestor's rule.

    Tree:
            50
           /  \
         30    70
        /  \
       20   45
           /
          10   <-- 10 is in 30's right subtree (must be > 30) but 10 < 30.
    """
    root = TreeNode(50)
    root.left = TreeNode(30)
    root.right = TreeNode(70)
    root.left.left = TreeNode(20)
    root.left.right = TreeNode(45)
    root.left.right.left = TreeNode(10)
    return root


def _build_invalid_duplicate_on_right():
    """
    Build an invalid BST where a duplicate value is on the RIGHT side.

    Tree:
            50
           /  \
         30    50   <-- duplicate 50 on the right violates the rule
        /  \
       20   40
    """
    root = TreeNode(50)
    root.left = TreeNode(30)
    root.right = TreeNode(50)
    root.left.left = TreeNode(20)
    root.left.right = TreeNode(40)
    return root


# -----------------------------------------------------------
# Valid BST
# -----------------------------------------------------------

def test_valid_bst_returns_true():
    """A properly constructed BST should be valid."""
    root = _build_valid_bst()
    assert is_valid_bst(root) is True


def test_valid_bst_via_insert():
    """A BST built by insert_bst should be valid."""
    root = build_bst([50, 30, 70, 20, 40, 60, 80])
    assert is_valid_bst(root) is True


def test_valid_bst_multi_level():
    """A larger multi-level BST should be valid."""
    root = build_bst([100, 50, 150, 25, 75, 125, 175, 10, 35])
    assert is_valid_bst(root) is True


# -----------------------------------------------------------
# Invalid BST
# -----------------------------------------------------------

def test_invalid_deep_descendant_violation():
    """
    A deep descendant that violates an ancestor boundary should be
    invalid, even though every immediate parent-child pair looks fine.
    """
    root = _build_invalid_deep_violation()
    assert is_valid_bst(root) is False


def test_invalid_duplicate_on_right():
    """A duplicate value on the right subtree violates the documented
    rule (duplicates must go left)."""
    root = _build_invalid_duplicate_on_right()
    assert is_valid_bst(root) is False


# -----------------------------------------------------------
# Empty tree
# -----------------------------------------------------------
# Left and right subtrees
# -----------------------------------------------------------

def test_left_subtree_only_is_valid():
    """A BST with only left children should be valid."""
    root = TreeNode(50)
    root.left = TreeNode(30)
    root.left.left = TreeNode(20)
    assert is_valid_bst(root) is True


def test_right_subtree_only_is_valid():
    """A BST with only right children should be valid."""
    root = TreeNode(50)
    root.right = TreeNode(70)
    root.right.right = TreeNode(80)
    assert is_valid_bst(root) is True


def test_left_child_greater_than_parent_is_invalid():
    """A left child greater than its parent is invalid."""
    root = TreeNode(50)
    root.left = TreeNode(60)
    assert is_valid_bst(root) is False


def test_right_child_less_than_parent_is_invalid():
    """A right child less than its parent is invalid."""
    root = TreeNode(50)
    root.right = TreeNode(40)
    assert is_valid_bst(root) is False


# -----------------------------------------------------------
# Duplicate values (documented rule: duplicates go LEFT)
# -----------------------------------------------------------

def test_valid_bst_with_duplicates_on_left():
    """A BST with duplicates inserted on the left should be valid."""
    root = build_bst([50, 30, 50, 20, 40])
    assert is_valid_bst(root) is True


def test_invalid_bst_with_duplicate_on_right():
    """A BST with a duplicate on the right should be invalid."""
    root = TreeNode(50)
    root.left = TreeNode(30)
    root.right = TreeNode(50)  # duplicate on right — invalid
    assert is_valid_bst(root) is False


# -----------------------------------------------------------
# Empty tree
# -----------------------------------------------------------

def test_empty_tree_is_valid():
    """An empty tree (None) is trivially a valid BST."""
    assert is_valid_bst(None) is True


# -----------------------------------------------------------
# Single-node tree
# -----------------------------------------------------------

def test_single_node_tree_is_valid():
    """A tree with only one node is always a valid BST."""
    root = TreeNode(42)
    assert is_valid_bst(root) is True


def test_single_node_tree_invalid_value():
    """A single node with any value is valid (no ancestors to violate)."""
    root = TreeNode(-999)
    assert is_valid_bst(root) is True


if __name__ == "__main__":
    test_valid_bst_returns_true()
    test_valid_bst_via_insert()
    test_valid_bst_multi_level()
    test_invalid_deep_descendant_violation()
    test_invalid_duplicate_on_right()
    test_empty_tree_is_valid()
    test_single_node_tree_is_valid()
    test_single_node_tree_invalid_value()
    test_left_subtree_only_is_valid()
    test_right_subtree_only_is_valid()
    test_left_child_greater_than_parent_is_invalid()
    test_right_child_less_than_parent_is_invalid()
    test_valid_bst_with_duplicates_on_left()
    test_invalid_bst_with_duplicate_on_right()
    print("All test_day26_validate_bst tests passed!")