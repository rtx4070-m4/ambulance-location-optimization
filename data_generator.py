
import pandas as pd
import numpy as np

def generate_data(n=50, seed=42):
    np.random.seed(seed)
    data = pd.DataFrame({
        "id": range(n),
        "x": np.random.uniform(0,20,n),
        "y": np.random.uniform(0,20,n),
        "demand": np.random.randint(1,100,n)
    })
    data.to_csv("data/synthetic_data.csv", index=False)
    return data

if __name__ == "__main__":
    generate_data()
