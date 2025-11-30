# Intrusion Detection System (IDS) using Machine Learning

## 🔍 Overview
This project implements a basic Intrusion Detection System (IDS) using machine learning.  
It uses an IDS dataset (NSL-KDD) to classify network connections as **normal** or **attack**.

---

## 🛠 Tools & Technologies
- Python 3
- NumPy
- Pandas
- Scikit-Learn
- Jupyter Notebook
- Joblib

---

## ⚙️ Approach

1. **Data Loading**
   - Loaded the NSL-KDD dataset from CSV.

2. **Preprocessing**
   - Encoded the label column (normal/attack) into numeric values.
   - Split the data into training and test sets.
   - Standardized features using `StandardScaler`.

3. **Model Training**
   - Trained a `RandomForestClassifier` on the scaled features.

4. **Evaluation**
   - Evaluated the model using accuracy, confusion matrix, and classification report.
   - Captured the results in `images/ids_results.png`.

5. **Prediction Script**
   - Created `scripts/test_ids.py` which loads the trained model and predicts on sample traffic rows.
   - Example output screenshot is stored in `images/ids_prediction.png`.

---

## 📂 Project Structure

```text
IDS-ML/
 ├── dataset/
 │    └── nsl_kdd.csv
 ├── notebooks/
 │    └── ids_training.ipynb
 ├── models/
 │    ├── ids_model.pkl
 │    ├── scaler.pkl
 │    └── label_encoder.pkl
 ├── scripts/
 │    └── test_ids.py
 ├── images/
 │    ├── ids_results.png
 │    └── ids_prediction.png
 └── README.md
How to Run
	1.	Create and activate virtual environment:python3 -m venv venv
source venv/bin/activate
pip install numpy pandas scikit-learn matplotlib jupyter joblib

Open training notebook:jupyter notebook
# Then run all cells in notebooks/ids_training.ipynb

	3.	Test predictions:python scripts/test_ids.py

