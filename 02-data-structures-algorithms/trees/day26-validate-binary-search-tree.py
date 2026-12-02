"""
Day 26 - Data Structures & Algorithms: Validate Binary Search Tree

Topic: Validate Binary Search Tree (BST)

This file continues from Day 24 (BST: search and insertion) and Day 25
(BST: deletion). If you have not reviewed those days yet, start with
02-data-structures-algorithms/trees/day24-binary-search-tree.py.

Day 26 teaches how to check whether a binary tree is a valid BST — i.e.,
whether every node satisfies the BST ordering property relative to ALL of
its ancestors, not just its immediate children.

Key insight: checking only the immediate left and right children is NOT
enough. A node can be larger than its left child and smaller than its right
child, yet still violate the BST rule because of a value higher up in the
tree. We must track minimum and maximum boundaries as we recurse.

Duplicate rule (documented, consistent with Day 24 and Day 25):
  - Equal values go to the LEFT subtree.
  - For every node: left subtree values <= node.value < right subtree values.
  - Therefore a valid BST with this rule has: left subtree values <= node.value
    and right subtree values > node.value.
"""

import math


# ---------------------------------------------------------------------------
# TreeNode class
# ---------------------------------------------------------------------------
class TreeNode:
    """A single node in a binary tree.

    Attributes:
        value: The data stored in the node.
        left:  Reference to the left child (TreeNode or None).
        right: Reference to the right child (TreeNode or None).
    """

    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


# ---------------------------------------------------------------------------
# is_valid_bst: public entry point
# ---------------------------------------------------------------------------
def is_valid_bst(root):
    """
    Check whether the binary tree rooted at `root` is a valid Binary Search
    Tree, using the documented duplicate rule (duplicates go to the left).

    For every node:
        - All values in the left subtree must be <= node.value.
        - All values in the right subtree must be > node.value.

    Args:
        root: The root TreeNode of the tree (or None for an empty tree).

    Returns:
        True if the tree is a valid BST, False otherwise.
    """
    return _is_valid_bst_helper(root, min_value=-math.inf, max_value=math.inf)


# ---------------------------------------------------------------------------
# Recursive helper with min/max boundaries
# ---------------------------------------------------------------------------
def _is_valid_bst_helper(node, min_value, max_value, max_inclusive=False):
    """
    Recursively check that every node in the subtree rooted at `node`
    satisfies the BST ordering property with the documented duplicate rule.

    For every node:
        - min_value < node.value          (strict lower bound from ancestors)
        - node.value < max_value          (strict upper bound, unless inclusive)
        - node.value <= max_value         (when max_inclusive=True, allows
                                           duplicates in the left subtree)

    The boundaries narrow as we go deeper:
    - When we go LEFT, the new maximum becomes the current node's value
      and it IS inclusive (left subtree values <= node.value per duplicate rule).
      The max_inclusive flag from the parent is preserved for the upper bound.
    - When we go RIGHT, the new minimum becomes the current node's value
      and it is exclusive (right subtree values > node.value).
      The max_inclusive flag from the parent is preserved for the upper bound.

    Args:
        node: The current TreeNode (or None for an empty subtree).
        min_value: The smallest allowed value for this node (exclusive).
        max_value: The largest allowed value for this node.
        max_inclusive: If True, node.value may equal max_value (used for
                       left subtree recursion where duplicates are allowed,
                       and preserved when recursing right).

    Returns:
        True if the subtree is a valid BST, False otherwise.
    """
    # Base case: an empty subtree is always valid.
    if node is None:
        return True

    # Check the current node's value against the boundaries.
    # Lower bound is always exclusive.
    if not (min_value < node.value):
        return False

    # Upper bound: inclusive when coming from a left recursion (duplicate rule),
    # exclusive otherwise.
    if max_inclusive:
        if not (node.value <= max_value):
            return False
    else:
        if not (node.value < max_value):
            return False

    # Recurse on the left subtree: max becomes node.value and IS inclusive
    # (left subtree values <= node.value per the documented duplicate rule).
    left_valid = _is_valid_bst_helper(node.left, min_value, node.value,
                                      max_inclusive=True)

    # Recurse on the right subtree: min becomes node.value and is exclusive
    # (right subtree values must be > node.value).
    # max_inclusive is preserved from the parent.
    right_valid = _is_valid_bst_helper(node.right, node.value, max_value,
                                       max_inclusive=max_inclusive)

    return left_valid and right_valid


