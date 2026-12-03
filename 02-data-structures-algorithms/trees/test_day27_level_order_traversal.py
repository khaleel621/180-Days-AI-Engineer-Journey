"""Tests for Day 27 binary-tree level order traversal (BFS)."""

import importlib.util
import os


_source = os.path.join(os.path.dirname(__file__), "day27-level-order-traversal.py")
_spec = importlib.util.spec_from_file_location("day27_level_order", _source)
_module = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_module)
TreeNode = _module.TreeNode
level_order_traversal = _module.level_order_traversal
level_order_traversal_flattened = _module.level_order_traversal_flattened


def test_empty_tree():
    assert level_order_traversal(None) == []
    assert level_order_traversal_flattened(None) == []


def test_single_node_tree():
    root = TreeNode(10)
    assert level_order_traversal(root) == [[10]]
    assert level_order_traversal_flattened(root) == [10]


def test_two_level_tree():
    root = TreeNode(1)
    root.left = TreeNode(2)
    root.right = TreeNode(3)
    assert level_order_traversal(root) == [[1], [2, 3]]


def test_multiple_levels_and_left_to_right_order():
    root = _module.build_example_tree()
    assert level_order_traversal(root) == [[1], [2, 3], [4, 5, 6]]
    assert level_order_traversal_flattened(root) == [1, 2, 3, 4, 5, 6]


def test_left_skewed_tree():
    root = TreeNode(1)
    root.left = TreeNode(2)
    root.left.left = TreeNode(3)
    root.left.left.left = TreeNode(4)
    assert level_order_traversal(root) == [[1], [2], [3], [4]]
    assert level_order_traversal_flattened(root) == [1, 2, 3, 4]


def test_right_skewed_tree():
    root = TreeNode(1)
    root.right = TreeNode(2)
    root.right.right = TreeNode(3)
    root.right.right.right = TreeNode(4)
    assert level_order_traversal(root) == [[1], [2], [3], [4]]
    assert level_order_traversal_flattened(root) == [1, 2, 3, 4]


if __name__ == "__main__":
    test_empty_tree()
    test_single_node_tree()
    test_two_level_tree()
    test_multiple_levels_and_left_to_right_order()
    test_left_skewed_tree()
    test_right_skewed_tree()
    print("All Day 27 level order traversal tests passed!")
