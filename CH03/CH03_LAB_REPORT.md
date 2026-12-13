# Lab Report — Chapter 3: Recursion

*Complete both sections and commit this file with your code.*

## Test Results

*Paste your output, including part of the call-stack trace.*

```text
----- Task 1: find_file -----
-> entering: /root
  -> entering: /root/readme.txt
  <- exiting: /root/readme.txt
  -> entering: /root/photo.jpg
  <- exiting: /root/photo.jpg
  -> entering: /root/documents
    -> entering: /root/documents/resume.docx
    <- exiting: /root/documents/resume.docx
    -> entering: /root/documents/cover_letter.docx
    <- exiting: /root/documents/cover_letter.docx
    -> entering: /root/documents/taxes
      -> entering: /root/documents/taxes/2022.pdf
      <- exiting: /root/documents/taxes/2022.pdf
      -> entering: /root/documents/taxes/2023.pdf
      <- exiting: /root/documents/taxes/2023.pdf
    <- exiting: /root/documents/taxes
  <- exiting: /root/documents
<- exiting: /root
/root/documents/taxes/2023.pdf
-> entering: /root
  -> entering: /root/readme.txt
  <- exiting: /root/readme.txt
  -> entering: /root/photo.jpg
  <- exiting: /root/photo.jpg
  -> entering: /root/documents
    -> entering: /root/documents/resume.docx
    <- exiting: /root/documents/resume.docx
    -> entering: /root/documents/cover_letter.docx
    <- exiting: /root/documents/cover_letter.docx
    -> entering: /root/documents/taxes
      -> entering: /root/documents/taxes/2022.pdf
      <- exiting: /root/documents/taxes/2022.pdf
      -> entering: /root/documents/taxes/2023.pdf
      <- exiting: /root/documents/taxes/2023.pdf
    <- exiting: /root/documents/taxes
  <- exiting: /root/documents
  -> entering: /root/music
    -> entering: /root/music/song1.mp3
    <- exiting: /root/music/song1.mp3
    -> entering: /root/music/song2.mp3
    <- exiting: /root/music/song2.mp3
    -> entering: /root/music/playlists
      -> entering: /root/music/playlists/workout.m3u
      <- exiting: /root/music/playlists/workout.m3u
    <- exiting: /root/music/playlists
  <- exiting: /root/music
  -> entering: /root/empty_folder
  <- exiting: /root/empty_folder
<- exiting: /root
None
----- Task 2: count_files -----
9
----- Task 3: total_size -----
374
----- Task 4 (bonus): print_tree_with_depth -----
root
  readme.txt
  photo.jpg
  documents
    resume.docx
    cover_letter.docx
    taxes
      2022.pdf
      2023.pdf
  music
    song1.mp3
    song2.mp3
    playlists
      workout.m3u
  empty_folder
```

## Reflection Questions

1. **Explain recursion to someone who has never programmed.**
   - *The book uses a box containing boxes. Say what the base case corresponds to.*
   -   Recursion is when a function solves a problem by calling itself on a smaller part of the same problem. The function keeps doing this until it reaches a base case, which tells it to stop. The book's example of a box containing more boxes is similar to a folder containing more folders. The base case would be reaching a box that does not contain any more boxes, or in this lab, reaching a file that has nothing inside it. At that point, the recursion stops and the function returns its result back up through the previous calls.
   

2. **An empty folder is a legitimate base case, not an error. Why does treating it as an error break the program?**
   - An empty folder is still a valid part of the file system, and it simply has zero items to search or count. For example, count_files() naturally returns 0 because its loop has nothing to process. If the program treated an empty folder as an error, it could stop the recursive search incorrectly or cause an exception instead of returning a valid result. The parent folder would then not be able to finish its calculation correctly.

3. **A folder nested 10,000 levels deep would crash your code. Why?**
  -Each recursive call creates another stack frame in memory. A very deeply nested folder structure would require thousands of recursive calls at the same time. Python has a recursion-depth limit to prevent the call stack from growing indefinitely, so a structure with 10,000 levels would normally exceed that limit and produce a Recursion Error. The problem is that the program runs out of allowed recursive stack depth before it can finish.
