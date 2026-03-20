
import pandas as pd
import numpy as np
from src.utils import distance

def greedy_mclp(data, p=5, radius=5):
    selected = []
    covered = set()

    for _ in range(p):
        best = None
        best_cover = 0

        for i,row in data.iterrows():
            if i in selected: continue
            cover = []
            for j,row2 in data.iterrows():
                if distance(np.array([row.x,row.y]), np.array([row2.x,row2.y])) <= radius:
                    cover.append(j)
            new_cover = len(set(cover) - covered)
            if new_cover > best_cover:
                best_cover = new_cover
                best = i

        selected.append(best)
        for j,row2 in data.iterrows():
            if distance(np.array([data.loc[best].x,data.loc[best].y]), np.array([row2.x,row2.y])) <= radius:
                covered.add(j)

    return selected
