
import pulp
import pandas as pd
import numpy as np
from src.utils import distance

def solve_mclp(data, p=5, radius=5):
    n = len(data)
    model = pulp.LpProblem("MCLP", pulp.LpMaximize)

    x = pulp.LpVariable.dicts("x", range(n), 0, 1, pulp.LpBinary)
    y = pulp.LpVariable.dicts("y", range(n), 0, 1, pulp.LpBinary)

    model += pulp.lpSum(data.loc[i,"demand"] * y[i] for i in range(n))

    for i in range(n):
        model += y[i] <= pulp.lpSum(
            x[j] for j in range(n)
            if distance(data.loc[i,["x","y"]].values, data.loc[j,["x","y"]].values) <= radius
        )

    model += pulp.lpSum(x[j] for j in range(n)) == p

    model.solve()
    return [j for j in range(n) if x[j].value()==1]
