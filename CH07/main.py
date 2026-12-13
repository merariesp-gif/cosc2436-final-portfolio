"""
Lab: Rooted & Compressed - Tree Traversal and Huffman Coding
COSC 2436 - Chapter 7
"""

from collections import deque
import heapq


# ---------------------------------------------------------------------------
# PART 1: File directory traversal (BFS vs DFS)
# ---------------------------------------------------------------------------

class DirNode:
    def __init__(self, name, children=None):
        self.name = name
        self.children = children if children is not None else []


def build_sample_directory():
    file1 = DirNode("notes.txt")
    file2 = DirNode("todo.txt")
    file3 = DirNode("photo.png")
    file4 = DirNode("song.mp3")
    file5 = DirNode("draft.docx")
    file6 = DirNode("index.html")
    file7 = DirNode("style.css")

    docs = DirNode("docs", [file1, file2, file5])
    media = DirNode("media", [file3, file4])
    web = DirNode("web", [file6, file7])

    root = DirNode("root", [docs, media, web])
    return root


def print_names_bfs(start_dir):
    """Print directory nodes using breadth-first search."""
    queue = deque([start_dir])

    # Trees have no cycles, and each node has only one parent.
    # Therefore, we do not need a searched set as we do for graphs.
    while queue:
        current = queue.popleft()
        print(current.name)

        for child in current.children:
            queue.append(child)


def print_names_dfs(start_dir):
    """Print directory nodes using recursive depth-first search."""
    print(start_dir.name)

    for child in start_dir.children:
        print_names_dfs(child)


# ---------------------------------------------------------------------------
# PART 2: DFS fails at shortest path - counterexample
# ---------------------------------------------------------------------------

class TreeNode:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right


def build_mango_tree():
    # The left target is deeper than the right target.
    left_leaf = TreeNode("target")
    left_level2 = TreeNode("L2", left=left_leaf)
    left_level1 = TreeNode("L1", left=left_level2)

    right_leaf = TreeNode("target")

    root = TreeNode("root", left=left_level1, right=right_leaf)
    return root


def dfs_search(root, target):
    """Search left first, exploring deeply before trying the right branch."""
    if root is None:
        return None

    if root.value == target:
        return root

    left_result = dfs_search(root.left, target)

    if left_result is not None:
        return left_result

    return dfs_search(root.right, target)


def bfs_search(root, target):
    """Search level by level and return the shallowest matching node."""
    queue = deque([root]) if root is not None else deque()

    while queue:
        current = queue.popleft()

        if current.value == target:
            return current

        if current.left is not None:
            queue.append(current.left)

        if current.right is not None:
            queue.append(current.right)

    return None


# ---------------------------------------------------------------------------
# PART 3: Mini Huffman coding
# ---------------------------------------------------------------------------

class HuffmanNode:
    def __init__(self, freq, char=None, left=None, right=None):
        self.freq = freq
        self.char = char
        self.left = left
        self.right = right

    def __lt__(self, other):
        # Let heapq compare nodes by their frequencies.
        return self.freq < other.freq


def count_frequencies(text):
    """Count how many times each character occurs."""
    freq_dict = {}

    for char in text:
        if char in freq_dict:
            freq_dict[char] += 1
        else:
            freq_dict[char] = 1

    return freq_dict


def build_huffman_tree(freq_dict):
    """Build a Huffman tree by repeatedly merging the lowest frequencies."""
    heap = []

    for char, freq in freq_dict.items():
        heapq.heappush(heap, HuffmanNode(freq, char))

    if not heap:
        return None

    # Handle text containing just one distinct character.
    if len(heap) == 1:
        only_node = heapq.heappop(heap)
        return HuffmanNode(only_node.freq, left=only_node)

    while len(heap) > 1:
        left = heapq.heappop(heap)
        right = heapq.heappop(heap)

        merged = HuffmanNode(
            left.freq + right.freq,
            char=None,
            left=left,
            right=right
        )

        heapq.heappush(heap, merged)

    return heap[0]


def generate_codes(root):
    """Generate binary codes by walking left with 0 and right with 1."""
    codes = {}

    def helper(node, path):
        if node is None:
            return

        # A node containing a character is a leaf.
        if node.char is not None:
            codes[node.char] = path if path else "0"
            return

        helper(node.left, path + "0")
        helper(node.right, path + "1")

    helper(root, "")
    return codes


def huffman_encode(text, codes):
    """Convert text into a bitstring using the Huffman code table."""
    encoded = ""

    for char in text:
        encoded += codes[char]

    return encoded


def huffman_decode(encoded, root):
    """Decode bits by walking the Huffman tree."""
    if root is None:
        return ""

    decoded = []
    current = root

    # Special case: a single-character alphabet uses the code "0".
    if root.char is None and root.left is not None and root.right is None:
        for bit in encoded:
            if bit != "0":
                raise ValueError("Invalid bit for single-character Huffman tree")
            decoded.append(root.left.char)
        return "".join(decoded)

    for bit in encoded:
        if bit == "0":
            current = current.left
        elif bit == "1":
            current = current.right
        else:
            raise ValueError("Encoded text must contain only 0 and 1")

        if current is None:
            raise ValueError("Invalid encoded bitstring")

        # When we reach a leaf, output its character and start again.
        if current.char is not None:
            decoded.append(current.char)
            current = root

    return "".join(decoded)


# ---------------------------------------------------------------------------
# Entry point - run all three parts
# ---------------------------------------------------------------------------

if __name__ == "__main__":

    # ---- Part 1: Directory traversal ----
    print("Part 1: Directory traversal")
    sample_root = build_sample_directory()

    print("BFS order:")
    print_names_bfs(sample_root)

    print("DFS order:")
    print_names_dfs(sample_root)

    # BFS visits one level at a time, while DFS follows one branch
    # as deeply as possible before moving to another branch.
    # Both visit the same nodes, but in different orders.
    # No searched set is needed because a tree has no cycles and
    # each node has only one parent.

    # ---- Part 2: DFS vs BFS shortest path ----
    print("Part 2: DFS vs BFS shortest path counterexample")
    mango_root = build_mango_tree()

    dfs_result = dfs_search(mango_root, "target")
    bfs_result = bfs_search(mango_root, "target")

    print("DFS found target node:")
    print(dfs_result)

    print("BFS found target node:")
    print(bfs_result)

    # DFS explores the left branch first and finds the deeper target.
    # BFS explores level by level and finds the closer target first.

    # ---- Part 3: Huffman coding ----
    print("Part 3: Mini Huffman coding")
    sample_text = "huffman coding builds trees from frequencies"

    freqs = count_frequencies(sample_text)
    print("Character frequencies:")
    print(freqs)

    huffman_root = build_huffman_tree(freqs)
    codes = generate_codes(huffman_root)
    print("Code table:")
    print(codes)

    encoded_text = huffman_encode(sample_text, codes)
    print("Encoded bitstring:")
    print(encoded_text)

    decoded_text = huffman_decode(encoded_text, huffman_root)
    print("Decoded text:")
    print(decoded_text)

    print("Round trip matches original:")
    print(decoded_text == sample_text)

    assert decoded_text == sample_text, "Huffman round-trip failed!"

    # Frequent characters tend to receive shorter codes because Huffman
    # repeatedly combines the two least-frequent nodes. Shorter codes for
    # common characters can reduce the total number of bits needed.

    fixed_width_bits = 8 * len(sample_text)
    compressed_bits = len(encoded_text)

    print("Fixed-width bit count (8 times length of string):")
    print(fixed_width_bits)

    print("Compressed bit count:")
    print(compressed_bits)

