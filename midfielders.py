#Who is the Most Creative Midfielder
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import zscore


#Dealing with the CSV File
BASE_DIR = Path("data.csv").resolve().parent
DATA_PATH = BASE_DIR/"data.csv"

#Weights of Each Stat
Weights = {
    "Assists":0.10,
    "xA":0.25,
    "Chances Created":0.20,
    "Big Chances Created":0.25,
    "Line Breaking Passes":0.20,
}

#Loaded CSV
df=pd.read_csv(DATA_PATH).set_index("Player")
print(df)

#Ensuring Weights Stay Equal to 1 if Ever Changed
assert round(sum(Weights.values()),2) == 1

#Calculating Z-Score
cols=list(Weights.keys())
df_zscore = df[cols].apply(zscore)

#Calculating Weighted Z-Score
df_weighted = df_zscore.dot(pd.Series(Weights))
print(df_weighted)  

#Identifying the Most Creative Midfielder
most_creative = df_weighted.idxmax()
print(f"The most creative midfielder is: {most_creative}")
