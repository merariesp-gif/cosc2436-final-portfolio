# Lab Report — Chapter 7: Trees and Huffman Coding

*Complete both sections and commit this file with your code.*

## Test Results

*Paste your BFS and DFS orders, your encode/decode round trip, and your bit counts.*

```text
Part 1: Directory traversal
BFS order:
root
docs
media
web
notes.txt
todo.txt
draft.docx
photo.png
song.mp3
index.html
style.css
DFS order:
root
docs
notes.txt
todo.txt
draft.docx
media
photo.png
song.mp3
web
index.html
style.css
Part 2: DFS vs BFS shortest path counterexample
DFS found target node:
<__main__.TreeNode object at 0x7fcfc2c53cb0>
BFS found target node:
<__main__.TreeNode object at 0x7fcfc2b68640>
Part 3: Mini Huffman coding
Character frequencies:
{'h': 1, 'u': 3, 'f': 4, 'm': 2, 'a': 1, 'n': 3, ' ': 5, 'c': 2, 'o': 2, 'd': 2, 'i': 3, 'g': 1, 'b': 1, 'l': 1, 's': 3, 't': 1, 'r': 3, 'e': 5, 'q': 1}
Code table:
{'f': '000', 'c': '0010', 'l': '00110', 'b': '00111', ' ': '010', 'e': '011', 'u': '1000', 'r': '1001', 'n': '1010', 'i': '1011', 's': '1100', 'q': '11010', 'o': '11011', 'm': '11100', 'd': '11101', 'h': '111100', 'g': '111101', 'a': '111110', 't': '111111'}
Encoded bitstring:
11110010000000001110011111010100100010110111110110111010111101010001111000101100110111011100010111111100101101111000100001001110111110001000010010111101010000111010001010110111100
Decoded text:
huffman coding builds trees from frequencies
Round trip matches original:
True
Fixed-width bit count (8 times length of string):
352
Compressed bit count:
179
```

## Reflection Questions

1. **Explain the difference between BFS and DFS to someone who has never programmed.**
   - *Searching a building floor by floor, versus following one hallway to its end.*
   - Breadth-First Search (BFS) visits nodes level by level. It visits the starting node first, then all the nodes directly connected to it, and then moves to the next level. Depth-First Search (DFS) follows one branch as far as possible before returning and exploring another branch. In my directory tree, BFS visits all nodes at one level before moving to the next level, while DFS explores one branch as far as possible before returning to explore another branch.

2. **Why do frequent letters get shorter codes? Use your own code table.**
   - Huffman coding gives shorter codes to characters that appear more frequently because those characters are encoded more often. Using shorter codes for frequent characters helps reduce the total number of bits needed to represent the text. In my output, the space character appears five times and has a 3-bit code (010), while q appears once and has a 5-bit code (11010). This demonstrates how the coding scheme can use fewer bits for frequently occurring characters.

3. **Your decoder reads a stream of bits with no separators and still gets it right. Why is there never any ambiguity?**
   - Huffman decoding works without separators because its codes are prefix-free. This means that no character's code is the beginning of another character's code. The decoder reads the bits until it reaches a complete character code, outputs that character, and then starts reading the next code. My program successfully decoded the encoded bitstring back into huffman coding builds trees from frequencies, and the round-trip comparison returned True.
