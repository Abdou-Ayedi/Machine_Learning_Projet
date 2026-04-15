# 🎯 Customer Churn Prediction Dashboard with PCA-based Machine Learning

## 📌 Project Overview

This project implements a complete Machine Learning powered **Customer Churn Prediction System** integrated with a real‑time interactive dashboard.

The objective is to predict the probability of customer churn using behavioural purchase patterns and visualize operational risk insights for decision support.

Unlike static ML models, this system dynamically logs prediction outcomes and updates business KPIs and churn analytics in real time.

---

## 🚀 Features

✅ Customer churn prediction using ML  
✅ PCA‑based dimensionality reduction  
✅ Real‑time dashboard interaction  
✅ Risk segmentation (Low / Medium / High)  
✅ Dynamic KPI updates  
✅ Churn distribution by region  
✅ Satisfaction score analysis  
✅ Lifecycle churn analysis  
✅ Prediction history storage  
✅ Business‑oriented decision support  

---

## 🧠 Machine Learning Pipeline

The predictive model uses the following preprocessing and modeling pipeline:
Raw Customer Input
↓
OneHotEncoder
↓
StandardScaler
↓
PCA (10 components)
↓
Logistic Regression
↓
Churn Probability Estimation

📁 Prediction History Logging
    Each dashboard prediction is stored in:
    data/predictions_history.csv

    Example entry:
    Age,Frequency,MonetaryTotal,SupportTicketsCount,
    SatisfactionScore,Region,SpendingCategory,
    CustomerType,ChurnProbability

    This historical dataset enables dynamic:

    KPI calculation
    Regional churn analytics
    Satisfaction distributions
    Lifecycle churn analysis
    Customer segmentation


📊 Dashboard Analytics
    Real‑time business intelligence visualizations include:

    Loyal vs Churned Customer Ratio
    Churn by Region
    Satisfaction Score Distribution
    Customer Lifecycle vs Churn Risk
    Risk‑Based Customer Segmentation

    All visual outputs update dynamically upon new predictions.



## ⚙️ Setup Instructions
1️⃣ Install Dependencies

```bash
pip install -r requirements.txt
npm install
```

2️⃣ Run Backend

```bash
python app.py
```
Flask API runs at:
http://127.0.0.1:5000

3️⃣ Run Frontend
```bash
cd Frontend
npm run dev
```