import pandas as pd

df = pd.read_csv("agaricus-lepiota.data", header=None)

df.to_excel("dataset.xlsx", index=False, header=False)

print("Created dataset.xlsx")