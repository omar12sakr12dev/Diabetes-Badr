"""Owner Role: 2 - Split and explore
Inputs: results/clean.csv
Outputs/Deliverables: train.csv, test.csv and exploration.png in results
"""
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split

df = pd.read_csv("results/clean.csv")
train, test = train_test_split(df, test_size=0.2, random_state=42,
                               stratify=df["Outcome"])
print("Train:", train.shape, "Test:", test.shape)
train.to_csv("results/train.csv", index=False)
test.to_csv("results/test.csv", index=False)

# Only explore training measurements.
print(train.describe())
print(train.groupby("Outcome")["Glucose"].mean())
plt.figure(figsize=(10, 4))
plt.subplot(1, 2, 1)
train["Outcome"].value_counts().sort_index().plot.bar(color=["teal", "coral"], rot=0)
plt.title("Training records by class")
plt.ylabel("Count")
plt.subplot(1, 2, 2)
for label in [0, 1]:
    glucose = train.loc[train["Outcome"] == label, "Glucose"].dropna()
    plt.hist(glucose, bins=range(0, 211, 10), alpha=0.6, label=str(label))
plt.title("Observed glucose by class")
plt.xlabel("Glucose")
plt.ylabel("Count")
plt.legend(title="Outcome")
plt.tight_layout()
plt.savefig("results/exploration.png")
plt.close()
