# UPI Fraud Awareness & Behavioural Risk Analysis Using Machine Learning.

## 📌 Project Overview

The **UPI Fraud Awareness & Behavioural Risk Analysis Using Machine Learning** is a data science project designed to analyse user awareness, behavioural patterns, and self-reported experiences related to Unified Payments Interface (UPI) fraud.

The project uses survey responses collected through Google Forms to understand how users interact with UPI applications, identify suspicious payment activities, and follow digital payment safety practices.

It combines **Data Analysis, Statistical Analysis, Machine Learning, and Interactive Data Visualization** to generate meaningful insights and support fraud awareness.

The project also includes an interactive Streamlit dashboard to explore survey findings, behavioural risk patterns, machine learning model performance, and feature importance.

> **Note:** This is a survey-based research and analytics project. It does not detect live UPI transactions or verify actual financial fraud.

---

## 🎯 Project Objectives

- Analyse UPI usage patterns and user behaviour.
- Understand users' awareness of UPI fraud and digital payment safety.
- Study self-reported confirmed and suspected fraud experiences.
- Identify behavioural patterns associated with reported fraud experiences.
- Perform statistical analysis and exploratory data analysis (EDA).
- Build and evaluate machine learning classification models.
- Understand important features influencing model predictions.
- Develop an interactive dashboard using Streamlit.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Plotly | Interactive charts |
| Scikit-learn | Machine learning and preprocessing |
| Jupyter Notebook | Data analysis and experimentation |
| Streamlit | Interactive dashboard |
| Excel | Survey data storage and analysis |
| Joblib | Model saving and loading |

---

## 📂 Project Structure

```text
UPI_Fraud_Analytics/
│
├── data/
│   ├── raw/
│   │   └── upi_survey_responses.xlsx
│   │
│   └── processed/
│       ├── upi_survey_cleaned.xlsx
│       └── upi_model_features.xlsx
│
├── notebooks/
│   ├── 01_Data_Exploration.ipynb
│   ├── 02_Data_Preprocessing.ipynb
│   ├── 03_Statistical_Analysis.ipynb
│   ├── 04_Feature_Engineering.ipynb
│   ├── 05_Machine_Learning.ipynb
│   └── 06_Model_Explainability.ipynb
│
├── src/
│   ├── preprocessing.py
│   ├── analysis.py
│   ├── feature_engineering.py
│   └── model_training.py
│
├── models/
│
├── outputs/
│
├── dashboard/
│   └── app.py
│
├── requirements.txt
└── README.md
```

---

## 📊 Dataset Description

The dataset was collected through a self-designed Google Forms questionnaire.

| Dataset Information | Details |
|---|---|
| Data Source | Google Forms Survey |
| Total Responses | 100 |
| Original Features | 21 |
| Duplicate Records | 0 |
| Missing Cells | 30 |
| Data Format | Excel (.xlsx) |

### Important Survey Parameters

- Age group
- Occupation
- UPI usage duration
- UPI applications used
- UPI transaction frequency
- Usual transaction amount
- Self-reported fraud experience
- Suspicious payment requests and messages
- PIN and OTP awareness
- Suspicious link interaction
- Payment verification habits
- Confidence in identifying fake payment requests

### Target Variable

The target variable is based on the survey question:

**"In the past 12 months, have you experienced confirmed UPI-related fraud?"**

For supervised machine learning, only two clearly defined response categories were used:

| Target Value | Meaning | Records |
|---|---|---:|
| 0 | No confirmed fraud | 43 |
| 1 | Confirmed fraud reported | 31 |
| | **Total modelling records** | **74** |

The remaining 26 responses, including suspected fraud, prefer-not-to-say, and missing responses, were excluded from this binary classification task. They were not treated as confirmed negative cases.

---

## ⚙️ Project Workflow

### 1. Data Exploration
- Loaded the original survey dataset.
- Examined rows, columns, and data types.
- Analysed missing values and duplicate records.
- Studied survey response distributions.
- Created exploratory visualizations.

### 2. Data Preprocessing
- Standardized inconsistent occupation labels.
- Checked missing values.
- Verified duplicate records.
- Preserved unanswered responses as missing.
- Saved the cleaned dataset.

### 3. Statistical Analysis
- Analysed age and occupation distributions.
- Studied UPI usage frequency.
- Examined fraud experience responses.
- Analysed PIN and OTP awareness.
- Compared occupation and self-reported fraud experience.
- Studied suspicious communication patterns.

