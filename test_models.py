
import pandas as pd
from src.data_generator import generate_data
from src.mclp_exact import solve_mclp

def test_mclp():
    data = generate_data(20)
    res = solve_mclp(data, p=3)
    assert len(res)==3
