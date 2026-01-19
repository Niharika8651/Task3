import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load Netflix dataset
df = pd.read_csv("netflix_dataset.csv")

# -----------------------------
# Basic Data Understanding
# -----------------------------
print("First 5 rows:")
print(df.head())

print("\nDataset Info:")
print(df.info())

# -----------------------------
# Count Plot - Movies vs TV Shows
# -----------------------------
sns.countplot(x="type", data=df)
plt.title("Movies vs TV Shows on Netflix")
plt.show()

# -----------------------------
# Count Plot - Ratings
# -----------------------------
sns.countplot(x="rating", data=df)
plt.title("Content Rating Distribution")
plt.show()

# -----------------------------
# Release Year Distribution
# -----------------------------
plt.hist(df["release_year"], bins=5)
plt.title("Distribution of Release Year")
plt.xlabel("Year")
plt.ylabel("Count")
plt.show()

# -----------------------------
# Country-wise Content Count
# -----------------------------
sns.countplot(y="country", data=df)
plt.title("Content Distribution by Country")
plt.show()
