# Lab Report — Chapter 1: Binary Search

*Complete both sections and commit this file with your code.*

## Test Results

*9 10 9 2 128 7 8 256 8 9 1024 10 11 2048 11 12 10 10 100 100 7 1000 1000 10 10000 10000 14 100000 100000 17 1000000 1000000 20 10 11*

The results show how linear search vs binary search grows as the list gets larger. Linear search increases with the size of the list, while binary search increases very slowly. For example, when the list reaches 1,000,000 elements, linear search takes 1,000,000 comparisons, while binary search takes only 20 comparisons. The growth chart shows the linear-search curve increasing much faster than the binary-search curve, that's the difference between O(n) and O(log n) growth.


## Reflection Questions

1. **Explain binary search to someone who has never programmed.**
   - *Imagine looking for a person's name in a phone book. ans nstead of starting at the first page and checking every name one by one, you open the phone book near the middle. If the name you want comes alphabetically before the names you see, you ignore the second half of the phone book. If it comes after them, you ignore the first half. Then you repeat the same process with the remaining half until you find the name.*

      *In binary search, the phone book is in a sorted list, the name we are looking for is the item, and opening to the middle is checking the middle element. Each guess eliminates about half of the remaining possibilities.*

2. **Doubling the list adds only one step to binary search. Why does that happen?**
   - *Each time binary search makes a guess, it deletes half of the remaining elements. When the list is doubled, binary search does not have to check every new element anymore. It only needs to keep deleting in half to reduce the larger search area back down to the previous size. That is why going from 1024 elements to 2048 elements adds only one comparison in the experiment.*

3. **Where does binary search show up in real software?**

* Binary-search ideas can be used whenever software needs to find something in data that is already sorted. Examples include searching sorted lists, looking up entries in ordered data, and efficiently locating a value or position in a large collection. The important requirement is that the data must be ordered so that one half can be eliminated after each comparison.*
