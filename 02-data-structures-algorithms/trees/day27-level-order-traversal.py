"""
Day 27 - DSA: Binary Tree Level Order Traversal (BFS)

Day 23 introduced binary trees and inorder, preorder, and postorder traversal.
Days 24-26 covered binary search trees, insertion/search, deletion, and BST
validation. This lesson adds Breadth-First Search (BFS), also called level
order traversal: visit the root, then each level from left to right.

DFS explores down a branch before backtracking. The Day 23 traversals are DFS.
BFS explores the current level before moving down. BFS uses a FIFO queue:
First In, First Out. A node discovered first is processed first.

collections.deque is used as the queue. Its popleft() and append() operations
are efficient. A list's pop(0) shifts the remaining elements, so it is a poor
choice for a large queue. This implementation uses no stack.

Time: O(n), where n is the number of nodes (each node is visited once).
Auxiliary queue space: O(w), where w is the maximum number of nodes in any
one level. In the worst case the queue can contain O(n) nodes. The returned
level lists also store O(n) output values; standard traversal space analysis
often states auxiliary queue space separately from the required output.

The TreeNode fields match the nodes in earlier tree lessons. This file defines
its own small TreeNode so the lesson can be run on its own without importing a
previous file.
"""

from collections import deque


class TreeNode:
    """One binary tree node, with a value and optional left/right children."""

    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


def level_order_traversal(root):
    """Return node values grouped by level, from left to right.

    Empty tree -> []. Example tree -> [[1], [2, 3], [4, 5, 6]].
    """
    if root is None:
        return []

    result = []
    queue = deque([root])

    while queue:
        # Capture this level's size before adding its children. This keeps
        # those children for the next level rather than the current one.
        level_size = len(queue)
        current_level = []

        for _ in range(level_size):
            node = queue.popleft()  # FIFO: process the earliest node first.
            current_level.append(node.value)

            if node.left is not None:
                queue.append(node.left)
            if node.right is not None:
                queue.append(node.right)

        result.append(current_level)

    return result


def level_order_traversal_flattened(root):
    """Return BFS values in one list, for example [1, 2, 3, 4, 5, 6]."""
    flattened = []
    for level in level_order_traversal(root):
        flattened.extend(level)
    return flattened


def explain_queue_processing(root):
    """Print each queue state to show how FIFO processes a tree."""
    if root is None:
        print("Empty tree: the queue stays empty.")
        return

    queue = deque([root])
    step = 1
    while queue:
        before = [node.value for node in queue]
        node = queue.popleft()
        added = []

        if node.left is not None:
            queue.append(node.left)
            added.append(node.left.value)
        if node.right is not None:
            queue.append(node.right)
            added.append(node.right.value)

        after = [item.value for item in queue]
        print(f"Step {step}: queue {before}; visit {node.value}; "
              f"add children {added}; queue becomes {after}")
        step += 1


def build_example_tree():
    """Build the example tree used in this lesson."""
    root = TreeNode(1)
    root.left = TreeNode(2)
    root.right = TreeNode(3)
    root.left.left = TreeNode(4)
    root.left.right = TreeNode(5)
    root.right.right = TreeNode(6)
    return root


def main():
    root = build_example_tree()
    print("Level by level:", level_order_traversal(root))
    print("Flattened:", level_order_traversal_flattened(root))
    print("\nQueue trace (each node is removed from the front):")
    explain_queue_processing(root)
    print("\nExpected grouped output: [[1], [2, 3], [4, 5, 6]]")
    print("Expected flattened output: [1, 2, 3, 4, 5, 6]")
    print("Try a single node, a skewed tree, and an empty tree next.")
    print("Learner practice is pending until you work through the examples.")


if __name__ == "__main__":
    main()
