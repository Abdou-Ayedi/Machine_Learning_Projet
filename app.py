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

    #  Save prediction to history
    new_row = {
        "Age": new_customer.loc[0,'Age'],
        "Frequency": new_customer.loc[0,'Frequency'],
        "MonetaryTotal": new_customer.loc[0,'MonetaryTotal'],
        "SupportTicketsCount": new_customer.loc[0,'SupportTicketsCount'],
        "SatisfactionScore": new_customer.loc[0,'SatisfactionScore'],
        "Region": new_customer.loc[0,'Region'],
        "SpendingCategory": new_customer.loc[0,'SpendingCategory'],
        "CustomerType": new_customer.loc[0,'CustomerType'],
        "ChurnProbability": probability
    }

    history = pd.read_csv("data/predictions_history.csv")
    history = pd.concat([history, pd.DataFrame([new_row])])
    history.to_csv("data/predictions_history.csv",index=False)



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


@app.route("/analytics")
def analytics():

    df = pd.read_csv("data/predictions_history.csv")

    total = len(df)

    churn_rate = (df["ChurnProbability"] > 15).mean()*100
    avg_sat = df["SatisfactionScore"].mean()
    avg_spend = df["MonetaryTotal"].mean()
    high_risk = (df["ChurnProbability"] > 20).sum()

    loyal = (df["ChurnProbability"] <= 15).sum()
    churn = (df["ChurnProbability"] > 15).sum()

    
    churn_region = (
        df.groupby("Region")["ChurnProbability"]
        .mean()
        .reset_index()
    )

    churn_region.columns = ["region","churn"]

    churn_region["churn"] = churn_region["churn"].round(2)


    satisfaction = df.groupby("SatisfactionScore").size().reset_index(name="count")
    satisfaction.columns = ["score","count"]
    df["tenureGroup"] = pd.cut(
    df["Age"],
    bins=[0,25,35,45,60,100],
    labels=["18-25","25-35","35-45","45-60","+60"]
)

    tenureRisk = df.groupby("tenureGroup")["ChurnProbability"].mean().reset_index()
    tenureRisk["risk"] = tenureRisk["ChurnProbability"].round(2)

    df["segment"] = pd.cut(
    df["ChurnProbability"],
    bins=[0,10,15,30,100],
    labels=["Champion","Fidèle","Potentiel","Dormant"]
)

    rfm = df["segment"].value_counts().reset_index()
    rfm.columns = ["name","value"]

    return jsonify({
        "totalCustomers":total,
        "churnRate":round(churn_rate,2),
        "avgSatisfaction":round(avg_sat,2),
        "avgSpend":round(avg_spend,2),
        "highRiskCustomers":int(high_risk),
        "loyal":int(loyal),
        "churn":int(churn),
        "churnByRegion":churn_region.to_dict(orient="records"),
        "satisfactionDistribution":satisfaction.to_dict(orient="records"),
        "tenureRisk": tenureRisk.to_dict(orient="records"),
        "rfmSegments": rfm.to_dict(orient="records"),
    })



app.run(debug=True)