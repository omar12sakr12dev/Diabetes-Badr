"""Owner Role: 3 - Preprocessing
Inputs: train.csv and test.csv in results
Outputs/Deliverables: X_train.csv, X_test.csv, y_train.csv, y_test.csv
"""
import pandas as pd
from sklearn.preprocessing import StandardScaler

train = pd.read_csv("results/train.csv")
test = pd.read_csv("results/test.csv")
X_train = train.drop(columns="Outcome")
X_test = test.drop(columns="Outcome")

# Learn both the medians and scaling parameters on training data only.
medians = X_train.median()
print("Training medians:", medians)
X_train = X_train.fillna(medians)
X_test = X_test.fillna(medians)
scaler = StandardScaler()
train_scaled = scaler.fit_transform(X_train)
test_scaled = scaler.transform(X_test)

pd.DataFrame(train_scaled, columns=X_train.columns).to_csv("results/X_train.csv", index=False)
pd.DataFrame(test_scaled, columns=X_test.columns).to_csv("results/X_test.csv", index=False)
train["Outcome"].to_csv("results/y_train.csv", index=False)
test["Outcome"].to_csv("results/y_test.csv", index=False)
