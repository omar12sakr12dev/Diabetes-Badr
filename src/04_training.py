"""Owner Role: 4 - Logistic regression
Inputs: X_train.csv, y_train.csv and unlabeled X_test.csv
Outputs/Deliverables: predictions.csv and coefficients.csv in results
"""
import pandas as pd
from sklearn.linear_model import LogisticRegression

X_train = pd.read_csv("results/X_train.csv")
y_train = pd.read_csv("results/y_train.csv")["Outcome"]
X_test = pd.read_csv("results/X_test.csv")

model = LogisticRegression(max_iter=1000, random_state=42)
model.fit(X_train, y_train)
predictions = model.predict(X_test)
pd.DataFrame({"Prediction": predictions}).to_csv("results/predictions.csv", index=False)

weights = pd.DataFrame({"Feature": X_train.columns, "Weight": model.coef_[0]})
print(weights)
print("Intercept:", model.intercept_[0])
weights.to_csv("results/coefficients.csv", index=False)
