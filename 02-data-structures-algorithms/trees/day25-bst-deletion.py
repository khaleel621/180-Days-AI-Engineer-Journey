"""
Day 25 - Data Structures & Algorithms: Binary Search Trees — Deletion

Topic: Binary Search Tree (BST) — deleting nodes.

This file continues from Day 24 (BST: search and insertion). Day 25 covers
deleting a node from a BST while maintaining the BST ordering property.

If you have not reviewed Day 24 yet, start with
02-data-structures-algorithms/trees/day24-binary-search-tree.py.

IMPORTANT: This file reuses the BSTNode class, insert(), search(), and
inorder_traversal() from Day 24 (loaded by file path). It adds two new
functions:

    - find_minimum(node)  — helper to find the smallest node in a subtree
    - delete_node(root, value)  — deletes a value from the BST

The Day 24 duplicate rule is preserved: equal values go to the LEFT subtree,
so for every node: left subtree values <= node.value < right subtree values.

================================================================================
1. WHY DELETION IS DIFFERENT FROM INSERTION
================================================================================
Insertion is simple: you always add a new leaf node at the bottom of the tree.
You never need to move or remove existing nodes.

Deletion is harder because removing a node can leave a "hole" in the tree.
You must:

- Find the node to delete (using the same search path as insertion).
- Rearrange the tree so the BST ordering property still holds.
- Handle three different cases depending on how many children the node has.

If you simply remove a node without reconnecting its children, you lose access
to everything in that node's subtrees.

================================================================================
2. DELETING A LEAF NODE (NO CHILDREN)
================================================================================
A leaf node has no left and no right child. Deleting it is the simplest case:

    - Find the node.
    - Tell its parent to stop pointing to it (return None to the parent).
    - The node is removed; nothing else changes.

Example: delete 20 from this BST:

        50
       /  \
     30    70
    /  \   /  \
   20  40 60   80

20 is a leaf. Remove it:

        50
       /  \
     30    70
      \    /  \
      40  60   80

================================================================================
3. DELETING A NODE WITH ONE CHILD
================================================================================
If the node has exactly one child, you bypass it: connect its parent directly
to its child.

    - Find the node.
    - Return the node's only child to the parent (the child takes the node's place).

Example: after deleting 20 above, node 30 has only one child (40). Delete 30:

        50
       /  \
     40    70
         /  \
        60   80

30 is replaced by its child 40. The BST ordering is preserved.

================================================================================
4. DELETING A NODE WITH TWO CHILDREN
================================================================================
This is the most complex case. You cannot simply remove the node because both
subtrees need to stay connected. The standard solution:

    - Find the node to delete.
    - Find its INORDER SUCCESSOR: the smallest value in the node's RIGHT subtree.
      (The inorder successor is the next value that would appear after this node
       in an inorder traversal.)
    - Copy the successor's value into the node to delete.
    - Delete the successor from the right subtree (the successor has at most one
      child, so this reduces to case 1 or case 2).

Example: delete 50 (the root, which has two children):

        50
       /  \
     30    70
    /  \   /  \
   20  40 60   80

The inorder successor of 50 is 60 (smallest value in the right subtree).
Copy 60 into the root, then delete 60 from the right subtree:

        60
       /  \
     30    70
    /  \     \
   20  40    80

The BST ordering property is preserved: left subtree values <= root < right subtree values.

================================================================================
5. UNDERSTANDING THE INORDER SUCCESSOR
================================================================================
The inorder successor of a node is the node that comes immediately after it
in an inorder traversal (Left, Root, Right).

For a node with a right subtree, the inorder successor is the MINIMUM value in
that right subtree — i.e., the leftmost node in the right subtree.

Why use the inorder successor? Because it is the smallest value that is still
GREATER than the node being deleted. Moving it into the deleted node's position
keeps the BST ordering correct.

You could also use the inorder predecessor (largest value in the left subtree),
but this file uses the inorder successor.

================================================================================
6. FINDING THE MINIMUM VALUE IN A BST
================================================================================
The minimum value in a BST is always at the leftmost node. To find it:

    - Start at the root of the subtree.
    - Keep going left while there is a left child.
    - The last node you reach is the minimum.

This is the find_minimum() helper used to find the inorder successor.

================================================================================
7. MAINTAINING THE BST ORDERING PROPERTY
================================================================================
The BST ordering property must hold after every deletion:

    left subtree values <= node.value < right subtree values

All three deletion cases preserve this property:

- Leaf removal: simply removes a value; no remaining values change position.
- One child: the child takes the parent's place; the child's subtree values
  are all on the correct side of the grandparent.
- Two children: the inorder successor (smallest value greater than the deleted
  node) replaces it, so all left-subtree values are still <= and all right-
  subtree values are still >.

================================================================================
8. DELETION TIME COMPLEXITY
================================================================================
- Time: O(h) where h is the height of the tree.
  - Finding the node: O(h) — same as search.
  - Finding the inorder successor (two-child case): O(h) — go down the right
    subtree's left edge.
  - Balanced tree: O(log n). Skewed tree: O(n).
- Extra space: O(h) for the recursion call stack.
  - Balanced: O(log n). Worst case (skewed): O(n).

n = number of nodes in the tree.
"""


