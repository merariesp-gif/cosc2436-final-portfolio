# Lab Report — Chapter 8: Balanced Trees

*Complete both sections and commit this file with your code.*

## Test Results

*Paste your output — both tree heights, comparison counts, and the AVL result.*

```text
=== PART 1: Basic BST operations ===
[20, 30, 40, 50, 70]
3
True
3

=== PART 2: Same values, different insertion order ===
Tree A height: 4
Tree B height: 12
Tree A in-order: [10, 20, 25, 30, 35, 40, 45, 50, 60, 65, 70, 80]
Tree B in-order: [10, 20, 25, 30, 35, 40, 45, 50, 60, 65, 70, 80]
Tree A search comparisons for largest value: 3
Tree B search comparisons for largest value: 12

=== PART 3: AVL rotations fix the shape ===
AVL tree height after sorted insertion: 4
AVL in-order: [10, 20, 25, 30, 35, 40, 45, 50, 60, 65, 70, 80]

=== REFLECTION ===
See comments above for the reflection table.
user@e2b:~$ cd /home/user && python3 main.py
user@e2b:~$ cd /home/user && python3 main.py
/home/user/main.py:156: SyntaxWarning: invalid escape sequence '\ '
  /    \                    /
/home/user/main.py:173: SyntaxWarning: invalid escape sequence '\ '
  \               /    \
=== PART 1: Basic BST operations ===
[20, 30, 40, 50, 70]
3
True
3

=== PART 2: Same values, different insertion order ===
Tree A height: 4
Tree B height: 12
Tree A in-order: [10, 20, 25, 30, 35, 40, 45, 50, 60, 65, 70, 80]
Tree B in-order: [10, 20, 25, 30, 35, 40, 45, 50, 60, 65, 70, 80]
Tree A search comparisons for largest value: 3
Tree B search comparisons for largest value: 12

=== PART 3: AVL rotations fix the shape ===
AVL tree height after sorted insertion: 4
AVL in-order: [10, 20, 25, 30, 35, 40, 45, 50, 60, 65, 70, 80]

=== REFLECTION ===
See comments above for the reflection table.

```

## Reflection Questions

1. **Explain a binary search tree to someone who has never programmed.**
   - *A "guess higher / guess lower" game works. Say what a node corresponds to.*
   - A binary search tree is like a guessing game where you try to find a number by asking whether it is higher or lower than another number. Each node represents a value, and it can have up to two children. If the number we are looking for is smaller than the current node, we go left. If it is larger, we go right. This makes it easier to find values because we do not have to check every number one by one when the tree is balanced.

2. **A tree built from sorted input performs no better than a plain list. Explain why, using your own two trees.**
   - In my experiment, Tree A was built using mixed-order input and had a height of 4. Searching for the largest value, 80, took only 3 comparisons. However, Tree B was built using sorted input and had a height of 12. Every new value was larger than the previous one, so the tree only grew to the right and became like a linked list. Searching for 80 required 12 comparisons. This shows that a regular BST can become inefficient when its values are inserted in sorted order.

3. **Chapter 8 says balanced trees are used for database indexes. Based on what you built, why is a tree a good fit for that job?**
   - Balanced trees are useful for database indexes because they allow searching and inserting data efficiently. My AVL tree maintained a height of 4 even when I inserted the values in sorted order. Unlike a sorted array, a balanced tree does not require shifting many elements when inserting a new value. Unlike a linked list, it does not require checking every element to find a value. This makes balanced trees a good choice for databases that need to search and update large amounts of data.
