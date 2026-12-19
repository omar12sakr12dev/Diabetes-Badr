"""Owner Role: 5 - Evaluation
Inputs: y_test.csv and predictions.csv
Outputs/Deliverables: evaluation.txt and confusion.png in results
"""
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

actual = pd.read_csv("results/y_test.csv")["Outcome"]
predicted = pd.read_csv("results/predictions.csv")["Prediction"]
accuracy = accuracy_score(actual, predicted)
matrix = confusion_matrix(actual, predicted, labels=[0, 1])
report = classification_report(actual, predicted, zero_division=0)
summary = f"Accuracy = {accuracy:.2%}\n{report}\n"
summary += f"Correct predictions = {sum(actual == predicted)} of {len(actual)}. "
summary += f"Missed positives = {matrix[1, 0]}. False positives = {matrix[0, 1]}."
print(summary)
with open("results/evaluation.txt", "w") as file:
    file.write(summary)

plt.figure(figsize=(5, 4))
plt.imshow(matrix, cmap="Blues")
for i in range(2):
    for j in range(2):
        color = "white" if matrix[i, j] > matrix.max()/2 else "black"
        plt.text(j, i, matrix[i, j], ha="center", va="center", color=color)
plt.xticks([0, 1])
plt.yticks([0, 1])
plt.xlabel("Predicted")
plt.ylabel("Actual")
plt.title("Test confusion matrix")
plt.tight_layout()
plt.savefig("results/confusion.png")
plt.close()

# Update the printable report when running the local project.
try:
    with open("Final_Report.html", encoding="utf-8") as page:
        html = page.read()
    baseline = actual.value_counts().max() / len(actual)
    evaluation = f'<pre>{summary}</pre><img src="results/confusion.png" alt="Test confusion matrix">'
    note = (f"Accuracy was {accuracy:.2%} compared with {baseline:.2%} for the test majority. "
            f"The model detected {matrix[1,1]} of {sum(actual == 1)} positive records.")
    html = html.split("<!--START-->")[0] + "<!--START-->" + evaluation + "<!--END-->" + html.split("<!--END-->")[1]
    html = html.split("<!--NOTE-->")[0] + "<!--NOTE-->" + note + "<!--STOP-->" + html.split("<!--STOP-->")[1]
    with open("Final_Report.html", "w", encoding="utf-8") as page:
        page.write(html)
except FileNotFoundError:
    print("HTML template unavailable. See results/evaluation.txt.")
