import pandas as pd
import numpy as np      
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
from sklearn.model_selection import train_test_split
df = pd.read_csv('../retail_customers_COMPLETE_CATEGORICAL.csv')

from utils import (
    clean_outliers,
    parse_dates,
    feature_engineering,
    remove_useless_features
)
def main():

    # 1️⃣ Load Data
    df = pd.read_csv('../retail_customers_COMPLETE_CATEGORICAL.csv')

    # 2️⃣ Cleaning & Feature Engineering
    df = clean_outliers(df)
    df = parse_dates(df)
    df = feature_engineering(df)
    df = remove_useless_features(df)
    df["Churn"].value_counts(normalize=True)
    df["Age"] = df["Age"].fillna(df["Age"].mean())



    X = df.drop("Churn", axis=1)
    y = df["Churn"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y,
        test_size=0.2,
        random_state=42,
        stratify=y
    )
   

 
    num_imputer = SimpleImputer(strategy="mean")
    X_train["AvgDaysBetweenPurchases"] = num_imputer.fit_transform(X_train["AvgDaysBetweenPurchases"].values.reshape(-1, 1))
    X_test["AvgDaysBetweenPurchases"] = num_imputer.transform(X_test["AvgDaysBetweenPurchases"].values.reshape(-1, 1))
    X_train["SatisfactionScore"] = num_imputer.fit_transform(X_train["SatisfactionScore"].values.reshape(-1, 1))
    X_test["SatisfactionScore"] = num_imputer.transform(X_test["SatisfactionScore"].values.reshape(-1, 1))
    X_train["SupportTicketsCount"] = num_imputer.fit_transform(X_train["SupportTicketsCount"].values.reshape(-1, 1))
    X_test["SupportTicketsCount"] = num_imputer.transform(X_test["SupportTicketsCount"].values.reshape(-1, 1))

    cols = X_train.columns

    X_train = pd.DataFrame(X_train, columns=cols)
    X_test  = pd.DataFrame(X_test,  columns=cols)


    # Sauvegarde dans data / train_test /
    X_train.to_csv("../data/train_test/X_train.csv", index=False)
    X_test.to_csv("../data/train_test/X_test.csv", index=False)
    y_train.to_csv("../data/train_test/y_train.csv", index=False)
    y_test.to_csv("../data/train_test/y_test.csv", index=False)

if __name__ == "__main__":
    main()

