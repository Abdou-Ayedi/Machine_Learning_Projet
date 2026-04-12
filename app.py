from flask import Flask, request, jsonify
import pandas as pd
import joblib


from flask_cors import CORS

app = Flask(__name__)
CORS(app)
pipeline = joblib.load("models/churn_pipeline.pkl")
X_train = pd.read_csv("data/train_test/X_train.csv")
@app.route("/")
def home():
    return "✅ Churn ML API is Running"
@app.route("/predict", methods=["POST"])
def predict():

    data = request.json
    print("React sent this:", data)   # ✅ ADD THIS
    # ✅ Create customer template
    new_customer = X_train.iloc[0:1].copy()

    # for col in new_customer.select_dtypes(include=["int64","float64"]).columns:
    #     new_customer.loc[0,col] = 0
    for col in new_customer.select_dtypes(include=["int64","float64"]).columns:

        if X_train[col].dtype == "int64":
            new_customer.loc[0,col] = int(X_train[col].mean())

        else:
            new_customer.loc[0,col] = float(X_train[col].mean())

    for col in new_customer.select_dtypes(include=['object']).columns:
        new_customer.loc[0,col] = X_train[col].mode()[0]

    # ✅ Fill dashboard inputs
    new_customer.loc[0,'Age'] = int(data['age'])
    new_customer.loc[0,'Frequency'] = int(data['purchaseFrequency'])
    new_customer.loc[0,'MonetaryTotal'] = float(data['monetaryTotal'])
    new_customer.loc[0,'SupportTicketsCount'] = int(data['supportTickets'])
    new_customer.loc[0,'SatisfactionScore'] = float(data['satisfactionScore'])
    new_customer.loc[0,'Region'] = data['region']
    new_customer.loc[0,'SpendingCategory'] = data['spendingCategory']
    new_customer.loc[0,'CustomerType'] = data['customerType']


    probability = pipeline.predict_proba(new_customer)[0][1] * 100
    print("PCA churn probability:", probability)
    if probability > 40:
        risk = "high"
    elif probability > 15:
        risk = "medium"
    else:
        risk = "low"

    return jsonify({
        "riskLevel": risk,
        "probability": round(probability,2),
        "confidence": round(probability+5,2)
    })

app.run(debug=True)