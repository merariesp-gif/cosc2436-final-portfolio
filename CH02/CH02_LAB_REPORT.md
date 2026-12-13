# Lab Report — Chapter 2: Selection Sort

*Complete both sections and commit this file with your code.*

## Test Results

*Paste your sorted lists and your ranked artist output.*

``` # find_smallest output
3
0
0

# selection_sort output
[2, 3, 5, 6, 10]
[]
[1, 4, 4]
[9, 1, 5]

# rank_artists output
['Radiohead', 'Kishore Kumar', 'Wilco', 'Neutral Milk Hotel', 'Beck', 'The Strokes', 'The Black Keys']
```

## Reflection Questions

1. **Explain selection sort to someone who has never programmed.**
   - *Sorting a hand of cards, or picking players for a team, both work.*
   Imagine you are holding an unsorted hand of playing cards. You scan through your entire hand to find the lowest card, pull it out, and lay it down on the table to start a new pile. Then you look through the remaining cards, find the smallest one left, pull it out, and place it behind the first card in your table pile. You repeat this process —finding the smallest remaining card and moving it over - until your hand is empty and the table pile is completely sorted.

2. **Your list gets twice as long. Does selection sort do twice the work, or more?**
   - *Answer from what your code does — how many passes, and how much each pass looks at.*
   It does four times as much work (more than twice). Because selection sort is an O(n^2) algorithm, doubling the input size (2n) quadruples the required operations ((2n)^2 = 4n^2). When you double the list length, you double both the total number of passes you must make and the average length of the list you scan during each pass.

3. **Chapter 2 says arrays are used more often than linked lists in practice. Based on what you built, why would that be?**
    Arrays provide random access (O(1) time to look up or replace an element by index), which allows  lists to instantly access any element during iteration or swapping. In contrast, linked lists only support sequential access (O(n) time), meaning you would have to step through every node from the beginning just to reach index i. Additionally, arrays store elements in contiguous memory blocks, making memory reads faster in practice due to CPU caching.
