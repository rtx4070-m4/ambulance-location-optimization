
import streamlit as st
import pandas as pd
from src.mclp_exact import solve_mclp
from src.greedy_mclp import greedy_mclp

data = pd.read_csv("data/synthetic_data.csv")

st.title("Ambulance Optimization")

p = st.slider("Number of ambulances",1,10,5)

if st.button("Run"):
    res1 = solve_mclp(data,p)
    res2 = greedy_mclp(data,p)

    st.write("Exact:", res1)
    st.write("Greedy:", res2)
