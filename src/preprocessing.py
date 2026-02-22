import pandas as pd
import numpy as np      
from sklearn.preprocessing import StandardScaler, OneHotEncoder
df = pd.read_csv('../RetailCustomers.csv')


df["SupportTicketsCount"] = df["SupportTicketsCount"].replace([-1, 999], np.nan)
df["SatisfactionScore"] = df["SatisfactionScore"].replace([-1, 99], np.nan)

df['RegistrationDate'] = pd.to_datetime(df['RegistrationDate'],dayfirst=True, errors='coerce')
df["RegYear"] = df["RegistrationDate"].dt.year
df["RegMonth"] = df["RegistrationDate"].dt.month
df["RegDay"] = df["RegistrationDate"].dt.day
df["RegWeekday"] = df["RegistrationDate"].dt.weekday
df.drop(columns=['RegistrationDate'], inplace=True)
df.drop(columns=['NewsletterSubscribed'], inplace=True)

df["IsPrivateIP"] = df["LastLoginIP"].apply(
    lambda x: 1 if x.startswith("192.") else 0
)
print(df['Churn'])
df.drop(columns=['LastLoginIP'], inplace=True)
df["Churn"].value_counts(normalize=True)



