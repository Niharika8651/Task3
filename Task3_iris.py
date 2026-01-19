import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load Iris dataset
df = pd.read_csv("iris_dataset.csv")

# -----------------------------
# Basic Data Understanding
# -----------------------------
print("First 5 rows:")
print(df.head())

print("\nDataset Info:")
print(df.info())

print("\nStatistical Summary:")
print(df.describe())

# -----------------------------
# Histogram (Numerical Features)
# -----------------------------
df.drop("species", axis=1).hist(figsize=(10, 6))
plt.suptitle("Distribution of Iris Numerical Features")
plt.show()

# -----------------------------
# Count Plot (Categorical Feature)
# -----------------------------
sns.countplot(x="species", data=df)
plt.title("Count of Each Iris Species")
plt.show()

# -----------------------------
# Box Plot (Outlier Detection)
# -----------------------------
sns.boxplot(data=df.drop("species", axis=1))
plt.title("Box Plot for Outlier Detection (Iris Dataset)")
plt.show()

# -----------------------------
# Correlation Heatmap
# -----------------------------
plt.figure(figsize=(8, 6))
sns.heatmap(df.drop("species", axis=1).corr(), annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap (Iris Dataset)")
plt.show()
