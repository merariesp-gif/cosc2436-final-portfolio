# Lab Report — Chapter 10: Greedy Algorithms

*Complete both sections and commit this file with your code.*

## Test Results

*Paste your scheduling result, both knapsack answers side by side, your set cover, and your subset counts.*

```text
Part 1: Scheduled classes
[('Art', 9.0, 10.0), ('Math', 10.0, 11.0), ('Music', 11.0, 12.0)]
Part 2: Greedy knapsack choice
[('stereo', 3000, 4)]
Part 2: Greedy knapsack value
3000
Part 2: Brute-force knapsack choice
[('laptop', 2000, 3), ('guitar', 1500, 1)]
Part 2: Brute-force knapsack value
3500
Part 2: Gap between brute force and greedy
500
Part 3: Stations chosen, in order
['kone', 'ktwo', 'kthree', 'kfive']
Part 3: Exact solver combinations to check for 5 stations
32
Part 3: Exact solver combinations to check for 20 stations
1048576
Part 3: Exact solver combinations to check for 100 stations
1267650600228229401496703205376
Reflection
Huffman tree construction is a greedy algorithm that works really well because it combines the two lowest-frequency nodes each time to create an optimal prefix code. It's an example of a greedy algorithm that actually finds the best solution, not just an approximation.
```

## Reflection Questions

1. **Explain the greedy strategy to someone who has never programmed.**
   - *Packing a suitcase, or filling a schedule, both work.*
   -   A greedy strategy is when you make the best choice you can at the moment without worrying too much about what might happen later. For example, if you are packing a suitcase, you might start by choosing the biggest or most useful items first. You keep making the best choice available until you run out of space. Sometimes this works perfectly, but other times a different combination of choices could have worked better.


2. **Greedy was perfect for scheduling and wrong for the knapsack. What changed about the problem?**
   - The scheduling problem worked well with greedy because choosing the class that ended earliest left more time for other classes. This helped us fit in the most classes without overlaps. The knapsack problem was different because choosing the item with the highest value first did not always give us the best total value. The stereo was worth 3,000, but the laptop and guitar together were worth 3,500. This shows that a choice that looks best right away is not always the best overall choice.
 
3. **You already wrote a greedy algorithm in an earlier lab — building the Huffman tree in Chapter 7 repeatedly merges the two lowest-frequency nodes. Is that one exactly optimal, or an approximation?**
   - Huffman tree construction is actually optimal, not just an approximation. It keeps combining the two nodes with the lowest frequencies until the tree is complete. Even though it uses a greedy strategy, it produces an optimal prefix code. So it is an example of a greedy algorithm that really does find the best solution.
   
 
