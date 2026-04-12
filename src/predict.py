import joblib
import pandas as pd

def main():

    # LOAD PIPELINE
    pipeline = joblib.load("../models/churn_pipeline_1.pkl")
    print("✅ PCA Pipeline loaded successfully")

    # LOAD TRAIN STRUCTURE (RAW ORIGINAL FEATURES)
    X_train = pd.read_csv("../data/train_test/X_train.csv")

    # CREATE FULL CUSTOMER TEMPLATE
    new_customer = X_train.iloc[0:1].copy()

    # SET NUMERIC = 0
    for col in new_customer.select_dtypes(include=['int64','float64']).columns:
        new_customer.loc[0,col] = 0

    # SET CATEGORICAL DEFAULT
    for col in new_customer.select_dtypes(include=['object']).columns:
        new_customer.loc[0,col] = X_train[col].mode()[0]

    # NOW ENTER DASHBOARD INPUTS ONLY
    new_customer.loc[0,'Age'] = 22
    new_customer.loc[0,'Frequency'] = 1
    new_customer.loc[0,'MonetaryTotal'] = 20
    new_customer.loc[0,'SupportTicketsCount'] = 7
    new_customer.loc[0,'SatisfactionScore'] = 1
    new_customer.loc[0,'Region'] = "Autre"
    new_customer.loc[0,'CustomerType'] = "Perdu"
    new_customer.loc[0,'SpendingCategory'] = "Low"

    # PREDICT
    prediction = pipeline.predict(new_customer)[0]

    probability = pipeline.predict_proba(new_customer)[0][1]*100

    print("Model churn probability:", probability)

    if prediction == 1:
        print("⚠️ This customer will likely CHURN")
    else:
        print("✅ This customer will likely STAY")

if __name__ == "__main__":
    main()