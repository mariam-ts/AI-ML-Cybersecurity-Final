# Task 3 – Spam vs Non-Spam Email Classifier

## 1. Overview
This project implements a machine learning model that classifies emails into **spam** and **not_spam**.  
It demonstrates how natural language processing (NLP) and machine learning can be used in cybersecurity
to protect users from phishing and malicious messages.

The solution uses:
- TF-IDF for text vectorization  
- Logistic Regression for classification  
- A confusion matrix for visualization  

---

## 2. Folder Contents

This folder contains:
- `data.csv` – dataset of labeled email messages  
- `spam_classifier.py` – the Python script that trains and evaluates the model  
- `README.md` – this documentation  

---

## 3. Dataset Description

The dataset contains two columns:
- `text` → the content of the email  
- `label` → either `spam` or `not_spam`  

Example:

"Your account is compromised, reset your password now", spam
"Are we still meeting tomorrow?", not_spam"

In real cybersecurity systems, this dataset would be much larger and continuously updated to detect new attack patterns.

---

## 4. How to Run the Project

### Step 1: Install Requirements

```bash
pip install pandas scikit-learn matplotlib seaborn
```
### Step 2: Run the Classifier
python spam_classifier.py


The program will:

Load and preprocess the dataset

Train a machine learning model

Evaluate the model

Display performance results and a confusion matrix

## 5. Output and Evaluation

The output includes:

A classification report containing:

Precision

Recall

F1-score

A confusion matrix visualization

In cybersecurity, false negatives (missed spam) are more dangerous than false positives.

## 6. Cybersecurity Use Case

This model can be integrated into:

Enterprise email security systems

SOC monitoring pipelines

Anti-phishing engines

It represents a realistic example of applying AI to strengthen cybersecurity defenses.

## 7. Future Work

Possible future improvements:

- Use a larger real-world dataset

- Try more advanced models (e.g., SVM or Transformer-based models)

- Add hyperparameter tuning

- Integrate real-time email stream processing
