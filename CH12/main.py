"""
Lab: "You Are Your Neighbors" -- Classification, Regression, and KNN

This lab builds a hand-rolled K-Nearest-Neighbors pipeline in three parts:

  Part 1: Turn real things into numbers (features) and measure the
          straight-line distance between them.
  Part 2: Watch KNN break in two different ways -- a badly chosen k,
          and features measured on wildly different scales.
  Part 3: Reuse the exact same k_nearest() neighbors for two different
          endings -- classify() (majority vote) and predict_rating()
          (average) -- to see that classification and regression are
          one algorithm with two different endings.

Scope: no scikit-learn, no train/test split, no accuracy metrics.
Everything below is hardcoded and deterministic -- no randomness, no
file I/O -- so results can be checked exactly.
"""

import math

# ---------------------------------------------------------------------------
# PART 1: Features and distance
# ---------------------------------------------------------------------------

# The book's oranges-vs-grapefruit dataset.
# size = diameter in cm, redness = rating from 1 (very orange) to 10 (very red)
FRUITS = [
    {"size": 5, "redness": 2, "label": "orange"},
    {"size": 6, "redness": 3, "label": "orange"},
    {"size": 5, "redness": 1, "label": "orange"},
    {"size": 6, "redness": 4, "label": "orange"},
    {"size": 7, "redness": 3, "label": "orange"},
    {"size": 6, "redness": 2, "label": "orange"},
    {"size": 9, "redness": 6, "label": "grapefruit"},
    {"size": 10, "redness": 7, "label": "grapefruit"},
    {"size": 9, "redness": 8, "label": "grapefruit"},
    {"size": 11, "redness": 6, "label": "grapefruit"},
    {"size": 10, "redness": 9, "label": "grapefruit"},
    {"size": 9, "redness": 7, "label": "grapefruit"},
]

# A fruit of unknown type -- this is what we want to classify.
NEW_FRUIT = {"size": 7, "redness": 5}


def extract_features(item):
    """
    Turn a fruit dict into a plain list of numbers.
    """
    size = item["size"]
    redness = item["redness"]
    return [size, redness]


def euclidean_distance(a, b):
    """
    Compute the straight-line distance between two feature lists.
    """
    total = 0

    for i in range(len(a)):
        diff = a[i] - b[i]
        total += diff ** 2

    return math.sqrt(total)


def k_nearest(training_set, new_item, k):
    """
    Return the k training items closest to new_item.
    """
    # The key function calculates the distance from each training
    # item's features to the new item's features.
    sorted_by_distance = sorted(
        training_set,
        key=lambda item: euclidean_distance(
            item["features"],
            new_item["features"]
        )
    )

    return sorted_by_distance[:k]


# ---------------------------------------------------------------------------
# Core KNN endings, used in Parts 1, 2, and 3
# ---------------------------------------------------------------------------

def classify(neighbors):
    """
    Majority vote: return the most common label.
    """
    counts = {}

    for neighbor in neighbors:
        label = neighbor["label"]
        counts[label] = counts.get(label, 0) + 1

    best_label = None
    best_count = -1

    for label, count in counts.items():
        if count > best_count:
            best_count = count
            best_label = label

    return best_label


def predict_rating(neighbors):
    """
    Average the values of the nearest neighbors.
    """
    total = 0

    for neighbor in neighbors:
        total += neighbor["value"]

    return total / len(neighbors)


# ---------------------------------------------------------------------------
# PART 2: The two ways KNN goes wrong
# ---------------------------------------------------------------------------

# --- Failure A: the wrong k ------------------------------------------------

TRAINING_SET_A = [
    {"features": [1, 1], "label": "cat"},
    {"features": [1, 2], "label": "cat"},
    {"features": [2, 1], "label": "cat"},
    {"features": [1, 3], "label": "cat"},
    {"features": [3, 1], "label": "cat"},
    {"features": [2, 3], "label": "cat"},
    {"features": [3, 2], "label": "cat"},
    {"features": [2, 2], "label": "dog"},  # mislabeled outlier
    {"features": [8, 8], "label": "dog"},
    {"features": [9, 9], "label": "dog"},
    {"features": [8, 9], "label": "dog"},
    {"features": [9, 8], "label": "dog"},
    {"features": [10, 10], "label": "dog"},
    {"features": [8, 10], "label": "dog"},
    {"features": [10, 8], "label": "dog"},
]

TEST_POINT_A = {"features": [2, 2]}


# --- Failure B: unscaled features ------------------------------------------

RAW_DATASET_B = [
    {"features": [500, 5], "label": "premium"},
    {"features": [520, 4], "label": "premium"},
    {"features": [480, 5], "label": "premium"},
    {"features": [510, 4], "label": "premium"},
    {"features": [495, 5], "label": "premium"},
    {"features": [505, 4], "label": "premium"},
    {"features": [150, 1], "label": "standard"},
    {"features": [160, 2], "label": "standard"},
    {"features": [140, 1], "label": "standard"},
    {"features": [155, 2], "label": "standard"},
    {"features": [145, 1], "label": "standard"},
    {"features": [165, 2], "label": "standard"},
]

TEST_POINT_B = {"features": [300, 5]}