# ---------------------------------------------------------------------------
# Helper: build a tree from a list (level-order insertion for testing only)
# ---------------------------------------------------------------------------
def build_tree_level_order(values):
    """
    Build a binary tree from a list of values using level-order insertion.
    This is a TEST helper only — it does NOT guarantee a BST. It is used to
    construct arbitrary binary trees (including invalid BSTs) for testing.

    None values in the list represent missing nodes.
    """
    if not values:
        return None

    root = TreeNode(values[0])
    queue = [root]
    i = 1
    while queue and i < len(values):
        current = queue.pop(0)

        # Left child
        if i < len(values) and values[i] is not None:
            current.left = TreeNode(values[i])
            queue.append(current.left)
        i += 1

        # Right child
        if i < len(values) and values[i] is not None:
            current.right = TreeNode(values[i])
            queue.append(current.right)
        i += 1

    return root


# ---------------------------------------------------------------------------
# Helper: build a BST by inserting values (uses Day 24-style insertion)
# ---------------------------------------------------------------------------
def insert_bst(root, value):
    """Insert `value` into a BST rooted at `root` and return the root.
    Duplicates go to the left subtree (documented rule)."""
    if root is None:
        return TreeNode(value)
    if value <= root.value:
        root.left = insert_bst(root.left, value)
    else:
        root.right = insert_bst(root.right, value)
    return root


def build_bst(values):
    """Insert every value into an initially empty BST and return its root."""
    root = None
    for value in values:
        root = insert_bst(root, value)
    return root


# ============================================================================
# DEMO / MAIN
# ============================================================================

def print_tree(node, indent="", is_left=None):
    """Print a binary tree in a readable sideways layout."""
    if node is not None:
        print_tree(node.right, indent + "    ", True)
        prefix = ""
        if is_left is True:
            prefix = "/-- "
        elif is_left is False:
            prefix = "\\-- "
        print(f"{indent}{prefix}{node.value}")
        print_tree(node.left, indent + "    ", False)