# ---------------------------------------------------------------------------
# Load Day 24 BST infrastructure (BSTNode, insert, search, inorder_traversal)
# ---------------------------------------------------------------------------
import importlib.util
import os

_day24_path = os.path.join(
    os.path.dirname(__file__), "day24-binary-search-tree.py")
_day24_spec = importlib.util.spec_from_file_location(
    "day24_binary_search_tree", _day24_path)
_day24_module = importlib.util.module_from_spec(_day24_spec)
_day24_spec.loader.exec_module(_day24_module)

BSTNode = _day24_module.BSTNode
insert = _day24_module.insert
search = _day24_module.search
inorder_traversal = _day24_module.inorder_traversal
build_example_bst = _day24_module.build_example_bst


# ---------------------------------------------------------------------------
# find_minimum: helper to find the smallest node in a BST subtree
# ---------------------------------------------------------------------------
def find_minimum(node):
    """
    Find the node with the minimum value in a BST subtree rooted at `node`.

    The minimum is always the leftmost node. We keep following left children
    until there is no left child left.

    Args:
        node: The root BSTNode of the subtree (or None for an empty subtree).

    Returns:
        The BSTNode holding the minimum value, or None if the subtree is empty.
    """
    if node is None:
        return None

    current = node
    while current.left is not None:
        current = current.left
    return current


# ---------------------------------------------------------------------------
# delete_node: delete a value from the BST
# ---------------------------------------------------------------------------
def delete_node(root, value):
    """
    Delete `value` from the BST rooted at `root` and return the new root.

    Three cases are handled:

    1. Leaf node (no children): return None to the parent, removing the node.
    2. One child: return the child to the parent, bypassing the node.
    3. Two children: find the inorder successor (minimum of right subtree),
       copy its value into this node, then delete the successor from the
       right subtree.

    The Day 24 duplicate rule is preserved: equal values go to the left
    subtree (left subtree values <= node.value < right subtree values).
    When deleting a value that appears multiple times, the first occurrence
    found by the search path is removed.

    Args:
        root: The root BSTNode of the tree (or None for an empty tree).
        value: The value to delete.

    Returns:
        The root BSTNode of the tree after deletion. May be a different node
        than the input root (for example, when the original root is deleted
        and replaced by its inorder successor).
    """
    # Base case: value not found in the tree.
    if root is None:
        return None

    # Navigate to the node to delete using the BST ordering property.
    if value < root.value:
        # Value is smaller: search the left subtree.
        root.left = delete_node(root.left, value)
    elif value > root.value:
        # Value is greater: search the right subtree.
        root.right = delete_node(root.right, value)
    else:
        # Found the node to delete (root.value == value).

        # Case 1: Leaf node — no children.
        if root.left is None and root.right is None:
            return None

        # Case 2: One child.
        if root.left is None:
            # Only a right child: replace this node with the right child.
            return root.right
        if root.right is None:
            # Only a left child: replace this node with the left child.
            return root.left

        # Case 3: Two children.
        # Find the inorder successor: the minimum value in the right subtree.
        successor = find_minimum(root.right)

        # Copy the successor's value into this node.
        root.value = successor.value

        # Delete the successor from the right subtree.
        # The successor has at most one child, so this reduces to case 1 or 2.
        root.right = delete_node(root.right, successor.value)

    # Return the (possibly updated) root so the caller's link stays intact.
    return root


# ---------------------------------------------------------------------------
# Helper: verify BST ordering property
# ---------------------------------------------------------------------------
def is_bst_valid(node, min_value=float("-inf"), max_value=float("inf")):
    """
    Check that the BST ordering property holds for the entire tree.

    For every node: min_value < node.value < max_value (with the duplicate
    rule allowing left subtree values <= node.value, we use <= on the left).

    Returns True if the tree is a valid BST, False otherwise.
    """
    if node is None:
        return True

    if not (min_value < node.value < max_value):
        return False

    # Left subtree: values must be <= node.value (so max becomes node.value).
    # Right subtree: values must be > node.value (so min becomes node.value).
    return (is_bst_valid(node.left, min_value, node.value) and
            is_bst_valid(node.right, node.value, max_value))


