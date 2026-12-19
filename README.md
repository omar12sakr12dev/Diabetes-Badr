# Diabetes classification | Badr University in Assiut

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/omar12sakr12dev/Diabetes-Badr/blob/main/Team.ipynb)

Open the notebook and select **Runtime → Run all**. The notebook downloads and checks the [public Pima CSV](https://raw.githubusercontent.com/plotly/datasets/master/diabetes.csv), runs the five stages in order, displays both plots and offers a ZIP of the results and printable report. No manual upload or Drive access is required. Use a CPU runtime.

**للتشغيل** افتح الزرار فوق واختار **Runtime → Run all**. النتائج والرسومات هتظهر تحت كل مرحلة. تقدر تنزّل التقرير والنتائج من آخر خلية.

## Project stages

| Stage | Python file | Responsibility |
|---|---|---|
| 1 | [Data cleaning](src/01_data_cleaning.py) | Inspect data quality and mark missing measurements |
| 2 | [Exploration](src/02_exploration.py) | Stratify the split and explore training data |
| 3 | [Preprocessing](src/03_preprocessing.py) | Estimate medians and scaling parameters from training rows |
| 4 | [Training](src/04_training.py) | Fit logistic regression and save predictions |
| 5 | [Evaluation](src/05_evaluation.py) | Measure test performance and update the HTML report |

The notebook includes the Python code for each stage so the whole analysis is visible in Colab. Keep the corresponding cell in sync if you edit a script.

## Run locally

Download the [CSV](https://raw.githubusercontent.com/plotly/datasets/master/diabetes.csv) to `data/raw/diabetes.csv`. Run `run.bat` on Windows with Python 3.12 installed, or use the following commands from the project root.

```bash
python -m pip install -r requirements.txt
python src/01_data_cleaning.py
python src/02_exploration.py
python src/03_preprocessing.py
python src/04_training.py
python src/05_evaluation.py
```

Open `Final_Report.html` after running. Keep it alongside the `results` folder so its chart loads. The CSV and generated files stay outside version control.

## Reference run

The model correctly classified 109 of 154 test records (70.78%). It detected 27 of 54 positive cases and produced 18 false positives. The majority baseline was 64.94%. This is an educational exercise on one split.