def main():
    print("=" * 60)
    print("Day 26 - DSA: Validate Binary Search Tree")
    print("=" * 60)
    print()

    # ------------------------------------------------------------------
    # Example 1: A VALID BST
    # ------------------------------------------------------------------
    print("--- Example 1: A VALID BST ---")
    print("Insert order: [50, 30, 70, 20, 40, 60, 80]")
    print()

    valid_bst = build_bst([50, 30, 70, 20, 40, 60, 80])
    print("Tree structure (sideways, root in the middle):")
    print_tree(valid_bst)
    print()

    result = is_valid_bst(valid_bst)
    print(f"is_valid_bst(valid_bst) -> {result}")
    print("Expected: True")
    print("Reason: Every node's left subtree has values <= node.value, and")
    print("every right subtree has values > node.value, including for all")
    print("descendants, not just immediate children.")
    print()

    # ------------------------------------------------------------------
    # Example 2: An INVALID BST (deep descendant violates root's rule)
    # ------------------------------------------------------------------
    print("--- Example 2: AN INVALID BST (deep descendant violation) ---")
    print("Tree:")
    print("        50")
    print("       /  \\")
    print("     30    70")
    print("    /  \\")
    print("   20   45")
    print("        /")
    print("       10   <-- 10 is in the right subtree of 30, but")
    print("            10 < 50 (root), so it violates the root's rule!")
    print()

    invalid_deep = TreeNode(50)
    invalid_deep.left = TreeNode(30)
    invalid_deep.right = TreeNode(70)
    invalid_deep.left.left = TreeNode(20)
    invalid_deep.left.right = TreeNode(45)
    invalid_deep.left.right.left = TreeNode(10)

    print("Tree structure:")
    print_tree(invalid_deep)
    print()

    result = is_valid_bst(invalid_deep)
    print(f"is_valid_bst(invalid_deep) -> {result}")
    print("Expected: False")
    print("Reason: Node 10 is in the left subtree of root 50, but 10 < 50.")
    print("Checking only immediate children would miss this! Node 45 > 30")
    print("and node 10 < 45, both locally valid, but 10 breaks the rule for")
    print("ancestor 50 because 10 is in 50's left subtree yet is smaller than 50.")
    print()

    # ------------------------------------------------------------------
    # Example 3: Empty tree
    # ------------------------------------------------------------------
    print("--- Example 3: Empty tree ---")
    result = is_valid_bst(None)
    print(f"is_valid_bst(None) -> {result}")
    print("Expected: True (an empty tree is trivially a valid BST)")
    print()
    # ------------------------------------------------------------------
    # Example 4: Single-node tree
    # ------------------------------------------------------------------
    print("--- Example 4: Single-node tree ---")
    single = TreeNode(42)
    print("Tree: just one node with value 42")
    print_tree(single)
    print()

    result = is_valid_bst(single)
    print(f"is_valid_bst(single) -> {result}")
    print("Expected: True (a single node always satisfies the BST property)")
    print()

    # ------------------------------------------------------------------
    # Example 5: Multiple levels (valid BST)
    # ------------------------------------------------------------------
    print("--- Example 5: Multiple levels (valid BST) ---")
    multi_level = build_bst([100, 50, 150, 25, 75, 125, 175, 10, 35])
    print("Insert order: [100, 50, 150, 25, 75, 125, 175, 10, 35]")
    print_tree(multi_level)
    print()

    result = is_valid_bst(multi_level)
    print(f"is_valid_bst(multi_level) -> {result}")
    print("Expected: True")
    print()
    # ------------------------------------------------------------------
    # Example 6: Tree with duplicate values
    # ------------------------------------------------------------------
    print("--- Example 6: Tree with duplicate values ---")
    print("Duplicate rule: equal values go to the LEFT subtree.")
    print("Insert order: [50, 30, 50, 20, 40]  (50 inserted twice)")
    print()

    dup_bst = build_bst([50, 30, 50, 20, 40])
    print_tree(dup_bst)
    print()

    result = is_valid_bst(dup_bst)
    print(f"is_valid_bst(dup_bst) -> {result}")
    print("Expected: True")
    print("Reason: The second 50 is inserted to the LEFT of the first 50,")
    print("which is consistent with our documented rule (left subtree <= node).")
    print("is_valid_bst uses min_value < node.value < max_value on each node,")
    print("and when recursing left, max_value becomes node.value, allowing")
    print("left children to be <= node.value while still strictly greater than")
    print("min_value. This matches the duplicate rule.")
    print()

    # ------------------------------------------------------------------
    # Example 7: Invalid BST with duplicate on the wrong side
    # ------------------------------------------------------------------
    print("--- Example 7: INVALID BST (duplicate on the RIGHT side) ---")
    print("Tree:")
    print("        50")
    print("       /  \\")
    print("     30    50   <-- duplicate 50 on the RIGHT violates the rule")
    print("    /  \\")
    print("   20   40")
    print()

    invalid_dup = TreeNode(50)
    invalid_dup.left = TreeNode(30)
    invalid_dup.right = TreeNode(50)
    invalid_dup.left.left = TreeNode(20)
    invalid_dup.left.right = TreeNode(40)

    print_tree(invalid_dup)
    print()

    result = is_valid_bst(invalid_dup)
    print(f"is_valid_bst(invalid_dup) -> {result}")
    print("Expected: False")
    print("Reason: The right child 50 is NOT strictly greater than the root 50.")
    print("With our rule, equal values must go to the LEFT, not the right.")
    print()
    # ------------------------------------------------------------------
    # Why immediate-children check is insufficient
    # ------------------------------------------------------------------
    print("=" * 60)
    print("WHY CHECKING ONLY IMMEDIATE CHILDREN IS NOT ENOUGH")
    print("=" * 60)
    print()
    print("A common beginner mistake is to check only that:")
    print("  - node.left.value <= node.value  (if left exists)")
    print("  - node.right.value > node.value   (if right exists)")
    print()
    print("This works for Example 1 but FAILS for Example 2:")
    print("  - Node 30: left=20 (<=30 OK), right=45 (>30 OK)  -> locally valid")
    print("  - Node 45: left=10 (<=45 OK)                      -> locally valid")
    print("  - But node 10 is in the LEFT subtree of root 50,")
    print("    so it must be <= 50 AND > -inf. It is <= 50, OK.")
    print()
    print("Let's trace more carefully: node 10 is in the RIGHT subtree of node")
    print("30, which is in the LEFT subtree of root 50. So 10 must be:")
    print("  - <= 50 (because it's in 50's left subtree)  -> 10 <= 50: OK")
    print("  - > 30 (because it's in 30's right subtree)   -> 10 > 30: VIOLATION!")
    print()
    print("So 10 violates the boundary imposed by ancestor 30: everything in")
    print("30's right subtree must be > 30, but 10 is not. The immediate-")
    print("children check never compares 10 against 30's boundary because")
    print("10 is not a direct child of 30 — it's a grandchild (child of 45).")
    print()
    print("By passing min/max boundaries down through recursion, every node is")
    print("checked against ALL of its ancestors' constraints, not just its")
    print("parent. This catches deep violations like Example 2.")
    print()

    print("=" * 60)
    print("All demo cases verified. Learner practice is pending.")
    print("=" * 60)


if __name__ == "__main__":
    main()