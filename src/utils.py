import pandas as pd
import numpy as np


def clean_outliers(df):
    df["SupportTicketsCount"] = df["SupportTicketsCount"].replace([-1, 999], np.nan)
    df["SatisfactionScore"] = df["SatisfactionScore"].replace([-1, 99], np.nan)
    return df


def parse_dates(df):
    df['RegistrationDate'] = pd.to_datetime(
        df['RegistrationDate'],
        dayfirst=True,
        errors='coerce'
    )

    df["RegYear"] = df["RegistrationDate"].dt.year
    df["RegMonth"] = df["RegistrationDate"].dt.month
    df["RegDay"] = df["RegistrationDate"].dt.day
    df["RegWeekday"] = df["RegistrationDate"].dt.weekday

    df.drop(columns=['RegistrationDate'], inplace=True)
    return df


def feature_engineering(df):
    df["MonetaryPerDay"] = df["MonetaryTotal"] / (df["Recency"] + 1)
    df["AvgBasketValue"] = df["MonetaryTotal"] / df["Frequency"]
    df["TenureRatio"] = df["Recency"] / (df["CustomerTenureDays"] + 1)
    return df


def remove_useless_features(df):
    if "NewsletterSubscribed" in df.columns:
        df.drop(columns=['NewsletterSubscribed'], inplace=True)

    if "LastLoginIP" in df.columns:
        df["IsPrivateIP"] = df["LastLoginIP"].apply(
            lambda x: 1 if isinstance(x, str) and x.startswith("192.") else 0
        )
        df.drop(columns=['LastLoginIP'], inplace=True)

    # Remove columns with >50% missing
    missing_percent = df.isna().mean()
    cols_to_drop = missing_percent[missing_percent > 0.5].index
    df.drop(cols_to_drop, axis=1, inplace=True)

    return df
