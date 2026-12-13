"""
Lab: "Out of Balance" -- Binary Search Trees and Why Shape Matters
"""


class BSTNode:
    """A single node in a binary search tree."""

    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


# ---------------------------------------------------------------------------
# PART 1: Build a working BST
# ---------------------------------------------------------------------------

def insert(root, value):
    """Recursively insert value into the BST."""
    if root is None:
        return BSTNode(value)

    if value < root.value:
        root.left = insert(root.left, value)
    else:
        root.right = insert(root.right, value)

    return root


def search(root, value):
    """
    Search for value and return (found, comparisons).

    Like binary search in an array, each comparison determines whether
    to continue left or right. Here we follow child pointers instead
    of calculating array indices.
    """
    comparisons = 0
    node = root

    while node is not None:
        comparisons += 1

        if node.value == value:
            return (True, comparisons)
        elif value < node.value:
            node = node.left
        else:
            node = node.right

    return (False, comparisons)


def height(root):
    """Return the height of the tree. An empty tree has height 0."""
    if root is None:
        return 0

    return 1 + max(height(root.left), height(root.right))


def in_order(root, result=None):
    """Return the BST values in sorted order using in-order DFS."""
    if result is None:
        result = []

    if root is None:
        return result

    in_order(root.left, result)
    result.append(root.value)
    in_order(root.right, result)

    return result


# ---------------------------------------------------------------------------
# PART 2: Watch it degenerate
# ---------------------------------------------------------------------------

def compare_bst_shapes():
    mixed_order = [
        50, 30, 70, 20, 40, 60,
        80, 10, 25, 35, 45, 65
    ]

    sorted_order = sorted(mixed_order)
    largest_value = max(mixed_order)

    tree_a = None
    tree_b = None

    # Build Tree A using mixed-order input.
    for value in mixed_order:
        tree_a = insert(tree_a, value)

    # Build Tree B using sorted input.
    for value in sorted_order:
        tree_b = insert(tree_b, value)

    height_a = height(tree_a)
    height_b = height(tree_b)

    in_order_a = in_order(tree_a)
    in_order_b = in_order(tree_b)

    found_a, comparisons_a = search(tree_a, largest_value)
    found_b, comparisons_b = search(tree_b, largest_value)

    print("Tree A height:", height_a)
    print("Tree B height:", height_b)

    print("Tree A in-order:", in_order_a)
    print("Tree B in-order:", in_order_b)

    print(
        "Tree A search comparisons for largest value:",
        comparisons_a
    )

    print(
        "Tree B search comparisons for largest value:",
        comparisons_b
    )

    # Sorted input is the worst case for a plain BST because every
    # new value is greater than the previous values.
    # The tree only grows to the right, becoming a straight chain
    # that behaves like a linked list.

    return tree_a, tree_b


# ---------------------------------------------------------------------------
# PART 3: Rotate to fix it
# ---------------------------------------------------------------------------

def balance_factor(node):
    """Return height(left subtree) - height(right subtree)."""
    if node is None:
        return 0

    return height(node.left) - height(node.right)


def rotate_right(node):
    """
    Single RIGHT rotation (fixes the LL case).

    Before:              After:
          node              pivot
         /                 /    \
      pivot               A     node
      /    \                    /
     A      B                  B
    """
    pivot = node.left

    node.left = pivot.right
    pivot.right = node

    return pivot


def rotate_left(node):
    """
    Single LEFT rotation (fixes the RR case).

    Before:             After:
      node                pivot
         \               /    \
        pivot           node    B
        /   \              \
       A     B               A
    """
    pivot = node.right

    node.right = pivot.left
    pivot.left = node

    return pivot


def rotate_left_right(node):
    """Double rotation for the LR case."""
    node.left = rotate_left(node.left)

    return rotate_right(node)


def rotate_right_left(node):
    """Double rotation for the RL case."""
    node.right = rotate_right(node.right)

    return rotate_left(node)


def avl_insert(root, value):
    """Insert value into an AVL tree and rebalance as needed."""

    # Base case
    if root is None:
        return BSTNode(value)

    # Recursive insertion
    if value < root.value:
        root.left = avl_insert(root.left, value)
    else:
        root.right = avl_insert(root.right, value)

    # Calculate balance factor
    balance = balance_factor(root)

    # LL case
    if balance > 1 and value < root.left.value:
        return rotate_right(root)

    # RR case
    if balance < -1 and value >= root.right.value:
        return rotate_left(root)

    # LR case
    if balance > 1 and value >= root.left.value:
        return rotate_left_right(root)

    # RL case
    if balance < -1 and value < root.right.value:
        return rotate_right_left(root)

    return root


def avl_demo():
    """Insert sorted values into an AVL tree and print its height."""

    sorted_order = sorted([
        50, 30, 70, 20, 40, 60,
        80, 10, 25, 35, 45, 65
    ])

    avl_root = None

    for value in sorted_order:
        avl_root = avl_insert(avl_root, value)

    print(
        "AVL tree height after sorted insertion:",
        height(avl_root)
    )

    print("AVL in-order:", in_order(avl_root))


# ---------------------------------------------------------------------------
# REFLECTION
# ---------------------------------------------------------------------------

def print_reflection():

    # Structure       Search       Insert
    # Sorted array    O(log n)     O(n)
    # Linked list     O(n)         O(1)*
    # Balanced BST    O(log n)     O(log n)
    #
    # *Linked-list insertion is O(1) when inserting at a known position.
    # Finding the desired position can take O(n).
    #
    # A database uses balanced tree indexes, such as B-trees, because
    # they allow efficient searching and insertion while maintaining
    # ordered data. Sorted arrays have expensive insertions, while
    # linked lists have expensive searches.

    print("See comments above for the reflection table.")


# ---------------------------------------------------------------------------
# MAIN
# ---------------------------------------------------------------------------

def main():

    print("=== PART 1: Basic BST operations ===")

    root = None

    starter_values = [50, 30, 70, 20, 40]

    for value in starter_values:
        root = insert(root, value)

    print(in_order(root))
    print(height(root))

    found, comparisons = search(root, 40)

    print(found)
    print(comparisons)

    print("\n=== PART 2: Same values, different insertion order ===")

    compare_bst_shapes()

    print("\n=== PART 3: AVL rotations fix the shape ===")

    avl_demo()

    print("\n=== REFLECTION ===")

    print_reflection()


if __name__ == "__main__":
    main()

