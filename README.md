
# Customer Churn Intelligence

## Project Overview
A machine learning application that predicts whether a telecom customer is likely to leave the company.

## Objectives
- Clean and analyze customer data.
- Explore customer churn patterns.
- Train a Logistic Regression model.
- Evaluate model performance.
- Deploy an interactive prediction application using Streamlit.

## Technologies
Python, Pandas, NumPy, Matplotlib, Seaborn, Scikit-learn, Streamlit.

## Model Evaluation
The model is evaluated using:
- Accuracy
- Precision
- Recall
- F1 Score
- ROC-AUC
  
## Important Findings

Missing target values: 0
Duplicate rows: 0
Dataset shape after cleaning: (7043, 21)

Use *Logistic Regression model*
1. Accuracy	0.735
2. Precision	0.501
3. Recall	0.802
4. F1 Score	0.617
5. ROC-AUC	0.840

## Run Locally
1. Install requirements:
   pip install -r requirements.txt
2. Train the model:
   python train_model.py
3. Launch the application:
   streamlit run app.py

## Output
An interactive customer churn prediction dashboard.
<img width="433" height="345" alt="image" src="https://github.com/user-attachments/assets/5a9bf576-29b5-4590-88f7-efc19edc561a" />


