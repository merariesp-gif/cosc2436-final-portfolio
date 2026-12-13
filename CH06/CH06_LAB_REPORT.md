# Lab Report — Chapter 6: Breadth-First Search

*Complete both sections and commit this file with your code.*

## Test Results

*Paste your output for all three searches — reachable, distance, and full path.*

```
True
True
2
['you', 'claire', 'thom', 'diego']
True
['create_repo_template', 'write_starter_code', 'write_tests', 'create_classroom_assignment', 'invite_students', 'grade_submissions']

```

## Reflection Questions

1. **Explain breadth-first search to someone who has never programmed.**
   - *Asking your friends, then their friends, is exactly it. Say what the queue corresponds to.*
       - Breadth-first search is a way to search through a network by checking the closest connections first before moving farther away. For example, if I am looking for someone who knows Python, I first check my direct contacts, then their contacts, and continue until I find someone with that skill. The queue stores the people waiting to be checked. It works like a line: the person who enters first is the person who gets checked first. This helps the search explore the network level by level and find the shortest path.
2. **Two people in your network each know the other. Walk through what happens without the `searched` set.**
      - If two people know each other, the search can keep adding the same people to the queue repeatedly. For example, if Alice is connected to Peggy and Peggy is connected back to Alice, the search can go from Alice to Peggy and then back to Alice again. Without the searched set, the program might never stop because it keeps revisiting the same people. The searched set solves this problem by remembering which people have already been checked, preventing unnecessary repeated searches and infinite loops.
3. **Where does this show up in real software?**
   - *"People you may know," shortest routes, network hops — pick one and say how it maps.*
      - Breadth-first search can be used in social media features such as "People you may know." A program can represent users as a network and their friendships as connections. It can start with my friends, then look at my friends' friends to find people I might know. By exploring the network one level at a time, the program can identify people who are connected to me through a small number of other users.
