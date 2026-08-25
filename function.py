import pandas as pd

def read_csv(filename):
    return pd.read_csv(filename)

input_data = pd.read_csv("input.csv", header=None)
for filename in input_data[0]:
    data = read_csv(filename + ".csv")
    print(data)
    history = pd.DataFrame([[filename]])
    history.to_csv("history.csv",mode="a",header=False,index=False)