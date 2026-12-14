# Lab Report — Chapter 12: K-Nearest Neighbors

*Complete both sections and commit this file with your code.*

## Test Results

*Paste your output — the k comparison, the before/after normalization results, and your recommendation.*

```text
[{'features': [6, 4], 'label': 'orange'}, {'features': [7, 3], 'label': 'orange'}, {'features': [6, 3], 'label': 'orange'}]
orange
k=1 -> dog
k=3 -> cat
k=15 -> dog
standard
premium
likes
4.666666666666667
4.666666666666667
```

## Reflection Questions

1. **Explain k-nearest neighbors to someone who has never programmed.**
   - *"You're similar to the people around you" is the whole idea.*
   - K-nearest neighbors is a way for a computer to make a prediction by looking at the most similar examples around it. For example, if someone wants to know whether a fruit is an orange or a grapefruit, the computer looks at nearby fruits with similar features, such as size and redness. It then uses those nearby examples to make its prediction. The basic idea is that things that are similar are likely to have something in common. 
2. **Two classmates pick k = 1 and k = 15 on the same data and get different answers. What is each one doing wrong, or right?**
  - The classmate using k = 1 is only looking at the single closest neighbor. This can make the prediction sensitive to an unusual or incorrectly labeled example. The classmate using k = 15 considers more neighbors, which can make the prediction more stable, but it can also include examples that are not very similar to the test point. Neither choice is automatically wrong. The best value of k depends on the dataset, and it is important to choose a value that balances these problems.

3. **Chapter 12 says Netflix-style recommendations work this way. Describe how someone's viewing history becomes the "features."**
   - example, the features could represent how often someone watches comedy, action, science fiction, or documentaries. Ratings, viewing frequency, and how much of a movie someone watches could also become features. The computer compares these numbers with other users to find people with similar viewing habits. It can then use those similar users' preferences to recommend movies or predict how someone might rate a movie. 