def normalize(dataset):
    """
    Rescale every feature to the 0-1 range using min-max scaling.
    """
    num_features = len(dataset[0]["features"])

    mins = []
    maxs = []

    # Find the minimum and maximum for each feature column.
    for i in range(num_features):
        column_values = [
            item["features"][i] for item in dataset
        ]
        mins.append(min(column_values))
        maxs.append(max(column_values))

    normalized = []

    # Create a new dataset with normalized feature values.
    for item in dataset:
        new_features = []

        for i in range(num_features):
            value = item["features"][i]
            min_val = mins[i]
            max_val = maxs[i]

            if max_val == min_val:
                scaled = 0.0
            else:
                scaled = (value - min_val) / (max_val - min_val)

            new_features.append(scaled)

        new_item = dict(item)
        new_item["features"] = new_features
        normalized.append(new_item)

    return normalized


# ---------------------------------------------------------------------------
# PART 3: Same neighbors, different question -- regression
# ---------------------------------------------------------------------------

USERS = [
    {"name": "Alice", "features": [5, 2, 1], "value": 5, "label": "likes"},
    {"name": "Bob", "features": [4, 3, 2], "value": 4, "label": "likes"},
    {"name": "Carol", "features": [5, 1, 1], "value": 5, "label": "likes"},
    {"name": "Dave", "features": [2, 4, 5], "value": 2, "label": "dislikes"},
    {"name": "Eve", "features": [1, 5, 4], "value": 1, "label": "dislikes"},
    {"name": "Frank", "features": [3, 3, 3], "value": 3, "label": "dislikes"},
    {"name": "Grace", "features": [5, 2, 2], "value": 4, "label": "likes"},
    {"name": "Heidi", "features": [2, 5, 5], "value": 2, "label": "dislikes"},
    {"name": "Ivan", "features": [4, 2, 1], "value": 5, "label": "likes"},
    {"name": "Judy", "features": [1, 4, 5], "value": 1, "label": "dislikes"},
]

TARGET_USER = {"name": "Sam", "features": [5, 2, 1]}


def recommend(user, users, k):
    """
    Predict how the user would rate the target movie.
    """
    # Find the k users closest to the target user.
    neighbors = k_nearest(users, user, k)

    # Predict the rating by averaging their values.
    predicted_rating = predict_rating(neighbors)

    return predicted_rating


# ---------------------------------------------------------------------------
# Main program
# ---------------------------------------------------------------------------

def main():

    # ----- Part 1: features and distance -----

    fruits_data = [
        {"features": extract_features(fruit), "label": fruit["label"]}
        for fruit in FRUITS
    ]

    new_fruit_item = {"features": extract_features(NEW_FRUIT)}

    fruit_neighbors = k_nearest(fruits_data, new_fruit_item, 3)
    print(fruit_neighbors)

    fruit_prediction = classify(fruit_neighbors)
    print(fruit_prediction)


    # ----- Part 2, Failure A: the wrong k -----

    for k in [1, 3, 15]:
        neighbors_a = k_nearest(TRAINING_SET_A, TEST_POINT_A, k)
        prediction_a = classify(neighbors_a)
        print(f"k={k} -> {prediction_a}")

    # At k=1, the mislabeled dog is the closest neighbor,
    # so it determines the prediction by itself.
    # At k=3, the two cats outvote the mislabeled dog.
    # At k=15, every point is included, and dogs are the majority.


    # ----- Part 2, Failure B: unscaled features -----

    raw_neighbors_b = k_nearest(RAW_DATASET_B, TEST_POINT_B, 3)
    raw_prediction_b = classify(raw_neighbors_b)
    print(raw_prediction_b)

    # Normalize the training set and test point together.
    combined_b = RAW_DATASET_B + [
        {"features": TEST_POINT_B["features"], "label": None}
    ]

    normalized_combined_b = normalize(combined_b)

    normalized_dataset_b = normalized_combined_b[:-1]
    normalized_test_point_b = {
        "features": normalized_combined_b[-1]["features"]
    }

    normalized_neighbors_b = k_nearest(
        normalized_dataset_b,
        normalized_test_point_b,
        3
    )

    normalized_prediction_b = classify(normalized_neighbors_b)
    print(normalized_prediction_b)

    # Weight in grams has much larger numerical values than quality.
    # In the raw data, weight dominates the distance calculation.
    # Normalization puts both features on a 0-1 scale, allowing
    # quality to contribute more fairly to the distance.


    # ----- Part 3: same neighbors, different question -----

    shared_neighbors = k_nearest(USERS, TARGET_USER, 3)

    # Both functions use the exact same neighbors.
    # Classification uses a majority vote.
    # Regression calculates the average of the neighbors' values.
    predicted_label = classify(shared_neighbors)
    predicted_rating = predict_rating(shared_neighbors)

    print(predicted_label)
    print(predicted_rating)

    recommended_rating = recommend(TARGET_USER, USERS, 3)
    print(recommended_rating)


if __name__ == "__main__":
    main()


# ---------------------------------------------------------------------------
# REFLECTION
# ---------------------------------------------------------------------------

# 1. Useful restaurant features include price, cuisine type,
#    distance, and average customer rating.
#
# 2. If one feature has the same value for every restaurant,
#    it cannot distinguish one restaurant from another.
#    It therefore contributes no useful information to the
#    distance calculation.