### 4. Feature Engineering
- Selected relevant survey-based predictor variables.
- Created a binary target variable.
- Excluded incident-related questions Q9, Q10, and Q11 from model predictors to reduce target leakage.
- Handled missing values using imputation.
- Encoded categorical features using One-Hot Encoding.

### 5. Machine Learning
Three classification algorithms were evaluated:

- Logistic Regression
- Decision Tree Classifier
- Random Forest Classifier

The dataset was divided using stratified train-test splitting, followed by five-fold cross-validation.

### 6. Model Explainability
- Examined feature importance.
- Used permutation importance to understand how predictor variables influence model performance.
- Compared the contribution of behavioural and demographic variables.

### 7. Interactive Dashboard
Developed a Streamlit dashboard containing:

- Overview
- Survey Analysis
- Fraud Awareness
- Behavioural Risk
- Machine Learning
- Model Explainability
- Survey-Based Prediction

---

## 🤖 Machine Learning Results

### Five-Fold Cross-Validation Results

| Model | Accuracy | Precision | Recall | F1-Score | ROC-AUC |
|---|---:|---:|---:|---:|---:|
| Logistic Regression | 0.704 | 0.627 | 0.638 | 0.621 | 0.746 |
| Decision Tree | 0.633 | 0.534 | 0.567 | 0.541 | 0.677 |
| Random Forest | 0.650 | 0.593 | 0.605 | 0.585 | 0.772 |

### Key Observations

- Logistic Regression achieved the highest mean accuracy, precision, recall, and F1-score in the five-fold evaluation.
- Random Forest achieved the highest mean ROC-AUC score.
- Model performance should be interpreted cautiously because the modelling dataset contains only 74 records.
- These results indicate patterns in this survey sample and do not establish reliable real-world UPI fraud detection capability.

---

## 📈 Key Findings

- The survey collected responses from 100 participants.
- 31 respondents reported confirmed UPI-related fraud experiences.
- 14 respondents suspected fraud but did not have confirmation.
- 72 respondents reported complete awareness that UPI PINs and OTPs should never be shared.
- Suspicious payment requests and collect requests were among the reported incident types.
- Age group, UPI usage frequency, suspicious communications, and occupation appeared among the higher-ranked features in the permutation importance analysis.

These findings describe the collected survey sample and should not be generalized to the entire UPI user population.

---

## 🚀 How to Run the Project

### Step 2: Open the Project

Open the project folder in Visual Studio Code.

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Run the Streamlit Dashboard

```bash
streamlit run dashboard/app.py
```

### Step 5: Open the Dashboard

Open the local URL displayed in your terminal, usually:

```text
http://localhost:8501
```

---

## 🔮 Future Scope

- Collect a larger and more diverse survey dataset.
- Improve model reliability using additional validated observations.
- Explore advanced classification algorithms.
- Develop a more comprehensive behavioural risk scoring framework.
- Add multilingual UPI fraud awareness resources.
- Include educational examples of common UPI scams.
- Improve dashboard filtering and reporting features.
- Explore integration with verified, privacy-preserving transaction datasets, subject to appropriate authorization.

---

## ⚠️ Limitations

- The project is based on self-reported survey responses.
- The dataset contains only 100 responses.
- The machine learning dataset contains 74 records after selecting the two confirmed target categories.
- Survey responses may contain recall errors or subjective interpretations.
- The models are experimental and are not suitable for financial decisions or live fraud prevention.
- The findings represent the survey participants and not all UPI users.

---

## 👨‍💻 Project Information

**Project Title:** UPI Fraud Awareness & Behavioural Risk Analytics System

**Domain:** Data Science, Machine Learning and Financial Analytics

**Project Type:** Academic Data Science Project

**Tools:** Python, Pandas, NumPy, Scikit-learn, Plotly, Streamlit and Jupyter Notebook

---

## 📜 Conclusion

The project demonstrates how data science and machine learning techniques can be applied to understand UPI fraud awareness and user behaviour.

Through survey analysis, statistical methods, classification models, and interactive visualizations, the system provides insights into digital payment habits and self-reported fraud experiences.

The project highlights the importance of digital payment awareness, safe UPI practices, and responsible use of machine learning in financial analytics.
