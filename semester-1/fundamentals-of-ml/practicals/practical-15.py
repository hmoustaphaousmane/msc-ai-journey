# Recommandation system using collaborative filtering
import pandas as pd

# 1. Create user-item rating matrix
ratings = {
    "Movie1": [5, 4, 0],
    "Movie2": [3, 0, 5],
    "Movie3": [4, 5, 4]
}

users = ["User1", "User2", "User3"]

df = pd.DataFrame(ratings, index=users)

# 3. Find nearest users
print("User rating marks")
print(df)

similarity = df.T.corr()

print("\nUser Similarity Matrix")
print(similarity)
