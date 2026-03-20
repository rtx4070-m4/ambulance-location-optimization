
import pulp
import pandas as pd
import numpy as np
from src.utils import distance

def solve_pmedian(data, p=5):
    n = len(data)
    model = pulp.LpProblem("pMedian", pulp.LpMinimize)

    x = pulp.LpVariable.dicts("x", range(n), 0,1, pulp.LpBinary)
    z = pulp.LpVariable.dicts("z", (range(n),range(n)),0,1,pulp.LpBinary)

    model += pulp.lpSum(
        data.loc[i,"demand"] * distance(data.loc[i,["x","y"]].values,
        data.loc[j,["x","y"]].values) * z[i][j]
        for i in range(n) for j in range(n)
    )

    for i in range(n):
        model += pulp.lpSum(z[i][j] for j in range(n)) == 1

    for i in range(n):
        for j in range(n):
            model += z[i][j] <= x[j]

    model += pulp.lpSum(x[j] for j in range(n)) == p

    model.solve()
    return [j for j in range(n) if x[j].value()==1]