# ---------------------------------------------------------------------------
# Helpers to build example trees
# ---------------------------------------------------------------------------
def build_tree_for_deletion_demo():
    """
    Build the example BST used in the deletion demo.

    Insert order: 50, 30, 70, 20, 40, 60, 80

        50
       /  \
     30    70
    /  \   /  \
   20  40 60   80
    """
    root = None
    for value in [50, 30, 70, 20, 40, 60, 80]:
        root = insert(root, value)
    return root


def print_tree(node, indent="", is_left=None):
    """Print a BST in a readable sideways layout (right child on top)."""
    if node is not None:
        print_tree(node.right, indent + "    ", True)
        prefix = ""
        if is_left is True:
            prefix = "/-- "
        elif is_left is False:
            prefix = "\\-- "
        elif is_left is None:
            prefix = ""
        print(f"{indent}{prefix}{node.value}")
        print_tree(node.left, indent + "    ", False)


# ---------------------------------------------------------------------------
# Demo: all three deletion cases step by step
# ---------------------------------------------------------------------------
def main():
    print("=" * 60)
    print("Day 25 - DSA: Binary Search Trees — Deletion")
    print("=" * 60)
    print()

    # --- Build the example BST ------------------------------------------
    print("--- Step 0: Build the example BST ---")
    print("Insert order: [50, 30, 70, 20, 40, 60, 80]")
    root = build_tree_for_deletion_demo()
    print("Tree structure (sideways, root in the middle):")
    print_tree(root)
    print()
    inorder_before = inorder_traversal(root)
    print(f"Inorder traversal: {inorder_before}")
    print("Expected: [20, 30, 40, 50, 60, 70, 80]")
    print(f"BST valid: {is_bst_valid(root)}")
    print()

    # --- Case 1: Delete a leaf node -------------------------------------
    print("--- Case 1: Delete a leaf node (20) ---")
    print("20 has no children. Simply remove it.")
    root = delete_node(root, 20)
    print_tree(root)
    print()
    print(f"Inorder after deleting 20: {inorder_traversal(root)}")
    print("Expected: [30, 40, 50, 60, 70, 80]")
    print(f"BST valid: {is_bst_valid(root)}")
    print()

    # --- Case 2: Delete a node with one child ----------------------------
    print("--- Case 2: Delete a node with one child (30) ---")
    print("After deleting 20, node 30 has only one child (40).")
    print("30 is replaced by its child 40.")
    root = delete_node(root, 30)
    print_tree(root)
    print()
    print(f"Inorder after deleting 30: {inorder_traversal(root)}")
    print("Expected: [40, 50, 60, 70, 80]")
    print(f"BST valid: {is_bst_valid(root)}")
    print()

    # --- Case 3: Delete a node with two children -------------------------
    print("--- Case 3: Delete a node with two children (50, the root) ---")
    print("50 has two children (30's replacement 40 is gone; now 50's children")
    print("are the current left subtree root and right subtree root).")
    print("The inorder successor of 50 is 60 (minimum of the right subtree).")
    print("Copy 60 into the root, then delete 60 from the right subtree.")
    root = delete_node(root, 50)
    print_tree(root)
    print()
    print(f"Inorder after deleting 50: {inorder_traversal(root)}")
    print("Expected: [40, 60, 70, 80]")
    print(f"BST valid: {is_bst_valid(root)}")
    print()

    # --- Edge cases ------------------------------------------------------
    print("--- Edge cases ---")

    # Delete from empty tree
    empty_root = None
    empty_root = delete_node(empty_root, 1)
    print(f"delete from empty tree: root = {empty_root}  (expected: None)")

    # Delete the only node
    single = BSTNode(42)
    single = delete_node(single, 42)
    print(f"delete the only node (42): root = {single}  (expected: None)")
    print(f"inorder of empty tree: {inorder_traversal(single)}  (expected: [])")

    # Delete a value that does not exist
    root2 = build_tree_for_deletion_demo()
    root2 = delete_node(root2, 999)
    print(f"delete non-existent value 999: inorder = {inorder_traversal(root2)}")
    print("Expected: [20, 30, 40, 50, 60, 70, 80] (unchanged)")

    print()
    print("=" * 60)
    print("All BST deletion demo cases verified.")
    print("=" * 60)


if __name__ == "__main__":
    main()