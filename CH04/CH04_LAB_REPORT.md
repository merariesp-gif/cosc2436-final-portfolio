# Lab Report — Chapter 4: Quicksort

*Complete both sections and commit this file with your code.*

## Test Results

*Paste your benchmark table — all six rows, including any `RecursionError`.*

```text
Part 1: Divide & Conquer warm-ups
recursive_sum: 52
recursive_count: 12
recursive_max: 10
binary_search_recursive (target=8): 9
binary_search_recursive (target=99): -1

Part 2: Quicksort
first pivot: [-3, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
random pivot: [-3, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
middle pivot: [-3, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

Part 3: Benchmark
shape             strategy    result            
------------------------------------------------
unsorted          first       0.001237 s        
unsorted          random      0.001260 s        
sorted            first       RecursionError    
sorted            random      0.001148 s        
reverse sorted    first       RecursionError    
reverse sorted    random      0.001176 s  
```

## Reflection Questions

1. **Explain quicksort to someone who has never programmed.**
   - *Splitting a pile of papers by last name works. Say what the pivot corresponds to.*
    - Imagine you have a giant unsorted stack of papers with last names on them. Instead of comparing every single paper one by one, you just grab one paper at random out of the pile — that paper is your pivot.

      Next, you make two quick piles: everyone whose last name comes before your pivot goes on the left, and everyone after goes on the right. You keep doing that exact same grab-and-split trick on the smaller piles until every pile only has one paper left. Line them all up in order, and the whole stack is sorted without you having to manually check every single sheet against every other sheet.

2. **A random pivot usually avoids the worst case. Why does randomness help here?**
   - Quicksort gets super slow when you accidentally pick the worst pivot possible every single time — like picking the very first item on a list that is already sorted. That leaves you with one empty pile and another pile that barely shrunk by one item, making Python stack up recursive calls until it crashes with a RecursionError.

     Picking a random pivot breaks that pattern. You might not pick the exact middle item every single time, but statistically, it is almost impossible to pick the absolute worst item over and over. Randomness keeps the split balanced enough so the algorithm runs fast and stays well within memory limits.

3. **Where does sorting show up in software you actually use?**
   - Sorting is everywhere behind the scenes. Whenever you sort an Amazon search by "Price: Low to High," order a Spotify playlist by track title, or view your phone's photo library by "Date Taken," a sorting algorithm is doing the heavy lifting. Even basic apps like Windows File Explorer or macOS Finder rely on it every time you organize files by size or date modified.
